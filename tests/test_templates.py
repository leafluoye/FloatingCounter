import unittest
from counter_app.templates import (
    PRESET_CSS_TEMPLATES,
    get_ai_css_prompt_doc,
    build_counter_html,
)


class TestTemplates(unittest.TestCase):
    def test_preset_templates_exist(self):
        self.assertIn("极简磨砂", PRESET_CSS_TEMPLATES)
        self.assertIn("赛博霓虹", PRESET_CSS_TEMPLATES)
        self.assertIn("悬浮胶囊", PRESET_CSS_TEMPLATES)
        self.assertIn("复古像素", PRESET_CSS_TEMPLATES)
        self.assertIn("漫画", PRESET_CSS_TEMPLATES)
        self.assertIn("惊爆价", PRESET_CSS_TEMPLATES)
        for name, css in PRESET_CSS_TEMPLATES.items():
            self.assertIn(".counter-card", css)
        # 验证手改版预设包含完整的自定义动画与样式
        self.assertIn("comic-reset", PRESET_CSS_TEMPLATES["漫画"])
        self.assertIn("starGlow", PRESET_CSS_TEMPLATES["惊爆价"])
        self.assertIn("cardBeat", PRESET_CSS_TEMPLATES["惊爆价"])

    def test_ai_css_prompt_doc(self):
        doc = get_ai_css_prompt_doc()
        self.assertIn(".counter-card", doc)
        self.assertIn(".counter-title", doc)
        self.assertIn(".counter-value", doc)
        self.assertIn(".is-inc", doc)
        self.assertIn(".is-dec", doc)
        self.assertIn(".is-reset", doc)
        self.assertIn("--bg-color", doc)
        self.assertIn("--fg-color", doc)
        self.assertIn("--font-size", doc)
        self.assertIn("--title-font-size", doc)
        self.assertIn("--opacity", doc)

    def test_build_counter_html_structure(self):
        html = build_counter_html(
            title="测试计数",
            value=100,
            show_title=True,
            bg_color="#112233",
            fg_color="#aabbcc",
            font_size=32,
            opacity=0.85,
            enable_custom_css=True,
            custom_css=".counter-card { border: 2px solid green; }",
            title_font_size=14,
        )
        self.assertIn("<!DOCTYPE html>", html)
        self.assertIn('class="counter-card"', html)
        self.assertIn('class="counter-title"', html)
        self.assertIn('class="counter-value"', html)
        self.assertIn("测试计数", html)
        self.assertIn("100", html)
        self.assertIn(".counter-card { border: 2px solid green; }", html)
        self.assertIn("--title-font-size: 14px;", html)

    def test_sanitize_malicious_or_broken_css_and_title(self):
        html = build_counter_html(
            title="<script>alert(1)</script>",
            value=0,
            show_title=True,
            bg_color="#112233",
            fg_color="#ffffff",
            font_size=36,
            opacity=0.9,
            enable_custom_css=True,
            custom_css="</style><script>bad()</script> .counter-card { color: red;",
        )
        self.assertNotIn("</style><script>bad()</script>", html)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", html)

    def test_double_click_delayed_drag_and_window_activation(self):
        html = build_counter_html(
            title="测试",
            value=0,
            show_title=True,
            bg_color="#112233",
            fg_color="#ffffff",
            font_size=36,
            opacity=0.9,
            enable_custom_css=False,
            custom_css="",
        )
        # 1. pointerdown must record dragStartPos instead of immediately calling setPointerCapture
        self.assertIn("dragStartPos", html)
        self.assertIn("Math.abs(dx) > 3", html)
        # 2. dblclick must be bound on card so clicking anywhere on card/value triggers inline edit
        self.assertIn("card.addEventListener('dblclick'", html)
        # 3. startInlineEdit must request window activation so the input can receive keyboard focus
        self.assertIn("window.pywebview.api.activate_window()", html)

    def test_sync_content_size_measures_unconstrained_title_and_waits_for_fonts(self):
        html = build_counter_html(
            title="非常长的测试标题文字",
            value=0,
            show_title=True,
            bg_color="#112233",
            fg_color="#ffffff",
            font_size=48,
            opacity=1.0,
            enable_custom_css=True,
            custom_css=".counter-card { max-width: 100%; } .counter-title { max-width: 100%; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }",
            title_font_size=48,
        )
        self.assertIn("setProperty('max-width', 'none', 'important')", html)
        self.assertIn("setProperty('flex-shrink', '0', 'important')", html)
        self.assertIn("valueEl.style.setProperty('white-space', 'nowrap', 'important')", html)
        self.assertIn("document.fonts", html)
