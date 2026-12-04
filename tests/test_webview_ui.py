import subprocess
import sys
import unittest

from counter_app.win32_api import copy_text_to_clipboard


class TestWebViewCounter(unittest.TestCase):
    def test_clipboard_unicode_copy(self):
        ok = copy_text_to_clipboard("桌面悬浮计数器 CSS 规范测试")
        self.assertTrue(ok)

    def test_set_visible_does_not_re_show_already_visible_window(self):
        from counter_app.config import CounterItem
        from counter_app.webview_ui import WebViewCounter

        class DummyWindow:
            def __init__(self):
                self.show_calls = 0
                self.hide_calls = 0

            def show(self):
                self.show_calls += 1

            def hide(self):
                self.hide_calls += 1

        wc = WebViewCounter.__new__(WebViewCounter)
        wc.item = CounterItem(visible=True)
        wc._window = DummyWindow()
        wc._hwnd = None
        wc._destroyed = False
        wc._is_shown = True

        # 已经显示时重复调用 set_visible(True) 不应再次调用 show() 抢焦点
        wc.set_visible(True)
        self.assertEqual(wc._window.show_calls, 0)
        # 切换隐藏后再显示应只调用一次
        wc.set_visible(False)
        self.assertEqual(wc._window.hide_calls, 1)
        wc.set_visible(True)
        self.assertEqual(wc._window.show_calls, 1)

    def test_webview_counter_live_lifecycle_and_custom_css(self):
        script = r"""
import time
import webview
from counter_app.config import CounterItem
from counter_app.webview_ui import WebViewCounter
from counter_app.templates import PRESET_CSS_TEMPLATES

master = webview.create_window("Master", html="<html></html>", hidden=True, width=10, height=10, min_size=(10, 10))

item1 = CounterItem(
    id="c1",
    name="测试1",
    value=5,
    enable_custom_css=True,
    custom_css=PRESET_CSS_TEMPLATES["赛博霓虹"],
    click_through=True,
    always_on_top=True,
)
item2 = CounterItem(
    id="c2",
    name="测试2",
    value=10,
    enable_custom_css=True,
    custom_css="</style><script>bad</script> .counter-card { invalid-prop: ???; }",
    click_through=False,
)

changed_calls = []
c1 = WebViewCounter(item1, lambda: changed_calls.append(1), lambda: None, lambda: None)
c2 = WebViewCounter(item2, lambda: changed_calls.append(2), lambda: None, lambda: None)

def run_checks():
    for _ in range(50):
        if c1._loaded and c2._loaded:
            break
        time.sleep(0.1)
    time.sleep(0.3)
    c1.inc_value()
    c1.dec_value()
    c2.inc_value()
    c2.reset_value()
    c1.apply_style_and_metadata()
    c2.apply_style_and_metadata()
    try:
        # Test inline double-click edit & commit_value in live WebView2
        c1._run_js("card.dispatchEvent(new MouseEvent('dblclick', {bubbles: true}));")
        time.sleep(0.35)
        c1._run_js("const inp = document.querySelector('.counter-edit-input'); if (inp) { inp.value = '42'; inp.dispatchEvent(new KeyboardEvent('keydown', {key: 'Enter', bubbles: true})); }")
        for _ in range(20):
            if c1.item.value == 42:
                break
            time.sleep(0.1)
        assert c1.item.value == 42, f"expected 42 after inline edit, got {c1.item.value}"
        assert c2.item.value == 0, f"expected 0, got {c2.item.value}"
        assert c1._hwnd is not None and c2._hwnd is not None
        assert c1._hwnd != c2._hwnd
        print("LIVE_WEBVIEW_OK")
    except Exception as e:
        import traceback
        traceback.print_exc()
    finally:
        c1.destroy()
        c2.destroy()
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
        self.assertIn("LIVE_WEBVIEW_OK", proc.stdout, msg=f"stderr: {proc.stderr}\nstdout: {proc.stdout}")
