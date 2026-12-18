#!/usr/bin/env python3
"""Keep the Content Security Policy in index.html in step with its script.

    python3 tools/csp.py           (run from the repository root after any change to index.html)
    python3 tools/csp.py --check   (only checks; exits with 1 if the policy is out of date)

The policy lets the page run nothing but its own inline script, recognised by the script's SHA-256 hash, and talk only
to the services it uses. So after any change to the script, the hash must be updated here, or browsers refuse to
run the app. Commit index.html after running this.
"""
import base64
import hashlib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "index.html")

POLICY = [
    "default-src 'none'",
    "script-src '{hash}'",
    "style-src 'self' 'unsafe-inline'",                       # inline styles only (no script can come in this way)
    "img-src 'self' data: blob: https:",                      # album covers come from many image hosts
    "media-src 'self' blob: data:",                           # your own files and the demos
    "connect-src 'self' https://api.spotify.com https://accounts.spotify.com https://lrclib.net"
    " https://api.open-meteo.com https://geocoding-api.open-meteo.com https://nominatim.openstreetmap.org https://soundcloud.com https://www.youtube.com",
    "frame-src https://www.youtube-nocookie.com https://w.soundcloud.com",
    "font-src 'self' data:",
    "manifest-src 'self'",
    "worker-src 'self'",                                      # the service worker (sw.js), for installing and offline
    "object-src 'none'",
    "base-uri 'none'",
    "form-action 'none'",
]


def main():
    page = open(PATH, encoding="utf-8").read()
    m = re.search(r"<script>(.*?)</script>", page, re.S)
    if not m:
        sys.exit("no inline <script> found in index.html")
    digest = base64.b64encode(hashlib.sha256(m.group(1).encode("utf-8")).digest()).decode()
    policy = "; ".join(POLICY).replace("{hash}", "sha256-" + digest)
    tag = '<meta http-equiv="Content-Security-Policy" content="%s">' % policy
    old = re.search(r'<meta http-equiv="Content-Security-Policy"[^>]*>', page)
    if "--check" in sys.argv:
        if not old or old.group(0) != tag:
            sys.exit("index.html: the Content Security Policy is out of date. Run: python3 tools/csp.py")
        print("index.html: the Content Security Policy matches the script")
        return
    if old:
        page = page.replace(old.group(0), tag)
    else:
        page = page.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n' + tag + "\n", 1)
        if tag not in page:
            sys.exit('could not find <meta charset="utf-8"> to put the policy after')
    with open(PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    print("index.html: Content Security Policy updated (script sha256-%s)" % digest)


if __name__ == "__main__":
    main()
