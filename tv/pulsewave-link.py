#!/usr/bin/env python3
"""Pulsewave link: lets Pulsewave TV react to the music on your PC (Spotify, YouTube, anything).

Double-click this file (or run: py pulsewave-link.py). Your browser opens a page on this PC:
press "Share my PC's sound", pick "Entire screen" and switch on "Share system audio".
Then, in Pulsewave TV on the television, choose "My PC over Wi-Fi" and type the address and the code this window shows.
The TV remembers them, so next time it's one press.

Only the levels of the sound (what the visuals need) travel to the TV, not the music itself.
Keep this window open while you use it. Python 3.7 or newer, nothing else to install.
"""
import base64
import hashlib
import http.server
import ipaddress
import json
import os
import re
import secrets
import socket
import struct
import sys
import threading
import time
import webbrowser

PORT = 8790
GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"
MAX_TVS, MAX_SENDERS, MAX_FRAME = 4, 2, 4096      # a frame is 2049 bytes; anything bigger is not from the page
CODE_FILE = os.path.join(os.path.expanduser("~"), ".pulsewave-link-code")


def pairing_code():
    """A 4-digit code the TV must give before it gets anything. Kept between runs, so the TV only types it once."""
    try:
        with open(CODE_FILE, encoding="ascii") as f:
            code = f.read().strip()
        if re.fullmatch(r"\d{4}", code):
            return code
    except OSError:
        pass
    code = "%04d" % secrets.randbelow(10000)
    try:
        with open(CODE_FILE, "w", encoding="ascii") as f:
            f.write(code)
    except OSError:
        pass
    return code


CODE = pairing_code()

SENDER_PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pulsewave link</title>
<style>
  :root { color-scheme: dark; font-family: system-ui, -apple-system, "Segoe UI", sans-serif; }
  body { margin: 0; min-height: 100vh; display: grid; place-items: center; background: radial-gradient(circle at 50% 35%, #241a44, #07060d 70%); color: #eee; }
  main { width: min(560px, 92vw); text-align: center; }
  h1 { font-weight: 600; letter-spacing: .02em; margin: 0 0 6px; }
  p { color: #b9b4cc; line-height: 1.5; }
  .addr { font-size: 44px; font-weight: 700; letter-spacing: .03em; margin: 8px 0; color: #fff; user-select: all; }
  .code { font-size: 28px; letter-spacing: .18em; color: #fff; }
  button { font: inherit; font-size: 18px; padding: 14px 26px; border-radius: 999px; border: 0; cursor: pointer; color: #fff; background: linear-gradient(135deg, #8a5cff, #ff5ca8); }
  button.off { background: rgba(255,255,255,.12); }
  canvas { width: 100%; height: 90px; display: block; margin: 18px 0 6px; }
  .st { font-size: 15px; } .dim { color: #7d7894; font-size: 13px; }
</style></head><body><main>
  <h1>Pulsewave link</h1>
  <p>In Pulsewave TV, choose <b>My PC over Wi-Fi</b> and type:</p>
  <div class="addr" id="addr">__ADDR__</div>
  <p>with the code <b class="code">__CODE__</b></p>
  <p><button id="go">Share my PC’s sound</button></p>
  <canvas id="cv" width="1120" height="180"></canvas>
  <p class="st" id="st">Not sharing yet.</p>
  <p class="dim">In the window that opens, choose <b>Entire screen</b> and switch on <b>Share system audio</b>. Only the sound’s levels go to the TV, not the music. Keep this tab and the black window open.</p>
</main>
<script>
const $ = s => document.querySelector(s);
let ws = null, ctx = null, an = null, stream = null, tvs = 0, sent = 0;
const FREQ = new Uint8Array(1024), WAVE = new Uint8Array(2048), OUT = new Uint8Array(2049);
function connect() {
  ws = new WebSocket(`ws://${location.host}/ws?role=send`);
  ws.binaryType = 'arraybuffer';
  ws.onmessage = e => { try { const j = JSON.parse(e.data); if ('tvs' in j) { tvs = j.tvs; status(); } } catch (_) {} };
  ws.onclose = () => { $('#st').textContent = 'Lost the connection to pulsewave-link.py. Is the black window still open?'; setTimeout(connect, 2000); };
}
connect();
function status() {
  $('#st').textContent = (stream ? 'Sharing your PC’s sound. ' : 'Not sharing yet. ') + (tvs ? `${tvs === 1 ? 'Your TV is' : tvs + ' TVs are'} connected.` : 'No TV connected yet.');
}
$('#go').onclick = async () => {
  if (stream) { stop(); return; }
  try {
    stream = await navigator.mediaDevices.getDisplayMedia({ video: true, audio: { echoCancellation: false, noiseSuppression: false, autoGainControl: false }, systemAudio: 'include' });
  } catch (e) { $('#st').textContent = 'Sharing was cancelled.'; return; }
  if (!stream.getAudioTracks().length) { stream.getTracks().forEach(t => t.stop()); stream = null; $('#st').textContent = 'No sound was shared. Try again and switch on “Share system audio” (choose Entire screen).'; return; }
  stream.getVideoTracks().forEach(t => t.stop());                 // only the sound is needed
  stream.getAudioTracks()[0].onended = stop;
  ctx = new AudioContext({ sampleRate: 48000 });
  an = ctx.createAnalyser(); an.fftSize = 2048; an.smoothingTimeConstant = 0.5; an.minDecibels = -92; an.maxDecibels = -12;
  const src = ctx.createMediaStreamSource(stream);
  src.connect(an);
  const tick = ctx.createScriptProcessor(1024, 1, 1);             // keeps sending when this tab is in the background
  an.connect(tick); const mute = ctx.createGain(); mute.gain.value = 0; tick.connect(mute); mute.connect(ctx.destination);
  tick.onaudioprocess = send;
  $('#go').textContent = 'Stop sharing'; $('#go').className = 'off';
  status(); draw();
};
function stop() {
  if (stream) stream.getTracks().forEach(t => t.stop());
  stream = null; if (ctx) ctx.close(); ctx = null; an = null;
  $('#go').textContent = 'Share my PC’s sound'; $('#go').className = '';
  status();
}
function send() {
  if (!an) return;
  an.getByteFrequencyData(FREQ); an.getByteTimeDomainData(WAVE);
  OUT[0] = 1; OUT.set(FREQ, 1);
  for (let i = 0; i < 1024; i++) OUT[1025 + i] = WAVE[i * 2];
  if (ws && ws.readyState === 1 && ws.bufferedAmount < 65536) { ws.send(OUT); sent++; }
}
function draw() {
  if (!an) return;
  const c = $('#cv'), g = c.getContext('2d'), w = c.width, h = c.height;
  g.clearRect(0, 0, w, h);
  const n = 96;
  for (let i = 0; i < n; i++) {
    const a = Math.floor(Math.pow(i / n, 2) * 700), v = FREQ[a] / 255;
    g.fillStyle = `hsl(${280 - i * 1.6}, 90%, ${45 + v * 25}%)`;
    const bh = Math.max(2, v * h);
    g.fillRect(i * w / n + 2, h - bh, w / n - 4, bh);
  }
  requestAnimationFrame(draw);
}
</script></body></html>
"""


class Hub:
    """Passes the latest frame from the PC page to every TV. A slow TV just skips frames."""
    def __init__(self):
        self.lock = threading.Lock()
        self.tvs = set()
        self.senders = set()
        self.fails = {}                                  # ip -> times of wrong codes, to stop guessing

    def too_many_fails(self, ip):
        now = time.time()
        with self.lock:
            recent = [t for t in self.fails.get(ip, []) if now - t < 60]
            self.fails[ip] = recent
            return len(recent) >= 5

    def failed(self, ip):
        with self.lock:
            self.fails.setdefault(ip, []).append(time.time())

    def counts(self):
        msg = json.dumps({"tvs": len(self.tvs)}).encode()
        for s in list(self.senders):
            s.post(msg, text=True)
        sharing = json.dumps({"pc": len(self.senders)}).encode()
        for t in list(self.tvs):
            t.post(sharing, text=True)


HUB = Hub()


class Peer:
    def __init__(self, sock):
        self.sock = sock
        self.cv = threading.Condition()
        self.frame = None
        self.texts = []
        self.alive = True
        threading.Thread(target=self.writer, daemon=True).start()

    def post(self, data, text=False):
        with self.cv:
            if text:
                self.texts.append(data)
            else:
                self.frame = data
            self.cv.notify()

    def writer(self):
        while self.alive:
            with self.cv:
                while self.alive and self.frame is None and not self.texts:
                    self.cv.wait(5)
                texts, self.texts = self.texts, []
                frame, self.frame = self.frame, None
            try:
                for t in texts:
                    self.sock.sendall(ws_frame(t, 1))
                if frame is not None:
                    self.sock.sendall(ws_frame(frame, 2))
            except OSError:
                self.alive = False

    def close(self):
        self.alive = False
        with self.cv:
            self.cv.notify()


def ws_frame(data, opcode):
    n = len(data)
    head = bytes([0x80 | opcode])
    if n < 126:
        head += bytes([n])
    elif n < 65536:
        head += bytes([126]) + struct.pack(">H", n)
    else:
        head += bytes([127]) + struct.pack(">Q", n)
    return head + data


def read_exact(f, n):
    b = f.read(n)
    if len(b) < n:
        raise EOFError
    return b


def ws_read(f):
    """One message from a browser (browsers always mask what they send). Returns (opcode, payload)."""
    b1, b2 = read_exact(f, 2)
    op, n = b1 & 0x0F, b2 & 0x7F
    if n == 126:
        n = struct.unpack(">H", read_exact(f, 2))[0]
    elif n == 127:
        n = struct.unpack(">Q", read_exact(f, 8))[0]
    if n > 1 << 16:                                     # nothing this small app needs is bigger
        raise EOFError
    mask = read_exact(f, 4) if b2 & 0x80 else b"\0\0\0\0"
    data = read_exact(f, n)
    if not n:
        return op, data
    m = (mask * (n // 4 + 1))[:n]                       # unmask the whole message at once
    return op, (int.from_bytes(data, "big") ^ int.from_bytes(m, "big")).to_bytes(n, "big")


def lan_address():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))                # picks the network card used for the home network; sends nothing
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


SCRIPT_HASH = base64.b64encode(hashlib.sha256(re.search(r"<script>(.*?)</script>", SENDER_PAGE, re.S).group(1).encode("utf-8")).digest()).decode()


def is_local_network(ip):
    try:
        a = ipaddress.ip_address(ip)
    except ValueError:
        return False
    return a.is_private or a.is_loopback or a.is_link_local


class Handler(http.server.BaseHTTPRequestHandler):
    server_version = "Pulsewave-link"
    sys_version = ""
    timeout = 20                                         # a connection that never finishes its request is dropped

    def log_message(self, *a):
        pass

    def do_GET(self):
        if not is_local_network(self.client_address[0]):  # only this PC and devices on the home network
            self.send_error(403)
            return
        path, _, query = self.path.partition("?")
        params = dict(kv.split("=", 1) for kv in query.split("&") if "=" in kv)
        if path == "/ws" and self.headers.get("Upgrade", "").lower() == "websocket":
            return self.websocket("send" if params.get("role") == "send" else "tv", params.get("code", ""))
        port = self.server.server_port
        if (self.headers.get("Host") or "").lower() not in ("127.0.0.1:%d" % port, "localhost:%d" % port):
            self.send_error(421, "Open this page on the PC: http://127.0.0.1:%d/" % port)   # also stops DNS-rebinding tricks
            return
        if path != "/":
            self.send_error(404)
            return
        addr = lan_address() + ("" if port == 8790 else ":%d" % port)
        body = SENDER_PAGE.replace("__ADDR__", addr).replace("__CODE__", CODE).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Content-Security-Policy", "default-src 'none'; script-src 'sha256-%s'; style-src 'unsafe-inline'; "
                         "connect-src ws://127.0.0.1:%d ws://localhost:%d; base-uri 'none'; form-action 'none'; frame-ancestors 'none'" % (SCRIPT_HASH, port, port))
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Permissions-Policy", "display-capture=(self), camera=(), microphone=(), geolocation=()")
        self.end_headers()
        self.wfile.write(body)

    def refuse(self, why):
        """Answer the WebSocket, say why, and hang up: the TV can't read an HTTP error, but it can read this."""
        self.connection.sendall(ws_frame(json.dumps({"err": why}).encode(), 1) + ws_frame(b"", 8))

    def websocket(self, role, code):
        ip, port = self.client_address[0], self.server.server_port
        if role == "send":
            origin = self.headers.get("Origin", "")
            if ip not in ("127.0.0.1", "::1", "::ffff:127.0.0.1") or origin not in ("http://127.0.0.1:%d" % port, "http://localhost:%d" % port):
                self.send_error(403, "Share the sound from the page on this PC")   # no other website can feed the TV
                return
        key = self.headers.get("Sec-WebSocket-Key", "")
        accept = base64.b64encode(hashlib.sha1((key + GUID).encode()).digest()).decode()
        self.send_response(101, "Switching Protocols")
        self.send_header("Upgrade", "websocket")
        self.send_header("Connection", "Upgrade")
        self.send_header("Sec-WebSocket-Accept", accept)
        self.end_headers()
        self.wfile.flush()
        self.connection.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        self.close_connection = True
        if role == "tv":
            if HUB.too_many_fails(ip):
                return self.refuse("wait")
            if not secrets.compare_digest(code.encode(), CODE.encode()):
                HUB.failed(ip)
                print("  A device at %s gave a wrong code" % ip)
                return self.refuse("code")
        group = HUB.senders if role == "send" else HUB.tvs
        if len(group) >= (MAX_SENDERS if role == "send" else MAX_TVS):
            return self.refuse("full")
        self.connection.settimeout(None)                 # from here on it's a long-lived stream
        peer = Peer(self.connection)
        with HUB.lock:
            group.add(peer)
        if role == "tv":
            print("  A TV connected from", self.client_address[0])
        HUB.counts()
        try:
            while peer.alive:
                op, data = ws_read(self.rfile)
                if op == 8:                              # close
                    break
                if op == 9:                              # ping
                    self.connection.sendall(ws_frame(data, 10))
                elif op == 2 and role == "send" and len(data) <= MAX_FRAME:
                    for t in list(HUB.tvs):
                        t.post(data)
        except (EOFError, OSError, ValueError):
            pass
        finally:
            peer.close()
            with HUB.lock:
                group.discard(peer)
            if role == "tv":
                print("  A TV disconnected")
            HUB.counts()


class Server(http.server.ThreadingHTTPServer):
    allow_reuse_address = False                       # never share a port with another program
    daemon_threads = True

    def server_bind(self):
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):    # Windows
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


def main():
    server = None
    for port in range(PORT, PORT + 10):
        try:
            server = Server(("0.0.0.0", port), Handler)
            break
        except OSError:
            continue
    if not server:
        input("Ports %d to %d are all busy. Close other copies of this window and try again. Press Enter to close." % (PORT, PORT + 9))
        return
    port = server.server_port
    tv_addr = lan_address() + ("" if port == 8790 else ":%d" % port)
    print()
    print("  Pulsewave link is running.")
    print()
    print("  1. In the browser page that opened, press \"Share my PC's sound\".")
    print("  2. On the TV, in Pulsewave choose \"My PC over Wi-Fi\" and type:")
    print()
    print("         address  " + tv_addr)
    print("         code     " + CODE)
    print()
    print("  The TV remembers both. Only devices on your home network with the code can connect.")
    print("  If Windows asks whether Python may use the network, allow it on private networks.")
    print("  Keep this window open. Press Ctrl+C to stop.")
    print()
    if "--no-browser" not in sys.argv:
        webbrowser.open("http://127.0.0.1:%d/" % port)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
