#!/usr/bin/env python3
"""Build the one-file launchers, with the whole page built in:

    pulsewave.py         the PC version, at http://127.0.0.1:8787/
    pulsewave-iphone.py  runs on the PC and serves Pulsewave over https on the Wi-Fi, so an iPhone can use its mic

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

SECURITY_HEADERS = (                              # on top of the page's own Content Security Policy
    ("X-Content-Type-Options", "nosniff"),
    ("X-Frame-Options", "DENY"),
    ("Content-Security-Policy", "frame-ancestors 'none'"),
    ("Referrer-Policy", "no-referrer"),
    ("Cross-Origin-Resource-Policy", "same-origin"),
    ("Permissions-Policy", "camera=(), microphone=(self), display-capture=(self), geolocation=(self), payment=(), usb=(), serial=(), hid=(), bluetooth=()"),
)
PORTS = [8787] + list(range(8788, 8798))
PAGE = zlib.decompress(base64.b64decode("""
@@BLOB@@
"""))


class Handler(http.server.BaseHTTPRequestHandler):
    server_version = "Pulsewave"
    sys_version = ""
    timeout = 20

    def do_GET(self):
        port = self.server.server_port
        if (self.headers.get("Host") or "").lower() not in ("127.0.0.1:%d" % port, "localhost:%d" % port):
            self.send_response(421)                # only the address this window opened: stops other websites reaching it by a trick (DNS rebinding)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html"):          # Spotify comes back to "/?code=..."
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(PAGE)))
            self.send_header("Cache-Control", "no-store")
            for k, v in SECURITY_HEADERS:
                self.send_header(k, v)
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

IPHONE_TEMPLATE = r'''#!/usr/bin/env python3
"""Pulsewave for iPhone: run this on your computer, open Pulsewave on your iPhone.

Double-click this file (Windows), or run it:
    py pulsewave-iphone.py           (Windows)
    python3 pulsewave-iphone.py      (macOS / Linux)

It prints an address like https://192.168.1.23:8443/ - type it into Safari on an iPhone that's on the
same Wi-Fi. The iPhone only lets a web page use its microphone over https, so this serves Pulsewave
over https with a certificate it makes itself. Safari warns about that certificate the first time:
tap Show Details, then "visit this website".

Keep this window open while you use Pulsewave on the iPhone; close it (or press Ctrl+C) to stop.
The PC version is pulsewave.py. This file doesn't change it, and both can run at the same time.
The whole page is built into this file, so it doesn't matter which folder it's in or what it's called.
"""
import base64
import datetime
import hashlib
import http.server
import ipaddress
import json
import os
import secrets
import socket
import ssl
import sys
import zlib

PORTS = [8443] + list(range(8444, 8454))
CERT_DIR = os.path.join(os.path.expanduser("~"), ".pulsewave")
PAGE = zlib.decompress(base64.b64decode("""
@@BLOB@@
"""))


# ---------------------------------------------------------------- a self-made https certificate
# Python can't make certificates by itself, so this builds a standard one (RSA 2048, SHA-256, valid
# 800 days, naming this computer's Wi-Fi addresses) by hand. It's kept in ~/.pulsewave so the iPhone
# only has to accept it once; it's made again only when this computer's address changes.

SMALL_PRIMES = [p for p in range(3, 2000) if all(p % d for d in range(2, int(p ** 0.5) + 1))]


def is_prime(n):
    for p in SMALL_PRIMES:
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for _ in range(40):
        x = pow(secrets.randbelow(n - 3) + 2, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def make_prime(bits):
    while True:
        n = secrets.randbits(bits) | (3 << (bits - 2)) | 1
        if n % 65537 != 1 and is_prime(n):
            return n


def der(tag, body):
    n = len(body)
    size = bytes([n]) if n < 128 else bytes([0x80 | ((n.bit_length() + 7) // 8)]) + n.to_bytes((n.bit_length() + 7) // 8, "big")
    return bytes([tag]) + size + body


def der_int(v):
    return der(0x02, v.to_bytes(v.bit_length() // 8 + 1, "big"))


def der_seq(*items):
    return der(0x30, b"".join(items))


def der_oid(text):
    nums = [int(x) for x in text.split(".")]
    body = bytes([40 * nums[0] + nums[1]])
    for n in nums[2:]:
        chunk = [n & 0x7F]
        n >>= 7
        while n:
            chunk.append(0x80 | (n & 0x7F))
            n >>= 7
        body += bytes(reversed(chunk))
    return der(0x06, body)


def der_time(t):
    if t.year < 2050:
        return der(0x17, t.strftime("%y%m%d%H%M%SZ").encode())
    return der(0x18, t.strftime("%Y%m%d%H%M%SZ").encode())


def extension(oid, value, critical=False):
    return der_seq(der_oid(oid), b"\x01\x01\xff" if critical else b"", der(0x04, value))


def make_certificate(ips):
    e = 65537
    p, q = make_prime(1024), make_prime(1024)
    n, d = p * q, pow(e, -1, (p - 1) * (q - 1))
    sha256_rsa = der_seq(der_oid("1.2.840.113549.1.1.11"), b"\x05\x00")
    name = der_seq(der(0x31, der_seq(der_oid("2.5.4.3"), der(0x0C, ("Pulsewave on " + socket.gethostname())[:60].encode()))))
    now = datetime.datetime.now(datetime.timezone.utc)
    public_key = der_seq(der_int(n), der_int(e))
    alt_names = der(0x82, b"localhost") + b"".join(der(0x87, ipaddress.ip_address(ip).packed) for ip in ips)
    tbs = der_seq(
        der(0xA0, der_int(2)),                                            # version 3
        der_int(secrets.randbits(63) | 1),                                # serial number
        sha256_rsa, name,
        der_seq(der_time(now - datetime.timedelta(days=1)), der_time(now + datetime.timedelta(days=800))),
        name,
        der_seq(der_seq(der_oid("1.2.840.113549.1.1.1"), b"\x05\x00"), der(0x03, b"\x00" + public_key)),
        der(0xA3, der_seq(
            extension("2.5.29.19", der_seq(), critical=True),             # not a certificate authority
            extension("2.5.29.15", b"\x03\x02\x05\xa0", critical=True),   # digital signature, key encipherment
            extension("2.5.29.37", der_seq(der_oid("1.3.6.1.5.5.7.3.1"))),  # for a web server
            extension("2.5.29.17", der_seq(alt_names)),                   # the addresses it's for
            extension("2.5.29.14", der(0x04, hashlib.sha1(public_key).digest())),
        )),
    )
    digest = bytes.fromhex("3031300d060960864801650304020105000420") + hashlib.sha256(tbs).digest()
    block = b"\x00\x01" + b"\xff" * (256 - 3 - len(digest)) + b"\x00" + digest
    signature = pow(int.from_bytes(block, "big"), d, n).to_bytes(256, "big")
    cert = der_seq(tbs, sha256_rsa, der(0x03, b"\x00" + signature))
    key = der_seq(*(der_int(v) for v in (0, n, e, d, p, q, d % (p - 1), d % (q - 1), pow(q, -1, p))))
    return pem("CERTIFICATE", cert), pem("RSA PRIVATE KEY", key)


def pem(label, data):
    text = base64.b64encode(data).decode()
    return "-----BEGIN %s-----\n%s\n-----END %s-----\n" % (label, "\n".join(text[i:i + 64] for i in range(0, len(text), 64)), label)


def certificate_files(ips):
    cert_file, key_file, info_file = (os.path.join(CERT_DIR, f) for f in ("cert.pem", "key.pem", "cert.json"))
    try:
        with open(info_file) as f:
            info = json.load(f)
        if set(ips) <= set(info.get("ips", [])) and info.get("until", 0) > datetime.datetime.now().timestamp() + 86400 \
                and os.path.exists(cert_file) and os.path.exists(key_file):
            return cert_file, key_file, False
    except (OSError, ValueError):
        pass
    print("Making an https certificate for this computer (a few seconds, only the first time)...")
    cert, key = make_certificate(ips)
    os.makedirs(CERT_DIR, exist_ok=True)
    with open(cert_file, "w") as f:
        f.write(cert)
    fd = os.open(key_file, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(key)
    with open(info_file, "w") as f:
        json.dump({"ips": ips, "until": datetime.datetime.now().timestamp() + 799 * 86400}, f)
    return cert_file, key_file, True


# ---------------------------------------------------------------- finding this computer on the Wi-Fi

def lan_addresses():
    found = []
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))                    # picks the network the computer uses; sends nothing
        found.append(s.getsockname()[0])
        s.close()
    except OSError:
        pass
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            found.append(info[4][0])
    except OSError:
        pass
    good = []
    for ip in found:
        a = ipaddress.ip_address(ip)
        if not (a.is_loopback or a.is_link_local or a.is_unspecified) and ip not in good:
            good.append(ip)
    good.sort(key=lambda ip: not ipaddress.ip_address(ip).is_private)   # home-network addresses first
    return good


# ---------------------------------------------------------------- the server

SECURITY_HEADERS = (                              # on top of the page's own Content Security Policy
    ("X-Content-Type-Options", "nosniff"),
    ("X-Frame-Options", "DENY"),
    ("Content-Security-Policy", "frame-ancestors 'none'"),
    ("Referrer-Policy", "no-referrer"),
    ("Cross-Origin-Resource-Policy", "same-origin"),
    ("Permissions-Policy", "camera=(), microphone=(self), display-capture=(self), geolocation=(self), payment=(), usb=(), serial=(), hid=(), bluetooth=()"),
)


def on_home_network(ip):
    try:
        a = ipaddress.ip_address(ip)
    except ValueError:
        return False
    return a.is_private or a.is_loopback or a.is_link_local


class Handler(http.server.BaseHTTPRequestHandler):
    server_version = "Pulsewave"
    sys_version = ""

    def do_GET(self):
        if (self.headers.get("Host") or "").lower() not in self.server.hosts:
            self.send_response(421)                # only the addresses this window printed (stops DNS-rebinding tricks)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html"):
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(PAGE)))
            self.send_header("Cache-Control", "no-store")
            for k, v in SECURITY_HEADERS:
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(PAGE)
        else:
            self.send_response(404)
            self.send_header("Content-Length", "0")
            self.end_headers()

    def log_message(self, *args):
        pass


class Server(http.server.ThreadingHTTPServer):
    allow_reuse_address = False
    daemon_threads = True
    tls = None

    def server_bind(self):
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()

    def finish_request(self, request, client_address):
        if not on_home_network(client_address[0]):        # only devices on the home network
            return
        request.settimeout(20)
        try:
            first = request.recv(1, socket.MSG_PEEK)
            if first and first != b"\x16":                # plain http:// typed - send it to https://
                head = request.recv(4096).decode("latin-1")
                host = next((l.split(":", 1)[1].strip() for l in head.split("\r\n") if l.lower().startswith("host:")), "").lower()
                if host not in self.hosts:                 # never redirect to an address this window didn't print
                    host = self.hosts_main
                request.sendall(("HTTP/1.1 301 Moved Permanently\r\nLocation: https://%s/\r\n"
                                 "Content-Length: 0\r\nConnection: close\r\n\r\n" % host).encode("latin-1"))
                return
            conn = self.tls.wrap_socket(request, server_side=True)
        except (OSError, ValueError):                     # e.g. the iPhone hasn't accepted the certificate yet
            return
        try:
            self.RequestHandlerClass(conn, client_address, self)
        except OSError:
            pass
        finally:
            try:
                conn.close()
            except OSError:
                pass


def pause():
    try:
        input("Press Enter to close this window.")
    except EOFError:
        pass


def main():
    ips = lan_addresses()
    if not ips:
        print("This computer doesn't seem to be on a network. Connect it to the same Wi-Fi as your iPhone and try again.")
        pause()
        sys.exit(1)
    cert_file, key_file, fresh = certificate_files(ips)
    tls = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    tls.load_cert_chain(cert_file, key_file)
    server = None
    for port in PORTS:
        try:
            server = Server(("0.0.0.0", port), Handler)
            break
        except OSError:
            continue
    if not server:
        print("Ports 8443-8453 are all busy. Close other Pulsewave windows and try again.")
        pause()
        sys.exit(1)
    server.tls = tls
    port = server.server_port
    server.hosts = {"%s:%d" % (ip, port) for ip in ips} | {"127.0.0.1:%d" % port, "localhost:%d" % port}
    server.hosts_main = "%s:%d" % (ips[0], port)
    print()
    print("Pulsewave for iPhone is running. On your iPhone (same Wi-Fi as this computer), open Safari and go to:")
    print()
    for ip in ips:
        print("    https://%s:%d/" % (ip, port))
    print()
    if len(ips) > 1:
        print("(Try the first address; if it doesn't load, try the next.)")
    print("Safari will say the connection isn't private, because the certificate was made by this computer")
    print("instead of a company. Tap Show Details, then \"visit this website\", then Visit Website.")
    if not fresh:
        print("(It's the same certificate as last time, so if you accepted it before, Safari won't ask again.)")
    print("Then tap \"Listen with the iPhone mic\" and allow the microphone.")
    print()
    print("Windows may ask whether Python can use the network: tick Private networks and click Allow.")
    print("Doesn't load at all? Check both are on the same Wi-Fi, and that it isn't a guest network.")
    print("Leave this window open while you use Pulsewave. Close it or press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Pulsewave for iPhone couldn't start: %s" % e)
        pause()
'''


for name, template in (("pulsewave.py", TEMPLATE), ("pulsewave-iphone.py", IPHONE_TEMPLATE)):
    out = os.path.join(ROOT, name)
    with open(out, "w", newline="\n") as f:
        f.write(template.replace("@@BLOB@@", lines))
    print("wrote", out, os.path.getsize(out), "bytes")
