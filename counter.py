import copy
import ctypes
import queue
import sys
import threading
from typing import Callable, Dict, List, Optional

# 必须在导入 GUI/WebView 之前尽早启用高 DPI 感知
from counter_app.win32_api import (
    create_single_instance_mutex,
    enable_dpi_awareness,
    set_tool_window,
)

enable_dpi_awareness()

import webview

from counter_app.auto_counter import AutoCounterEngine
from counter_app.config import (
    AppConfig,
    CounterItem,
    DebouncedConfigSaver,
    create_default_config,
    get_app_icon_path,
    get_default_config_path,
    load_config,
)
from counter_app.hotkeys import HotkeyPoller
from counter_app.i18n import detect_system_language, get_text
from counter_app.obs_server import ObsBrowserServer
from counter_app.tray import NativeSystemTray
from counter_app.webview_settings import WebViewSettings
from counter_app.webview_ui import WebViewCounter


class FloatingCounterApp:
    def __init__(self):
        self.config_path = get_default_config_path()
        self.config: AppConfig = load_config(self.config_path)
        self.saver = DebouncedConfigSaver(self.config, self.config_path, delay_sec=0.5)

        self.windows: Dict[str, WebViewCounter] = {}
        self._last_known_values: Dict[str, int] = {}
        self.settings_window: Optional[WebViewSettings] = None

        self._action_queue: "queue.Queue[Optional[Callable[[], None]]]" = queue.Queue()
        self._running = True
        self._worker_thread = threading.Thread(
            target=self._process_actions, daemon=True, name="AppActionWorker"
        )

        self.hotkey_poller = HotkeyPoller(poll_interval=0.010)
        self.hotkey_poller.strict_single_key_hotkeys = self.config.strict_single_key_hotkeys
        self.auto_engine = AutoCounterEngine(on_counter_action=self._request_auto_counter_action)
        self.hotkey_poller.set_event_listener(self.auto_engine.process_frame)

        self.tray = NativeSystemTray(
            app_title=get_text("app.name", self.config.language),
            on_open_settings=self._request_open_settings,
            on_toggle_all_click_through=self._request_toggle_all_click_through,
            on_create_counter=self._request_create_counter,
            on_exit=self._request_exit,
            get_counters_info=self._get_counters_info_for_tray,
            on_counter_action=self._handle_tray_counter_action,
            lang=self.config.language,
            on_toggle_language=self._request_toggle_language,
        )

        # 隐藏的 Master 宿主窗口，保证全部计数器隐藏/关闭或重建时 WebView2 事件循环不提前退出
        self._master_window = webview.create_window(
            title="FloatingCounterHost",
            html="<html><body></body></html>",
            hidden=True,
            width=10,
            height=10,
            min_size=(10, 10),
            frameless=True,
        )

        self.obs_server = ObsBrowserServer()
        self._is_previewing = False
        self._sync_counter_windows(self.config.counters)
        if self.config.obs_server_enabled:
            self.obs_server.start(self.config.obs_server_port)
        self._rebind_hotkeys()

    def _on_counter_data_changed(self):
        # 仅在非预览模式下允许防抖保存，避免预览修改意外落盘
        if not self._is_previewing:
            self.saver.notify_changed()

    def _on_webview_ready(self):
        try:
            if getattr(self._master_window, "native", None):
                set_tool_window(self._master_window.native.Handle.ToInt64())
        except Exception:
            pass

        self._worker_thread.start()
        self.hotkey_poller.start()
        self.tray.start()

    def _enqueue(self, fn: Callable[[], None]):
        if self._running:
            self._action_queue.put(fn)

    def _process_actions(self):
        while self._running:
            fn = self._action_queue.get()
            if fn is None:
                break
            try:
                fn()
            except Exception:
                pass

    def _sync_counter_windows(
        self,
        target_counters: List[CounterItem],
        sync_value: bool = False,
        is_preview: bool = False,
    ):
        target_ids = {c.id for c in target_counters}

        for cid in list(self.windows.keys()):
            if cid not in target_ids:
                try:
                    self.windows[cid].destroy()
                except Exception:
                    pass
                del self.windows[cid]

        for item in target_counters:
            if item.id in self.windows:
                win = self.windows[item.id]
                # 预览模式下避免直接改写 self.config.counters 所引用的同一对象，防止未保存就被污染
                if is_preview and any(win.item is cfg_item for cfg_item in self.config.counters):
                    win.item = copy.deepcopy(win.item)

                win.item.name = item.name
                win.item.show_title = item.show_title
                if sync_value:
                    win.item.value = int(item.value)
                else:
                    item.value = win.item.value
                win.item.hotkey_inc = item.hotkey_inc
                win.item.hotkey_dec = item.hotkey_dec
                win.item.hotkey_reset = item.hotkey_reset
                win.item.always_on_top = item.always_on_top
                win.item.click_through = item.click_through
                win.item.opacity = item.opacity
                win.item.bg_color = item.bg_color
                win.item.fg_color = item.fg_color
                win.item.font_size = item.font_size
                win.item.title_font_size = item.title_font_size
                win.item.visible = item.visible
                win.item.enable_custom_css = item.enable_custom_css
                win.item.custom_css = item.custom_css
                win.item.css_template_name = item.css_template_name
                win.item.enable_auto_count = item.enable_auto_count
                win.item.auto_rules = list(item.auto_rules)
                win.item.enable_custom_rule_script = item.enable_custom_rule_script
                win.item.custom_rule_script = item.custom_rule_script
                win.item.rule_script_template_name = item.rule_script_template_name
                win.item.hotkey_hold_repeat = item.hotkey_hold_repeat
                win.item.hotkey_hold_delay = item.hotkey_hold_delay
                win.item.hotkey_hold_interval = item.hotkey_hold_interval

                if win.item.x is not None:
                    item.x = win.item.x
                if win.item.y is not None:
                    item.y = win.item.y

                if not is_preview:
                    # 非预览模式下，确保 self.config.counters 持有同一个 win.item 对象，保持单一数据源
                    for idx, cfg_item in enumerate(self.config.counters):
                        if cfg_item.id == item.id and cfg_item is not win.item:
                            self.config.counters[idx] = win.item

                win.apply_style_and_metadata()
                win.set_visible(item.visible)
            else:
                win_item = copy.deepcopy(item) if is_preview else item
                win = WebViewCounter(
                    item=win_item,
                    on_data_changed=self._on_counter_data_changed,
                    on_open_settings=self._request_open_settings,
                    on_exit_app=self._request_exit,
                    on_value_changed=self._on_counter_value_changed,
                    lang=self.config.language,
                    on_toggle_language=self._request_toggle_language,
                )
                self.windows[item.id] = win
            self._last_known_values[item.id] = int(self.windows[item.id].item.value)

        current_items = [w.item for w in self.windows.values()]
        self.auto_engine.update_counters(current_items)
        self.obs_server.sync_counters(current_items)

    def _on_counter_value_changed(self, counter_id: str, new_value: int, depth: int = 0):
        old_value = self._last_known_values.get(counter_id, int(new_value))
        self._last_known_values[counter_id] = int(new_value)
        for item in self.config.counters:
            if item.id == counter_id:
                item.value = int(new_value)
        if self.settings_window and self.settings_window.is_alive():
            self.settings_window.push_value_update(counter_id, int(new_value))
        if int(new_value) != old_value:
            change_type = "inc" if int(new_value) > old_value else "dec"
        else:
            change_type = ""
        self.obs_server.notify_value_change(counter_id, int(new_value), change_type=change_type)
        self.auto_engine.notify_value_change(counter_id, old_value, int(new_value), depth=depth)

    def _request_auto_counter_action(self, counter_id: str, action: str, amount: int = 1):
        depth = getattr(self.auto_engine, "current_dispatch_depth", 0)
        self._enqueue(lambda d=depth: self._action_counter(counter_id, action, amount, depth=d))

    def _rebind_hotkeys(self):
        bindings = []

        if self.config.global_toggle_click_through:
            def _toggle_all():
                self._enqueue(self._toggle_all_click_through)
            bindings.append((self.config.global_toggle_click_through, _toggle_all))

        for item in self.config.counters:
            cid = item.id
            repeat_cfg = (
                (float(item.hotkey_hold_delay), float(item.hotkey_hold_interval))
                if getattr(item, "hotkey_hold_repeat", False)
                else None
            )

            if item.hotkey_inc:
                def _inc(i=cid):
                    self._enqueue(lambda: self._action_counter(i, "inc"))
                bindings.append((item.hotkey_inc, _inc, repeat_cfg))

            if item.hotkey_dec:
                def _dec(i=cid):
                    self._enqueue(lambda: self._action_counter(i, "dec"))
                bindings.append((item.hotkey_dec, _dec, repeat_cfg))

            if item.hotkey_reset:
                def _reset(i=cid):
                    self._enqueue(lambda: self._action_counter(i, "reset"))
                bindings.append((item.hotkey_reset, _reset, None))

        self.hotkey_poller.strict_single_key_hotkeys = self.config.strict_single_key_hotkeys
        self.hotkey_poller.set_bindings(bindings)

    def _action_counter(self, counter_id: str, action: str, amount: int = 1, depth: int = 0):
        win = self.windows.get(counter_id)
        if not win:
            return
        old_val = int(win.item.value)
        if action == "inc":
            if int(amount) == 1:
                win.inc_value(notify=False)
            else:
                win.set_value(old_val + int(amount), notify=False)
        elif action == "dec":
            if int(amount) == 1:
                win.dec_value(notify=False)
            else:
                win.set_value(old_val - int(amount), notify=False)
        elif action == "reset":
            win.reset_value(notify=False)
        elif action == "set":
            win.set_value(int(amount), notify=False)

        new_val = int(win.item.value)
        self._last_known_values[counter_id] = new_val
        if new_val != old_val or action == "reset":
            obs_change_type = action if action in ("inc", "dec", "reset") else (
                "inc" if new_val > old_val else ("dec" if new_val < old_val else "")
            )
            self.obs_server.notify_value_change(counter_id, new_val, change_type=obs_change_type)
        if new_val != old_val:
            for item in self.config.counters:
                if item.id == counter_id:
                    item.value = new_val
            if self.settings_window and self.settings_window.is_alive():
                self.settings_window.push_value_update(counter_id, new_val)
            self.auto_engine.notify_value_change(counter_id, old_val, new_val, depth=depth)

    def _toggle_all_click_through(self):
        current_states = [w.item.click_through for w in self.windows.values()]
        new_state = not all(current_states) if current_states else False
        for win in self.windows.values():
            win.set_click_through_state(new_state)
        self.saver.notify_changed()
    def _request_open_settings(self):
        self._enqueue(self._open_settings)

    def _open_settings(self):
        if self.settings_window is not None and self.settings_window.is_alive():
            self.settings_window.focus()
            return

        for item in self.config.counters:
            win = self.windows.get(item.id)
            if win:
                item.value = win.item.value

        self._preview_seq = 0

        def _on_save(new_config: AppConfig):
            self._is_previewing = False
            self._preview_seq += 1
            for item in new_config.counters:
                win = self.windows.get(item.id)
                if win and win.item.x is not None and win.item.y is not None:
                    item.x = win.item.x
                    item.y = win.item.y
            self.config = new_config
            self.tray.set_language(new_config.language)
            for win in self.windows.values():
                win.lang = new_config.language
            self.saver.config = new_config
            self._sync_counter_windows(self.config.counters, sync_value=True)
            self.saver.flush_immediate()
            self._rebind_hotkeys()

        def _on_live_preview(preview_config: AppConfig):
            self._is_previewing = True
            self._preview_seq += 1
            seq = self._preview_seq
            def _exec_preview():
                if self._preview_seq == seq and self._is_previewing:
                    self._sync_counter_windows(preview_config.counters, sync_value=True, is_preview=True)
            self._enqueue(_exec_preview)

        def _apply_obs_config(cfg: AppConfig):
            if cfg.obs_server_enabled:
                return self.obs_server.start(cfg.obs_server_port, lang=cfg.language)
            self.obs_server.stop()
            return True, ""

        def _on_restore() -> AppConfig:
            default_cfg = create_default_config()
            _apply_obs_config(default_cfg)
            _on_save(default_cfg)
            return default_cfg

        def _on_close():
            self._is_previewing = False
            self._preview_seq += 1
            self.settings_window = None
            self._enqueue(lambda: self._sync_counter_windows(self.config.counters, sync_value=True, is_preview=False))

        def _on_save_templates(templates: Dict[str, str]):
            self.config.custom_css_templates = dict(templates)
            self.saver.flush_immediate()

        def _on_save_rule_templates(templates: Dict[str, str]):
            self.config.custom_rule_templates = dict(templates)
            self.saver.flush_immediate()

        self.settings_window = WebViewSettings(
            config=self.config,
            hotkey_poller=self.hotkey_poller,
            on_save_config=_on_save,
            on_restore_default=_on_restore,
            on_live_preview=_on_live_preview,
            on_close=_on_close,
            on_exit_app=self._request_exit,
            on_save_templates=_on_save_templates,
            on_save_rule_templates=_on_save_rule_templates,
            get_obs_status=self.obs_server.get_status,
            on_apply_obs_config=_apply_obs_config,
            on_toggle_language=self._toggle_language_from_settings,
        )

    def _request_toggle_language(self):
        self._enqueue(self._toggle_language)

    def _toggle_language_from_settings(self, new_lang: str):
        self.config.language = new_lang
        self.tray.set_language(new_lang)
        for win in self.windows.values():
            win.lang = new_lang
        self.saver.flush_immediate()

    def _toggle_language(self):
        new_lang = "en" if self.config.language == "zh-CN" else "zh-CN"
        self.config.language = new_lang
        self.tray.set_language(new_lang)
        for win in self.windows.values():
            win.lang = new_lang
        if self.settings_window and self.settings_window.is_alive():
            self.settings_window.config.language = new_lang
            self.settings_window.push_language_update(new_lang)
        self.saver.flush_immediate()

    def _request_toggle_all_click_through(self):
        self._enqueue(self._toggle_all_click_through)

    def _request_create_counter(self):
        self._enqueue(self._create_new_counter)

    def _create_new_counter(self):
        cname_prefix = get_text("counter.default_name", self.config.language)
        new_item = CounterItem(
            name=f"{cname_prefix} {len(self.config.counters) + 1}",
            value=0,
            hotkey_inc="",
            hotkey_dec="",
            hotkey_reset="",
        )
        self.config.counters.append(new_item)
        self.saver.flush_immediate()
        self._sync_counter_windows(self.config.counters)
        self._rebind_hotkeys()

    def _request_exit(self):
        if not self._running:
            return
        threading.Thread(target=self._exit_app, daemon=True).start()

    def _exit_app(self):
        self._running = False
        self._action_queue.put(None)
        try:
            self.hotkey_poller.stop()
        except Exception:
            pass
        try:
            self.tray.stop()
        except Exception:
            pass
        try:
            self.obs_server.stop()
        except Exception:
            pass
        try:
            self.saver.stop()
        except Exception:
            pass

        if self.settings_window is not None:
            try:
                self.settings_window.close()
            except Exception:
                pass
            self.settings_window = None

        for win in list(self.windows.values()):
            try:
                win.destroy()
            except Exception:
                pass
        self.windows.clear()

        if self._master_window:
            try:
                self._master_window.destroy()
            except Exception:
                pass

    def _get_counters_info_for_tray(self) -> List[dict]:
        return [
            {
                "id": c.id,
                "name": c.name,
                "value": c.value,
                "click_through": c.click_through,
                "visible": c.visible,
            }
            for c in self.config.counters
        ]

    def _handle_tray_counter_action(self, counter_id: str, action: str):
        def _exec():
            win = self.windows.get(counter_id)
            if not win:
                return
            if action == "toggle_vis":
                win.set_visible(not win.item.visible)
                self.saver.notify_changed()
            elif action == "toggle_ct":
                win.toggle_click_through()
            elif action == "reset":
                win.reset_value()

        self._enqueue(_exec)

    def run(self):
        icon_path = get_app_icon_path()
        webview.start(self._on_webview_ready, icon=icon_path)


def main():
    mutex, already_exists = create_single_instance_mutex("Global\\FloatingCounterApp_SingleInstance")
    if already_exists:
        sys_lang = detect_system_language()
        ctypes.windll.user32.MessageBoxW(
            None,
            get_text("app.already_running", sys_lang),
            get_text("app.name", sys_lang),
            0x40 | 0x40000,
        )
        sys.exit(0)

    app = FloatingCounterApp()
    try:
        app.run()
    finally:
        if mutex:
            try:
                ctypes.windll.kernel32.CloseHandle(mutex)
            except Exception:
                pass


if __name__ == "__main__":
    main()

