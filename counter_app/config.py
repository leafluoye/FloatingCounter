import os
import sys
import json
import uuid
import shutil
import threading
import time
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional

from counter_app.i18n import detect_system_language, get_text


def get_base_dir() -> str:
    """
    获取可执行文件或脚本所在的基准目录，
    兼容 PyInstaller -F 单文件打包模式，避免写入临时目录。
    """
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def get_default_config_path() -> str:
    return os.path.join(get_base_dir(), "counter_config.json")


def get_app_icon_path() -> Optional[str]:
    """
    获取应用程序图标路径。
    优先级 1: 可执行文件同级目录的 icon.ico (支持免重新打包随时更换图标)
    优先级 2: PyInstaller 打包解压目录 assets/app_icon.ico
    优先级 3: 源码根目录 assets/app_icon.ico
    """
    ext_path = os.path.join(get_base_dir(), "icon.ico")
    if os.path.isfile(ext_path):
        return ext_path

    if getattr(sys, "frozen", False):
        meipass = getattr(sys, "_MEIPASS", get_base_dir())
        pkg_icon = os.path.join(meipass, "assets", "app_icon.ico")
        if os.path.isfile(pkg_icon):
            return pkg_icon

    local_icon = os.path.join(get_base_dir(), "assets", "app_icon.ico")
    if os.path.isfile(local_icon):
        return local_icon

    return None


@dataclass
class CounterItem:
    id: str = field(default_factory=lambda: f"c_{uuid.uuid4().hex[:8]}")
    name: str = "默认计数"
    value: int = 0
    show_title: bool = True
    hotkey_inc: str = "Ctrl+Alt+Up"
    hotkey_dec: str = "Ctrl+Alt+Down"
    hotkey_reset: str = "Ctrl+Alt+0"
    always_on_top: bool = True
    click_through: bool = False
    opacity: float = 0.90
    bg_color: str = "#2B3238"  # 莫兰迪雾霭灰蓝
    fg_color: str = "#C9D4DC"
    font_size: int = 36
    title_font_size: int = 12
    x: Optional[int] = None
    y: Optional[int] = None
    visible: bool = True
    enable_custom_css: bool = False
    custom_css: str = ""
    css_template_name: str = ""
    
    enable_auto_count: bool = False
    auto_rules: List[dict] = field(default_factory=list)
    enable_custom_rule_script: bool = False
    custom_rule_script: str = ""
    rule_script_template_name: str = ""

    hotkey_hold_repeat: bool = False
    hotkey_hold_delay: float = 0.4
    hotkey_hold_interval: float = 0.1


@dataclass
class AppConfig:
    global_toggle_click_through: str = "Ctrl+Alt+L"
    strict_single_key_hotkeys: bool = True
    obs_server_enabled: bool = False
    obs_server_port: int = 18765
    language: str = field(default_factory=detect_system_language)
    counters: List[CounterItem] = field(default_factory=list)
    custom_css_templates: Dict[str, str] = field(default_factory=dict)
    custom_rule_templates: Dict[str, str] = field(default_factory=dict)

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "AppConfig":
        global_toggle = data.get("global_toggle_click_through", "Ctrl+Alt+L")
        strict_single = bool(data.get("strict_single_key_hotkeys", True))
        obs_enabled = bool(data.get("obs_server_enabled", False))
        try:
            obs_port = int(data.get("obs_server_port", 18765))
        except (TypeError, ValueError):
            obs_port = 18765
        if not (1024 <= obs_port <= 65535):
            obs_port = 18765

        raw_lang = data.get("language")
        if raw_lang and isinstance(raw_lang, str) and raw_lang.strip():
            lang = "zh-CN" if raw_lang.strip().lower().startswith("zh") else "en"
        else:
            lang = detect_system_language()

        raw_counters = data.get("counters", [])
        raw_templates = data.get("custom_css_templates", {})
        raw_rule_templates = data.get("custom_rule_templates", {})
        
        custom_css_templates: Dict[str, str] = {}
        if isinstance(raw_templates, dict):
            for k, v in raw_templates.items():
                if isinstance(k, str) and isinstance(v, str) and k.strip():
                    custom_css_templates[k.strip()] = v
                    
        custom_rule_templates: Dict[str, str] = {}
        if isinstance(raw_rule_templates, dict):
            for k, v in raw_rule_templates.items():
                if isinstance(k, str) and isinstance(v, str) and k.strip():
                    custom_rule_templates[k.strip()] = v

        counters = []
        for c in raw_counters:
            if isinstance(c, dict):
                # 过滤并补充默认值
                item = CounterItem()
                for k, v in c.items():
                    if hasattr(item, k):
                        setattr(item, k, v)
                counters.append(item)
        if not counters:
            counters.append(CounterItem())
        return cls(
            global_toggle_click_through=global_toggle,
            strict_single_key_hotkeys=strict_single,
            obs_server_enabled=obs_enabled,
            obs_server_port=obs_port,
            language=lang,
            counters=counters,
            custom_css_templates=custom_css_templates,
            custom_rule_templates=custom_rule_templates,
        )


def create_default_config() -> AppConfig:
    cfg = AppConfig()
    default_name = f"{get_text('counter.default_name', cfg.language)} 1"
    cfg.counters = [
        CounterItem(
            id="c_main",
            name=default_name,
            value=0,
            show_title=True,
            hotkey_inc="Ctrl+Alt+Up",
            hotkey_dec="Ctrl+Alt+Down",
            hotkey_reset="Ctrl+Alt+0",
            always_on_top=True,
            click_through=False,
            opacity=0.90,
            bg_color="#2B3238",
            fg_color="#C9D4DC",
            font_size=36,
            title_font_size=12,
        )
    ]
    return cfg


def load_config(config_path: Optional[str] = None) -> AppConfig:
    if config_path is None:
        config_path = get_default_config_path()

    if not os.path.exists(config_path):
        return create_default_config()

    try:
        with open(config_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            raise ValueError("Root JSON element must be an object")
        return AppConfig.from_dict(data)
    except Exception:
        # 文件损坏或格式错误时，生成备份并返回默认配置
        try:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            backup_path = f"{config_path}.corrupt_backup_{timestamp}"
            shutil.copyfile(config_path, backup_path)
        except Exception:
            pass
        return create_default_config()


def save_config_atomic(config: AppConfig, config_path: Optional[str] = None) -> None:
    if config_path is None:
        config_path = get_default_config_path()

    tmp_path = f"{config_path}.tmp_{uuid.uuid4().hex}"
    data = config.to_dict()
    content = json.dumps(data, indent=2, ensure_ascii=False)

    dirname = os.path.dirname(config_path)
    if dirname and not os.path.exists(dirname):
        os.makedirs(dirname, exist_ok=True)

    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(content)
        f.flush()
        os.fsync(f.fileno())

    # 原子替换
    os.replace(tmp_path, config_path)


class DebouncedConfigSaver:
    """
    防抖写盘，避免数字高频变动引发频繁磁盘 IO。
    """
    def __init__(self, config: AppConfig, config_path: Optional[str] = None, delay_sec: float = 0.5):
        self.config = config
        self.config_path = config_path or get_default_config_path()
        self.delay_sec = delay_sec
        self._lock = threading.Lock()
        self._timer: Optional[threading.Timer] = None
        self._running = True

    def notify_changed(self) -> None:
        with self._lock:
            if not self._running:
                return
            if self._timer is not None:
                self._timer.cancel()
            self._timer = threading.Timer(self.delay_sec, self._flush)
            self._timer.daemon = True
            self._timer.start()

    def _flush(self) -> None:
        with self._lock:
            self._timer = None
        try:
            save_config_atomic(self.config, self.config_path)
        except Exception:
            pass

    def flush_immediate(self) -> None:
        with self._lock:
            if self._timer is not None:
                self._timer.cancel()
                self._timer = None
        try:
            save_config_atomic(self.config, self.config_path)
        except Exception:
            pass

    def stop(self) -> None:
        with self._lock:
            self._running = False
            if self._timer is not None:
                self._timer.cancel()
                self._timer = None
        self.flush_immediate()
