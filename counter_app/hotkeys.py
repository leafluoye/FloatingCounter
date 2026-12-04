import ctypes
import threading
import time
from typing import Dict, Set, Optional, List, Tuple, Callable

# Win32 虚拟键码常量
VK_LBUTTON = 0x01
VK_RBUTTON = 0x02
VK_MBUTTON = 0x04
VK_XBUTTON1 = 0x05  # 鼠标侧键 1 (后退 / Mouse4)
VK_XBUTTON2 = 0x06  # 鼠标侧键 2 (前进 / Mouse5)

VK_BACK = 0x08
VK_TAB = 0x09
VK_RETURN = 0x0D
VK_SHIFT = 0x10
VK_CONTROL = 0x11
VK_MENU = 0x12  # Alt
VK_PAUSE = 0x13
VK_CAPITAL = 0x14  # CapsLock
VK_ESCAPE = 0x1B
VK_SPACE = 0x20
VK_PRIOR = 0x21  # Page Up
VK_NEXT = 0x22   # Page Down
VK_END = 0x23
VK_HOME = 0x24
VK_LEFT = 0x25
VK_UP = 0x26
VK_RIGHT = 0x27
VK_DOWN = 0x28
VK_PRINT = 0x2A
VK_INSERT = 0x2D
VK_DELETE = 0x2E

# 主键盘 0-9: 0x30 - 0x39
VK_0 = 0x30

# 字母 A-Z: 0x41 - 0x5A
VK_A = 0x41

VK_LWIN = 0x5B
VK_RWIN = 0x5C

# 数字小键盘: 0x60 - 0x6F
VK_NUMPAD0 = 0x60
VK_MULTIPLY = 0x6A
VK_ADD = 0x6B
VK_SUBTRACT = 0x6D
VK_DECIMAL = 0x6E
VK_DIVIDE = 0x6F

# 功能键 F1-F12: 0x70 - 0x7B
VK_F1 = 0x70

# 常见标点与符号
VK_OEM_1 = 0xBA       # ;:
VK_OEM_PLUS = 0xBB    # =+
VK_OEM_COMMA = 0xBC   # ,<
VK_OEM_MINUS = 0xBD   # -_
VK_OEM_PERIOD = 0xBE  # .>
VK_OEM_2 = 0xBF       # /?
VK_OEM_3 = 0xC0       # `~
VK_OEM_4 = 0xDB       # [{
VK_OEM_5 = 0xDC       # \|
VK_OEM_6 = 0xDD       # ]}
VK_OEM_7 = 0xDE       # '"

# 左右修饰键
VK_LSHIFT = 0xA0
VK_RSHIFT = 0xA1
VK_LCONTROL = 0xA2
VK_RCONTROL = 0xA3
VK_LMENU = 0xA4
VK_RMENU = 0xA5

MODIFIER_VKS = {
    VK_CONTROL, VK_MENU, VK_SHIFT, VK_LWIN, VK_RWIN,
    VK_LCONTROL, VK_RCONTROL, VK_LMENU, VK_RMENU, VK_LSHIFT, VK_RSHIFT
}

KEY_NAMES: Dict[str, int] = {
    # 鼠标按键
    "MOUSELEFT": VK_LBUTTON,
    "LBUTTON": VK_LBUTTON,
    "MOUSERIGHT": VK_RBUTTON,
    "RBUTTON": VK_RBUTTON,
    "MOUSEMID": VK_MBUTTON,
    "MBUTTON": VK_MBUTTON,
    "MOUSE4": VK_XBUTTON1,
    "XBUTTON1": VK_XBUTTON1,
    "MOUSE5": VK_XBUTTON2,
    "XBUTTON2": VK_XBUTTON2,

    # 常用按键
    "UP": VK_UP,
    "DOWN": VK_DOWN,
    "LEFT": VK_LEFT,
    "RIGHT": VK_RIGHT,
    "PAGEUP": VK_PRIOR,
    "PAGEDOWN": VK_NEXT,
    "HOME": VK_HOME,
    "END": VK_END,
    "INSERT": VK_INSERT,
    "DELETE": VK_DELETE,
    "SPACE": VK_SPACE,
    "TAB": VK_TAB,
    "ENTER": VK_RETURN,
    "RETURN": VK_RETURN,
    "BACKSPACE": VK_BACK,
    "ESC": VK_ESCAPE,
    "ESCAPE": VK_ESCAPE,
    "CAPSLOCK": VK_CAPITAL,
    "PAUSE": VK_PAUSE,
    "PRINT": VK_PRINT,

    # 小键盘与符号
    "ADD": VK_ADD,
    "NUM+": VK_ADD,
    "NUMADD": VK_ADD,
    "NUMPAD+": VK_ADD,
    "SUBTRACT": VK_SUBTRACT,
    "NUM-": VK_SUBTRACT,
    "NUMSUBTRACT": VK_SUBTRACT,
    "NUMPAD-": VK_SUBTRACT,
    "MULTIPLY": VK_MULTIPLY,
    "NUM*": VK_MULTIPLY,
    "NUMMULTIPLY": VK_MULTIPLY,
    "NUMPAD*": VK_MULTIPLY,
    "DIVIDE": VK_DIVIDE,
    "NUM/": VK_DIVIDE,
    "NUMDIVIDE": VK_DIVIDE,
    "NUMPAD/": VK_DIVIDE,
    "DECIMAL": VK_DECIMAL,
    "NUMDECIMAL": VK_DECIMAL,
    "NUMPADDECIMAL": VK_DECIMAL,
    "SEMICOLON": VK_OEM_1,
    "PLUS": VK_OEM_PLUS,
    "COMMA": VK_OEM_COMMA,
    "MINUS": VK_OEM_MINUS,
    "PERIOD": VK_OEM_PERIOD,
    "SLASH": VK_OEM_2,
    "BACKQUOTE": VK_OEM_3,
    "TILDE": VK_OEM_3,
    "LBRACKET": VK_OEM_4,
    "BACKSLASH": VK_OEM_5,
    "RBRACKET": VK_OEM_6,
    "QUOTE": VK_OEM_7,
}

for i in range(10):
    KEY_NAMES[str(i)] = VK_0 + i

for i in range(26):
    KEY_NAMES[chr(ord('A') + i)] = VK_A + i

for i in range(10):
    KEY_NAMES[f"NUM{i}"] = VK_NUMPAD0 + i
    KEY_NAMES[f"NUMPAD{i}"] = VK_NUMPAD0 + i

for i in range(1, 13):
    KEY_NAMES[f"F{i}"] = VK_F1 + (i - 1)

VK_TO_NAME: Dict[int, str] = {}
for name, vk in KEY_NAMES.items():
    if vk not in VK_TO_NAME or len(name) < len(VK_TO_NAME[vk]):
        VK_TO_NAME[vk] = name.capitalize()

# 常用友好展示名称覆盖
VK_TO_NAME[VK_LBUTTON] = "MouseLeft"
VK_TO_NAME[VK_RBUTTON] = "MouseRight"
VK_TO_NAME[VK_MBUTTON] = "MouseMid"
VK_TO_NAME[VK_XBUTTON1] = "Mouse4"
VK_TO_NAME[VK_XBUTTON2] = "Mouse5"

VK_TO_NAME[VK_UP] = "Up"
VK_TO_NAME[VK_DOWN] = "Down"
VK_TO_NAME[VK_LEFT] = "Left"
VK_TO_NAME[VK_RIGHT] = "Right"
VK_TO_NAME[VK_RETURN] = "Enter"
VK_TO_NAME[VK_SPACE] = "Space"
VK_TO_NAME[VK_CAPITAL] = "CapsLock"
VK_TO_NAME[VK_ADD] = "Num+"
VK_TO_NAME[VK_SUBTRACT] = "Num-"
VK_TO_NAME[VK_MULTIPLY] = "Num*"
VK_TO_NAME[VK_DIVIDE] = "Num/"

for i in range(10):
    VK_TO_NAME[VK_0 + i] = str(i)
    VK_TO_NAME[VK_NUMPAD0 + i] = f"Num{i}"


class Hotkey:
    def __init__(self, primary_vk: int, ctrl: bool = False, alt: bool = False, shift: bool = False, win: bool = False):
        self.primary_vk = primary_vk
        self.ctrl = ctrl
        self.alt = alt
        self.shift = shift
        self.win = win

    def has_modifier(self) -> bool:
        return self.ctrl or self.alt or self.shift or self.win

    def to_canonical_string(self) -> str:
        parts = []
        if self.ctrl:
            parts.append("Ctrl")
        if self.alt:
            parts.append("Alt")
        if self.shift:
            parts.append("Shift")
        if self.win:
            parts.append("Win")
        primary_name = VK_TO_NAME.get(self.primary_vk, f"Key_{self.primary_vk}")
        parts.append(primary_name)
        return "+".join(parts)

    def matches_pressed_state(self, active_vks: Set[int], strict_single: bool = True) -> bool:
        if self.primary_vk not in active_vks:
            return False

        has_ctrl = (VK_CONTROL in active_vks) or (VK_LCONTROL in active_vks) or (VK_RCONTROL in active_vks)
        has_alt = (VK_MENU in active_vks) or (VK_LMENU in active_vks) or (VK_RMENU in active_vks)
        has_shift = (VK_SHIFT in active_vks) or (VK_LSHIFT in active_vks) or (VK_RSHIFT in active_vks)
        has_win = (VK_LWIN in active_vks) or (VK_RWIN in active_vks)

        if self.has_modifier():
            # 组合键模式：必须精确匹配声明的修饰键
            return (
                has_ctrl == self.ctrl
                and has_alt == self.alt
                and has_shift == self.shift
                and has_win == self.win
            )
        else:
            # 单键模式：如果没有显式声明修饰键，且开启了严格模式，则要求此时没有任何修饰键按下
            if strict_single and (has_ctrl or has_alt or has_shift or has_win):
                return False
            return True


# 预去重待轮询的非修饰键集合，降低 100Hz (10ms) 轮询时的 Win32 GetAsyncKeyState 系统调用开销
_SCANNABLE_NON_MOD_VKS: Tuple[int, ...] = tuple(set(v for v in KEY_NAMES.values() if v not in MODIFIER_VKS))


def parse_hotkey(hotkey_str: str) -> Optional[Hotkey]:
    if not hotkey_str or not isinstance(hotkey_str, str):
        return None

    raw = hotkey_str.strip()
    if not raw:
        return None

    # 特殊处理以 '+' 作为主键的情形 (例如 'Ctrl+Num+', 'Num+', 'Ctrl++', '+')
    primary_override: Optional[str] = None
    upper_raw = raw.upper()
    if upper_raw.endswith("NUM+"):
        primary_override = "NUM+"
        prefix = raw[:-4].rstrip("+").strip()
        tokens = [t.strip().upper() for t in prefix.split("+") if t.strip()]
    elif raw == "+":
        primary_override = "PLUS"
        tokens = []
    elif raw.endswith("++"):
        # 例如 'Ctrl++', 'Alt++'
        primary_override = "PLUS"
        prefix = raw[:-2].rstrip("+").strip()
        tokens = [t.strip().upper() for t in prefix.split("+") if t.strip()]
    elif raw.endswith("+"):
        # 例如 'Ctrl+' 只有修饰键与加号，缺少主键，非法
        return None
    else:
        tokens = [t.strip().upper() for t in raw.split("+") if t.strip()]

    if not tokens and not primary_override:
        return None

    ctrl = False
    alt = False
    shift = False
    win = False
    primary_vk: Optional[int] = None

    if primary_override:
        primary_vk = KEY_NAMES.get(primary_override)
        if primary_vk is None:
            return None

    for token in tokens:
        if token in ("CTRL", "CONTROL"):
            ctrl = True
        elif token in ("ALT", "MENU"):
            alt = True
        elif token in ("SHIFT",):
            shift = True
        elif token in ("WIN", "WINDOWS", "LWIN", "RWIN"):
            win = True
        else:
            if primary_vk is not None:
                # 已经有主键了，不能同时有两个主键
                return None
            if token in KEY_NAMES:
                primary_vk = KEY_NAMES[token]
            else:
                return None

    if primary_vk is None:
        return None
    return Hotkey(primary_vk=primary_vk, ctrl=ctrl, alt=alt, shift=shift, win=win)



def format_hotkey(hotkey: Optional[Hotkey]) -> str:
    if hotkey is None:
        return ""
    return hotkey.to_canonical_string()


def validate_hotkey_string(hotkey_str: str) -> bool:
    h = parse_hotkey(hotkey_str)
    if h is None:
        return False
    # 主键不能是单独的修饰键（如单独按 Ctrl/Alt/Shift/Win）
    return h.primary_vk not in MODIFIER_VKS


def find_hotkey_conflicts(counters_data: List[dict], global_hotkey: str = "", lang: str = "zh-CN") -> List[str]:
    used: Dict[str, str] = {}
    conflicts: List[str] = []
    is_en = (str(lang).lower().startswith("en"))

    if global_hotkey:
        gh = parse_hotkey(global_hotkey)
        if gh:
            canon = gh.to_canonical_string()
            used[canon] = "Global Click-Through" if is_en else "全局穿透切换快捷键"

    default_name = "Untitled" if is_en else "未命名窗口"
    labels = {"inc": "+1", "dec": "-1", "reset": "0"} if is_en else {"inc": "+1", "dec": "-1", "reset": "归零"}

    for c in counters_data:
        c_name = c.get("name") or default_name
        hotkeys = c.get("hotkeys", {})
        for action, raw_str in hotkeys.items():
            if not raw_str:
                continue
            h = parse_hotkey(raw_str)
            if not h:
                continue
            canon = h.to_canonical_string()
            tag = f"{c_name} [{labels.get(action, action)}]"
            if canon in used:
                if is_en:
                    conflicts.append(f"Hotkey '{canon}' conflicts between '{used[canon]}' and '{tag}'!")
                else:
                    conflicts.append(f"快捷键 '{canon}' 在 '{used[canon]}' 与 '{tag}' 之间冲突！")
            else:
                used[canon] = tag

    return conflicts


class HotkeyTriggerTracker:
    def __init__(self, debounce_cooldown: float = 0.10):
        self.debounce_cooldown = debounce_cooldown
        self._last_state: Dict[str, bool] = {}
        self._last_trigger_time: Dict[str, float] = {}
        self._press_start_time: Dict[str, float] = {}
        self._last_repeat_time: Dict[str, float] = {}

    def update_and_check(
        self,
        hotkey: Hotkey,
        active_vks: Set[int],
        current_time: Optional[float] = None,
        strict_single: bool = True,
        repeat_delay: Optional[float] = None,
        repeat_interval: Optional[float] = None,
    ) -> bool:
        if current_time is None:
            current_time = time.monotonic()

        key_id = hotkey.to_canonical_string()
        is_matched = hotkey.matches_pressed_state(active_vks, strict_single)
        was_matched = self._last_state.get(key_id, False)

        self._last_state[key_id] = is_matched

        if is_matched:
            if not was_matched:
                self._press_start_time[key_id] = current_time
                self._last_repeat_time[key_id] = current_time
                last_t = self._last_trigger_time.get(key_id, 0.0)
                if (current_time - last_t) >= self.debounce_cooldown:
                    self._last_trigger_time[key_id] = current_time
                    return True
            elif repeat_delay is not None and repeat_interval is not None:
                start_t = self._press_start_time.get(key_id, current_time)
                hold_dur = current_time - start_t
                if hold_dur + 1e-6 >= repeat_delay:
                    last_rep = self._last_repeat_time.get(key_id, start_t)
                    if (current_time - last_rep) + 1e-6 >= max(0.01, float(repeat_interval)):
                        self._last_repeat_time[key_id] = current_time
                        return True
        else:
            self._press_start_time.pop(key_id, None)
            self._last_repeat_time.pop(key_id, None)

        return False


def is_key_down(vk: int) -> bool:
    return bool(ctypes.windll.user32.GetAsyncKeyState(vk) & 0x8000)


def scan_active_keys() -> Set[int]:
    active = set()
    if is_key_down(VK_CONTROL):
        active.add(VK_CONTROL)
    if is_key_down(VK_MENU):
        active.add(VK_MENU)
    if is_key_down(VK_SHIFT):
        active.add(VK_SHIFT)
    if is_key_down(VK_LWIN) or is_key_down(VK_RWIN):
        active.add(VK_LWIN)

    for vk in _SCANNABLE_NON_MOD_VKS:
        if is_key_down(vk):
            active.add(vk)

    return active


class HotkeyPoller:
    def __init__(self, poll_interval: float = 0.010):
        # 10ms (100Hz) 采样率，游戏内高速/短促按键与鼠标侧键 0 漏键
        self.poll_interval = poll_interval
        self.strict_single_key_hotkeys = True
        self._thread: Optional[threading.Thread] = None
        self._stop_event = threading.Event()
        self._lock = threading.Lock()

        self._bindings: List[Tuple[Hotkey, Callable[[], None], Optional[Tuple[float, float]]]] = []
        self._tracker = HotkeyTriggerTracker()
        self._locked_primary_vks: Set[int] = set()
        self._event_listener: Optional[Callable[[Set[int], float], None]] = None

        self._recording = False
        self._recording_waiting_release = False
        self._record_callback: Optional[Callable[[Optional[str]], None]] = None

    def set_event_listener(self, listener: Optional[Callable[[Set[int], float], None]]) -> None:
        with self._lock:
            self._event_listener = listener

    def set_bindings(
        self,
        bindings: List[Tuple[str, Callable[[], None], Optional[Tuple[float, float]]]],
    ) -> None:
        new_list = []
        for item in bindings:
            if len(item) == 3:
                raw_str, cb, repeat_cfg = item
            else:
                raw_str, cb = item[0], item[1]
                repeat_cfg = None
            h = parse_hotkey(raw_str)
            if h:
                new_list.append((h, cb, repeat_cfg))
        # 在绑定阶段预排序：优先匹配带有修饰键的较具体组合键，再匹配单键，避免 100Hz 轮询时重复排序
        new_list.sort(key=lambda b: (not b[0].has_modifier(), b[0].to_canonical_string()))
        with self._lock:
            self._bindings = new_list
            self._locked_primary_vks.clear()

    def start(self) -> None:
        if self._thread is not None and self._thread.is_alive():
            return
        self._stop_event.clear()
        self._thread = threading.Thread(target=self._loop, daemon=True, name="HotkeyPollerThread")
        self._thread.start()

    def stop(self) -> None:
        self._stop_event.set()
        if self._thread is not None and self._thread.is_alive():
            self._thread.join(timeout=0.5)

    def start_recording(self, callback: Callable[[Optional[str]], None]) -> None:
        with self._lock:
            self._recording = True
            self._recording_waiting_release = True
            self._record_callback = callback

    def cancel_recording(self) -> None:
        with self._lock:
            self._recording = False
            self._recording_waiting_release = False
            self._record_callback = None

    def _process_frame(self, active_vks: Set[int], now: Optional[float] = None) -> None:
        if now is None:
            now = time.monotonic()

        with self._lock:
            if self._recording:
                self._handle_recording(active_vks)
                return
            bindings = list(self._bindings)
            strict_single = getattr(self, "strict_single_key_hotkeys", True)
            listener = self._event_listener

        # 清理已经松开的被锁定主键
        self._locked_primary_vks = {vk for vk in self._locked_primary_vks if vk in active_vks}

        consumed_vks: Set[int] = set(self._locked_primary_vks)

        for hotkey, callback, repeat_cfg in bindings:
            delay, interval = (repeat_cfg[0], repeat_cfg[1]) if repeat_cfg else (None, None)

            if not hotkey.has_modifier() and hotkey.primary_vk in consumed_vks:
                # 主键正处于组合键锁定中，跳过单键状态更新与触发
                key_id = hotkey.to_canonical_string()
                self._tracker._last_state[key_id] = False
                self._tracker._press_start_time.pop(key_id, None)
                self._tracker._last_repeat_time.pop(key_id, None)
                continue
            if hotkey.primary_vk in consumed_vks and hotkey.has_modifier():
                # 同一主键的另一个组合键若已触发则跳过，但仍更新状态
                self._tracker.update_and_check(
                    hotkey,
                    active_vks,
                    current_time=now,
                    strict_single=strict_single,
                    repeat_delay=delay,
                    repeat_interval=interval,
                )
                continue
            if self._tracker.update_and_check(
                hotkey,
                active_vks,
                current_time=now,
                strict_single=strict_single,
                repeat_delay=delay,
                repeat_interval=interval,
            ):
                consumed_vks.add(hotkey.primary_vk)
                if hotkey.has_modifier():
                    self._locked_primary_vks.add(hotkey.primary_vk)
                try:
                    callback()
                except Exception:
                    pass
            elif hotkey.has_modifier() and hotkey.matches_pressed_state(active_vks, strict_single=strict_single):
                # 组合键持续按住期间，持续锁定该主键，直至主键完全松开
                self._locked_primary_vks.add(hotkey.primary_vk)
                consumed_vks.add(hotkey.primary_vk)

        if listener is not None:
            try:
                listener(active_vks, now)
            except Exception:
                pass

    def _loop(self) -> None:
        while not self._stop_event.is_set():
            time.sleep(self.poll_interval)
            active_vks = scan_active_keys()
            self._process_frame(active_vks, time.monotonic())

    def _handle_recording(self, active_vks: Set[int]) -> None:
        # 阶段 1: 等待之前点击「录制」按钮时的按键或鼠标键松开，防止瞬间误录鼠标左键
        if self._recording_waiting_release:
            non_mod_down = [vk for vk in active_vks if vk not in MODIFIER_VKS]
            if not non_mod_down:
                self._recording_waiting_release = False
            return

        # 阶段 2: 按 Esc 取消录制
        if VK_ESCAPE in active_vks:
            cb = self._record_callback
            self._recording = False
            self._recording_waiting_release = False
            self._record_callback = None
            if cb:
                cb(None)
            return

        # 阶段 3: 捕获单键或组合键
        has_ctrl = (VK_CONTROL in active_vks) or (VK_LCONTROL in active_vks) or (VK_RCONTROL in active_vks)
        has_alt = (VK_MENU in active_vks) or (VK_LMENU in active_vks) or (VK_RMENU in active_vks)
        has_shift = (VK_SHIFT in active_vks) or (VK_LSHIFT in active_vks) or (VK_RSHIFT in active_vks)
        has_win = (VK_LWIN in active_vks) or (VK_RWIN in active_vks)

        non_mod = [vk for vk in active_vks if vk not in MODIFIER_VKS]
        if len(non_mod) == 1:
            primary_vk = non_mod[0]
            hotkey = Hotkey(primary_vk=primary_vk, ctrl=has_ctrl, alt=has_alt, shift=has_shift, win=has_win)
            hotkey_str = hotkey.to_canonical_string()
            cb = self._record_callback
            self._recording = False
            self._recording_waiting_release = False
            self._record_callback = None
            if cb:
                cb(hotkey_str)

