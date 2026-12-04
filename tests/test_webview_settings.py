import subprocess
import sys
import unittest

from counter_app.config import create_default_config
from counter_app.settings_template import build_settings_html


class TestWebViewSettings(unittest.TestCase):
    def test_settings_i18n_keys_match_and_hk_rate_hint(self):
        """测试设置页前端中英文词典键集合严格一致，且包含 hkRateHint，避免中文显示为 key 名"""
        import re
        from counter_app.settings_template import get_settings_asset_path

        js_path = get_settings_asset_path("settings.js")
        with open(js_path, "r", encoding="utf-8") as f:
            js_content = f.read()

        # 提取 zh-CN 和 en 字典中的键
        zh_match = re.search(r"Object\.assign\(I18N\['zh-CN'\],\s*\{([\s\S]*?)\}\);", js_content)
        self.assertIsNotNone(zh_match, "未能提取 I18N['zh-CN'] 字典")
        zh_block = zh_match.group(1)

        en_blocks = re.findall(r"Object\.assign\(I18N\['en'\],\s*\{([\s\S]*?)\}\);", js_content)
        self.assertTrue(len(en_blocks) >= 1, "未能提取 I18N['en'] 字典")
        en_block = "\n".join(en_blocks)

        zh_keys = set(re.findall(r"^\s*([a-zA-Z0-9_]+)\s*:", zh_block, re.MULTILINE))
        en_keys = set(re.findall(r"^\s*([a-zA-Z0-9_]+)\s*:", en_block, re.MULTILINE))

        self.assertIn("hkRateHint", zh_keys, "I18N['zh-CN'] 缺少 hkRateHint，导致长按连发频率中文显示为 key 名！")
        self.assertIn("hkRateHint", en_keys, "I18N['en'] 缺少 hkRateHint！")

        missing_in_zh = en_keys - zh_keys
        missing_in_en = zh_keys - en_keys
        self.assertEqual(missing_in_zh, set(), f"以下键在 en 中存在但在 zh-CN 中缺失: {missing_in_zh}")
        self.assertEqual(missing_in_en, set(), f"以下键在 zh-CN 中存在但在 en 中缺失: {missing_in_en}")

    def test_settings_html_contains_tabs_and_css_editor(self):
        html = build_settings_html()
        self.assertIn("基础与热键", html)
        self.assertIn("外观样式", html)
        self.assertIn("自定义 CSS", html)
        self.assertIn("fCustomCss", html)
        self.assertIn("btnCopyAiDoc", html)
        self.assertIn("fTitleFontSize", html)
        self.assertIn("hsvPickerPopover", html)
        # 自动计数面板与自定义规则文档抽屉必须有完整渲染与交互支持
        self.assertIn("ruleDocDrawer", html)
        self.assertIn("document.getElementById('ruleDocDrawer').innerText = state.aiRuleDoc", html)
        self.assertIn("moveAutoRule", html)
        self.assertIn("trigger_type", html)
        self.assertIn("rapid_press", html)
        self.assertIn("long_press", html)
        self.assertIn("sequence", html)
        self.assertIn("timer", html)
        # Scratch 积木式自动计数、计数器联动、进程列表选择与防抖预览
        self.assertIn("counter_link", html)
        self.assertIn("scratch-block", html)
        self.assertIn("openProcessPicker", html)
        self.assertIn("schedulePreview", html)
        # 复制到其它计数器目标选择弹窗交互
        self.assertIn("copyTargetModal", html)
        self.assertIn("openCopyTargetModal", html)
        self.assertIn("confirmCopyTarget", html)
        self.assertIn("toggleSelectAllCopyTargets", html)
        # 验证拆分后 CSS/JS 修复点已正确注入
        self.assertIn("--primary:", html)
        self.assertIn("ruleScriptTimer", html)
        self.assertIn("btnRecRuleKeyLong_", html)
        self.assertIn("function schedulePreview()", html)
        self.assertIn("function renderRulePresets()", html)
        self.assertIn("openCopyTargetModal('css')", html)
        self.assertIn("openCopyTargetModal('rule')", html)
        self.assertIn("cancel_record_hotkey", html)
        self.assertIn("cancel_color_picker", html)
        self.assertIn("enable_auto_count", html)
        self.assertIn("fCounterId", html)
        self.assertIn("copyCurrentCounterId", html)
        self.assertIn("fHkHoldRepeat", html)
        self.assertIn("fHkHoldDelay", html)
        self.assertIn("fHkHoldInterval", html)
        self.assertIn("fObsEnabled", html)
        self.assertIn("fObsPort", html)
        self.assertIn("fObsUrl", html)
        self.assertIn("btnCopyObsUrl", html)
        self.assertIn("obsStatusBadge", html)
        self.assertNotIn(r"[,，\s\->]+", html)
        self.assertIn('stepFont(-1)', html)
        self.assertIn('step="0.01"', html)
        self.assertIn('btnLangToggle', html)
        self.assertIn('toggleLanguage', html)
        self.assertIn('data-i18n="globalHkLabel"', html)
        self.assertNotIn('data-i18n="appTitle"', html)
        self.assertIn('data-i18n="tabBasic"', html)
        self.assertIn('data-i18n="tabStyle"', html)
        self.assertIn('data-i18n="tabCss"', html)
        self.assertIn('data-i18n="tabAuto"', html)
        self.assertIn('data-i18n="tabRule"', html)
        self.assertNotIn("<!-- __INJECT_CSS__ -->", html)
        self.assertNotIn("<!-- __INJECT_JS__ -->", html)

    def test_webview_settings_live_open_save_and_rollback(self):
        script = r"""
import sys
import traceback
import time
import webview
from counter_app.config import create_default_config
from counter_app.hotkeys import HotkeyPoller
from counter_app.webview_settings import WebViewSettings

master = webview.create_window("Master", html="<html></html>", hidden=True, width=10, height=10, min_size=(10, 10))
cfg = create_default_config()
poller = HotkeyPoller()
previews = []
saved = []
closed = []
templates_saved = []

settings = WebViewSettings(
    config=cfg,
    hotkey_poller=poller,
    on_save_config=lambda c: saved.append(c),
    on_restore_default=lambda: create_default_config(),
    on_live_preview=lambda c: previews.append(c),
    on_close=lambda: closed.append(True),
    on_save_templates=lambda t: templates_saved.append(t),
)

def run_checks():
    try:
        # 轮询等待 WebView2 JS 初始化完成
        for _ in range(40):
            if settings._window:
                try:
                    ready = settings._window.evaluate_js("Boolean(typeof state !== 'undefined' && document.getElementById('ruleDocDrawer').innerText.includes('on_event'))")
                    if ready:
                        break
                except Exception:
                    pass
            time.sleep(0.15)

        # 1. Initial state
        init_state = settings._api.get_initial_state()
        assert "ai_doc" in init_state
        assert "ai_rule_doc" in init_state and len(init_state["ai_rule_doc"]) > 100
        assert "rule_presets" in init_state and "倒计时" in init_state["rule_presets"]

        procs = settings._api.list_running_processes()
        assert isinstance(procs, list)
        if procs:
            assert "process_name" in procs[0] and "window_title" in procs[0]

        settings._window.run_js("addAutoRule(); addAutoRuleFromPreset('seq_qer'); addAutoRuleFromPreset('link_10'); moveAutoRule(0, 1);")
        for _ in range(25):
            if len(previews) >= 1:
                break
            time.sleep(0.1)
        assert len(previews) >= 1, "Expected live_preview to be triggered from auto rules UI"
        auto_rules = previews[-1].counters[0].auto_rules
        assert len(auto_rules) == 3, f"Expected 3 auto rules, got {auto_rules}"
        assert auto_rules[0]["trigger_type"] == "sequence" and auto_rules[1]["trigger_type"] == "rapid_press" and auto_rules[2]["trigger_type"] == "counter_link"
        assert auto_rules[2]["link_condition"] == "inc_by" and auto_rules[2]["link_threshold"] == 10
        previews.clear()

        # 2. Save custom templates (CSS & Rule Script) & test runtime JS helpers
        pk_num = settings._window.evaluate_js("extractPrimaryKeyName('Ctrl+Num+')")
        assert pk_num == "Num+", f"Expected Num+, got {pk_num}"
        pk_plus = settings._window.evaluate_js("extractPrimaryKeyName('Ctrl++')")
        assert pk_plus == "Plus", f"Expected Plus, got {pk_plus}"

        hsv_short = settings._window.evaluate_js("JSON.stringify(hexToHsv('#FFF'))")
        assert "NaN" not in hsv_short, f"hexToHsv('#FFF') produced NaN: {hsv_short}"

        res_tpl = settings._api.save_custom_templates({"my_tpl": ".test { color: red; }"})
        assert res_tpl["ok"] is True
        assert len(templates_saved) == 1
        assert templates_saved[0]["my_tpl"] == ".test { color: red; }"

        res_rtpl = settings._api.save_custom_rule_templates({"my_rule": "def on_event(ctx):\n    pass\n"})
        assert res_rtpl["ok"] is True

        ok_js = settings._window.evaluate_js(
            "typeof schedulePreview === 'function' && typeof renderRulePresets === 'function' && "
            "document.getElementById('rulePresetSelect').options.length >= 2"
        )
        assert ok_js is True, "Expected schedulePreview and renderRulePresets to be initialized"

        previews.clear()
        settings._window.run_js("applyRulePreset('builtin:倒计时');")
        for _ in range(25):
            if len(previews) >= 1:
                break
            time.sleep(0.1)
        assert len(previews) >= 1, "Expected applyRulePreset to trigger live_preview"
        assert previews[-1].counters[0].enable_custom_rule_script is True
        rule_val = settings._window.evaluate_js("document.getElementById('fRuleScript').value")
        assert "CANCEL_KEYS" in rule_val, "Expected builtin countdown preset script to load"
        previews.clear()

        # Test language toggle and frontend dictionary
        lang_res = settings._api.toggle_language("en")
        assert lang_res["ok"] is True and lang_res["language"] == "en"
        en_doc_title = settings._window.evaluate_js("document.title")
        assert "Floating Counter" in en_doc_title, f"Expected English document.title, got {en_doc_title}"
        en_tab = settings._window.evaluate_js("document.querySelector('[data-i18n=\"tabBasic\"]').innerText")
        assert "Basic" in en_tab, f"Expected English tab label, got {en_tab}"
        en_btn = settings._window.evaluate_js("document.getElementById('btnLangToggle').innerText")
        assert "EN / 中文" in en_btn, f"Expected toggle button label, got {en_btn}"

        # Test sequence regex preserves Num-
        seq_parts = settings._window.evaluate_js("'Num-, Q -> E, Num+'.split(/(?:,|，|->|\\s)+/).map(s => s.trim()).filter(Boolean)")
        assert seq_parts == ["Num-", "Q", "E", "Num+"], f"Unexpected seq_parts: {seq_parts}"

        # 3. Invalid hotkey rejected
        bad_cfg = cfg.to_dict()
        bad_cfg["counters"][0]["hotkey_inc"] = "INVALID_KEY_XYZ"
        res_bad = settings._api.save_config(bad_cfg)
        assert res_bad["ok"] is False

        # 4. Preview then cancel rolls back to snapshot
        mod_cfg = cfg.to_dict()
        mod_cfg["counters"][0]["enable_custom_css"] = True
        mod_cfg["counters"][0]["custom_css"] = ".counter-card { background: red; }"
        settings._api.live_preview(mod_cfg)
        assert len(previews) == 1
        assert previews[-1].counters[0].enable_custom_css is True

        # 5. Selective copy modal check
        settings._window.run_js("addCounter(); addCounter(); state.currentIndex = 0; loadCurrentForm(); document.getElementById('fEnableCss').checked = true; document.getElementById('fCustomCss').value = '.c0 { color: blue; }'; state.counters[1].enable_custom_css = true; state.counters[1].custom_css = '.c1 { color: green; }'; openCopyTargetModal('css');")
        time.sleep(0.25)
        settings._window.run_js("toggleSelectAllCopyTargets(true);")
        time.sleep(0.15)

        previews.clear()
        settings._window.run_js("const cbs = document.querySelectorAll('.copy-target-cb'); cbs.forEach(cb => { cb.checked = (cb.dataset.idx === '2'); }); updateCopyModalFooter(); confirmCopyTarget();")
        for _ in range(25):
            if len(previews) >= 1:
                break
            time.sleep(0.1)
        assert len(previews) >= 1, "Expected live_preview after confirmCopyTarget"
        assert previews[-1].counters[1].custom_css == ".c1 { color: green; }", "Unchecked counter 1 should not be overwritten"
        assert previews[-1].counters[2].custom_css == ".c0 { color: blue; }", "Checked counter 2 should receive copied CSS"

        settings.close()
        assert len(previews) >= 2
        assert previews[-1].counters[0].enable_custom_css is False
        assert len(closed) == 1
        print("SETTINGS_LIVE_OK")
    except Exception:
        traceback.print_exc()
        raise
    finally:
        try:
            settings.close()
        except Exception:
            pass
        master.destroy()

webview.start(run_checks)
"""
        proc = subprocess.run(
            [sys.executable, "-c", script],
            capture_output=True,
            text=True,
            timeout=20,
        )
        self.assertEqual(proc.returncode, 0, msg=f"stderr: {proc.stderr}\nstdout: {proc.stdout}")
        self.assertIn("SETTINGS_LIVE_OK", proc.stdout, msg=f"stderr: {proc.stderr}\nstdout: {proc.stdout}")

    def test_webview_settings_counter_id_display_and_copy_api(self):
        script = r"""
import ctypes
import sys
import time
import traceback
import webview
from counter_app.config import create_default_config
from counter_app.hotkeys import HotkeyPoller
from counter_app.webview_settings import WebViewSettings

master = webview.create_window("Master", html="<html></html>", hidden=True, width=10, height=10, min_size=(10, 10))
cfg = create_default_config()
poller = HotkeyPoller()
settings = WebViewSettings(
    config=cfg,
    hotkey_poller=poller,
    on_save_config=lambda c: None,
    on_restore_default=lambda: create_default_config(),
)

def run_checks():
    try:
        for _ in range(40):
            if settings._window:
                try:
                    ready = settings._window.evaluate_js("Boolean(typeof state !== 'undefined' && state.counters && state.counters.length > 0 && document.getElementById('ruleDocDrawer').innerText.includes('on_event'))")
                    if ready:
                        break
                except Exception:
                    pass
            time.sleep(0.15)

        displayed_id = settings._window.evaluate_js("document.getElementById('fCounterId').innerText")
        assert displayed_id == "c_main", f"Expected c_main, got {displayed_id}"

        settings._window.evaluate_js("addCounter(); state.counters[state.currentIndex].id")
        second_id = settings._window.evaluate_js("document.getElementById('fCounterId').innerText")
        assert second_id and second_id != "c_main", f"Expected new counter id, got {second_id}"

        ok = settings._api.copy_text(second_id)
        assert ok is True, "Expected copy_text to succeed"

        obs_url = settings._window.evaluate_js("document.getElementById('fObsUrl').value")
        assert obs_url == f"http://127.0.0.1:18765/counter/{second_id}", f"Unexpected obs_url: {obs_url}"
        settings._window.run_js("document.getElementById('fObsPort').value = '19500'; onObsFieldChange();")
        obs_url2 = settings._window.evaluate_js("document.getElementById('fObsUrl').value")
        assert obs_url2 == f"http://127.0.0.1:19500/counter/{second_id}", f"Unexpected updated obs_url: {obs_url2}"

        # 无效端口保存应拦截并返回错误
        bad_obs = cfg.to_dict()
        bad_obs["obs_server_enabled"] = True
        bad_obs["obs_server_port"] = 80
        res_bad_obs = settings._api.save_config(bad_obs)
        assert res_bad_obs["ok"] is False and "1024" in res_bad_obs["error"]
        print("COUNTER_ID_OK")
    except Exception:
        traceback.print_exc()
        raise
    finally:
        try:
            settings.close()
        except Exception:
            pass
        master.destroy()

webview.start(run_checks)
"""
        proc = subprocess.run(
            [sys.executable, "-c", script],
            capture_output=True,
            text=True,
            timeout=20,
        )
        self.assertEqual(proc.returncode, 0, msg=f"stderr: {proc.stderr}\nstdout: {proc.stdout}")
        self.assertIn("COUNTER_ID_OK", proc.stdout, msg=f"stderr: {proc.stderr}\nstdout: {proc.stdout}")
