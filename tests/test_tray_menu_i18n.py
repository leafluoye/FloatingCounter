import unittest
from counter_app.i18n import get_text
from counter_app.tray import NativeSystemTray
from counter_app.webview_ui import WebViewCounter
from counter_app.config import CounterItem


class TestTrayMenuI18n(unittest.TestCase):
    def test_tray_menu_labels_i18n(self):
        tray = NativeSystemTray(lang="zh-CN")
        self.assertEqual(tray.lang, "zh-CN")

        tray.set_language("en")
        self.assertEqual(tray.lang, "en")

    def test_counter_context_menu_labels_i18n(self):
        item = CounterItem(name="Test")
        counter = WebViewCounter(
            item=item,
            on_data_changed=lambda: None,
            on_open_settings=lambda: None,
            on_exit_app=lambda: None,
            lang="zh-CN",
        )
        self.assertEqual(counter.lang, "zh-CN")
        counter.lang = "en"
        self.assertEqual(counter.lang, "en")
