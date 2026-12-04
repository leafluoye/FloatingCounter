import ctypes
from ctypes import wintypes
import json
import threading
from typing import Callable, Optional

import webview

from counter_app.config import CounterItem
from counter_app.i18n import get_text
from counter_app.templates import build_counter_html, sanitize_css
from counter_app.win32_api import (
    SWP_NOACTIVATE,
    SWP_NOZORDER,
    activate_window,
    enable_dwm_transparency,
    get_cursor_pos,
    get_monitor_work_area_at_point,
    get_primary_work_area,
    get_root_hwnd,
    get_window_dpi_scale,
    get_window_rect,
    is_window_in_any_monitor,
    move_window_phys,
    set_click_through,
    set_tool_window,
    set_window_topmost,
    show_popup_menu,
    show_window_no_activate,
)


class _CounterJsApi:
    def __init__(self, owner: "WebViewCounter"):
        self._owner = owner

    def on_mouse_down(self, screen_x: float = 0, screen_y: float = 0):
        self._owner._handle_mouse_down()

    def on_mouse_drag(self, screen_x: float = 0, screen_y: float = 0):
        self._owner._handle_mouse_drag()

    def on_mouse_up(self, screen_x: float = 0, screen_y: float = 0):
        self._owner._handle_mouse_up()

    def activate_window(self):
        self._owner._activate_for_edit()

    def commit_value(self, new_val: int):
        try:
            self._owner.set_value(int(new_val))
        except Exception:
            pass

    def on_context_menu(self, screen_x: float = 0, screen_y: float = 0):
        self._owner._handle_context_menu()

    def on_size_change(self, logical_w: int, logical_h: int):
        self._owner._handle_size_change(int(logical_w), int(logical_h))


class WebViewCounter:
    def __init__(
        self,
        item: CounterItem,
        on_data_changed: Callable[[], None],
        on_open_settings: Callable[[], None],
        on_exit_app: Callable[[], None],
        on_value_changed: Optional[Callable[[str, int], None]] = None,
        lang: str = "zh-CN",
        on_toggle_language: Optional[Callable[[], None]] = None,
    ):
        self.item = item
        self.on_data_changed = on_data_changed
        self.on_open_settings = on_open_settings
        self.on_exit_app = on_exit_app
        self.on_value_changed = on_value_changed
        self.lang = lang
        self.on_toggle_language = on_toggle_language

        self._api = _CounterJsApi(self)
        self._window: Optional[webview.Window] = None
        self._hwnd: Optional[int] = None
        self._loaded = False
        self._destroyed = False
        self._is_shown = False

        self._drag_cursor_start = (0, 0)
        self._drag_win_start = (0, 0)
        self._is_dragging = False
        self._last_logical_size = (0, 0)
        self._lock = threading.Lock()

        html = build_counter_html(
            title=self.item.name,
            value=self.item.value,
            show_title=self.item.show_title,
            bg_color=self.item.bg_color,
            fg_color=self.item.fg_color,
            font_size=self.item.font_size,
            opacity=self.item.opacity,
            enable_custom_css=self.item.enable_custom_css,
            custom_css=self.item.custom_css,
            title_font_size=self.item.title_font_size,
        )

        self._window = webview.create_window(
            title=self.item.name,
            html=html,
            js_api=self._api,
            width=150,
            height=90,
            min_size=(60, 40),
            resizable=False,
            frameless=True,
            easy_drag=False,
            shadow=False,
            transparent=True,
            on_top=self.item.always_on_top,
            hidden=True, # 初始隐藏，防止屏幕中央闪烁
        )
        self._window.events.loaded += self._on_loaded

    def _on_loaded(self):
        if self._destroyed or not self._window:
            return
        self._loaded = True
        try:
            self._hwnd = self._window.native.Handle.ToInt64()
        except Exception:
            self._hwnd = None

        if self._hwnd:
            self._apply_window_transparency()
            set_tool_window(self._hwnd)
            set_window_topmost(self._hwnd, self.item.always_on_top)
            set_click_through(self._hwnd, self.item.click_through)
            self._restore_initial_position()

        self.apply_style_and_metadata()
        self._push_value(self.item.value, "")

        # 加载并应用样式后，如果配置为可见，则无激活显示窗口（避免启动抢焦点）
        if self.item.visible:
            if self._hwnd:
                show_window_no_activate(self._hwnd)
            else:
                self._window.show()
            self._is_shown = True
            self._run_js("window.syncContentSize && window.syncContentSize();")

    def _apply_window_transparency(self):
        if self._destroyed or not self._window:
            return
        try:
            form = getattr(self._window, "native", None)
            if form is not None:
                from System import Action
                from System.Drawing import Color

                def _apply():
                    form.BackColor = Color.Black
                    if self._hwnd:
                        enable_dwm_transparency(self._hwnd)
                    form.Invalidate()

                if form.InvokeRequired:
                    form.Invoke(Action(_apply))
                else:
                    _apply()
            elif self._hwnd:
                enable_dwm_transparency(self._hwnd)
        except Exception:
            if self._hwnd:
                enable_dwm_transparency(self._hwnd)

    def _restore_initial_position(self):
        if not self._hwnd:
            return
        left, top, right, bottom = get_window_rect(self._hwnd)
        w = max(80, right - left)
        h = max(50, bottom - top)

        cur_x = self.item.x
        cur_y = self.item.y
        if cur_x is None or cur_y is None or not is_window_in_any_monitor(cur_x, cur_y, w, h):
            rc = get_primary_work_area()
            cur_x = rc[2] - w - 80
            cur_y = rc[1] + 120
            self.item.x = cur_x
            self.item.y = cur_y
            self.on_data_changed()

        move_window_phys(self._hwnd, cur_x, cur_y)

    def _run_js(self, script: str):
        if self._destroyed or not self._loaded or not self._window:
            return
        try:
            self._window.run_js(script)
        except Exception:
            pass

    def _handle_mouse_down(self):
        if not self._hwnd:
            return
        self._drag_cursor_start = get_cursor_pos()
        left, top, _, _ = get_window_rect(self._hwnd)
        self._drag_win_start = (left, top)
        self._is_dragging = False

    def _handle_mouse_drag(self):
        if not self._hwnd:
            return
        cx, cy = get_cursor_pos()
        dx = cx - self._drag_cursor_start[0]
        dy = cy - self._drag_cursor_start[1]
        if abs(dx) > 2 or abs(dy) > 2:
            self._is_dragging = True
            new_x = self._drag_win_start[0] + dx
            new_y = self._drag_win_start[1] + dy
            move_window_phys(self._hwnd, new_x, new_y)

    def _handle_mouse_up(self):
        if self._is_dragging and self._hwnd:
            left, top, _, _ = get_window_rect(self._hwnd)
            self.item.x = left
            self.item.y = top
            self.on_data_changed()
        self._is_dragging = False

    def _activate_for_edit(self):
        if self._hwnd:
            try:
                activate_window(self._hwnd)
            except Exception:
                pass

    def _handle_double_click(self):
        self._activate_for_edit()
        self._run_js("window.startInlineEdit && window.startInlineEdit();")

    def _handle_size_change(self, logical_w: int, logical_h: int):
        if self._destroyed or not self._hwnd:
            return
        if (logical_w, logical_h) == self._last_logical_size:
            return
        self._last_logical_size = (logical_w, logical_h)

        scale = get_window_dpi_scale(self._hwnd)
        phys_w = max(60, int(round(logical_w * scale)))
        phys_h = max(40, int(round(logical_h * scale)))

        left, top, right, bottom = get_window_rect(self._hwnd)
        # 计算当前窗口中心点，用于匹配显示器
        cx = (left + right) // 2
        cy = (top + bottom) // 2
        
        # 获取当前窗口所在的显示器工作区，防止跳回主屏
        rc = get_monitor_work_area_at_point(cx, cy)

        orig_x = self.item.x if self.item.x is not None else left
        orig_y = self.item.y if self.item.y is not None else top
        cur_x, cur_y = orig_x, orig_y

        # 边界保护：如果变宽/变高后超出当前显示器，则向内靠拢
        if cur_x + phys_w > rc[2]:
            cur_x = max(rc[0], rc[2] - phys_w - 10)
        if cur_y + phys_h > rc[3]:
            cur_y = max(rc[1], rc[3] - phys_h - 10)
        if cur_x < rc[0]:
            cur_x = rc[0]
        if cur_y < rc[1]:
            cur_y = rc[1]

        if (cur_x != orig_x or cur_y != orig_y) and self.item.x is not None and self.item.y is not None:
            self.item.x = int(cur_x)
            self.item.y = int(cur_y)
            self.on_data_changed()

        real_hwnd = get_root_hwnd(self._hwnd)
        ctypes.windll.user32.SetWindowPos(
            wintypes.HWND(real_hwnd),
            None,
            int(cur_x),
            int(cur_y),
            int(phys_w),
            int(phys_h),
            SWP_NOZORDER | SWP_NOACTIVATE,
        )

    def _handle_context_menu(self):
        cx, cy = get_cursor_pos()
        menu_items = [
            {"id": "edit", "label": get_text("menu.edit", self.lang)},
            {"id": "reset", "label": get_text("menu.reset", self.lang)},
            {"separator": True},
            {"id": "toggle_title", "label": get_text("menu.hide_title", self.lang) if self.item.show_title else get_text("menu.show_title", self.lang)},
            {"id": "toggle_top", "label": get_text("menu.topmost", self.lang), "checked": self.item.always_on_top},
            {"id": "toggle_ct", "label": get_text("menu.click_through", self.lang), "checked": self.item.click_through},
            {"separator": True},
            {"id": "settings", "label": get_text("menu.settings", self.lang)},
        ]
        if self.on_toggle_language:
            menu_items.append({"id": "switch_lang", "label": get_text("menu.switch_lang", self.lang)})
        menu_items.append({"id": "exit", "label": get_text("menu.exit", self.lang)})

        chosen = show_popup_menu(menu_items, cx, cy)
        if chosen == "edit":
            self._handle_double_click()
        elif chosen == "reset":
            self.reset_value()
        elif chosen == "toggle_title":
            self.toggle_title()
        elif chosen == "toggle_top":
            self.toggle_topmost()
        elif chosen == "toggle_ct":
            self.toggle_click_through()
        elif chosen == "settings":
            if self.on_open_settings:
                self.on_open_settings()
        elif chosen == "switch_lang":
            if self.on_toggle_language:
                self.on_toggle_language()
        elif chosen == "exit":
            if self.on_exit_app:
                self.on_exit_app()

    def _push_value(self, value: int, change_type: str):
        js_arg_type = json.dumps(change_type)
        self._run_js(f"window.updateValue && window.updateValue({int(value)}, {js_arg_type});")

    def _notify_value_updated(self, val: int, notify: bool = True):
        self.on_data_changed()
        if notify and self.on_value_changed:
            try:
                self.on_value_changed(self.item.id, int(val))
            except Exception:
                pass

    def inc_value(self, notify: bool = True):
        with self._lock:
            self.item.value += 1
            val = self.item.value
        self._push_value(val, "inc")
        self._notify_value_updated(val, notify=notify)

    def dec_value(self, notify: bool = True):
        with self._lock:
            self.item.value -= 1
            val = self.item.value
        self._push_value(val, "dec")
        self._notify_value_updated(val, notify=notify)

    def reset_value(self, notify: bool = True):
        with self._lock:
            self.item.value = 0
            val = self.item.value
        self._push_value(val, "reset")
        self._notify_value_updated(val, notify=notify)

    def set_value(self, val: int, notify: bool = True):
        with self._lock:
            old_val = self.item.value
            self.item.value = int(val)
            new_val = self.item.value
        change_type = "inc" if new_val > old_val else ("dec" if new_val < old_val else "")
        self._push_value(new_val, change_type)
        self._notify_value_updated(new_val, notify=notify)

    def toggle_title(self):
        self.item.show_title = not self.item.show_title
        self.apply_style_and_metadata()
        self.on_data_changed()

    def toggle_topmost(self):
        self.item.always_on_top = not self.item.always_on_top
        if self._hwnd:
            set_window_topmost(self._hwnd, self.item.always_on_top)
        self.on_data_changed()

    def toggle_click_through(self):
        self.set_click_through_state(not self.item.click_through)
        self.on_data_changed()

    def set_click_through_state(self, enable: bool):
        self.item.click_through = bool(enable)
        if self._hwnd:
            set_click_through(self._hwnd, self.item.click_through)

    def set_visible(self, visible: bool):
        target_visible = bool(visible)
        self.item.visible = target_visible
        if not self._window or self._destroyed:
            return
        if target_visible == getattr(self, "_is_shown", False):
            return
        try:
            if target_visible:
                if self._hwnd:
                    show_window_no_activate(self._hwnd)
                    self._apply_window_transparency()
                    set_tool_window(self._hwnd)
                    set_window_topmost(self._hwnd, self.item.always_on_top)
                    set_click_through(self._hwnd, self.item.click_through)
                else:
                    self._window.show()
                self._is_shown = True
                self._run_js("window.syncContentSize && window.syncContentSize();")
            else:
                self._window.hide()
                self._is_shown = False
        except Exception:
            pass

    def apply_style_and_metadata(self):
        if self._destroyed:
            return
        css_vars = {
            "--bg-color": str(self.item.bg_color),
            "--fg-color": str(self.item.fg_color),
            "--font-size": f"{int(self.item.font_size)}px",
            "--title-font-size": f"{int(self.item.title_font_size)}px",
            "--opacity": str(float(self.item.opacity)),
        }
        safe_css = sanitize_css(self.item.custom_css)
        self._run_js(
            f"window.updateStyleVars && window.updateStyleVars({json.dumps(css_vars)}, {json.dumps(safe_css)}, {json.dumps(bool(self.item.enable_custom_css))});"
        )
        self._run_js(
            f"window.updateMetadata && window.updateMetadata({json.dumps(self.item.name)}, {json.dumps(bool(self.item.show_title))});"
        )
        self._run_js(f"window.updateValue && window.updateValue({int(self.item.value)}, '');")
        if self._hwnd:
            set_window_topmost(self._hwnd, self.item.always_on_top)
            set_click_through(self._hwnd, self.item.click_through)

    def destroy(self):
        if self._destroyed:
            return
        self._destroyed = True
        if self._window:
            try:
                self._window.destroy()
            except Exception:
                pass
            self._window = None
