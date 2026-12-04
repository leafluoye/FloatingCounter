import json
import queue
import socket
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Dict, List, Optional, Set, Tuple
from urllib.parse import unquote, urlparse

from counter_app.config import CounterItem
from counter_app.i18n import get_text
from counter_app.templates import build_obs_counter_html


def _item_to_snapshot(item: CounterItem) -> dict:
    return {
        "found": True,
        "id": str(item.id),
        "name": str(item.name),
        "value": int(item.value),
        "show_title": bool(item.show_title),
        "bg_color": str(item.bg_color),
        "fg_color": str(item.fg_color),
        "font_size": int(item.font_size),
        "title_font_size": int(item.title_font_size),
        "opacity": float(item.opacity),
        "enable_custom_css": bool(item.enable_custom_css),
        "custom_css": str(item.custom_css or ""),
    }


class _LocalThreadingHTTPServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = False

    def server_bind(self):
        # Windows 上开启独占绑定，避免其他进程占着端口时仍能静默重用
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            try:
                self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
            except OSError:
                pass
        super().server_bind()


class ObsBrowserServer:
    """仅监听 127.0.0.1 的本地 OBS 浏览器源 HTTP/SSE 服务。"""

    def __init__(self):
        self._lock = threading.RLock()
        self._counters: Dict[str, dict] = {}
        self._subscribers: Dict[str, Set[queue.Queue]] = {}
        self._server: Optional[_LocalThreadingHTTPServer] = None
        self._thread: Optional[threading.Thread] = None
        self._port: int = 18765
        self._running: bool = False
        self._last_error: str = ""

    def is_running(self) -> bool:
        with self._lock:
            return bool(self._running and self._server is not None)

    def get_port(self) -> int:
        with self._lock:
            return int(self._port)

    def get_status(self) -> dict:
        with self._lock:
            return {
                "running": bool(self._running and self._server is not None),
                "port": int(self._port),
                "error": self._last_error,
            }

    def start(self, port: int = 18765, lang: str = "zh-CN") -> Tuple[bool, str]:
        try:
            target_port = int(port)
        except (TypeError, ValueError):
            return False, get_text("error.port_int", lang)
        if not (1024 <= target_port <= 65535):
            return False, get_text("error.port_range", lang)

        with self._lock:
            if self._running and self._server is not None:
                if self._port == target_port:
                    self._last_error = ""
                    return True, ""
                old_port = self._port
                self._stop_locked()
            else:
                old_port = None

            ok, err = self._start_locked(target_port, lang=lang)
            if not ok and old_port is not None:
                # 若切换端口失败，尽量恢复原端口服务
                self._start_locked(old_port, lang=lang)
                with self._lock:
                    self._last_error = err
            return ok, err

    def _start_locked(self, target_port: int, lang: str = "zh-CN") -> Tuple[bool, str]:
        owner = self

        class _Handler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, format, *args):
                # 静默标准输出，避免污染控制台或无控制台进程异常
                return

            def do_GET(self):
                parsed = urlparse(self.path)
                path = parsed.path

                if path == "/health":
                    body = json.dumps({"ok": True, "port": owner.get_port()}).encode("utf-8")
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json; charset=utf-8")
                    self.send_header("Content-Length", str(len(body)))
                    self.send_header("Cache-Control", "no-store")
                    self.end_headers()
                    self.wfile.write(body)
                    return

                if path.startswith("/counter/"):
                    cid = unquote(path[len("/counter/"):]).strip("/")
                    if not cid or "/" in cid:
                        self._send_404()
                        return
                    snap = owner._get_snapshot(cid)
                    if snap:
                        html_text = build_obs_counter_html(
                            counter_id=cid,
                            title=snap["name"],
                            value=snap["value"],
                            show_title=snap["show_title"],
                            bg_color=snap["bg_color"],
                            fg_color=snap["fg_color"],
                            font_size=snap["font_size"],
                            opacity=snap["opacity"],
                            enable_custom_css=snap["enable_custom_css"],
                            custom_css=snap["custom_css"],
                            title_font_size=snap["title_font_size"],
                            found=True,
                        )
                    else:
                        html_text = build_obs_counter_html(counter_id=cid, found=False)
                    body = html_text.encode("utf-8")
                    self.send_response(200)
                    self.send_header("Content-Type", "text/html; charset=utf-8")
                    self.send_header("Content-Length", str(len(body)))
                    self.send_header("Cache-Control", "no-store")
                    self.end_headers()
                    self.wfile.write(body)
                    return

                if path.startswith("/api/counter/"):
                    cid = unquote(path[len("/api/counter/"):]).strip("/")
                    if not cid or "/" in cid:
                        self._send_404()
                        return
                    snap = owner._get_snapshot(cid)
                    payload = snap if snap else {"found": False, "id": cid}
                    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json; charset=utf-8")
                    self.send_header("Content-Length", str(len(body)))
                    self.send_header("Cache-Control", "no-store")
                    self.end_headers()
                    self.wfile.write(body)
                    return

                if path.startswith("/events/"):
                    cid = unquote(path[len("/events/"):]).strip("/")
                    if not cid or "/" in cid:
                        self._send_404()
                        return
                    self._handle_sse(cid)
                    return

                self._send_404()

            def _send_404(self):
                body = b"Not Found"
                self.send_response(404)
                self.send_header("Content-Type", "text/plain; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def _handle_sse(self, counter_id: str):
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream; charset=utf-8")
                self.send_header("Cache-Control", "no-cache")
                self.send_header("Connection", "keep-alive")
                self.send_header("X-Accel-Buffering", "no")
                self.end_headers()

                q = owner._subscribe(counter_id)
                try:
                    initial = owner._get_snapshot(counter_id) or {"found": False, "id": counter_id}
                    self._write_sse_event("state", initial)
                    while owner.is_running():
                        try:
                            payload = q.get(timeout=15.0)
                        except queue.Empty:
                            self.wfile.write(b": keepalive\n\n")
                            self.wfile.flush()
                            continue
                        if payload is None:
                            break
                        self._write_sse_event("state", payload)
                except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError, OSError):
                    pass
                finally:
                    owner._unsubscribe(counter_id, q)

            def _write_sse_event(self, event_name: str, payload: dict):
                data_str = json.dumps(payload, ensure_ascii=False)
                msg = f"event: {event_name}\ndata: {data_str}\n\n".encode("utf-8")
                self.wfile.write(msg)
                self.wfile.flush()

        try:
            server = _LocalThreadingHTTPServer(("127.0.0.1", target_port), _Handler)
        except OSError as exc:
            err_msg = get_text("error.obs_port_busy", lang, port=target_port, exc=exc)
            self._last_error = err_msg
            self._running = False
            self._server = None
            return False, err_msg

        self._server = server
        self._port = int(server.server_address[1])
        self._running = True
        self._last_error = ""
        self._thread = threading.Thread(
            target=server.serve_forever,
            kwargs={"poll_interval": 0.3},
            daemon=True,
            name="ObsBrowserServerThread",
        )
        self._thread.start()
        return True, ""

    def stop(self):
        with self._lock:
            self._stop_locked()

    def _stop_locked(self):
        self._running = False
        for subs in self._subscribers.values():
            for q in list(subs):
                try:
                    q.put_nowait(None)
                except Exception:
                    pass
        server = self._server
        thread = self._thread
        self._server = None
        self._thread = None

        if server is not None:
            try:
                server.shutdown()
            except Exception:
                pass
            try:
                server.server_close()
            except Exception:
                pass

        if thread is not None and thread.is_alive():
            try:
                thread.join(timeout=1.5)
            except Exception:
                pass

    def _get_snapshot(self, counter_id: str) -> Optional[dict]:
        with self._lock:
            snap = self._counters.get(counter_id)
            return dict(snap) if snap is not None else None

    def _subscribe(self, counter_id: str) -> queue.Queue:
        q: queue.Queue = queue.Queue()
        with self._lock:
            self._subscribers.setdefault(counter_id, set()).add(q)
        return q

    def _unsubscribe(self, counter_id: str, q: queue.Queue):
        with self._lock:
            subs = self._subscribers.get(counter_id)
            if subs and q in subs:
                subs.discard(q)
                if not subs:
                    del self._subscribers[counter_id]

    def _broadcast_locked(self, counter_id: str, payload: dict):
        subs = self._subscribers.get(counter_id)
        if not subs:
            return
        for q in list(subs):
            try:
                q.put_nowait(dict(payload))
            except Exception:
                pass

    def sync_counters(self, counters: List[CounterItem]):
        with self._lock:
            new_map: Dict[str, dict] = {}
            for item in counters:
                new_map[str(item.id)] = _item_to_snapshot(item)

            removed_ids = [cid for cid in self._counters.keys() if cid not in new_map]
            for cid in removed_ids:
                self._broadcast_locked(cid, {"found": False, "id": cid})

            for cid, snap in new_map.items():
                old = self._counters.get(cid)
                if old != snap:
                    payload = dict(snap)
                    if old is not None and snap["value"] != old["value"]:
                        payload["change_type"] = "inc" if snap["value"] > old["value"] else "dec"
                    self._broadcast_locked(cid, payload)

            self._counters = new_map

    def notify_value_change(self, counter_id: str, new_value: int, change_type: str = ""):
        with self._lock:
            snap = self._counters.get(counter_id)
            if snap is None:
                return
            old_val = int(snap["value"])
            new_val = int(new_value)
            snap["value"] = new_val
            payload = dict(snap)
            if change_type:
                payload["change_type"] = change_type
            elif new_val != old_val:
                payload["change_type"] = "inc" if new_val > old_val else "dec"
            self._broadcast_locked(counter_id, payload)
