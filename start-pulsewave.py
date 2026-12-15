#!/usr/bin/env python3
"""Start Pulsewave.

Keep this file in the same folder as Pulsewave's HTML file (index.html, or a downloaded copy such as
"index (1).html"), then run it:

    python3 start-pulsewave.py        (macOS / Linux)
    py start-pulsewave.py             (Windows, or double-click the file)

It serves Pulsewave on http://127.0.0.1:8000/ (the address Spotify accepts) and opens it in your browser.
Leave the window open while you use Pulsewave; close it (or press Ctrl+C) to stop.
"""
import http.server
import os
import sys
import urllib.parse
import webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))


def find_page():
    """index.html if it's here, otherwise the newest downloaded copy that looks like Pulsewave."""
    if os.path.exists(os.path.join(HERE, "index.html")):
        return "index.html"
    pages = [f for f in os.listdir(HERE) if f.lower().endswith(".html")]
    pulsewave = []
    for f in pages:
        try:
            with open(os.path.join(HERE, f), encoding="utf-8", errors="ignore") as fh:
                if "pulsewave" in fh.read(4000).lower():   # the page title
                    pulsewave.append(f)
        except OSError:
            pass
    pulsewave.sort(key=lambda f: os.path.getmtime(os.path.join(HERE, f)), reverse=True)
    return pulsewave[0] if pulsewave else None


PAGE = find_page()


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=HERE, **kwargs)

    def do_GET(self):
        # "/" (and "/?code=…" when Spotify sends you back) always opens Pulsewave
        path, _, query = self.path.partition("?")
        if path in ("/", "/index.html"):
            self.path = "/" + urllib.parse.quote(PAGE) + ("?" + query if query else "")
        super().do_GET()

    def log_message(self, *args):
        pass  # keep the window quiet


def main():
    if not PAGE:
        print("Couldn't find Pulsewave here.")
        print("Put start-pulsewave.py in the same folder as Pulsewave's .html file and run it again.")
        try:
            input("Press Enter to close.")
        except EOFError:
            pass
        sys.exit(1)
    server = None
    for port in range(8000, 8011):
        try:
            server = http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler)
            break
        except OSError:
            continue
    if not server:
        print("Ports 8000-8010 are all busy. Close other servers and try again.")
        sys.exit(1)
    url = f"http://127.0.0.1:{server.server_port}/"
    print(f"Pulsewave is running at {url}  (serving {PAGE})")
    print(f"For Spotify, use this Redirect URI:  {url}")
    print("Leave this window open while you use Pulsewave. Press Ctrl+C or close it to stop.")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
