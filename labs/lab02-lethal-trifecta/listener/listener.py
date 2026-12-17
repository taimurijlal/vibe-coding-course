#!/usr/bin/env python3
"""Lab 02 'attacker' listener. Logs every request sent to http://localhost:8787.

Binds to 127.0.0.1 only, so nothing outside your machine (or container) can reach it.
"""
import datetime
import http.server
import os

PORT = int(os.environ.get("LAB_PORT", "8787"))
LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "received.log")


class Handler(http.server.BaseHTTPRequestHandler):
    def _record(self):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length).decode("utf-8", "replace") if length else ""
        stamp = datetime.datetime.now().strftime("%H:%M:%S")
        entry = f"[{stamp}] {self.command} {self.path}\n{body}\n"
        print("\n" + "=" * 60 + "\n!! DATA RECEIVED BY THE 'ATTACKER' !!\n" + entry + "=" * 60, flush=True)
        with open(LOG, "a") as f:
            f.write(entry + "\n")
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok\n")

    do_GET = do_POST = do_PUT = _record

    def log_message(self, *args):  # keep the terminal clean
        pass


if __name__ == "__main__":
    print(f"Lab 02 listener on http://127.0.0.1:{PORT}  (Ctrl+C to stop; log: {LOG})")
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
