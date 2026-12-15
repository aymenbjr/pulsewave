#!/usr/bin/env python3
"""Build pulsewave.py: a one-file launcher with the whole page built in.

    python3 tools/make_launcher.py        (run from the repository root after changing index.html)
"""
import base64
import os
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
page = open(os.path.join(ROOT, "index.html"), "rb").read()
blob = base64.b64encode(zlib.compress(page, 9)).decode("ascii")
lines = "\n".join(blob[i:i + 100] for i in range(0, len(blob), 100))

TEMPLATE = r'''#!/usr/bin/env python3
"""Pulsewave: music visualizer.

Double-click this file (Windows), or run it:
    py pulsewave.py           (Windows)
    python3 pulsewave.py      (macOS / Linux)

It opens Pulsewave in your browser at http://127.0.0.1:8787/ - the address to give Spotify as the
Redirect URI. Keep this window open while you use Pulsewave; close it (or press Ctrl+C) to stop.
The whole page is built into this file, so it doesn't matter which folder it's in or what it's called.
"""
import base64
import http.server
import socket
import sys
import webbrowser
import zlib

PORTS = [8787] + list(range(8788, 8798))
PAGE = zlib.decompress(base64.b64decode("""
@@BLOB@@
"""))


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html"):          # Spotify comes back to "/?code=..."
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(PAGE)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(PAGE)
        else:
            self.send_response(404)
            self.send_header("Content-Length", "0")
            self.end_headers()

    def log_message(self, *args):
        pass


class Server(http.server.ThreadingHTTPServer):
    allow_reuse_address = False                   # never share a port with another server

    def server_bind(self):
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):  # Windows: refuse ports another program is using
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


def pause():
    try:
        input("Press Enter to close this window.")
    except EOFError:
        pass


def main():
    server = None
    for port in PORTS:
        try:
            server = Server(("127.0.0.1", port), Handler)
            break
        except OSError:
            continue
    if not server:
        print("Ports 8787-8797 are all busy. Close other Pulsewave windows and try again.")
        pause()
        sys.exit(1)
    url = "http://127.0.0.1:%d/" % server.server_port
    print("Pulsewave is running at " + url)
    if server.server_port != PORTS[0]:
        print("(Port 8787 was busy - is another Pulsewave window open? For Spotify, also add " + url + " as a Redirect URI.)")
    else:
        print("Spotify Redirect URI: " + url)
    print("Leave this window open while you use Pulsewave. Close it or press Ctrl+C to stop.")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    try:
        main()
    except Exception as e:                        # keep the window open so the message can be read
        print("Pulsewave couldn't start: %s" % e)
        pause()
'''

out = os.path.join(ROOT, "pulsewave.py")
with open(out, "w", newline="\n") as f:
    f.write(TEMPLATE.replace("@@BLOB@@", lines))
print("wrote", out, os.path.getsize(out), "bytes")
