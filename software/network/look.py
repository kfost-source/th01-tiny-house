# SPDX-License-Identifier: GPL-3.0-or-later
"""The page for a phone far away. A program of its own on the home server, on a port of its own, because the login of the real screens cannot be trusted to be
"look only": the owner's account may do everything there. This one has no way to ask for anything: it answers GET / and nothing else, holds no password of
the message broker, and only reads a small file that the screens' program writes. The tunnel reaches this port and no other."""
import html, json, sys, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
SHOWN = {"mode": "Mode", "alarms": "Alarms", "t_room": "Room, °C", "t_out": "Outdoors, °C", "battery": "Battery, %", "fresh": "Fresh water, %", "waste": "Waste tank, %"}      # nothing about who is at home
OLD_S = 120


def page(state, now):
    """The words of the page. Unknown keys are left out; an old file is called old, so that a dead house does not look well."""
    age = now - state["at"] if isinstance(state.get("at"), (int, float)) else None; head = "No fresh report from the house" if age is None or not 0 <= age <= OLD_S else "The house, now"
    return f"<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width'><title>House</title><h1>{head}</h1><table>" + "".join(f"<tr><td>{t}<td>{html.escape(str(state.get(k, 'unknown')))[:200]}" for k, t in SHOWN.items()) + "</table>"


def handler(file, clock=time.time):
    class Look(BaseHTTPRequestHandler):
        server_version, sys_version, timeout = "look", "", 10
        def do_GET(self):
            if self.path != "/": return self.send_error(404)
            try: state = json.loads(Path(file).read_text(encoding="utf-8")); state = state if isinstance(state, dict) else {}
            except (OSError, ValueError): state = {}
            body = page(state, clock()).encode(); self.send_response(200)
            for k, v in (("Content-Type", "text/html; charset=utf-8"), ("Content-Length", str(len(body))), ("Cache-Control", "no-store"), ("Content-Security-Policy", "default-src 'none'")): self.send_header(k, v)
            self.end_headers(); self.wfile.write(body)
        def log_message(self, *a): pass
    return Look


if __name__ == "__main__": ThreadingHTTPServer((sys.argv[1], int(sys.argv[2])), handler(sys.argv[3])).serve_forever()
