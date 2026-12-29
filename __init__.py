"""Hermes Live Preview. The Desktop half alone owns project folder grants.

No tools, model calls, database access, native executables or startup services.
The optional browser mirror gets only the rendered snapshot supplied by Desktop.
"""
import json
import os
import re
import secrets
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from hermes_sdk import Plugin


plugin = Plugin()
_ROOT = Path(__file__).resolve().parent
_LOCK = threading.RLock()
_SIGNALS = {}
_MIRRORS = {}
_LIMIT = 28 * 1024 * 1024
_TTL = 95
_SID = re.compile(r"[a-zA-Z0-9_.:-]{1,200}")


def _sid(ctx):
    value = ctx.session_id
    if not isinstance(value, str) or not _SID.fullmatch(value):
        raise ValueError("Open a local Desktop chat first.")
    return value


@plugin.command("livepreview", "Open Live Preview in this Desktop chat", busy_policy="dispatch")
def show(ctx, raw_args):
    if str(ctx.platform).lower() not in ("desktop", "local"):
        return "Open Live Preview in Hermes Desktop."
    sid = _sid(ctx)
    with _LOCK:
        if len(_SIGNALS) >= 64:
            _SIGNALS.pop(next(iter(_SIGNALS)))
        _SIGNALS[sid] = (secrets.token_hex(8), time.monotonic())
    return "Live Preview · 헤르메스 하단에서도 열 수 있어요."


def _workmode(sid):
    """Opt-in, local default-profile companion. No project or answer file reads."""
    roaming = os.environ.get("APPDATA")
    if not roaming or not sid.startswith("local-"):
        return None
    folder = Path(roaming) / "Hermes" / "plugin-files" / "data" / "ultra-progress"
    if not folder.is_dir() or folder.is_symlink() or folder.resolve() != folder:
        return None
    selected = None
    best = (False, 0)
    for i, f in enumerate(folder.glob("wmjob-wm-*.json")):
        if i >= 200:
            break
        if not re.fullmatch(r"wmjob-wm-[0-9a-f]{16}\.json", f.name):
            continue
        try:
            st = f.stat()
            if f.is_symlink() or st.st_nlink != 1 or st.st_size > 1024 * 1024:
                continue
            with f.open("rb") as stream:
                obj = json.loads(stream.read(1024 * 1024))
            if not isinstance(obj, dict) or obj.get("sid") != sid or obj.get("mode") not in ("persistent", "ultra"):
                continue
            if obj.get("id") != f.stem[6:]:
                continue
            status = str(obj.get("status", ""))[:30]
            live = status not in ("done", "archived", "cancelled")
            at = int(float(obj.get("created", 0)))
            if (live, at) <= best:
                continue
            best = (live, at)
            selected = dict(mode=obj["mode"], id=obj["id"], live=live, created=at, status=status,
                            project=str(obj.get("project") or "")[:1024])
        except (OSError, TypeError, ValueError, OverflowError, RecursionError):
            continue
    return selected


@plugin.rpc("poll")
def poll(ctx, params):
    sid = _sid(ctx)
    with _LOCK:
        token, stamp = _SIGNALS.get(sid, ("", 0))
    work = _workmode(sid) if params.get("workModes") is True else None
    return dict(version="1.1.0", show=token if time.monotonic() - stamp < 10 else "", job=work)


@plugin.rpc("library")
def library(ctx, params):
    """Two fixed, redistributable text modules. Never accept a file name."""
    _sid(ctx)
    key = params.get("build")
    if key not in ("module", "webgpu"):
        raise ValueError("Unknown library")
    part = int(params.get("part", 0))
    if not 0 <= part < 24:
        raise ValueError("Invalid part")
    source = (_ROOT / "vendor" / ("three." + key + ".js")).read_text(encoding="utf8")
    width = 110000
    return dict(text=source[part * width:(part + 1) * width], more=(part + 1) * width < len(source))


_SHELL = b"""<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hermes Live Preview</title></head><body style="background:#101319;color:#f0f4fa;margin:0">
<div id="root"></div><script src="/viewer.js"></script></body></html>"""


class _Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def setup(self):
        super().setup()
        self.connection.settimeout(5)

    def _reply(self, code, mime, body=b""):
        self.send_response(code)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        self.send_header("Content-Security-Policy",
                         "default-src 'none'; script-src 'self' 'unsafe-inline' data:; "
                         "connect-src 'self' data: blob:; style-src 'unsafe-inline'; "
                         "font-src data:; img-src data: blob:; media-src data: blob:; "
                         "frame-src data: blob:; base-uri 'none'; form-action 'none'; frame-ancestors 'none'")
        self.end_headers()
        if body:
            self.wfile.write(body)

    def do_GET(self):
        def deny():
            self._reply(404, "text/plain")
        channel = self.server
        if self.headers.get("Host") != channel.host or self.headers.get("Sec-Fetch-Site") not in (None, "same-origin", "none"):
            return deny()
        if self.path == "/":
            return self._reply(200, "text/html; charset=utf-8", _SHELL)
        if self.path == "/viewer.js":
            return self._reply(200, "text/javascript; charset=utf-8", channel.script)
        proof = self.headers.get("X-Preview-Key", "")
        if not proof.isascii() or not secrets.compare_digest(channel.token, proof):
            return deny()
        if self.path == "/close":
            channel.exit.set()
            return self._reply(204, "text/plain")
        match = re.fullmatch(r"/view\?v=([0-9]{0,12})", self.path)
        if not match:
            return deny()
        channel.reader = time.monotonic()
        version, payload = channel.current
        if not payload or match[1] == str(version):
            return self._reply(204, "application/json")
        self._reply(200, "application/json; charset=utf-8", payload)


class _Mirror(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = False

    def __init__(self, sid):
        self.sid = sid
        self.token = secrets.token_urlsafe(32)
        self.script = (_ROOT / "viewer.js").read_bytes()
        self.current = (0, b"")
        self.exit = threading.Event()
        self.reader = self.writer = time.monotonic()
        self.parts = []
        self.length = 0
        self.sequence = ""
        super().__init__(("127.0.0.1", 0), _Handler)
        self.host = "127.0.0.1:" + str(self.server_port)
        self.timeout = 0.6

    def run(self):
        try:
            while not self.exit.is_set() and time.monotonic() - min(self.reader, self.writer) < _TTL:
                self.handle_request()
        finally:
            self.exit.set()
            self.server_close()
            with _LOCK:
                _MIRRORS.pop(self.token, None)
                self.parts.clear()
                self.current = (0, b"")

    def update(self, values):
        self.writer = time.monotonic()
        op = values.get("op")
        if op == "close":
            self.exit.set()
        elif op == "push":
            seq, data = values.get("seq"), values.get("chunk")
            if not isinstance(seq, str) or len(seq) > 64 or not isinstance(data, str) or len(data) > 125000:
                raise ValueError("Invalid payload")
            if values.get("part") == 0:
                self.sequence = seq
                self.parts = []
                self.length = 0
            if seq != self.sequence or len(self.parts) != values.get("part") or len(self.parts) >= 320:
                raise ValueError("Out of order")
            body = data.encode("utf8")
            self.length += len(body)
            if self.length > _LIMIT:
                self.parts.clear()
                raise ValueError("Preview too large")
            self.parts.append(body)
            if values.get("last") is True:
                blob = b"".join(self.parts)
                self.parts.clear()
                self.sequence = ""
                version = self.current[0] + 1
                self.current = (version, b'{"version":' + str(version).encode() + b',"frame":' + blob + b'}')
        return dict(alive=not self.exit.is_set())


@plugin.rpc("mirror")
def mirror(ctx, params):
    """The viewer only receives session-bound snapshots. No directory server."""
    sid = _sid(ctx)
    with _LOCK:
        if params.get("op") == "open":
            if len(_MIRRORS) >= 3:
                raise ValueError("Close an existing preview first")
            server = _Mirror(sid)
            _MIRRORS[server.token] = server
            threading.Thread(target=server.run, name="HermesPreview", daemon=True).start()
            return dict(port=server.server_port, token=server.token)
        key = params.get("token")
        server = _MIRRORS.get(key) if isinstance(key, str) else None
        if server is None or server.sid != sid or server.exit.is_set():
            return dict(alive=False)
        return server.update(params)


@plugin.setup
def startup(ctx):
    def shutdown():
        with _LOCK:
            for server in _MIRRORS.values():
                server.exit.set()
            _SIGNALS.clear()
    return shutdown
