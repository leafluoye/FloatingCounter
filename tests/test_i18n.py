import unittest
from counter_app import i18n


class TestI18n(unittest.TestCase):
    def test_detect_system_language(self):
        lang = i18n.detect_system_language()
        self.assertIn(lang, ("zh-CN", "en"))

    def test_get_text_bilingual(self):
        # 验证基础键在中英双语下都有有效文本
        self.assertEqual(i18n.get_text("tray.settings", "zh-CN"), "设置...")
        self.assertEqual(i18n.get_text("tray.settings", "en"), "Settings...")
        self.assertEqual(i18n.get_text("menu.reset", "zh-CN"), "重置为 0")
        self.assertEqual(i18n.get_text("menu.reset", "en"), "Reset to 0")

    def test_get_ai_docs_bilingual(self):
        zh_css = i18n.get_ai_css_prompt_doc("zh-CN")
        en_css = i18n.get_ai_css_prompt_doc("en")
        self.assertIn("桌面悬浮计数器", zh_css)
        self.assertIn("Floating Counter", en_css)
        self.assertIn(".counter-card", zh_css)
        self.assertIn(".counter-card", en_css)

        zh_rule = i18n.get_ai_auto_counter_doc("zh-CN")
        en_rule = i18n.get_ai_auto_counter_doc("en")
        self.assertIn("自定义自动计数", zh_rule)
        self.assertIn("Auto Counter", en_rule)
        self.assertIn("def on_event(ctx):", zh_rule)
        self.assertIn("def on_event(ctx):", en_rule)
