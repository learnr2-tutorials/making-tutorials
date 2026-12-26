#!/usr/bin/env python3
"""A private file drop for the machine where the tutorials run.

    python3 file_drop.py

GET /name reads ~/.check/name and POST /name writes it, on port 7447. It listens
on the local address only. In a Codespace, reach it through the forwarded port
and keep that port private. The encryption key is never served or overwritten.
"""
import http.server
import os

FOLDER = os.path.expanduser("~/.check")
PRIVATE = {"", "key"}


class Handler(http.server.BaseHTTPRequestHandler):
    def path_of(self):
        name = os.path.basename(self.path)
        return None if name in PRIVATE else os.path.join(FOLDER, name)

    def reply(self, body, status=200):
        self.send_response(status)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path_of()
        if path is None or not os.path.isfile(path):
            return self.reply(b"none", 404)
        with open(path, "rb") as f:
            self.reply(f.read())

    def do_POST(self):
        path = self.path_of()
        body = self.rfile.read(int(self.headers["Content-Length"]))
        if path is None:
            return self.reply(b"refused", 403)
        with open(path, "wb") as f:
            f.write(body)
        self.reply(b"saved")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    os.makedirs(FOLDER, exist_ok=True)
    http.server.ThreadingHTTPServer(("127.0.0.1", 7447), Handler).serve_forever()
