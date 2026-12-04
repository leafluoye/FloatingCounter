import unittest
import os
import tempfile
import time

from counter_app.config import (
    CounterItem,
    AppConfig,
    load_config,
    save_config_atomic,
    create_default_config,
    DebouncedConfigSaver,
    get_app_icon_path,
)


class TestConfig(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.config_path = os.path.join(self.test_dir.name, "counter_config.json")

    def tearDown(self):
        self.test_dir.cleanup()

    def test_default_config_creation(self):
        cfg = create_default_config()
        self.assertIsInstance(cfg, AppConfig)
        self.assertIn(cfg.language, ("zh-CN", "en"))
        self.assertGreaterEqual(len(cfg.counters), 1)
        first = cfg.counters[0]
        self.assertEqual(first.value, 0)
        self.assertEqual(first.hotkey_inc, "Ctrl+Alt+Up")
        self.assertEqual(first.hotkey_dec, "Ctrl+Alt+Down")
        self.assertEqual(first.hotkey_reset, "Ctrl+Alt+0")
        self.assertTrue(first.always_on_top)
        self.assertFalse(first.click_through)
        self.assertFalse(first.hotkey_hold_repeat)
        self.assertEqual(first.hotkey_hold_delay, 0.4)
        self.assertEqual(first.hotkey_hold_interval, 0.1)

    def test_save_and_load_config_atomic(self):
        cfg = create_default_config()
        cfg.counters[0].value = 42
        cfg.counters[0].name = "测试计数"
        save_config_atomic(cfg, self.config_path)

        loaded = load_config(self.config_path)
        self.assertEqual(len(loaded.counters), len(cfg.counters))
        self.assertEqual(loaded.counters[0].value, 42)
        self.assertEqual(loaded.counters[0].name, "测试计数")

    def test_corrupt_config_fallback_to_default(self):
        with open(self.config_path, "w", encoding="utf-8") as f:
            f.write("{invalid json format: corrupt")

        loaded = load_config(self.config_path)
        self.assertIsInstance(loaded, AppConfig)
        self.assertGreaterEqual(len(loaded.counters), 1)
        self.assertEqual(loaded.counters[0].value, 0)
        # 应该保留原损坏文件的备份（比如 .corrupt_backup）
        backup_files = [f for f in os.listdir(self.test_dir.name) if "corrupt" in f]
        self.assertGreaterEqual(len(backup_files), 1)

    def test_custom_css_fields(self):
        item = CounterItem()
        self.assertFalse(item.enable_custom_css)
        self.assertEqual(item.custom_css, "")
        self.assertEqual(item.title_font_size, 12)
        self.assertEqual(item.css_template_name, "")

        item.enable_custom_css = True
        item.custom_css = ".counter-card { background: red; }"
        item.title_font_size = 14
        item.css_template_name = "custom:test"

        cfg = AppConfig(counters=[item], custom_css_templates={"test": "css"})
        data = cfg.to_dict()
        self.assertTrue(data["counters"][0]["enable_custom_css"])
        self.assertEqual(data["counters"][0]["custom_css"], ".counter-card { background: red; }")
        self.assertEqual(data["counters"][0]["title_font_size"], 14)
        self.assertEqual(data["counters"][0]["css_template_name"], "custom:test")
        self.assertEqual(data["custom_css_templates"]["test"], "css")

        # 旧版本无新字段反序列化时应平滑赋默认值
        old_data = {"counters": [{"name": "old"}]}
        loaded_cfg = AppConfig.from_dict(old_data)
        self.assertFalse(loaded_cfg.counters[0].enable_custom_css)
        self.assertEqual(loaded_cfg.counters[0].custom_css, "")
        self.assertEqual(loaded_cfg.counters[0].title_font_size, 12)
        self.assertEqual(loaded_cfg.custom_css_templates, {})

    def test_multiple_counters_support(self):
        cfg = create_default_config()
        c2 = CounterItem(
            id="c_2",
            name="第二个计数器",
            value=10,
            hotkey_inc="Ctrl+Shift+Up",
            hotkey_dec="Ctrl+Shift+Down",
            hotkey_reset="Ctrl+Shift+0",
            bg_color="#FFFFFF",
            fg_color="#000000",
        )
        cfg.counters.append(c2)
        save_config_atomic(cfg, self.config_path)

        loaded = load_config(self.config_path)
        self.assertEqual(len(loaded.counters), 2)
        self.assertEqual(loaded.counters[1].name, "第二个计数器")
        self.assertEqual(loaded.counters[1].value, 10)
        self.assertEqual(loaded.counters[1].fg_color, "#000000")

    def test_debounced_saver(self):
        cfg = create_default_config()
        saver = DebouncedConfigSaver(cfg, self.config_path, delay_sec=0.1)
        try:
            cfg.counters[0].value = 99
            saver.notify_changed()
            # 尚未达到 delay_sec 时文件应还未写入或未更新为 99
            time.sleep(0.02)
            cfg.counters[0].value = 100
            saver.notify_changed()
            # 等待防抖触发写入
            time.sleep(0.2)
            loaded = load_config(self.config_path)
            self.assertEqual(loaded.counters[0].value, 100)
        finally:
            saver.stop()
    def test_app_icon_resolution(self):
        icon_path = get_app_icon_path()
        self.assertIsNotNone(icon_path)
        self.assertTrue(os.path.isfile(icon_path))
        self.assertTrue(icon_path.endswith(".ico"))


    def test_obs_server_config_defaults_and_validation(self):
        cfg = create_default_config()
        self.assertFalse(cfg.obs_server_enabled)
        self.assertEqual(cfg.obs_server_port, 18765)

        cfg.obs_server_enabled = True
        cfg.obs_server_port = 19000
        save_config_atomic(cfg, self.config_path)
        loaded = load_config(self.config_path)
        self.assertTrue(loaded.obs_server_enabled)
        self.assertEqual(loaded.obs_server_port, 19000)

        # 非法端口或旧版本缺失字段应安全回退默认值
        fallback_invalid = AppConfig.from_dict({"obs_server_enabled": True, "obs_server_port": 80})
        self.assertTrue(fallback_invalid.obs_server_enabled)
        self.assertEqual(fallback_invalid.obs_server_port, 18765)

        fallback_old = AppConfig.from_dict({"counters": []})
        self.assertFalse(fallback_old.obs_server_enabled)
        self.assertEqual(fallback_old.obs_server_port, 18765)


if __name__ == "__main__":
    unittest.main()
