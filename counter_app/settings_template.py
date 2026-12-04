import os
import sys
from typing import Optional

_CACHED_SETTINGS_HTML: Optional[str] = None


def get_settings_asset_path(filename: str) -> str:
    """
    获取设置页前端静态资源路径，兼容 PyInstaller 单文件打包模式与源码运行模式。
    """
    if getattr(sys, "frozen", False):
        base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
        cand1 = os.path.join(base, "counter_app", "settings_assets", filename)
        if os.path.isfile(cand1):
            return cand1
        cand2 = os.path.join(base, "settings_assets", filename)
        if os.path.isfile(cand2):
            return cand2

    curr_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(curr_dir, "settings_assets", filename)


def build_settings_html(force_reload: bool = False) -> str:
    """
    读取 settings_assets 目录下的 html, css, js，组装为内联的完整独立 HTML 页面。
    """
    global _CACHED_SETTINGS_HTML
    if _CACHED_SETTINGS_HTML is not None and not force_reload:
        return _CACHED_SETTINGS_HTML

    html_path = get_settings_asset_path("settings.html")
    css_path = get_settings_asset_path("settings.css")
    js_path = get_settings_asset_path("settings.js")

    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()

    with open(css_path, "r", encoding="utf-8") as f:
        css_content = f.read()

    with open(js_path, "r", encoding="utf-8") as f:
        js_content = f.read()

    html_content = html_content.replace(
        '<link rel="stylesheet" href="settings.css">\n<!-- __INJECT_CSS__ -->',
        f"<style>\n{css_content}\n</style>",
    )
    html_content = html_content.replace(
        '<script src="settings.js"></script>\n<!-- __INJECT_JS__ -->',
        f"<script>\n{js_content}\n</script>",
    )

    _CACHED_SETTINGS_HTML = html_content
    return html_content
