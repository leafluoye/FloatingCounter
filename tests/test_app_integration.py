import subprocess
import sys
import unittest


class TestAppIntegration(unittest.TestCase):
    def test_floating_counter_app_end_to_end(self):
        script = r"""
import os
import tempfile
import threading
import time

import counter
from counter_app.config import create_default_config, save_config_atomic

tmp_dir = tempfile.TemporaryDirectory()
cfg_path = os.path.join(tmp_dir.name, "counter_config.json")
save_config_atomic(create_default_config(), cfg_path)

counter.get_default_config_path = lambda: cfg_path
app = counter.FloatingCounterApp()

def driver():
    try:
        time.sleep(1.5)
        cid = app.config.counters[0].id
        app._action_counter(cid, "inc")
        app._action_counter(cid, "inc")
        app._request_open_settings()
        for _ in range(30):
            if app.settings_window is not None and app.settings_window.is_alive():
                break
            time.sleep(0.1)
        assert app.settings_window is not None and app.settings_window.is_alive()

        # 触发仅预览（不保存），验证主配置不被未保存预览污染
        mod_dict = app.config.to_dict()
        mod_dict["counters"][0]["name"] = "未保存预览名称"
        app.settings_window._api.live_preview(mod_dict)
        time.sleep(0.25)
        assert app.config.counters[0].name != "未保存预览名称", "Live preview must not mutate saved config"
        app.settings_window.close()
        time.sleep(0.25)

        app._request_create_counter()
        time.sleep(0.8)
        assert len(app.config.counters) == 2
        assert app.windows[cid].item.value == 2
        app._request_toggle_all_click_through()
        time.sleep(0.3)
        assert all(w.item.click_through for w in app.windows.values())
    finally:
        app._request_exit()

threading.Thread(target=driver, daemon=True).start()
app.run()
tmp_dir.cleanup()
print("APP_E2E_OK")
"""
        proc = subprocess.run(
            [sys.executable, "-c", script],
            capture_output=True,
            text=True,
            timeout=25,
        )
        self.assertEqual(proc.returncode, 0, msg=f"stderr: {proc.stderr}\nstdout: {proc.stdout}")
        self.assertIn("APP_E2E_OK", proc.stdout)
