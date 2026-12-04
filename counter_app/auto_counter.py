import ast
from dataclasses import dataclass, field
import math
import threading
import time
from typing import Any, Callable, Dict, List, Optional, Set, Tuple

from counter_app.hotkeys import MODIFIER_VKS, VK_TO_NAME
from counter_app.i18n import get_text


class ScriptContext:
    def __init__(
        self,
        event_type: str,
        key: str,
        active_vks: Set[int],
        vk_to_name: Dict[int, str],
        current_value: int,
        window_title: str,
        process_name: str,
        state_dict: Dict[str, Any],
        history_manager: Any,
        now: Optional[float] = None,
        counters_map: Optional[Dict[str, int]] = None,
        counter_id: str = "",
        counter_name: str = "",
        source_id: str = "",
        source_name: str = "",
        source_old_value: int = 0,
        source_new_value: int = 0,
        source_delta: int = 0,
    ):
        self.event_type = event_type
        self.key = key
        self.active_vks = set(active_vks)
        self.vk_to_name = vk_to_name
        self.active_keys: Set[str] = {
            vk_to_name.get(vk, str(vk)) for vk in active_vks if vk in vk_to_name
        }
        self.value = current_value
        self.counter_id = counter_id
        self.counter_name = counter_name
        self.counters: Dict[str, int] = dict(counters_map) if counters_map else {}

        # 跨计数窗联动事件属性 (event_type == "counter_change")
        self.source_id = source_id
        self.source_name = source_name
        self.source_old_value = source_old_value
        self.source_new_value = source_new_value
        self.source_delta = source_delta

        self.window_title = window_title
        self.process_name = process_name
        self.state = state_dict
        self._history = history_manager
        self.now = time.monotonic() if now is None else float(now)

        self.action_delta = 0
        self.action_type: Optional[str] = None
        self.action_target_val = 0

        # 跨计数窗动作队列: List[Tuple[target_id_or_name, action_type, amount]]
        self.target_actions: List[Tuple[str, str, int]] = []

    def pressed_count(self, key_name: str, within_sec: float = 2.0) -> int:
        return self._history.get_pressed_count(str(key_name).upper(), self.now, float(within_sec))

    def hold_duration(self, key_name: str) -> float:
        return self._history.get_hold_duration(str(key_name).upper(), self.now)

    def matched_sequence(self, keys_list: List[str], within_sec: float = 2.0) -> bool:
        upper_list = [str(k).upper() for k in keys_list if str(k).strip()]
        return self._history.match_sequence(upper_list, self.now, float(within_sec))

    def in_cooldown(self, tag: str = "default") -> bool:
        return self._history.in_cooldown(str(tag), self.now)

    def start_cooldown(self, sec: float, tag: str = "default") -> None:
        self._history.start_cooldown(str(tag), float(sec), self.now)

    def clear_history(self, key_name: Optional[str] = None) -> None:
        self._history.clear_key_history(str(key_name).upper() if key_name else None)

    def add(self, n: int = 1) -> None:
        self.action_delta += int(n)

    def sub(self, n: int = 1) -> None:
        self.action_delta -= int(n)

    def reset(self) -> None:
        self.action_type = "reset"

    def set_value(self, val: int) -> None:
        self.action_type = "set"
        self.action_target_val = int(val)

    # 跨计数窗联动修改方法 (target 可传计数器名称或 ID)
    def add_counter(self, target: str, n: int = 1) -> None:
        if target:
            self.target_actions.append((str(target), "inc", int(n)))

    def sub_counter(self, target: str, n: int = 1) -> None:
        if target:
            self.target_actions.append((str(target), "dec", int(n)))

    def set_counter(self, target: str, val: int) -> None:
        if target:
            self.target_actions.append((str(target), "set", int(val)))

    def reset_counter(self, target: str) -> None:
        if target:
            self.target_actions.append((str(target), "reset", 0))


class ScriptHistoryManager:
    def __init__(self):
        self.press_events: List[Tuple[str, float]] = []
        self.key_down_times: Dict[str, float] = {}
        self.long_press_fired: Set[str] = set()
        self.cooldowns: Dict[str, float] = {}

    def record_key_down(self, key_name: str, now: float):
        norm = key_name.upper()
        self.press_events.append((norm, now))
        if norm not in self.key_down_times:
            self.key_down_times[norm] = now
        self.press_events = [e for e in self.press_events if now - e[1] <= 30.0]

    def record_key_up(self, key_name: str, now: float):
        norm = key_name.upper()
        self.key_down_times.pop(norm, None)
        suffix = f":{norm}"
        self.long_press_fired = {
            k for k in self.long_press_fired if k != norm and not k.endswith(suffix)
        }

    def get_pressed_count(self, key_name: str, now: float, within_sec: float) -> int:
        norm = key_name.upper()
        return sum(1 for k, t in self.press_events if k == norm and (now - t) <= within_sec)

    def get_hold_duration(self, key_name: str, now: float) -> float:
        down_t = self.key_down_times.get(key_name.upper())
        if down_t is None:
            return 0.0
        return max(0.0, now - down_t)

    def match_sequence(self, keys_list: List[str], now: float, within_sec: float) -> bool:
        if not keys_list:
            return False
        target = [k.upper() for k in keys_list if k]
        if not target:
            return False
        recent = [k for k, t in self.press_events if (now - t) <= within_sec]
        if len(recent) < len(target):
            return False
        idx = 0
        for k in recent:
            if k == target[idx]:
                idx += 1
                if idx == len(target):
                    return True
        return False

    def in_cooldown(self, tag: str, now: float) -> bool:
        exp = self.cooldowns.get(tag, 0.0)
        return now < exp

    def start_cooldown(self, tag: str, sec: float, now: float):
        if sec > 0:
            self.cooldowns[tag] = now + sec

    def clear_key_history(self, key_name: Optional[str]):
        if key_name is None:
            self.press_events.clear()
        else:
            norm = key_name.upper()
            self.press_events = [e for e in self.press_events if e[0] != norm]


FORBIDDEN_CALL_NAMES = {
    "eval",
    "exec",
    "compile",
    "open",
    "__import__",
    "getattr",
    "setattr",
    "delattr",
    "globals",
    "locals",
    "vars",
    "dir",
    "input",
    "breakpoint",
}


def validate_python_script(code_str: str, lang: str = "zh-CN") -> Tuple[bool, str]:
    if not code_str or not code_str.strip():
        return False, get_text("error.script_empty", lang)
    try:
        tree = ast.parse(code_str)
    except SyntaxError as e:
        return False, get_text("error.script_syntax", lang, lineno=e.lineno, msg=e.msg)

    allowed_nodes = (
        ast.Module,
        ast.FunctionDef,
        ast.Return,
        ast.Assign,
        ast.AnnAssign,
        ast.AugAssign,
        ast.Expr,
        ast.Name,
        ast.Load,
        ast.Store,
        ast.Del,
        ast.Constant,
        ast.arguments,
        ast.arg,
        ast.keyword,
        ast.BinOp,
        ast.UnaryOp,
        ast.BoolOp,
        ast.Compare,
        ast.If,
        ast.IfExp,
        ast.While,
        ast.For,
        ast.Break,
        ast.Continue,
        ast.Pass,
        ast.Call,
        ast.Attribute,
        ast.Subscript,
        ast.Index,
        ast.Slice,
        ast.List,
        ast.Dict,
        ast.Tuple,
        ast.Set,
        ast.ListComp,
        ast.SetComp,
        ast.DictComp,
        ast.GeneratorExp,
        ast.comprehension,
        ast.Delete,
        ast.Lambda,
        ast.JoinedStr,
        ast.FormattedValue,
        ast.Add,
        ast.Sub,
        ast.Mult,
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
        ast.UAdd,
        ast.USub,
        ast.Not,
        ast.Invert,
        ast.And,
        ast.Or,
        ast.Eq,
        ast.NotEq,
        ast.Lt,
        ast.LtE,
        ast.Gt,
        ast.GtE,
        ast.Is,
        ast.IsNot,
        ast.In,
        ast.NotIn,
    )

    has_on_event = False
    for node in ast.walk(tree):
        if not isinstance(node, allowed_nodes):
            return False, get_text("error.script_forbidden_node", lang, node=type(node).__name__)
        if isinstance(node, ast.FunctionDef) and node.name == "on_event":
            has_on_event = True
        if isinstance(node, ast.Attribute) and node.attr.startswith("__"):
            return False, get_text("error.script_private_attr", lang, attr=node.attr)
        if isinstance(node, ast.Name) and (node.id.startswith("__") or node.id in FORBIDDEN_CALL_NAMES):
            return False, get_text("error.script_forbidden_id", lang, name=node.id)

    if not has_on_event:
        return False, get_text("error.script_no_on_event", lang)

    return True, get_text("script.valid", lang)

@dataclass
class AutoCounterRule:
    id: str = "r_1"
    name: str = "默认规则"
    enabled: bool = True
    trigger_type: str = "rapid_press"  # rapid_press, long_press, sequence, timer, counter_link
    target_key: str = "F"
    press_count: int = 3
    time_window: float = 2.0
    long_press_duration: float = 1.0
    sequence_keys: List[str] = field(default_factory=lambda: ["Q", "E", "R"])
    timer_interval: float = 60.0
    source_counter_id: str = ""
    link_condition: str = "inc_by"  # inc_by, dec_by, reach_gte, reach_lte, reach_eq
    link_threshold: int = 10
    action_type: str = "inc"  # inc, dec, reset, set
    action_value: int = 1
    cooldown: float = 3.0
    window_filter: str = ""

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "enabled": self.enabled,
            "trigger_type": self.trigger_type,
            "target_key": self.target_key,
            "press_count": self.press_count,
            "time_window": self.time_window,
            "long_press_duration": self.long_press_duration,
            "sequence_keys": list(self.sequence_keys),
            "timer_interval": self.timer_interval,
            "source_counter_id": self.source_counter_id,
            "link_condition": self.link_condition,
            "link_threshold": self.link_threshold,
            "action_type": self.action_type,
            "action_value": self.action_value,
            "cooldown": self.cooldown,
            "window_filter": self.window_filter,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "AutoCounterRule":
        if not isinstance(data, dict):
            return cls()
        return cls(
            id=str(data.get("id", "r_1")),
            name=str(data.get("name", "默认规则")),
            enabled=bool(data.get("enabled", True)),
            trigger_type=str(data.get("trigger_type", "rapid_press")),
            target_key=str(data.get("target_key", "F")),
            press_count=int(data.get("press_count", 3)),
            time_window=float(data.get("time_window", 2.0)),
            long_press_duration=float(data.get("long_press_duration", 1.0)),
            sequence_keys=list(data.get("sequence_keys", ["Q", "E", "R"])),
            timer_interval=float(data.get("timer_interval", 60.0)),
            source_counter_id=str(data.get("source_counter_id", "")),
            link_condition=str(data.get("link_condition", "inc_by")),
            link_threshold=int(data.get("link_threshold", 10)),
            action_type=str(data.get("action_type", "inc")),
            action_value=int(data.get("action_value", 1)),
            cooldown=float(data.get("cooldown", 3.0)),
            window_filter=str(data.get("window_filter", "")),
        )


def get_ai_auto_counter_doc() -> str:
    return '''# 桌面悬浮计数器 · 自定义自动计数 Python 脚本编写指南

你正在为 Windows 桌面悬浮计数器的「自定义规则脚本」功能编写受限 Python 脚本。
**请严格遵守本指南中的运行模型、沙箱语法规范与输出格式要求，确保生成代码能够一次性通过校验并正确运行。**

---

## 一、运行环境与多窗填写机制（必读）

1. **每个计数窗独立填写、独立运行**：
   - 应用内可以有多个计数器悬浮窗，**每个计数窗都有自己独立的「自定义规则脚本」输入框**。
   - 不存在“全局统一脚本”——每段脚本只会挂载并运行在**它被粘贴进去的那一个窗口**里。
   - 每个窗口各自拥有独立的 `ctx.state`（跨事件字典）、独立的冷却计时器（`in_cooldown`/`start_cooldown`）以及独立的按键历史。
   - **判断当前是哪个窗口**：通过 `ctx.counter_name`（窗口名称）或 `ctx.counter_id`（窗口 ID）识别自身。

2. **多计数窗联动的两种写法**：
   - **单主控窗模式（推荐，能集中就集中）**：只需在一个主控窗口填写脚本，通过 `ctx.add_counter(target, n)` / `ctx.sub_counter(target, n)` / `ctx.set_counter(target, val)` / `ctx.reset_counter(target)` 直接修改其他窗口数值；其他被动窗口无需写脚本。
   - **多窗协作模式（各自响应）**：当某个窗口需要根据其他窗口的数值变化做出独立反应时，让该窗口监听 `ctx.event_type == "counter_change"`；此时**每个需要执行逻辑的窗口都必须分别填写一段独立脚本**。

3. **AI 输出格式硬性要求（多窗场景）**：
   - 当需求涉及多个计数窗时，**严禁把多个窗口的逻辑混写成一段模糊代码**。
   - 必须按目标窗口拆分为多个明确的代码块，每个代码块上方清晰标明：**“以下脚本请粘贴到【窗口名称】的自定义规则中”**，且每段代码都必须是完整可独立运行的 `def on_event(ctx):`。
   - 如果采用单主控窗即可实现，也要明确说明：**“只需粘贴到【某窗口】即可，其余窗口保持空脚本”**。

4. **窗口名称 vs 窗口 ID 使用规范**：
   - 联动或查询其他窗口时（`ctx.source_name`、`ctx.counters.get("名称", 0)`、`ctx.add_counter("名称", 1)`），**默认优先使用「窗口名称」**。
   - 每个窗口也有系统自动生成的只读唯一 ID（可在设置页「基础与热键 -> 窗口 ID」查看和复制，例如 `c_main`）。
   - 仅在用户主动提供了窗口 ID，或存在重名窗口需要区分时才使用 ID；**严禁凭空猜测或编造 `counter_id` / `source_id`**。

---

## 二、沙箱语法规范（非常重要，违反将校验失败）

脚本在受限 AST 沙箱中执行，保存前会进行严格语法树白名单检查：

### 1. 禁止使用的语法与操作
- **禁止 `import` / `from ... import ...`**：不允许导入任何模块（`math` 已预注入，可直接使用 `math.ceil()`、`math.floor()`、`math.sqrt()` 等）。
- **禁止异常与上下文语句**：不支持 `try` / `except` / `finally` / `raise`、`with`、`assert`（请用 `dict.get()`、`in` 判断和条件分支替代 `try/except`）。
- **禁止高级定义与生成器函数**：不支持 `class`、`yield` / `yield from`、`async` / `await`、`global` / `nonlocal`、`match` / `case`。
- **禁止危险调用与私有属性**：禁止 `eval`、`exec`、`compile`、`open`、`getattr`、`setattr`、`delattr`、`globals`、`locals`、`vars`、`dir`、`input`、`breakpoint`，以及任何以 `__` 开头的属性或标识符（如 `__class__`）。

### 2. 允许使用的语法与预注入环境
- **必须定义入口函数**：必须包含 `def on_event(ctx):`（支持定义辅助函数与顶层常量）。
- **允许的常用语法**：`if/elif/else`、三元表达式、`for`/`while`/`break`/`continue`、`del`（如 `del ctx.state["k"]`）、`lambda`、f-string、列表/集合/字典推导式以及生成器表达式（如 `any(... for ...)`、`sum(... for ...)`）、集合交并差运算（`&`、`|`、`^`、`-`）。
- **已预注入的内置函数与模块（无需 import 直接使用）**：
  `abs`, `all`, `any`, `bool`, `dict`, `enumerate`, `float`, `int`, `isinstance`, `len`, `list`, `max`, `min`, `pow`, `range`, `reversed`, `round`, `set`, `sorted`, `str`, `sum`, `tuple`, `zip`, `True`, `False`, `None`, `math`。

---

## 三、真实事件模型与按键名规范

1. **事件循环与触发频率**：
   - 底层以约 10ms（100Hz）采样键盘与鼠标状态，产生 `"key_down"` / `"key_up"` 事件。
   - 若本帧没有物理按键变化，约每 50ms 触发一次 `"tick"` 事件（用于倒计时、延时判定等）。
   - 其他计数器数值发生变化时，触发当前窗口的 `"counter_change"` 事件（**自身数值变动不会向自己发送 `counter_change`**）。
   - **异常熔断**：若脚本运行期连续抛出异常累计 10 次，该窗口脚本将被自动停用，直到重新编辑保存。
   - **级联深度保护**：多窗联动深度上限为 8 层，防止相互触发导致死循环。

2. **精确按键名称规范（区分大小写）**：
   - **修饰键限制**：`Ctrl`、`Alt`、`Shift`、`Win` 属于修饰键，**单独按下/松开不会触发 `key_down`/`key_up`，也不会出现在 `ctx.active_keys` 中**（请勿判断 `"Ctrl" in ctx.active_keys`）。
   - **字母与数字**：字母为大写 `"A"`~`"Z"`；主键盘数字 `"0"`~`"9"`；小键盘 `"Num0"`~`"Num9"`、`"Num+"`、`"Num-"`、`"Num*"`、`"Num/"`。
   - **功能键与方向键**：`"F1"`~`"F12"`；`"Up"`、`"Down"`、`"Left"`、`"Right"`、`"Pageup"`、`"Pagedown"`、`"Home"`、`"End"`、`"Insert"`、`"Delete"`。
   - **常用特殊键**：`"Esc"`（**注意不是 `"Escape"`**）、`"Enter"`（不是 `"Return"`）、`"Space"`、`"Tab"`、`"Backspace"`、`"CapsLock"`。
   - **鼠标按键**：`"MouseLeft"`、`"MouseRight"`、`"MouseMid"`、`"Mouse4"`（侧键后退）、`"Mouse5"`（侧键前进）。

---

## 四、脚本契约与 `ctx` 接口参考

### 入口签名与返回值优先级
```python
def on_event(ctx):
    # 返回正整数表示 +N，负整数表示 -N，0 或 None 表示无动作
    # 也可以直接调用 ctx.add(1), ctx.sub(1), ctx.reset(), ctx.set_value(10)
    if ctx.event_type == "key_down" and ctx.key == "F":
        if ctx.pressed_count("F", within_sec=2.0) >= 3:
            if not ctx.in_cooldown("f_rapid"):
                ctx.start_cooldown(3.0, tag="f_rapid")
                ctx.clear_history("F")
                return 1
    return 0
```
- **动作优先级**：同一次 `on_event(ctx)` 调用中，若调用了 `ctx.reset()` 或 `ctx.set_value(val)`，它们会覆盖本次的 `ctx.add()` / `ctx.sub()` 和整数返回值 `return N`。

### 上下文对象 (`ctx`) 基础属性
- `ctx.event_type`: 事件类型：
  - `"key_down"`: 物理按键按下
  - `"key_up"`: 物理按键释放
  - `"tick"`: 周期性时钟事件（约 50ms 一次，用于倒计时或持续轮询）
  - `"counter_change"`: 其他计数窗数值发生改变时触发（用于多窗联动）
- `ctx.key`: 触发按键的标准名称（如 `"F"`, `"Mouse4"`, `"Up"` 等）
- `ctx.active_keys`: 当前按住的所有非修饰按键集合 (`set` of strings)
- `ctx.now`: 当前单调时间戳 (`float`)
- `ctx.value`: 当前计数窗的计数值 (`int`)
- `ctx.counter_id`: 当前计数窗的唯一 ID (`str`)
- `ctx.counter_name`: 当前计数窗的名称 (`str`)
- `ctx.counters`: 所有计数器的实时数值字典 (`dict`, 可按名称或 ID 查询，如 `ctx.counters.get("箱子", 0)`)
- `ctx.window_title`: 当前前台窗口标题 (`str`)
- `ctx.process_name`: 当前前台进程名 (`str`)
- `ctx.state`: 跨事件持久化字典 (`dict`)，可用于记录状态机变量或计时器

### 多计数窗联动专有属性（仅在 `ctx.event_type == "counter_change"` 时提供）
- `ctx.source_id`: 发生数值改变的来源计数器 ID (`str`)
- `ctx.source_name`: 发生数值改变的来源计数器名称 (`str`)
- `ctx.source_old_value`: 来源计数器变更前的值 (`int`)
- `ctx.source_new_value`: 来源计数器变更后的值 (`int`)
- `ctx.source_delta`: 来源计数器的变动差值 (`new - old`, 正数表示增加，负数表示减少)

### 可用工具方法
- `ctx.pressed_count(key, within_sec)`: 统计某键最近 `within_sec` 秒内的按下次数 (`int`)
- `ctx.hold_duration(key)`: 查询某键当前已持续按住的秒数 (`float`)
- `ctx.matched_sequence(keys_list, within_sec)`: 检查最近是否按顺序触发了按键序列 (`bool`)
- `ctx.in_cooldown(tag="default")`: 检查指定标签是否处于冷却中 (`bool`)
- `ctx.start_cooldown(sec, tag="default")`: 启动指定标签的冷却计时
- `ctx.clear_history(key=None)`: 清空某键的历史点击记录
- `ctx.add(n=1)` / `ctx.sub(n=1)` / `ctx.reset()` / `ctx.set_value(val)`: 修改当前计数窗动作

### 跨计数窗联动控制方法（修改其他计数窗）
支持通过目标计数器的**名称**（优先）或 **ID** 进行跨窗控制：
- `ctx.add_counter(target, n=1)`: 使指定计数器增加 n
- `ctx.sub_counter(target, n=1)`: 使指定计数器减少 n
- `ctx.set_counter(target, val)`: 将指定计数器设为固定值
- `ctx.reset_counter(target)`: 将指定计数器重置为 0

---

## 五、多计数窗联动示例代码

### 示例 1：被动联动（请粘贴到「精英进度」窗口的自定义规则中）
当名为“小怪击杀”的计数器每累计增加 10，本计数器（“精英进度”）自动 +1（“小怪击杀”窗口无需填写脚本）：
```python
def on_event(ctx):
    # 监听其他计数器数值变动事件
    if ctx.event_type == "counter_change":
        if ctx.source_name == "小怪击杀" and ctx.source_delta > 0:
            ctx.state["acc"] = ctx.state.get("acc", 0) + ctx.source_delta
            if ctx.state["acc"] >= 10:
                step = ctx.state["acc"] // 10
                ctx.state["acc"] = ctx.state["acc"] % 10
                return step
    return 0
```

### 示例 2：主动联动（只需粘贴到主控窗口的自定义规则中）
按快捷键 F5，给当前计数器 +1 的同时，将“击杀统计”+1，并将“倒计时”重置（其余两个窗口保持空脚本即可）：
```python
def on_event(ctx):
    if ctx.event_type == "key_down" and ctx.key == "F5":
        ctx.add_counter("击杀统计", 1)
        ctx.reset_counter("倒计时")
        return 1
    return 0
```
'''


PRESET_RULE_SCRIPTS: Dict[str, str] = {
    "倒计时": """\"\"\"
倒计时脚本
----------
按启动键开始倒计时 → 计数器实时显示剩余秒数 → 到 0 自动停止。
再次按同一个启动键 = 重置倒计时；按取消键 = 提前结束。

配置区按需修改即可。
\"\"\"

# ================== 配置区 ==================
# 触发键 -> 倒计时秒数（可以按需增删）
START_KEYS = {
    "F1": 60,     # 1 分钟
    "F2": 180,    # 3 分钟
    "F3": 300,    # 5 分钟
    "F4": 600,    # 10 分钟
}

CANCEL_KEYS = {"Escape", "Esc"}       # 取消当前倒计时

# 到 0 之后：
#   False -> 计数器归零
#   True  -> 计数器记录"累计完成的倒计时次数"（每完成一次 +1）
COUNT_ON_FINISH = False
# ============================================

def on_event(ctx):
    st = ctx.state

    # ---------- 按键事件 ----------
    if ctx.event_type == "key_down":
        # 启动（或重置）倒计时
        if ctx.key in START_KEYS:
            total = START_KEYS[ctx.key]
            st["end"] = ctx.now + total
            st["running"] = True
            ctx.set_value(total)          # 立刻把计数器设成总秒数
            return 0

        # 取消
        if ctx.key in CANCEL_KEYS and st.get("running"):
            st["running"] = False
            ctx.set_value(0)
            return 0

    # ---------- 时钟事件：推进倒计时 ----------
    if ctx.event_type == "tick" and st.get("running"):
        remain = st["end"] - ctx.now

        if remain <= 0:
            # 到点
            st["running"] = False
            if COUNT_ON_FINISH:
                st["done"] = st.get("done", 0) + 1
                ctx.set_value(st["done"])
            else:
                ctx.set_value(0)
            return 0

        # 向上取整显示剩余秒数（避免 59.9 秒只显示 59）
        sec_left = int(remain)
        if sec_left < remain:
            sec_left += 1

        if sec_left != ctx.value:
            ctx.set_value(sec_left)
        return 0

    return 0
""",
}

SAFE_BUILTINS: Dict[str, Any] = {
    "abs": abs,
    "all": all,
    "any": any,
    "bool": bool,
    "dict": dict,
    "enumerate": enumerate,
    "float": float,
    "int": int,
    "isinstance": isinstance,
    "len": len,
    "list": list,
    "max": max,
    "min": min,
    "pow": pow,
    "range": range,
    "reversed": reversed,
    "round": round,
    "set": set,
    "sorted": sorted,
    "str": str,
    "sum": sum,
    "tuple": tuple,
    "zip": zip,
    "True": True,
    "False": False,
    "None": None,
    "math": math,
}


class AutoCounterEngine:
    """驱动所有计数器的基础自动计数规则与受限 Python 规则脚本"""

    def __init__(
        self,
        on_counter_action: Callable[[str, str, int], None],
        fg_info_provider: Optional[Callable[[], Tuple[str, str]]] = None,
    ):
        self.on_counter_action = on_counter_action
        if fg_info_provider is None:
            from counter_app.win32_api import get_foreground_window_info
            self.fg_info_provider = get_foreground_window_info
        else:
            self.fg_info_provider = fg_info_provider

        self._lock = threading.RLock()
        self._counters: List[Any] = []
        self._last_active_vks: Set[int] = set()
        self._histories: Dict[str, ScriptHistoryManager] = {}
        self._script_states: Dict[str, Dict[str, Any]] = {}
        self._compiled_scripts: Dict[str, Tuple[str, Optional[Callable[[ScriptContext], Any]]]] = {}
        self._script_errors: Dict[str, int] = {}
        self._timer_last_run: Dict[str, float] = {}
        self._last_tick_time: Dict[str, float] = {}
        self._link_accumulators: Dict[str, int] = {}
        self._parsed_rules: Dict[str, List[AutoCounterRule]] = {}
        self._dispatch_local = threading.local()
        self._cached_fg: Tuple[str, str] = ("", "")
        self._cached_fg_time: float = -1.0

    @property
    def current_dispatch_depth(self) -> int:
        return getattr(self._dispatch_local, "depth", 0)

    def _set_dispatch_depth(self, depth: int) -> None:
        self._dispatch_local.depth = depth

    def _get_rules_for_item(self, item: Any) -> List[AutoCounterRule]:
        cid = getattr(item, "id", "")
        raw_rules = getattr(item, "auto_rules", []) or []
        cached = self._parsed_rules.get(cid)
        if cached is not None and len(cached) == len(raw_rules):
            # 若内容未在后台被直接替换，返回缓存（update_counters 时会失效重建）
            return cached
        parsed = [
            r_data if isinstance(r_data, AutoCounterRule) else AutoCounterRule.from_dict(r_data)
            for r_data in raw_rules
        ]
        if cid:
            self._parsed_rules[cid] = parsed
        return parsed

    @staticmethod
    def _build_counters_index(counters: List[Any]) -> Tuple[Dict[str, int], Dict[str, Any], Dict[str, Any]]:
        counters_map: Dict[str, int] = {}
        id_to_item: Dict[str, Any] = {}
        name_to_item: Dict[str, Any] = {}
        for c in counters:
            val = int(getattr(c, "value", 0))
            cid_val = getattr(c, "id", "")
            cname_val = getattr(c, "name", "")
            counters_map[cid_val] = val
            id_to_item[cid_val] = c
            if cname_val:
                counters_map[cname_val] = val
                name_to_item[cname_val] = c
        return counters_map, id_to_item, name_to_item

    def _dispatch_script_result(
        self,
        item_id: str,
        ret: Any,
        ctx: ScriptContext,
        id_to_item: Dict[str, Any],
        name_to_item: Dict[str, Any],
    ) -> None:
        if ctx.action_type == "reset":
            self.on_counter_action(item_id, "reset", 0)
        elif ctx.action_type == "set":
            self.on_counter_action(item_id, "set", ctx.action_target_val)
        else:
            delta = ctx.action_delta
            if isinstance(ret, (int, float)) and not isinstance(ret, bool) and int(ret) != 0:
                delta += int(ret)
            if delta > 0:
                self.on_counter_action(item_id, "inc", delta)
            elif delta < 0:
                self.on_counter_action(item_id, "dec", abs(delta))

        for tgt, act_type, act_val in ctx.target_actions:
            target_item = id_to_item.get(tgt) or name_to_item.get(tgt)
            if target_item:
                self.on_counter_action(target_item.id, act_type, act_val)

    def update_counters(self, counters: List[Any]) -> None:
        with self._lock:
            self._counters = list(counters)
            active_ids = {c.id for c in self._counters}
            self._parsed_rules.clear()
            for item in self._counters:
                raw_rules = getattr(item, "auto_rules", []) or []
                self._parsed_rules[item.id] = [
                    r_data if isinstance(r_data, AutoCounterRule) else AutoCounterRule.from_dict(r_data)
                    for r_data in raw_rules
                ]

            for cid in list(self._histories.keys()):
                if cid not in active_ids:
                    self._histories.pop(cid, None)
                    self._script_states.pop(cid, None)
                    self._compiled_scripts.pop(cid, None)
                    self._script_errors.pop(cid, None)
                    self._last_tick_time.pop(cid, None)

            for k in list(self._timer_last_run.keys()):
                owner_cid = k.split(":", 1)[0]
                if owner_cid not in active_ids:
                    self._timer_last_run.pop(k, None)

            for k in list(self._link_accumulators.keys()):
                parts = k.split(":")
                if len(parts) >= 3 and (parts[0] not in active_ids or parts[2] not in active_ids):
                    self._link_accumulators.pop(k, None)

    def notify_value_change(
        self,
        source_cid: str,
        old_val: int,
        new_val: int,
        now: Optional[float] = None,
        depth: int = 0,
    ) -> None:
        if depth >= 8 or old_val == new_val:
            return
        if now is None:
            now = time.monotonic()

        with self._lock:
            counters = list(self._counters)

        # 查找来源计数器信息
        source_item = next((c for c in counters if getattr(c, "id", "") == source_cid), None)
        source_name = getattr(source_item, "name", "") if source_item else ""

        has_link_rules = any(
            getattr(c, "enable_auto_count", False)
            and any(
                (r.get("trigger_type") if isinstance(r, dict) else getattr(r, "trigger_type", "")) == "counter_link"
                for r in (getattr(c, "auto_rules", []) or [])
            )
            for c in counters
        )
        has_scripts = any(
            getattr(c, "enable_custom_rule_script", False) and bool(getattr(c, "custom_rule_script", "").strip())
            for c in counters
        )
        if not has_link_rules and not has_scripts:
            return

        fg_title, fg_proc = self._get_fg_info(now)

        for item in counters:
            hist = self._histories.setdefault(item.id, ScriptHistoryManager())

            # 1. 基础积木式联动规则 (counter_link)
            if getattr(item, "enable_auto_count", False):
                for idx, rule in enumerate(self._get_rules_for_item(item)):
                    if not rule.enabled or rule.trigger_type != "counter_link":
                        continue
                    if not rule.source_counter_id or rule.source_counter_id != source_cid:
                        continue
                    if not self._window_matches(rule.window_filter, fg_title, fg_proc):
                        continue

                    cd_tag = f"rule_{rule.id or idx}"
                    if hist.in_cooldown(cd_tag, now):
                        continue

                    cond = (rule.link_condition or "inc_by").lower()
                    threshold = int(rule.link_threshold)
                    acc_key = f"{item.id}:{cd_tag}:{source_cid}:{cond}:{threshold}"
                    trigger_times = 0

                    if cond == "inc_by":
                        step = max(1, threshold)
                        delta = int(new_val) - int(old_val)
                        if delta > 0:
                            acc = self._link_accumulators.get(acc_key, 0) + delta
                            trigger_times = acc // step
                            self._link_accumulators[acc_key] = acc % step
                    elif cond == "dec_by":
                        step = max(1, threshold)
                        delta = int(old_val) - int(new_val)
                        if delta > 0:
                            acc = self._link_accumulators.get(acc_key, 0) + delta
                            trigger_times = acc // step
                            self._link_accumulators[acc_key] = acc % step
                    elif cond == "reach_gte":
                        if int(old_val) < threshold <= int(new_val):
                            trigger_times = 1
                    elif cond == "reach_lte":
                        if int(old_val) > threshold >= int(new_val):
                            trigger_times = 1
                    elif cond == "reach_eq":
                        if int(old_val) != threshold and int(new_val) == threshold:
                            trigger_times = 1

                    if trigger_times > 0:
                        if rule.cooldown > 0:
                            trigger_times = 1
                            hist.start_cooldown(cd_tag, float(rule.cooldown), now)
                        self._set_dispatch_depth(depth + 1)
                        try:
                            for _ in range(min(trigger_times, 50)):
                                self._dispatch_rule_action(item.id, rule.action_type, rule.action_value)
                        finally:
                            self._set_dispatch_depth(0)

            # 2. 自定义规则脚本联动 (counter_change 事件，排除自己通知自己)
            if getattr(item, "enable_custom_rule_script", False) and item.id != source_cid:
                code_str = getattr(item, "custom_rule_script", "") or ""
                if code_str.strip() and self._script_errors.get(item.id, 0) < 10:
                    fn = self._get_compiled_fn(item.id, code_str)
                    if fn is not None:
                        state_dict = self._script_states.setdefault(item.id, {})
                        counters_map, id_to_item, name_to_item = self._build_counters_index(counters)

                        ctx = ScriptContext(
                            event_type="counter_change",
                            key="",
                            active_vks=set(),
                            vk_to_name=VK_TO_NAME,
                            current_value=int(getattr(item, "value", 0)),
                            window_title=fg_title,
                            process_name=fg_proc,
                            state_dict=state_dict,
                            history_manager=hist,
                            now=now,
                            counters_map=counters_map,
                            counter_id=item.id,
                            counter_name=getattr(item, "name", ""),
                            source_id=source_cid,
                            source_name=source_name,
                            source_old_value=int(old_val),
                            source_new_value=int(new_val),
                            source_delta=int(new_val) - int(old_val),
                        )
                        try:
                            ret = fn(ctx)
                        except Exception:
                            self._script_errors[item.id] = self._script_errors.get(item.id, 0) + 1
                            continue

                        self._set_dispatch_depth(depth + 1)
                        try:
                            self._dispatch_script_result(item.id, ret, ctx, id_to_item, name_to_item)
                        finally:
                            self._set_dispatch_depth(0)

    def _get_fg_info(self, now: float) -> Tuple[str, str]:
        if (now - self._cached_fg_time) >= 0.15 or self._cached_fg_time < 0:
            try:
                self._cached_fg = self.fg_info_provider()
            except Exception:
                self._cached_fg = ("", "")
            self._cached_fg_time = now
        return self._cached_fg

    def process_frame(self, active_vks: Set[int], now: Optional[float] = None) -> None:
        if now is None:
            now = time.monotonic()

        non_mod_active = {vk for vk in active_vks if vk not in MODIFIER_VKS and vk in VK_TO_NAME}

        with self._lock:
            counters = list(self._counters)
            prev_active = set(self._last_active_vks)
            self._last_active_vks = set(non_mod_active)

        has_any_enabled = any(
            getattr(c, "enable_auto_count", False) or getattr(c, "enable_custom_rule_script", False)
            for c in counters
        )
        if not has_any_enabled:
            return

        down_vks = non_mod_active - prev_active
        up_vks = prev_active - non_mod_active
        fg_title, fg_proc = self._get_fg_info(now)

        for item in counters:
            cid = item.id
            enable_basic = bool(getattr(item, "enable_auto_count", False))
            enable_script = bool(getattr(item, "enable_custom_rule_script", False))
            if not enable_basic and not enable_script:
                continue

            hist = self._histories.setdefault(cid, ScriptHistoryManager())
            for vk in down_vks:
                kname = VK_TO_NAME.get(vk, "")
                if kname:
                    hist.record_key_down(kname, now)
            for vk in up_vks:
                kname = VK_TO_NAME.get(vk, "")
                if kname:
                    hist.record_key_up(kname, now)

            if enable_basic:
                self._evaluate_basic_rules(item, hist, down_vks, non_mod_active, fg_title, fg_proc, now)

            if enable_script:
                self._evaluate_custom_script(item, hist, down_vks, up_vks, active_vks, fg_title, fg_proc, now)

    def _window_matches(self, window_filter: str, fg_title: str, fg_proc: str) -> bool:
        wf = (window_filter or "").strip().lower()
        if not wf:
            return True
        return (wf in (fg_title or "").lower()) or (wf in (fg_proc or "").lower())

    def _dispatch_rule_action(self, cid: str, action_type: str, action_value: int) -> None:
        act = (action_type or "inc").lower()
        val = int(action_value)
        if act == "inc":
            self.on_counter_action(cid, "inc", val)
        elif act == "dec":
            self.on_counter_action(cid, "dec", val)
        elif act == "reset":
            self.on_counter_action(cid, "reset", 0)
        elif act == "set":
            self.on_counter_action(cid, "set", val)

    def _evaluate_basic_rules(
        self,
        item: Any,
        hist: ScriptHistoryManager,
        down_vks: Set[int],
        non_mod_active: Set[int],
        fg_title: str,
        fg_proc: str,
        now: float,
    ) -> None:
        down_names = {VK_TO_NAME.get(vk, "").upper() for vk in down_vks if vk in VK_TO_NAME}
        active_names = {VK_TO_NAME.get(vk, "").upper() for vk in non_mod_active if vk in VK_TO_NAME}

        for idx, rule in enumerate(self._get_rules_for_item(item)):
            if not rule.enabled:
                continue
            if not self._window_matches(rule.window_filter, fg_title, fg_proc):
                continue

            cd_tag = f"rule_{rule.id or idx}"
            if hist.in_cooldown(cd_tag, now):
                continue

            ttype = (rule.trigger_type or "rapid_press").lower()
            triggered = False

            if ttype == "rapid_press":
                tkey = (rule.target_key or "").strip().upper()
                if tkey and tkey in down_names:
                    need = max(1, int(rule.press_count))
                    win_sec = max(0.1, float(rule.time_window))
                    if hist.get_pressed_count(tkey, now, win_sec) >= need:
                        triggered = True
                        hist.clear_key_history(tkey)

            elif ttype == "long_press":
                tkey = (rule.target_key or "").strip().upper()
                fire_key = f"{cd_tag}:{tkey}"
                if tkey and tkey in active_names:
                    dur = max(0.1, float(rule.long_press_duration))
                    if fire_key not in hist.long_press_fired and hist.get_hold_duration(tkey, now) >= dur:
                        hist.long_press_fired.add(fire_key)
                        triggered = True
                else:
                    hist.long_press_fired.discard(fire_key)

            elif ttype == "sequence":
                seq = [str(k).strip().upper() for k in (rule.sequence_keys or []) if str(k).strip()]
                if seq and seq[-1] in down_names:
                    win_sec = max(0.2, float(rule.time_window))
                    if hist.match_sequence(seq, now, win_sec):
                        triggered = True
                        hist.clear_key_history(None)

            elif ttype == "timer":
                interval = max(0.2, float(rule.timer_interval))
                timer_key = f"{item.id}:{cd_tag}"
                last_t = self._timer_last_run.get(timer_key)
                if last_t is None:
                    self._timer_last_run[timer_key] = now
                elif (now - last_t) >= interval:
                    self._timer_last_run[timer_key] = now
                    triggered = True

            if triggered:
                if rule.cooldown > 0:
                    hist.start_cooldown(cd_tag, float(rule.cooldown), now)
                self._dispatch_rule_action(item.id, rule.action_type, rule.action_value)

    def _get_compiled_fn(self, cid: str, code_str: str) -> Optional[Callable[[ScriptContext], Any]]:
        with self._lock:
            cached = self._compiled_scripts.get(cid)
            if cached and cached[0] == code_str:
                return cached[1]

        ok, _ = validate_python_script(code_str)
        if not ok:
            with self._lock:
                self._compiled_scripts[cid] = (code_str, None)
            return None

        try:
            compiled = compile(code_str, f"<auto_rule_{cid}>", "exec")
            env: Dict[str, Any] = {"__builtins__": dict(SAFE_BUILTINS), "math": math}
            exec(compiled, env, env)
            fn = env.get("on_event")
            if callable(fn):
                with self._lock:
                    self._compiled_scripts[cid] = (code_str, fn)
                    self._script_errors[cid] = 0
                return fn
        except Exception:
            pass

        with self._lock:
            self._compiled_scripts[cid] = (code_str, None)
        return None

    def _evaluate_custom_script(
        self,
        item: Any,
        hist: ScriptHistoryManager,
        down_vks: Set[int],
        up_vks: Set[int],
        active_vks: Set[int],
        fg_title: str,
        fg_proc: str,
        now: float,
    ) -> None:
        code_str = getattr(item, "custom_rule_script", "") or ""
        if not code_str.strip():
            return
        if self._script_errors.get(item.id, 0) >= 10:
            return

        fn = self._get_compiled_fn(item.id, code_str)
        if fn is None:
            return

        events: List[Tuple[str, str]] = []
        for vk in down_vks:
            kname = VK_TO_NAME.get(vk, "")
            if kname:
                events.append(("key_down", kname))
        for vk in up_vks:
            kname = VK_TO_NAME.get(vk, "")
            if kname:
                events.append(("key_up", kname))

        last_tick = self._last_tick_time.get(item.id, 0.0)
        if not events and (now - last_tick) >= 0.05:
            self._last_tick_time[item.id] = now
            events.append(("tick", ""))

        state_dict = self._script_states.setdefault(item.id, {})
        with self._lock:
            all_counters = list(self._counters)
        counters_map, id_to_item, name_to_item = self._build_counters_index(all_counters)

        for ev_type, key_name in events:
            ctx = ScriptContext(
                event_type=ev_type,
                key=key_name,
                active_vks=active_vks,
                vk_to_name=VK_TO_NAME,
                current_value=int(getattr(item, "value", 0)),
                window_title=fg_title,
                process_name=fg_proc,
                state_dict=state_dict,
                history_manager=hist,
                now=now,
                counters_map=counters_map,
                counter_id=item.id,
                counter_name=getattr(item, "name", ""),
            )
            try:
                ret = fn(ctx)
            except Exception:
                self._script_errors[item.id] = self._script_errors.get(item.id, 0) + 1
                return

            self._dispatch_script_result(item.id, ret, ctx, id_to_item, name_to_item)
