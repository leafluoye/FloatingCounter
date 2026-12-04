import ctypes
import locale
import os
from typing import Dict, Any


def detect_system_language() -> str:
    """
    检测系统语言，中文环境返回 'zh-CN'，其它返回 'en'。
    优先调用 Windows GetUserDefaultUILanguage API，兼顾标准 locale 回退。
    """
    try:
        lang_id = ctypes.windll.kernel32.GetUserDefaultUILanguage() & 0xFF
        if lang_id == 0x04:  # LANG_CHINESE
            return "zh-CN"
    except Exception:
        pass

    try:
        loc = locale.getdefaultlocale()[0]
        if loc and loc.lower().startswith("zh"):
            return "zh-CN"
    except Exception:
        pass

    try:
        env_lang = os.environ.get("LANG", "").lower()
        if "zh" in env_lang:
            return "zh-CN"
    except Exception:
        pass

    return "en"


TRANSLATIONS: Dict[str, Dict[str, str]] = {
    "zh-CN": {
        "app.name": "桌面悬浮计数器",
        "app.already_running": "桌面悬浮计数器已在运行中！\n请查看屏幕右下角系统托盘图标。",
        "tray.new_counter": "+ 新建计数窗",
        "tray.global_ct": "全局鼠标穿透 (一键切换)",
        "tray.show_window": "显示窗口",
        "tray.click_through": "鼠标穿透",
        "tray.reset": "重置为 0",
        "tray.settings": "设置...",
        "tray.switch_lang": "语言 / Language (EN)",
        "tray.exit": "退出程序",
        "menu.edit": "修改数字 (双击)",
        "menu.reset": "重置为 0",
        "menu.hide_title": "隐藏标题",
        "menu.show_title": "显示标题",
        "menu.topmost": "始终置顶",
        "menu.click_through": "鼠标穿透",
        "menu.settings": "设置...",
        "menu.switch_lang": "语言 / Language (EN)",
        "menu.exit": "退出程序",
        "counter.default_name": "计数器",
        "settings.title": "桌面悬浮计数器 · 设置",
        "error.port_range": "OBS 端口必须在 1024 ~ 65535 之间",
        "error.port_int": "OBS 端口必须是 1024 ~ 65535 之间的整数",
        "error.hk_invalid": "'{label}' 的快捷键 '{hk}' 无效",
        "error.hk_conflict": "快捷键冲突: {detail}",
        "error.rule_script_invalid": "'{name}' 的规则脚本无效: {msg}",
        "error.script_empty": "脚本内容不能为空",
        "error.script_syntax": "语法错误 (第 {lineno} 行): {msg}",
        "error.script_forbidden_node": "不允许使用的语法结构: {node}",
        "error.script_private_attr": "禁止访问私有属性: {attr}",
        "error.script_forbidden_id": "禁止使用标识符或函数: {name}",
        "error.script_no_on_event": "脚本中未找到必须的 `def on_event(ctx):` 函数定义",
        "script.valid": "验证通过",
        "error.obs_start_failed": "OBS 浏览器源启动失败",
        "error.obs_port_busy": "OBS 浏览器源端口 {port} 启动失败（可能已被其他程序占用）: {exc}",
    },
    "en": {
        "app.name": "Floating Counter",
        "app.already_running": "Floating Counter is already running!\nPlease check the system tray icon in the taskbar.",
        "tray.new_counter": "+ New Counter",
        "tray.global_ct": "Toggle Global Click-Through",
        "tray.show_window": "Show Window",
        "tray.click_through": "Click-Through",
        "tray.reset": "Reset to 0",
        "tray.settings": "Settings...",
        "tray.switch_lang": "Language / 语言 (中文)",
        "tray.exit": "Exit",
        "menu.edit": "Edit Value (Double Click)",
        "menu.reset": "Reset to 0",
        "menu.hide_title": "Hide Title",
        "menu.show_title": "Show Title",
        "menu.topmost": "Always on Top",
        "menu.click_through": "Click-Through",
        "menu.settings": "Settings...",
        "menu.switch_lang": "Language / 语言 (中文)",
        "menu.exit": "Exit",
        "counter.default_name": "Counter",
        "settings.title": "Floating Counter · Settings",
        "error.port_range": "OBS port must be between 1024 and 65535",
        "error.port_int": "OBS port must be an integer between 1024 and 65535",
        "error.hk_invalid": "Hotkey '{hk}' for '{label}' is invalid",
        "error.hk_conflict": "Hotkey conflict: {detail}",
        "error.rule_script_invalid": "Rule script for '{name}' is invalid: {msg}",
        "error.script_empty": "Script content cannot be empty",
        "error.script_syntax": "Syntax error (line {lineno}): {msg}",
        "error.script_forbidden_node": "Syntax not allowed: {node}",
        "error.script_private_attr": "Access to private attribute is forbidden: {attr}",
        "error.script_forbidden_id": "Forbidden identifier or function: {name}",
        "error.script_no_on_event": "Required function `def on_event(ctx):` not found in script",
        "script.valid": "Validation passed",
        "error.obs_start_failed": "Failed to start OBS browser source",
        "error.obs_port_busy": "Failed to start OBS port {port} (may be in use by another program): {exc}",
    },
}


def get_text(key: str, lang: str = "zh-CN", **kwargs) -> str:
    norm_lang = "zh-CN" if str(lang).lower().startswith("zh") else "en"
    text = TRANSLATIONS.get(norm_lang, {}).get(key)
    if text is None:
        text = TRANSLATIONS.get("en", {}).get(key, key)
    if kwargs:
        try:
            return text.format(**kwargs)
        except Exception:
            return text
    return text


def get_ai_css_prompt_doc(lang: str = "zh-CN") -> str:
    norm_lang = "zh-CN" if str(lang).lower().startswith("zh") else "en"
    if norm_lang == "zh-CN":
        from counter_app.templates import get_ai_css_prompt_doc as _zh_doc
        return _zh_doc()
    return """[Floating Counter - AI Custom CSS Specification Guide]

You are designing custom styles for the Windows Floating Counter widget.
Please ONLY output valid modern CSS code inside a standard markdown code block (` ```css ... ``` `).
Do NOT include <html>, <body>, or any HTML tags.

### 1. HTML DOM Structure Contract
```html
<div class="counter-card">
  <div class="counter-title">Counter Name</div>
  <div class="counter-value">0</div>
</div>
```

### 2. Class Names & Roles
- `.counter-card`: Outer container card with full per-pixel transparency. Recommended properties: `border-radius`, `background`, `border`, `box-shadow`, `padding`, `backdrop-filter`.
- `.counter-title`: Title text element (hidden when user disables title display).
- `.counter-value`: Number text element. Usually large and bold.

### 3. Numerical Animation State Classes
- `.counter-value.is-inc`: Triggered when value increases (+1).
- `.counter-value.is-dec`: Triggered when value decreases (-1).
- `.counter-value.is-reset`: Triggered when value resets to 0.

### 4. Injected System CSS Variables
- `var(--bg-color)`: Background hex color
- `var(--fg-color)`: Foreground hex color
- `var(--font-size)`: Number font size (with px)
- `var(--title-font-size)`: Title font size (with px)
- `var(--opacity)`: Overall opacity decimal (0.1 ~ 1.0)
"""


def get_ai_auto_counter_doc(lang: str = "zh-CN") -> str:
    norm_lang = "zh-CN" if str(lang).lower().startswith("zh") else "en"
    if norm_lang == "zh-CN":
        from counter_app.auto_counter import get_ai_auto_counter_doc as _zh_doc
        return _zh_doc()
    return '''# Floating Counter - Custom Python Auto Counter Script Guide

You are writing a sandboxed Python script for the "Custom Rule Script" feature of Windows Floating Counter.
**Please strictly follow the AST sandbox constraints and formatting rules below.**

## 1. Execution Model
- Each floating counter window has its own independent "Custom Rule Script" editor.
- Each window maintains its own `ctx.state`, cooldown timers, and key history.
- Single controller mode is recommended: write the script in one primary window and use `ctx.add_counter(target, n)`, `ctx.sub_counter(target, n)`, `ctx.set_counter(target, val)`, or `ctx.reset_counter(target)`.

## 2. Sandbox Syntax Constraints
- No `import` statements (`math` is pre-injected).
- No exceptions or context managers (`try/except/with`).
- Must define `def on_event(ctx):`.

## 3. Events & Context
- `ctx.event_type`: `"key_down"`, `"key_up"`, `"tick"` (~50ms periodic), `"counter_change"`.
- `ctx.key`: Triggering key name (`"F"`, `"Mouse4"`, `"Space"`, etc.).
- `ctx.value`: Current counter value.
- Methods: `ctx.pressed_count(key, sec)`, `ctx.hold_duration(key)`, `ctx.in_cooldown(tag)`, `ctx.start_cooldown(sec, tag)`, `ctx.add(n)`, `ctx.sub(n)`, `ctx.reset()`, `ctx.set_value(val)`.

Example:
```python
def on_event(ctx):
    if ctx.event_type == "counter_change":
        if ctx.source_name == "Kills" and ctx.source_delta > 0:
            ctx.state["acc"] = ctx.state.get("acc", 0) + ctx.source_delta
            if ctx.state["acc"] >= 10:
                steps = ctx.state["acc"] // 10
                ctx.state["acc"] = ctx.state["acc"] % 10
                return steps
    return 0
```
'''
