import copy
import json
import threading
from typing import Callable, Dict, Optional, Tuple

import webview

from counter_app.config import AppConfig
from counter_app.hotkeys import find_hotkey_conflicts, validate_hotkey_string
from counter_app.i18n import (
    get_text,
    get_ai_css_prompt_doc,
    get_ai_auto_counter_doc,
)
from counter_app.settings_template import build_settings_html
from counter_app.templates import PRESET_CSS_TEMPLATES
from counter_app.win32_api import (
    copy_text_to_clipboard,
    is_admin,
    list_running_window_processes,
    pick_screen_color,
    relaunch_as_admin,
)

MORANDI_PRESETS = {
    "雾霭灰蓝": {"bg": "#2B3238", "fg": "#C9D4DC"},
    "鼠尾草绿": {"bg": "#2E3631", "fg": "#C5D1C3"},
    "暖陶燕麦": {"bg": "#3A3330", "fg": "#DFD4C8"},
    "烟粉暮紫": {"bg": "#363038", "fg": "#D7C7CF"},
    "海盐浅灰": {"bg": "#E4E2DD", "fg": "#464A4E"},
}


class _SettingsJsApi:
    def __init__(self, owner: "WebViewSettings"):
        self._owner = owner

    def get_initial_state(self):
        from counter_app.auto_counter import PRESET_RULE_SCRIPTS
        lang = getattr(self._owner.config, "language", "zh-CN")
        return {
            "config": self._owner.config.to_dict(),
            "is_admin": is_admin(),
            "morandi_presets": MORANDI_PRESETS,
            "css_presets": PRESET_CSS_TEMPLATES,
            "ai_doc": get_ai_css_prompt_doc(lang),
            "rule_presets": PRESET_RULE_SCRIPTS,
            "ai_rule_doc": get_ai_auto_counter_doc(lang),
            "obs_status": self._owner._get_obs_status_dict(),
        }

    def live_preview(self, data: dict):
        self._owner._handle_live_preview(data)

    def save_config(self, data: dict):
        return self._owner._handle_save_config(data)

    def restore_default(self):
        return self._owner._handle_restore_default()

    def copy_ai_doc(self):
        lang = getattr(self._owner.config, "language", "zh-CN")
        return copy_text_to_clipboard(get_ai_css_prompt_doc(lang))

    def copy_text(self, text: str) -> bool:
        return copy_text_to_clipboard(str(text or ""))

    def start_record_hotkey(self, target: str):
        self._owner._handle_start_record(target)

    def cancel_record_hotkey(self):
        self._owner.poller.cancel_recording()

    def start_color_picker(self, target: str):
        self._owner._handle_start_color_picker(target)

    def cancel_color_picker(self):
        self._owner._handle_cancel_color_picker()

    def save_custom_templates(self, templates: dict):
        return self._owner._handle_save_custom_templates(templates)

    def save_custom_rule_templates(self, templates: dict):
        return self._owner._handle_save_custom_rule_templates(templates)

    def cancel_and_close(self):
        self._owner.close()

    def validate_rule_script(self, script: str) -> dict:
        from counter_app.auto_counter import validate_python_script
        lang = getattr(self._owner.config, "language", "zh-CN")
        ok, msg = validate_python_script(script, lang=lang)
        return {"ok": ok, "error": msg if not ok else ""}

    def copy_ai_rule_doc(self) -> bool:
        lang = getattr(self._owner.config, "language", "zh-CN")
        return copy_text_to_clipboard(get_ai_auto_counter_doc(lang))

    def toggle_language(self, new_lang: Optional[str] = None) -> dict:
        return self._owner._handle_toggle_language(new_lang)

    def list_running_processes(self):
        return list_running_window_processes()

    def relaunch_admin(self):
        if relaunch_as_admin():
            if self._owner.on_exit_app:
                self._owner.on_exit_app()


class WebViewSettings:
    def __init__(
        self,
        config: AppConfig,
        hotkey_poller,
        on_save_config: Callable[[AppConfig], None],
        on_restore_default: Callable[[], AppConfig],
        on_live_preview: Optional[Callable[[AppConfig], None]] = None,
        on_close: Optional[Callable[[], None]] = None,
        on_exit_app: Optional[Callable[[], None]] = None,
        on_save_templates: Optional[Callable[[Dict[str, str]], None]] = None,
        on_save_rule_templates: Optional[Callable[[Dict[str, str]], None]] = None,
        get_obs_status: Optional[Callable[[], dict]] = None,
        on_apply_obs_config: Optional[Callable[[AppConfig], Tuple[bool, str]]] = None,
        on_toggle_language: Optional[Callable[[str], None]] = None,
    ):
        self.config = copy.deepcopy(config)
        self._saved_config_snapshot = copy.deepcopy(config)
        self.poller = hotkey_poller
        self.on_save_config = on_save_config
        self.on_restore_default = on_restore_default
        self.on_live_preview = on_live_preview
        self.on_close = on_close
        self.on_exit_app = on_exit_app
        self.on_save_templates = on_save_templates
        self.on_save_rule_templates = on_save_rule_templates
        self.get_obs_status = get_obs_status
        self.on_apply_obs_config = on_apply_obs_config
        self.on_toggle_language = on_toggle_language

        self._has_preview_changes = False
        self._closed = False
        self._color_pick_cancel = threading.Event()
        self._color_pick_thread: Optional[threading.Thread] = None
        self._api = _SettingsJsApi(self)

        init_lang = getattr(self.config, "language", "zh-CN")
        self._window = webview.create_window(
            title=get_text("settings.title", init_lang),
            html=build_settings_html(),
            js_api=self._api,
            width=880,
            height=640,
            min_size=(760, 540),
            resizable=True,
            on_top=True,
            background_color="#F5F7FA",
        )
        self._window.events.closing += self._on_closing

    def focus(self):
        if self._window and not self._closed:
            try:
                self._window.show()
                if getattr(self._window, "native", None):
                    self._window.native.Activate()
            except Exception:
                pass

    def push_language_update(self, new_lang: str):
        self.config.language = new_lang
        self._saved_config_snapshot.language = new_lang
        if self._closed or not self._window:
            return
        try:
            if hasattr(self._window, "set_title"):
                self._window.set_title(get_text("settings.title", new_lang))
            ai_doc = get_ai_css_prompt_doc(new_lang)
            ai_rule_doc = get_ai_auto_counter_doc(new_lang)
            self._window.run_js(
                f"window.onLanguageUpdated && window.onLanguageUpdated({json.dumps(new_lang)}, {json.dumps(ai_doc)}, {json.dumps(ai_rule_doc)});"
            )
        except Exception:
            pass

    def _handle_toggle_language(self, new_lang: Optional[str] = None) -> dict:
        target_lang = new_lang or ("en" if self.config.language == "zh-CN" else "zh-CN")
        self.config.language = target_lang
        self._saved_config_snapshot.language = target_lang
        if self.on_toggle_language:
            try:
                self.on_toggle_language(target_lang)
            except Exception:
                pass
        self.push_language_update(target_lang)
        return {"ok": True, "language": target_lang}

    def push_value_update(self, counter_id: str, new_value: int):
        for c in self.config.counters:
            if c.id == counter_id:
                c.value = int(new_value)
        for c in self._saved_config_snapshot.counters:
            if c.id == counter_id:
                c.value = int(new_value)
        if self._closed or not self._window:
            return
        try:
            self._window.run_js(
                f"window.onCounterValueUpdated && window.onCounterValueUpdated({json.dumps(counter_id)}, {int(new_value)});"
            )
        except Exception:
            pass

    def _get_obs_status_dict(self) -> dict:
        if self.get_obs_status:
            try:
                return dict(self.get_obs_status())
            except Exception:
                pass
        return {
            "running": False,
            "port": int(self.config.obs_server_port),
            "error": "",
        }

    def is_alive(self) -> bool:
        return not self._closed and self._window is not None

    def _handle_live_preview(self, data: dict):
        if self._closed:
            return
        self._has_preview_changes = True
        preview_cfg = AppConfig.from_dict(data)
        if self.on_live_preview:
            self.on_live_preview(preview_cfg)

    def _handle_save_config(self, data: dict) -> dict:
        lang = data.get("language") or getattr(self.config, "language", "zh-CN")
        raw_port = data.get("obs_server_port", 18765)
        try:
            parsed_port = int(raw_port)
        except (TypeError, ValueError):
            return {"ok": False, "error": get_text("error.port_int", lang)}
        if not (1024 <= parsed_port <= 65535):
            return {"ok": False, "error": get_text("error.port_range", lang)}
        new_config = AppConfig.from_dict(data)
        new_config.obs_server_port = parsed_port
        lang = new_config.language
        all_hk = [(get_text("tray.global_ct", lang), new_config.global_toggle_click_through)]
        counters_data = []

        inc_label = "Inc" if lang == "en" else "递增"
        dec_label = "Dec" if lang == "en" else "递减"
        reset_label = "Reset" if lang == "en" else "重置"

        for c in new_config.counters:
            for tag, val in [(inc_label, c.hotkey_inc), (dec_label, c.hotkey_dec), (reset_label, c.hotkey_reset)]:
                if val:
                    all_hk.append((f"{c.name} [{tag}]", val))
            counters_data.append({
                "id": c.id,
                "name": c.name,
                "hotkeys": {
                    "inc": c.hotkey_inc,
                    "dec": c.hotkey_dec,
                    "reset": c.hotkey_reset,
                },
            })
            
            # 校验自定义规则脚本
            if c.enable_custom_rule_script and c.custom_rule_script:
                from counter_app.auto_counter import validate_python_script
                ok, msg = validate_python_script(c.custom_rule_script, lang=lang)
                if not ok:
                    return {"ok": False, "error": get_text("error.rule_script_invalid", lang, name=c.name, msg=msg)}

        for label, hk_str in all_hk:
            if hk_str and not validate_hotkey_string(hk_str):
                return {"ok": False, "error": get_text("error.hk_invalid", lang, label=label, hk=hk_str)}

        conflicts = find_hotkey_conflicts(counters_data, new_config.global_toggle_click_through, lang=lang)
        if conflicts:
            return {"ok": False, "error": get_text("error.hk_conflict", lang, detail="; ".join(conflicts))}

        if self.on_apply_obs_config:
            obs_ok, obs_err = self.on_apply_obs_config(new_config)
            if not obs_ok:
                return {
                    "ok": False,
                    "error": obs_err or get_text("error.obs_start_failed", lang),
                    "obs_status": self._get_obs_status_dict(),
                }

        self.on_save_config(new_config)
        self.config = copy.deepcopy(new_config)
        self._saved_config_snapshot = copy.deepcopy(new_config)
        self._has_preview_changes = False
        return {"ok": True, "obs_status": self._get_obs_status_dict()}

    def _handle_restore_default(self) -> dict:
        restored = self.on_restore_default()
        self.config = copy.deepcopy(restored)
        self._saved_config_snapshot = copy.deepcopy(restored)
        self._has_preview_changes = False
        lang = getattr(restored, "language", "zh-CN")
        return {
            "ok": True,
            "config": restored.to_dict(),
            "ai_doc": get_ai_css_prompt_doc(lang),
            "ai_rule_doc": get_ai_auto_counter_doc(lang),
            "obs_status": self._get_obs_status_dict(),
        }

    def _handle_start_record(self, target: str):
        def _cb(hk_str: Optional[str]):
            if self._closed or not self._window:
                return
            try:
                self._window.run_js(
                    f"window.onHotkeyRecorded && window.onHotkeyRecorded({json.dumps(target)}, {json.dumps(hk_str or '')});"
                )
            except Exception:
                pass

        self.poller.start_recording(_cb)

    def _handle_cancel_color_picker(self):
        self._color_pick_cancel.set()

    def _handle_start_color_picker(self, target: str):
        self._color_pick_cancel.set()
        if self._color_pick_thread and self._color_pick_thread.is_alive():
            self._color_pick_thread.join(timeout=0.25)
        self._color_pick_cancel.clear()

        def _notify(hex_color: str, is_final: bool):
            if self._closed or not self._window:
                return
            try:
                self._window.run_js(
                    f"window.onColorPicked && window.onColorPicked({json.dumps(target)}, {json.dumps(hex_color)}, {json.dumps(bool(is_final))});"
                )
            except Exception:
                pass

        def _worker():
            picked = pick_screen_color(
                on_preview=lambda hx: _notify(hx, False),
                cancel_event=self._color_pick_cancel,
            )
            _notify(picked or "", True)

        self._color_pick_thread = threading.Thread(
            target=_worker, daemon=True, name="ScreenColorPicker"
        )
        self._color_pick_thread.start()

    def _handle_save_custom_templates(self, templates: dict) -> dict:
        clean: Dict[str, str] = {}
        if isinstance(templates, dict):
            for k, v in templates.items():
                if isinstance(k, str) and isinstance(v, str) and k.strip():
                    clean[k.strip()] = v
        self.config.custom_css_templates = copy.deepcopy(clean)
        self._saved_config_snapshot.custom_css_templates = copy.deepcopy(clean)
        if self.on_save_templates:
            try:
                self.on_save_templates(clean)
            except Exception:
                pass
        return {"ok": True, "templates": clean}

    def _handle_save_custom_rule_templates(self, templates: dict) -> dict:
        clean: Dict[str, str] = {}
        if isinstance(templates, dict):
            for k, v in templates.items():
                if isinstance(k, str) and isinstance(v, str) and k.strip():
                    clean[k.strip()] = v
        self.config.custom_rule_templates = copy.deepcopy(clean)
        self._saved_config_snapshot.custom_rule_templates = copy.deepcopy(clean)
        if self.on_save_rule_templates:
            try:
                self.on_save_rule_templates(clean)
            except Exception:
                pass
        return {"ok": True, "templates": clean}

    def _rollback_and_cleanup(self):
        if self._closed:
            return
        self._closed = True
        self._color_pick_cancel.set()
        self.poller.cancel_recording()
        if self._has_preview_changes and self.on_live_preview:
            try:
                self.on_live_preview(self._saved_config_snapshot)
            except Exception:
                pass
            self._has_preview_changes = False
        if self.on_close:
            self.on_close()

    def _on_closing(self):
        self._rollback_and_cleanup()

    def close(self):
        self._rollback_and_cleanup()
        if self._window:
            try:
                self._window.destroy()
            except Exception:
                pass
            self._window = None
