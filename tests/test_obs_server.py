import json
import socket
import time
import unittest
import urllib.request

from counter_app.config import CounterItem
from counter_app.obs_server import ObsBrowserServer


def _find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


def _read_sse_event(resp) -> dict:
    event_name = None
    data_lines = []
    while True:
        raw = resp.readline()
        if not raw:
            raise EOFError("SSE stream closed")
        line = raw.decode("utf-8").rstrip("\r\n")
        if line == "":
            if data_lines:
                return {
                    "event": event_name or "message",
                    "data": json.loads("\n".join(data_lines)),
                }
            continue
        if line.startswith(":"):
            continue
        if line.startswith("event:"):
            event_name = line[len("event:"):].strip()
        elif line.startswith("data:"):
            data_lines.append(line[len("data:"):].strip())


class TestObsBrowserServer(unittest.TestCase):
    def setUp(self):
        self.server = ObsBrowserServer()
        self.port = _find_free_port()

    def tearDown(self):
        self.server.stop()

    def test_html_and_api_render_with_custom_css(self):
        item = CounterItem(
            id="c_obs_1",
            name="击杀数",
            value=7,
            show_title=True,
            bg_color="#112233",
            fg_color="#FFEEAA",
            font_size=48,
            title_font_size=14,
            opacity=0.85,
            enable_custom_css=True,
            custom_css=".counter-card { border: 2px solid #ff00ff; }</style>",
        )
        self.server.sync_counters([item])
        ok, err = self.server.start(self.port)
        self.assertTrue(ok, msg=err)

        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/counter/c_obs_1", timeout=3) as resp:
            self.assertEqual(resp.status, 200)
            self.assertIn("text/html", resp.headers.get("Content-Type", ""))
            html_body = resp.read().decode("utf-8")

        self.assertIn("background: transparent !important;", html_body)
        self.assertIn("击杀数", html_body)
        self.assertIn("border: 2px solid #ff00ff;", html_body)
        self.assertNotIn("</style></style>", html_body)
        self.assertIn("EventSource('/events/'", html_body)

        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/api/counter/c_obs_1", timeout=3) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        self.assertTrue(data["found"])
        self.assertEqual(data["value"], 7)
        self.assertEqual(data["bg_color"], "#112233")
        self.assertEqual(data["font_size"], 48)

        # 未找到的计数器应返回隐藏占位页而非 404，方便提前在 OBS 中配置
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/counter/missing_id", timeout=3) as resp:
            missing_html = resp.read().decode("utf-8")
        self.assertIn('class="counter-card is-missing"', missing_html)

        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/api/counter/missing_id", timeout=3) as resp:
            missing_data = json.loads(resp.read().decode("utf-8"))
        self.assertFalse(missing_data["found"])

    def test_sse_realtime_updates_and_clean_stop(self):
        item = CounterItem(id="c_sse", name="死亡", value=0)
        self.server.sync_counters([item])
        ok, err = self.server.start(self.port)
        self.assertTrue(ok, msg=err)

        resp = urllib.request.urlopen(f"http://127.0.0.1:{self.port}/events/c_sse", timeout=5)
        try:
            ev1 = _read_sse_event(resp)
            self.assertEqual(ev1["event"], "state")
            self.assertEqual(ev1["data"]["value"], 0)

            self.server.notify_value_change("c_sse", 1, change_type="inc")
            ev2 = _read_sse_event(resp)
            self.assertEqual(ev2["data"]["value"], 1)
            self.assertEqual(ev2["data"]["change_type"], "inc")

            # 更新样式与标题
            item2 = CounterItem(
                id="c_sse",
                name="死亡次数",
                value=1,
                enable_custom_css=True,
                custom_css=".counter-value { color: #00ffcc; }",
            )
            self.server.sync_counters([item2])
            ev3 = _read_sse_event(resp)
            self.assertEqual(ev3["data"]["name"], "死亡次数")
            self.assertTrue(ev3["data"]["enable_custom_css"])
            self.assertIn("#00ffcc", ev3["data"]["custom_css"])

            # 移除计数器应通知前端隐藏
            self.server.sync_counters([])
            ev4 = _read_sse_event(resp)
            self.assertFalse(ev4["data"]["found"])
        finally:
            resp.close()

        t0 = time.monotonic()
        self.server.stop()
        self.assertLess(time.monotonic() - t0, 2.0)
        self.assertFalse(self.server.is_running())

    def test_port_validation_and_conflict_rollback(self):
        ok_bad, err_bad = self.server.start(80)
        self.assertFalse(ok_bad)
        self.assertIn("1024", err_bad)

        ok1, err1 = self.server.start(self.port)
        self.assertTrue(ok1, msg=err1)
        self.assertTrue(self.server.is_running())

        # 占用另一个端口，测试切换端口冲突时回滚到原端口
        busy_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        busy_sock.bind(("127.0.0.1", 0))
        busy_sock.listen(1)
        busy_port = int(busy_sock.getsockname()[1])
        try:
            ok2, err2 = self.server.start(busy_port)
            self.assertFalse(ok2)
            self.assertIn(str(busy_port), err2)
            # 原端口服务应保持可用
            self.assertTrue(self.server.is_running())
            self.assertEqual(self.server.get_port(), self.port)
            with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/health", timeout=2) as resp:
                health = json.loads(resp.read().decode("utf-8"))
                self.assertTrue(health["ok"])
        finally:
            busy_sock.close()
