# SPDX-License-Identifier: GPL-3.0-or-later
"""The page for a phone far away. A program of its own on the home server, on a port of its own, because the login of the real screens cannot be trusted to be
"look only": the owner's account may do everything there. This one has no way to ask for anything: it answers GET / and nothing else, holds no password of
the message broker, and only reads a small file that the screens' program writes; `at` in it is the time of the controllers' last report, not of the writing. The tunnel reaches this port and no other."""
import html, json, socket, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
SHOWN = {"mode": "Mode", "alarms": "Alarms", "t_room": "Room, °C", "t_out": "Outdoors, °C", "battery": "Battery, %", "fresh": "Fresh water, %", "waste": "Waste tank, %"}      # nothing about who is at home
OLD_S = 120


def page(state, now):
    """The words of the page. Unknown keys are left out. It says when the controllers last spoke, and an old report is called old, so that neither a dead house nor a page left open looks well."""
    at = state.get("at"); fresh = type(at) in (int, float) and 0 <= now - at <= OLD_S; when = time.strftime("%d %b, %H:%M:%S", time.localtime(at)) if type(at) in (int, float) and 0 < at <= now else "unknown"
    say = lambda v: html.escape(str(v)[:200]) if type(v) in (str, int, float, bool) else ", ".join(html.escape(x[:60]) for x in v[:12]) or "none" if type(v) is list and all(type(x) is str for x in v) else "unknown"
    return f"<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width'><meta http-equiv=refresh content=60><title>House</title><h1>{'The house' if fresh else 'No fresh report from the house'}</h1><p>Last report: {when}, house time<table>" + "".join(f"<tr><td>{t}<td>{say(state.get(k))}" for k, t in SHOWN.items()) + "</table>"


def handler(file, clock=time.time):
    class Look(BaseHTTPRequestHandler):
        server_version, sys_version, timeout = "look", "", 10
        def do_GET(self):
            if self.path != "/": return self.send_error(404)
            try: state = json.loads(Path(file).read_text(encoding="utf-8")); state = state if isinstance(state, dict) else {}
            except (OSError, ValueError, RecursionError): state = {}
            body = page(state, clock()).encode("utf-8", "replace"); self.send_response(200)
            for k, v in (("Content-Type", "text/html; charset=utf-8"), ("Content-Length", str(len(body))), ("Cache-Control", "no-store"), ("Content-Security-Policy", "default-src 'none'")): self.send_header(k, v)
            self.end_headers(); self.wfile.write(body)
        def log_message(self, *a): pass
    return Look


class Few(ThreadingHTTPServer):
    """At most eight callers at a time, ten seconds each, so that slow ones cannot fill the server."""
    def __init__(self, *a): self.room = threading.BoundedSemaphore(8); super().__init__(*a)
    def process_request(self, request, who):
        if self.room.acquire(blocking=False): super().process_request(request, who)
        else: self.shutdown_request(request)
    def process_request_thread(self, request, who):
        def cut():
            try: request.shutdown(socket.SHUT_RDWR)
            except OSError: pass
        t = threading.Timer(10, cut); t.daemon = True; t.start()
        try: super().process_request_thread(request, who)
        finally: t.cancel(); self.room.release()


if __name__ == "__main__": Few((sys.argv[1], int(sys.argv[2])), handler(sys.argv[3])).serve_forever()
