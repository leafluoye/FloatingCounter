import ctypes
from ctypes import wintypes
import sys
import os
import threading
import time
from typing import Callable, Tuple, List, Optional

# Win32 常量
GWL_EXSTYLE = -20
WS_EX_TRANSPARENT = 0x00000020
WS_EX_LAYERED = 0x00080000
WS_EX_TOOLWINDOW = 0x00000080

SWP_NOSIZE = 0x0001
SWP_NOMOVE = 0x0002
SWP_NOZORDER = 0x0004
SWP_NOACTIVATE = 0x0010
SWP_FRAMECHANGED = 0x0020
HWND_TOPMOST = -1
HWND_NOTOPMOST = -2

GA_ROOT = 2
ERROR_ALREADY_EXISTS = 183


def enable_dpi_awareness() -> bool:
    """
    尽早启用 Windows 高 DPI 感知，确保文字在 125%/150% 等缩放比例下清晰。
    必须在创建 GUI/WebView 窗口之前调用。
    """
    try:
        # Per-Monitor V2 DPI awareness (Windows 10 1703+)
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
        return True
    except Exception:
        try:
            # Per-Monitor DPI aware
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
            return True
        except Exception:
            try:
                # System DPI aware (Windows Vista+)
                ctypes.windll.user32.SetProcessDPIAware()
                return True
            except Exception:
                return False


def is_admin() -> bool:
    """
    检测当前进程是否具有 Windows 管理员权限。
    许多全屏或竞技游戏（及反作弊程序）以管理员权限运行；
    普通权限进程在 Windows UIPI 限制下无法读取管理员窗口的前台热键。
    """
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def relaunch_as_admin() -> bool:
    """
    以管理员权限重新启动当前进程。
    若成功唤起 UAC 并启动新进程则返回 True，调用方可退出当前普通权限实例。
    """
    if is_admin():
        return True

    try:
        if getattr(sys, "frozen", False):
            exe_path = sys.executable
            args = ""
        else:
            exe_path = sys.executable
            main_script = os.path.abspath(sys.argv[0])
            args = f'"{main_script}"'

        res = ctypes.windll.shell32.ShellExecuteW(
            None,
            "runas",
            exe_path,
            args,
            None,
            1,  # SW_SHOWNORMAL
        )
        return int(res) > 32
    except Exception:
        return False


def get_root_hwnd(hwnd: int) -> int:
    """
    获取顶层根窗口 HWND (GA_ROOT)。
    WinForms / WebView2 控件的句柄可能是内部客户区子窗口，
    直接对其设置 WS_EX_TRANSPARENT 可能导致透明层渲染异常，必须作用于最外层顶层 HWND。
    """
    try:
        root = ctypes.windll.user32.GetAncestor(wintypes.HWND(hwnd), GA_ROOT)
        return int(root) if root else hwnd
    except Exception:
        return hwnd


def get_window_long_ptr(hwnd: int, index: int) -> int:
    if ctypes.sizeof(ctypes.c_void_p) == 8:
        ctypes.windll.user32.GetWindowLongPtrW.restype = ctypes.c_ssize_t
        ctypes.windll.user32.GetWindowLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int]
        return ctypes.windll.user32.GetWindowLongPtrW(wintypes.HWND(hwnd), index)
    else:
        ctypes.windll.user32.GetWindowLongW.restype = ctypes.c_long
        ctypes.windll.user32.GetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int]
        return ctypes.windll.user32.GetWindowLongW(wintypes.HWND(hwnd), index)


def set_window_long_ptr(hwnd: int, index: int, new_val: int) -> int:
    if ctypes.sizeof(ctypes.c_void_p) == 8:
        ctypes.windll.user32.SetWindowLongPtrW.restype = ctypes.c_ssize_t
        ctypes.windll.user32.SetWindowLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_ssize_t]
        return ctypes.windll.user32.SetWindowLongPtrW(wintypes.HWND(hwnd), index, ctypes.c_ssize_t(new_val))
    else:
        ctypes.windll.user32.SetWindowLongW.restype = ctypes.c_long
        ctypes.windll.user32.SetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_long]
        return ctypes.windll.user32.SetWindowLongW(wintypes.HWND(hwnd), index, ctypes.c_long(new_val))


def set_tool_window(hwnd: int) -> None:
    """
    将窗口设置为 ToolWindow（不在任务栏显示独立图标，不参与 Alt+Tab 切换）。
    作用于真正顶层窗口。若样式已设置则跳过，避免不必要的 HWND 刷新。
    """
    try:
        real_hwnd = get_root_hwnd(hwnd)
        ex_style = get_window_long_ptr(real_hwnd, GWL_EXSTYLE)
        if not (ex_style & WS_EX_TOOLWINDOW):
            ex_style |= WS_EX_TOOLWINDOW
            set_window_long_ptr(real_hwnd, GWL_EXSTYLE, ex_style)
            ctypes.windll.user32.SetWindowPos(
                wintypes.HWND(real_hwnd),
                None,
                0, 0, 0, 0,
                SWP_NOMOVE | SWP_NOSIZE | SWP_NOZORDER | SWP_FRAMECHANGED | SWP_NOACTIVATE,
            )
    except Exception:
        pass


def set_click_through(hwnd: int, enable: bool) -> None:
    """
    开启或关闭鼠标穿透。开启后鼠标点击直接穿透到下层游戏或程序。
    作用于真正顶层根窗口，仅在状态切换时更新 Win32 样式并引发框架刷新。
    """
    try:
        real_hwnd = get_root_hwnd(hwnd)
        ex_style = get_window_long_ptr(real_hwnd, GWL_EXSTYLE)
        is_transparent = bool(ex_style & WS_EX_TRANSPARENT)
        if is_transparent == enable:
            return
        if enable:
            ex_style |= (WS_EX_TRANSPARENT | WS_EX_LAYERED)
        else:
            ex_style &= ~WS_EX_TRANSPARENT
        set_window_long_ptr(real_hwnd, GWL_EXSTYLE, ex_style)
        ctypes.windll.user32.SetWindowPos(
            wintypes.HWND(real_hwnd),
            None,
            0, 0, 0, 0,
            SWP_NOMOVE | SWP_NOSIZE | SWP_NOZORDER | SWP_FRAMECHANGED | SWP_NOACTIVATE,
        )
    except Exception:
        pass


class RECT(ctypes.Structure):
    _fields_ = [
        ("left", wintypes.LONG),
        ("top", wintypes.LONG),
        ("right", wintypes.LONG),
        ("bottom", wintypes.LONG),
    ]


class MONITORINFO(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("rcMonitor", RECT),
        ("rcWork", RECT),
        ("dwFlags", wintypes.DWORD),
    ]


def get_all_monitors_work_areas() -> List[Tuple[int, int, int, int]]:
    """
    返回所有已连接显示器的工作区矩形列表 (left, top, right, bottom)。
    支持副屏与多显示器排列。
    """
    results: List[Tuple[int, int, int, int]] = []

    def _callback(hMonitor, hdcMonitor, lprcMonitor, dwData):
        mi = MONITORINFO()
        mi.cbSize = ctypes.sizeof(MONITORINFO)
        if ctypes.windll.user32.GetMonitorInfoW(hMonitor, ctypes.byref(mi)):
            rc = mi.rcWork
            results.append((rc.left, rc.top, rc.right, rc.bottom))
        return 1

    MONITORENUMPROC = ctypes.WINFUNCTYPE(
        ctypes.c_int,
        wintypes.HMONITOR,
        wintypes.HDC,
        ctypes.POINTER(RECT),
        wintypes.LPARAM,
    )
    cb = MONITORENUMPROC(_callback)
    ctypes.windll.user32.EnumDisplayMonitors(None, None, cb, 0)
    return results


def is_window_in_any_monitor(x: int, y: int, w: int, h: int) -> bool:
    """
    判断指定窗口区域是否至少有部分可见于某个显示器的工作区内。
    """
    monitors = get_all_monitors_work_areas()
    if not monitors:
        return True

    for left, top, right, bottom in monitors:
        # 只要窗口与显示器工作区有至少 20x20 的重叠即可视作有效
        overlap_x = max(0, min(x + w, right) - max(x, left))
        overlap_y = max(0, min(y + h, bottom) - max(y, top))
        if overlap_x >= 20 and overlap_y >= 20:
            return True
    return False


def get_primary_work_area() -> Tuple[int, int, int, int]:
    """
    获取主显示器工作区 (left, top, right, bottom)，若失败返回 (0, 0, 1920, 1080)。
    """
    rc = RECT()
    SPI_GETWORKAREA = 0x0030
    if ctypes.windll.user32.SystemParametersInfoW(SPI_GETWORKAREA, 0, ctypes.byref(rc), 0):
        return (rc.left, rc.top, rc.right, rc.bottom)
    return (0, 0, 1920, 1080)


def create_single_instance_mutex(mutex_name: str = "Global\\FloatingCounterApp_SingleInstance"):
    """
    创建命名互斥锁。若已存在返回 (None, True)，否则返回 (mutex_handle, False)。
    """
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
    kernel32.CreateMutexW.restype = wintypes.HANDLE
    ctypes.set_last_error(0)
    h_mutex = kernel32.CreateMutexW(None, False, mutex_name)
    last_err = ctypes.get_last_error()
    if last_err == ERROR_ALREADY_EXISTS:
        if h_mutex:
            kernel32.CloseHandle(h_mutex)
        return None, True
    return h_mutex, False


class POINT(ctypes.Structure):
    _fields_ = [("x", wintypes.LONG), ("y", wintypes.LONG)]


def get_cursor_pos() -> Tuple[int, int]:
    pt = POINT()
    if ctypes.windll.user32.GetCursorPos(ctypes.byref(pt)):
        return int(pt.x), int(pt.y)
    return 0, 0


def get_window_rect(hwnd: int) -> Tuple[int, int, int, int]:
    rc = RECT()
    real_hwnd = get_root_hwnd(hwnd)
    if ctypes.windll.user32.GetWindowRect(wintypes.HWND(real_hwnd), ctypes.byref(rc)):
        return int(rc.left), int(rc.top), int(rc.right), int(rc.bottom)
    return 0, 0, 0, 0


def get_window_dpi_scale(hwnd: int) -> float:
    try:
        real_hwnd = get_root_hwnd(hwnd)
        dpi = ctypes.windll.user32.GetDpiForWindow(wintypes.HWND(real_hwnd))
        if dpi > 0:
            return dpi / 96.0
    except Exception:
        pass
    return 1.0


def move_window_phys(hwnd: int, x: int, y: int) -> None:
    try:
        real_hwnd = get_root_hwnd(hwnd)
        ctypes.windll.user32.SetWindowPos(
            wintypes.HWND(real_hwnd),
            None,
            int(x),
            int(y),
            0,
            0,
            SWP_NOSIZE | SWP_NOZORDER | SWP_NOACTIVATE,
        )
    except Exception:
        pass


def set_window_topmost(hwnd: int, enable: bool) -> None:
    try:
        real_hwnd = get_root_hwnd(hwnd)
        insert_after = wintypes.HWND(HWND_TOPMOST if enable else HWND_NOTOPMOST)
        ctypes.windll.user32.SetWindowPos(
            wintypes.HWND(real_hwnd),
            insert_after,
            0,
            0,
            0,
            0,
            SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE,
        )
    except Exception:
        pass


def copy_text_to_clipboard(text: str) -> bool:
    """使用纯 Win32 API 将 Unicode 文本写入系统剪贴板。"""
    CF_UNICODETEXT = 13
    GMEM_MOVEABLE = 0x0002
    user32 = ctypes.windll.user32
    kernel32 = ctypes.windll.kernel32

    kernel32.GlobalAlloc.argtypes = [wintypes.UINT, ctypes.c_size_t]
    kernel32.GlobalAlloc.restype = wintypes.HGLOBAL
    kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
    kernel32.GlobalLock.restype = ctypes.c_void_p
    kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
    kernel32.GlobalUnlock.restype = wintypes.BOOL
    kernel32.GlobalFree.argtypes = [wintypes.HGLOBAL]
    user32.OpenClipboard.argtypes = [wintypes.HWND]
    user32.OpenClipboard.restype = wintypes.BOOL
    user32.EmptyClipboard.restype = wintypes.BOOL
    user32.SetClipboardData.argtypes = [wintypes.UINT, wintypes.HANDLE]
    user32.SetClipboardData.restype = wintypes.HANDLE
    user32.CloseClipboard.restype = wintypes.BOOL

    if not user32.OpenClipboard(None):
        return False
    try:
        user32.EmptyClipboard()
        encoded = (text + "\0").encode("utf-16-le")
        h_mem = kernel32.GlobalAlloc(GMEM_MOVEABLE, len(encoded))
        if not h_mem:
            return False
        ptr = kernel32.GlobalLock(h_mem)
        if not ptr:
            kernel32.GlobalFree(h_mem)
            return False
        try:
            ctypes.memmove(ptr, encoded, len(encoded))
        finally:
            kernel32.GlobalUnlock(h_mem)
        if not user32.SetClipboardData(CF_UNICODETEXT, h_mem):
            kernel32.GlobalFree(h_mem)
            return False
        return True
    finally:
        user32.CloseClipboard()



def show_popup_menu(items: List[dict], x: Optional[int] = None, y: Optional[int] = None) -> Optional[str]:
    """
    在当前线程创建临时消息窗口并弹出原生 Win32 右键菜单。
    items 元素格式: {"id": str, "label": str, "checked": bool} 或 {"separator": True}
    返回选中的 id，未选择返回 None。
    """
    MF_STRING = 0x00000000
    MF_CHECKED = 0x00000008
    MF_UNCHECKED = 0x00000000
    MF_SEPARATOR = 0x00000800
    TPM_RIGHTBUTTON = 0x0002
    TPM_RETURNCMD = 0x0100

    user32 = ctypes.windll.user32
    kernel32 = ctypes.windll.kernel32
    user32.DefWindowProcW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
    user32.DefWindowProcW.restype = wintypes.LPARAM

    WNDPROCTYPE = ctypes.WINFUNCTYPE(
        wintypes.LPARAM, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM
    )
    wnd_proc = WNDPROCTYPE(lambda h, m, w, l: user32.DefWindowProcW(h, m, w, l))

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

    h_inst = kernel32.GetModuleHandleW(None)
    cls_name = f"FloatingCounterCtxMenu_{threading.get_ident()}"

    wc = WNDCLASSW()
    wc.lpfnWndProc = wnd_proc
    wc.hInstance = h_inst
    wc.lpszClassName = cls_name
    user32.RegisterClassW(ctypes.byref(wc))

    hwnd = user32.CreateWindowExW(0, cls_name, "", 0, 0, 0, 1, 1, None, None, h_inst, None)
    if not hwnd:
        return None

    h_menu = user32.CreatePopupMenu()
    cmd_map = {}
    cmd_id = 100
    for item in items:
        if item.get("separator"):
            user32.AppendMenuW(h_menu, MF_SEPARATOR, 0, None)
        else:
            flags = MF_STRING | (MF_CHECKED if item.get("checked") else MF_UNCHECKED)
            user32.AppendMenuW(h_menu, flags, cmd_id, item.get("label", ""))
            cmd_map[cmd_id] = item.get("id")
            cmd_id += 1

    if x is None or y is None:
        x, y = get_cursor_pos()

    user32.SetForegroundWindow(hwnd)
    chosen = user32.TrackPopupMenuEx(
        h_menu,
        TPM_RIGHTBUTTON | TPM_RETURNCMD,
        int(x),
        int(y),
        hwnd,
        None,
    )
    user32.PostMessageW(hwnd, 0x0000, 0, 0)  # WM_NULL: 确保 Win32 菜单消息队列正常收起
    user32.DestroyMenu(h_menu)
    user32.DestroyWindow(hwnd)
    user32.UnregisterClassW(cls_name, h_inst)
    return cmd_map.get(chosen)


class MARGINS(ctypes.Structure):
    _fields_ = [
        ("cxLeftWidth", ctypes.c_int),
        ("cxRightWidth", ctypes.c_int),
        ("cyTopHeight", ctypes.c_int),
        ("cyBottomHeight", ctypes.c_int),
    ]


def enable_dwm_transparency(hwnd: int) -> bool:
    """
    通过 DwmExtendFrameIntoClientArea(-1) 开启 Windows 桌面窗口管理器 (DWM)
    逐像素 Alpha 透明合成，并尝试禁用 Windows 11 默认的窗口圆角与 1px 描边，
    消除 WinForms + WebView2 透明窗口背后的白色/灰白色底块。
    """
    try:
        real_hwnd = get_root_hwnd(hwnd)
        if not real_hwnd:
            return False
        dwmapi = ctypes.windll.dwmapi
        margins = MARGINS(-1, -1, -1, -1)
        hr = dwmapi.DwmExtendFrameIntoClientArea(wintypes.HWND(real_hwnd), ctypes.byref(margins))

        # 禁用系统背景材质 (DWMWA_SYSTEMBACKDROP_TYPE = 38, DWMSBT_NONE = 1)
        # 防止 Windows 11 在透明窗口背后显示 Mica/Acrylic 纹理
        try:
            backdrop_type = ctypes.c_int(1)
            dwmapi.DwmSetWindowAttribute(
                wintypes.HWND(real_hwnd),
                38,
                ctypes.byref(backdrop_type),
                ctypes.sizeof(backdrop_type),
            )
        except Exception:
            pass

        # Windows 11: 禁用系统窗口圆角与 1px 边框
        DWMWA_WINDOW_CORNER_PREFERENCE = 33
        DWMWCP_DONOTROUND = 1
        DWMWA_BORDER_COLOR = 34
        DWMWA_COLOR_NONE = 0xFFFFFFFE
        try:
            corner_pref = ctypes.c_int(DWMWCP_DONOTROUND)
            dwmapi.DwmSetWindowAttribute(
                wintypes.HWND(real_hwnd),
                DWMWA_WINDOW_CORNER_PREFERENCE,
                ctypes.byref(corner_pref),
                ctypes.sizeof(corner_pref),
            )
        except Exception:
            pass
        try:
            border_color = ctypes.c_uint(DWMWA_COLOR_NONE)
            dwmapi.DwmSetWindowAttribute(
                wintypes.HWND(real_hwnd),
                DWMWA_BORDER_COLOR,
                ctypes.byref(border_color),
                ctypes.sizeof(border_color),
            )
        except Exception:
            pass

        return hr == 0
    except Exception:
        return False


def get_monitor_work_area_at_point(x: int, y: int) -> Tuple[int, int, int, int]:
    """获取包含指定坐标点的显示器工作区。若不在任何显示器内，返回主显示器工作区。"""
    monitors = get_all_monitors_work_areas()
    for left, top, right, bottom in monitors:
        if left <= x < right and top <= y < bottom:
            return (left, top, right, bottom)
    return get_primary_work_area()


def get_screen_pixel_hex(x: int, y: int) -> Optional[str]:
    """读取屏幕物理坐标 (x, y) 的像素颜色并格式化为 #RRGGBB。"""
    try:
        user32 = ctypes.windll.user32
        gdi32 = ctypes.windll.gdi32
        hdc = user32.GetDC(0)
        if not hdc:
            return None
        try:
            color_ref = gdi32.GetPixel(hdc, int(x), int(y))
        finally:
            user32.ReleaseDC(0, hdc)
        if color_ref == 0xFFFFFFFF or color_ref < 0:
            return None
        r = color_ref & 0xFF
        g = (color_ref >> 8) & 0xFF
        b = (color_ref >> 16) & 0xFF
        return f"#{r:02X}{g:02X}{b:02X}"
    except Exception:
        return None


def pick_screen_color(
    on_preview: Optional[Callable[[str], None]] = None,
    cancel_event: Optional[threading.Event] = None,
    poll_interval: float = 0.025,
) -> Optional[str]:
    """
    全屏吸色器：实时追踪鼠标下方的屏幕像素并回调 on_preview(hex)。
    左键单击确认并返回 #RRGGBB；右键或 Esc 或 cancel_event 触发则返回 None。
    """
    VK_LBUTTON = 0x01
    VK_RBUTTON = 0x02
    VK_ESCAPE = 0x1B
    user32 = ctypes.windll.user32

    def _is_down(vk: int) -> bool:
        return bool(user32.GetAsyncKeyState(vk) & 0x8000)

    # 先等待触发按钮的左键松开，避免立即误触发确认
    wait_start = time.monotonic()
    while _is_down(VK_LBUTTON) and (time.monotonic() - wait_start < 1.0):
        if cancel_event and cancel_event.is_set():
            return None
        time.sleep(0.015)

    last_hex: Optional[str] = None
    last_preview_ts = 0.0
    prev_l = _is_down(VK_LBUTTON)
    prev_r = _is_down(VK_RBUTTON)
    prev_esc = _is_down(VK_ESCAPE)

    while True:
        if cancel_event and cancel_event.is_set():
            return None

        cur_l = _is_down(VK_LBUTTON)
        cur_r = _is_down(VK_RBUTTON)
        cur_esc = _is_down(VK_ESCAPE)

        if (cur_r and not prev_r) or (cur_esc and not prev_esc):
            return None

        x, y = get_cursor_pos()
        hex_col = get_screen_pixel_hex(x, y)

        if cur_l and not prev_l:
            return hex_col or last_hex

        now = time.monotonic()
        if hex_col and (hex_col != last_hex or now - last_preview_ts >= 0.12):
            last_hex = hex_col
            last_preview_ts = now
            if on_preview:
                try:
                    on_preview(hex_col)
                except Exception:
                    pass

        prev_l, prev_r, prev_esc = cur_l, cur_r, cur_esc
        time.sleep(poll_interval)


def get_foreground_window_info() -> Tuple[str, str]:
    """获取当前前台窗口的标题和进程名"""
    try:
        user32 = ctypes.windll.user32
        hwnd = user32.GetForegroundWindow()
        if not hwnd:
            return "", ""

        # 获取标题
        length = user32.GetWindowTextLengthW(hwnd)
        buf = ctypes.create_unicode_buffer(length + 1)
        user32.GetWindowTextW(hwnd, buf, length + 1)
        title = buf.value

        # 获取进程名（复用带 LIMITED 权限与 QueryFullProcessImageNameW 的稳健实现）
        pid = wintypes.DWORD()
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
        proc_name = _get_process_name_by_pid(pid.value) if pid.value else ""
        return title, proc_name
    except Exception:
        return "", ""

def activate_window(hwnd: int) -> None:
    """激活指定顶层窗口，使其能够接收键盘输入（跨线程安全，不调用跨线程 SetFocus）"""
    try:
        user32 = ctypes.windll.user32
        real_hwnd = get_root_hwnd(hwnd)
        if user32.IsIconic(real_hwnd):
            user32.ShowWindow(real_hwnd, 9)  # SW_RESTORE
        user32.SetForegroundWindow(real_hwnd)
    except Exception:
        pass


def show_window_no_activate(hwnd: int) -> None:
    """无焦点显示顶层窗口，避免抢走设置窗口或游戏的当前输入焦点。"""
    try:
        user32 = ctypes.windll.user32
        real_hwnd = get_root_hwnd(hwnd)
        SW_SHOWNOACTIVATE = 4
        user32.ShowWindow(real_hwnd, SW_SHOWNOACTIVATE)
    except Exception:
        pass


def _get_process_name_by_pid(pid: int) -> str:
    kernel32 = ctypes.windll.kernel32
    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
    PROCESS_QUERY_INFORMATION = 0x0400
    PROCESS_VM_READ = 0x0010

    h_process = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not h_process:
        h_process = kernel32.OpenProcess(PROCESS_QUERY_INFORMATION | PROCESS_VM_READ, False, pid)
    if not h_process:
        return ""
    try:
        buf = ctypes.create_unicode_buffer(520)
        size = wintypes.DWORD(520)
        if hasattr(kernel32, "QueryFullProcessImageNameW"):
            if kernel32.QueryFullProcessImageNameW(h_process, 0, buf, ctypes.byref(size)):
                return os.path.basename(buf.value)
        psapi = ctypes.windll.psapi
        exe_buf = ctypes.create_unicode_buffer(260)
        if psapi.GetModuleBaseNameW(h_process, None, exe_buf, 260) > 0:
            return exe_buf.value
    except Exception:
        pass
    finally:
        kernel32.CloseHandle(h_process)
    return ""


def list_running_window_processes() -> List[dict]:
    """枚举当前系统所有可见顶层窗口的进程名与窗口标题，供窗口过滤选择器使用。"""
    user32 = ctypes.windll.user32
    current_pid = os.getpid()
    seen = set()
    items: List[dict] = []

    WNDENUMPROC = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

    def _enum_cb(hwnd, lparam):
        try:
            if not user32.IsWindowVisible(hwnd):
                return True
            length = user32.GetWindowTextLengthW(hwnd)
            if length <= 0:
                return True
            buf = ctypes.create_unicode_buffer(length + 1)
            user32.GetWindowTextW(hwnd, buf, length + 1)
            title = buf.value.strip()
            if not title:
                return True

            pid = wintypes.DWORD()
            user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
            if not pid.value or pid.value == current_pid:
                return True

            proc_name = _get_process_name_by_pid(pid.value)
            if not proc_name:
                return True

            dedup_key = (proc_name.lower(), title)
            if dedup_key in seen:
                return True
            seen.add(dedup_key)
            items.append({"process_name": proc_name, "window_title": title})
        except Exception:
            pass
        return True

    cb = WNDENUMPROC(_enum_cb)
    try:
        user32.EnumWindows(cb, 0)
    except Exception:
        pass

    items.sort(key=lambda x: (x["process_name"].lower(), x["window_title"].lower()))
    return items

