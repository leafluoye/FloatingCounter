import os
import ctypes
from ctypes import wintypes
import threading
from typing import Callable, Dict, List, Optional
from .config import get_app_icon_path
from .i18n import get_text

IMAGE_ICON = 1
LR_LOADFROMFILE = 0x00000010

WM_USER = 0x0400
WM_TRAYICON = WM_USER + 20
WM_RBUTTONUP = 0x0205
WM_LBUTTONDBLCLK = 0x0203
WM_DESTROY = 0x0002

NIM_ADD = 0x00000000
NIM_MODIFY = 0x00000001
NIM_DELETE = 0x00000002

NIF_MESSAGE = 0x00000001
NIF_ICON = 0x00000002
NIF_TIP = 0x00000004

MF_STRING = 0x00000000
MF_POPUP = 0x00000010
MF_CHECKED = 0x00000008
MF_UNCHECKED = 0x00000000
MF_SEPARATOR = 0x00000800

TPM_RIGHTBUTTON = 0x0002
TPM_RETURNCMD = 0x0100


class NOTIFYICONDATAW(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("hWnd", wintypes.HWND),
        ("uID", wintypes.UINT),
        ("uFlags", wintypes.UINT),
        ("uCallbackMessage", wintypes.UINT),
        ("hIcon", wintypes.HANDLE),
        ("szTip", wintypes.WCHAR * 128),
        ("dwState", wintypes.DWORD),
        ("dwStateMask", wintypes.DWORD),
        ("szInfo", wintypes.WCHAR * 256),
        ("uTimeoutOrVersion", wintypes.UINT),
        ("szInfoTitle", wintypes.WCHAR * 64),
        ("dwInfoFlags", wintypes.DWORD),
    ]


class POINT(ctypes.Structure):
    _fields_ = [("x", wintypes.LONG), ("y", wintypes.LONG)]


def create_default_icon_handle() -> int:
    """
    在内存中生成一个带数字框轮廓的 16x16 纯 Win32 图标，避免依赖外部 ico 文件。
    """
    user32 = ctypes.windll.user32

    # 16x16 像素，每行 2 字节（16 位），16 行 = 32 字节
    and_mask = (ctypes.c_byte * 32)()
    xor_mask = (ctypes.c_byte * 32)()

    # 外框深色，内部白色背景和深色边框
    for y in range(16):
        for byte_idx in range(2):
            if y == 1 or y == 14:
                and_mask[y * 2 + byte_idx] = 0x00
                xor_mask[y * 2 + byte_idx] = 0x7E if byte_idx == 0 else 0x7E
            elif 2 <= y <= 13:
                and_mask[y * 2 + byte_idx] = 0x00
                xor_mask[y * 2 + byte_idx] = 0x42 if byte_idx == 0 else 0x42
            else:
                and_mask[y * 2 + byte_idx] = 0xFF
                xor_mask[y * 2 + byte_idx] = 0x00

    hInstance = ctypes.windll.kernel32.GetModuleHandleW(None)
    hIcon = user32.CreateIcon(hInstance, 16, 16, 1, 1, and_mask, xor_mask)
    if not hIcon:
        IDI_APPLICATION = 32512
        hIcon = user32.LoadIconW(None, wintypes.LPCWSTR(IDI_APPLICATION))
    return hIcon

def load_app_icon_handle() -> int:
    """
    通过 LoadImageW 加载应用图标，支持读取矢量/高 DPI ico 文件。
    若无外部或内置 ico 文件，则回退到纯内存默认图标。
    """
    user32 = ctypes.windll.user32
    icon_path = get_app_icon_path()
    if icon_path and os.path.isfile(icon_path):
        try:
            user32.LoadImageW.argtypes = [
                wintypes.HINSTANCE, wintypes.LPCWSTR, wintypes.UINT,
                ctypes.c_int, ctypes.c_int, wintypes.UINT
            ]
            user32.LoadImageW.restype = wintypes.HANDLE
            hIcon = user32.LoadImageW(None, icon_path, IMAGE_ICON, 16, 16, LR_LOADFROMFILE)
            if hIcon:
                return hIcon
        except Exception:
            pass
    return create_default_icon_handle()


class NativeSystemTray:
    def __init__(
        self,
        app_title: str = "桌面悬浮计数器",
        on_open_settings: Optional[Callable[[], None]] = None,
        on_toggle_all_click_through: Optional[Callable[[], None]] = None,
        on_create_counter: Optional[Callable[[], None]] = None,
        on_exit: Optional[Callable[[], None]] = None,
        get_counters_info: Optional[Callable[[], List[dict]]] = None,
        on_counter_action: Optional[Callable[[str, str], None]] = None,
        lang: str = "zh-CN",
        on_toggle_language: Optional[Callable[[], None]] = None,
    ):
        self.app_title = app_title
        self.on_open_settings = on_open_settings
        self.on_toggle_all_click_through = on_toggle_all_click_through
        self.on_create_counter = on_create_counter
        self.on_exit = on_exit
        self.get_counters_info = get_counters_info
        self.on_counter_action = on_counter_action
        self.lang = lang
        self.on_toggle_language = on_toggle_language

        self.hwnd: Optional[int] = None
        self.hIcon: Optional[int] = None
        self._thread: Optional[threading.Thread] = None
        self._stop_event = threading.Event()
        self._action_map: Dict[int, Callable[[], None]] = {}

    def set_language(self, new_lang: str) -> None:
        self.lang = new_lang
        if self.hwnd:
            nid = NOTIFYICONDATAW()
            nid.cbSize = ctypes.sizeof(NOTIFYICONDATAW)
            nid.hWnd = self.hwnd
            nid.uID = 1
            nid.uFlags = NIF_TIP
            tip_text = get_text("app.name", self.lang)
            nid.szTip = tip_text[:127]
            ctypes.windll.shell32.Shell_NotifyIconW(NIM_MODIFY, ctypes.byref(nid))

    def start(self) -> None:
        self._stop_event.clear()
        ready_event = threading.Event()
        self._thread = threading.Thread(
            target=self._run_msg_loop,
            args=(ready_event,),
            daemon=True,
            name="Win32NativeTrayThread",
        )
        self._thread.start()
        ready_event.wait(timeout=2.0)

    def stop(self) -> None:
        self._stop_event.set()
        if self.hwnd:
            nid = NOTIFYICONDATAW()
            nid.cbSize = ctypes.sizeof(NOTIFYICONDATAW)
            nid.hWnd = self.hwnd
            nid.uID = 1
            ctypes.windll.shell32.Shell_NotifyIconW(NIM_DELETE, ctypes.byref(nid))
            ctypes.windll.user32.PostMessageW(self.hwnd, 0x0010, 0, 0)
            self.hwnd = None
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=0.5)
        if self.hIcon:
            try:
                ctypes.windll.user32.DestroyIcon(self.hIcon)
            except Exception:
                pass
            self.hIcon = None

    def _run_msg_loop(self, ready_event: threading.Event) -> None:
        user32 = ctypes.windll.user32
        kernel32 = ctypes.windll.kernel32

        # 显式声明 64 位兼容签名，避免 lParam 溢出
        user32.DefWindowProcW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
        user32.DefWindowProcW.restype = wintypes.LPARAM

        WNDPROCTYPE = ctypes.WINFUNCTYPE(
            wintypes.LPARAM, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM
        )

        def _wnd_proc(hwnd, msg, wparam, lparam):
            if msg == WM_TRAYICON:
                if lparam == WM_RBUTTONUP:
                    self._show_tray_menu(hwnd)
                elif lparam == WM_LBUTTONDBLCLK:
                    if self.on_open_settings:
                        self.on_open_settings()
                return 0
            elif msg == WM_DESTROY:
                user32.PostQuitMessage(0)
                return 0
            return user32.DefWindowProcW(hwnd, msg, wparam, lparam)

        self._proc_delegate = WNDPROCTYPE(_wnd_proc)

        class WNDCLASSW(ctypes.Structure):
            _fields_ = [
                ("style", wintypes.UINT),
                ("lpfnWndProc", WNDPROCTYPE),
                ("cbClsExtra", ctypes.c_int),
                ("cbWndExtra", ctypes.c_int),
                ("hInstance", wintypes.HINSTANCE),
                ("hIcon", wintypes.HANDLE),
                ("hCursor", wintypes.HANDLE),
                ("hbrBackground", wintypes.HBRUSH),
                ("lpszMenuName", wintypes.LPCWSTR),
                ("lpszClassName", wintypes.LPCWSTR),
            ]

        hInstance = kernel32.GetModuleHandleW(None)
        cls_name = "FloatingCounterTrayMsgWindow"

        wc = WNDCLASSW()
        wc.style = 0
        wc.lpfnWndProc = self._proc_delegate
        wc.hInstance = hInstance
        wc.lpszClassName = cls_name

        user32.RegisterClassW(ctypes.byref(wc))

        self.hwnd = user32.CreateWindowExW(
            0, cls_name, cls_name, 0, 0, 0, 0, 0, None, None, hInstance, None
        )
        self.hIcon = load_app_icon_handle()

        nid = NOTIFYICONDATAW()
        nid.cbSize = ctypes.sizeof(NOTIFYICONDATAW)
        nid.hWnd = self.hwnd
        nid.uID = 1
        nid.uFlags = NIF_MESSAGE | NIF_ICON | NIF_TIP
        nid.uCallbackMessage = WM_TRAYICON
        nid.hIcon = self.hIcon
        tip_text = get_text("app.name", self.lang)
        nid.szTip = tip_text[:127]

        ctypes.windll.shell32.Shell_NotifyIconW(NIM_ADD, ctypes.byref(nid))
        ready_event.set()

        msg = wintypes.MSG()
        while user32.GetMessageW(ctypes.byref(msg), 0, 0, 0) > 0:
            user32.TranslateMessage(ctypes.byref(msg))
            user32.DispatchMessageW(ctypes.byref(msg))


    def _show_tray_menu(self, hwnd: int) -> None:
        user32 = ctypes.windll.user32
        h_menu = user32.CreatePopupMenu()
        self._action_map.clear()
        cmd_id = 1000

        def add_item(menu, text, action, checked=False):
            nonlocal cmd_id
            flags = MF_STRING | (MF_CHECKED if checked else MF_UNCHECKED)
            user32.AppendMenuW(menu, flags, cmd_id, text)
            if action:
                self._action_map[cmd_id] = action
            cmd_id += 1

        def add_separator(menu):
            user32.AppendMenuW(menu, MF_SEPARATOR, 0, None)

        add_item(h_menu, get_text("tray.new_counter", self.lang), self.on_create_counter)

        counters_info = self.get_counters_info() if self.get_counters_info else []
        all_through = bool(counters_info) and all(c.get("click_through", False) for c in counters_info)
        add_item(h_menu, get_text("tray.global_ct", self.lang), self.on_toggle_all_click_through, checked=all_through)

        if counters_info:
            add_separator(h_menu)
            for c in counters_info:
                cid = c.get("id")
                cname = c.get("name", get_text("counter.default_name", self.lang))
                val = c.get("value", 0)
                is_through = c.get("click_through", False)
                is_visible = c.get("visible", True)

                sub_menu = user32.CreatePopupMenu()

                def make_toggle_vis(i):
                    return lambda: self.on_counter_action and self.on_counter_action(i, "toggle_vis")
                add_item(sub_menu, get_text("tray.show_window", self.lang), make_toggle_vis(cid), checked=is_visible)

                def make_toggle_ct(i):
                    return lambda: self.on_counter_action and self.on_counter_action(i, "toggle_ct")
                add_item(sub_menu, get_text("tray.click_through", self.lang), make_toggle_ct(cid), checked=is_through)

                def make_reset(i):
                    return lambda: self.on_counter_action and self.on_counter_action(i, "reset")
                add_item(sub_menu, get_text("tray.reset", self.lang), make_reset(cid))

                user32.AppendMenuW(h_menu, MF_POPUP, sub_menu, f"{cname} ({val})")

        add_separator(h_menu)
        add_item(h_menu, get_text("tray.settings", self.lang), self.on_open_settings)
        if self.on_toggle_language:
            add_item(h_menu, get_text("tray.switch_lang", self.lang), self.on_toggle_language)
        add_item(h_menu, get_text("tray.exit", self.lang), self.on_exit)

        pt = POINT()
        user32.GetCursorPos(ctypes.byref(pt))
        user32.SetForegroundWindow(hwnd)

        chosen_id = user32.TrackPopupMenuEx(
            h_menu,
            TPM_RIGHTBUTTON | TPM_RETURNCMD,
            pt.x,
            pt.y,
            hwnd,
            None,
        )
        user32.PostMessageW(hwnd, 0x0000, 0, 0)  # WM_NULL: 确保点击菜单外区域正常关闭菜单
        user32.DestroyMenu(h_menu)

        if chosen_id in self._action_map:
            cb = self._action_map[chosen_id]
            if cb:
                cb()

