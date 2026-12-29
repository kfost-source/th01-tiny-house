# SPDX-License-Identifier: GPL-3.0-or-later
"""Runs on the home server between the gateway's serial cable and the message broker. Tells the screens what the controllers report, and carries one of three
words and the forecast back. Nothing in the house waits for this program. It keeps the messages for people who are out until the internet is there, and sends the sign of life.
    python3 bridge.py /etc/th01/bridge.yaml"""
import json, os, re, socket, sys, threading, time, urllib.request
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "network")]
import limits, link, may_we as W, messages as M, todo as T  # noqa: E402
SIG = yaml.safe_load((HERE / "signals.yaml").read_text(encoding="utf-8"))
WORDS = ("HOME", "SAVER", "WINTER")
AGAIN_S, BLIND_S, OLD_S, AWAY_S = 15, 30, 40, 300                      # everything is told again this often; the screens call a value unknown after OLD_S without it
topic = lambda name: f"th01/{next(d[name]['area'] for d in SIG.values() if name in d)}/{name}"
TOLD_H = 14
REST_S, SAY_S, FLAG_S = 10, 90, 10      # the word "server_rests" must stand this long; the message to the phones gets this long at most; then the file `rest` is renewed this often. th01-server sees it within 10 s and stops Home Assistant, 90 s at most: 200 of the 300 s that the controllers leave (server_warn_s)
SLOW = {topic(n) for n in SIG["number"]}                   # readings only every AGAIN_S, or two months of history would fill the disk; alarms, words and yes or no at once


def believable(name, status):
    """One reading out of the controllers' report, checked and rounded, or None. Whatever is not on the list never gets this far."""
    kind = next(k for k, d in SIG.items() if name in d); s = SIG[kind][name]; a, _, b = s.get("word", name).partition("."); x = status.get(a); x = x.get(b) if b and isinstance(x, dict) else None if b else x
    if kind == "yesno": return x if type(x) is bool else None
    if kind == "word": return None if not isinstance(x, str) or ("words" in s and x not in s["words"]) else re.sub(r"[^\w ,.:;()%°-]", "", x)[:120]
    if kind == "list": return None if not isinstance(x, list) else [re.sub(r"[^\w ,.:;()%°/-]", "", str(i))[:700] for i in x[:40]]
    if type(x) not in (int, float): return None
    x *= s.get("scale", 1); lo, hi = s["range"]
    if not lo <= x <= hi: return None
    st = s["step"]; x = round(round(x / st) * st, 3); return int(x) if st >= 1 else x


def news(old, new):
    """Which fixed messages (software/network/messages.py) a change of the report is worth. Both are lists of alarm words."""
    fresh = [a for a in new.get("alarms") or [] if a not in (old.get("alarms") or [])]; has = lambda *w: any(x in a for a in fresh for x in w); out = []
    kinds = set(new.get("emergency") or []) - set(old.get("emergency") or [])
    if kinds - {"person"} or has("SMOKE AND", "NO FRESH AIR, BOTH FANS", "AIR IS USED UP", "GAS FANS AT THE CLIMATE UNITS ARE DEAD", "carbon monoxide at 9 ppm"): out.append("emergency")
    if "person" in kinds: out.append("person")                              # somebody inside needs help: the other message says do not go in
    if has("LEAVE TODAY", "COOLING LOST", "ROOM IS OVER", "the rooms are over", "NOT ENOUGH POWER TO COOL"): out.append("heat")
    if has("NO HEAT", "freezing and battery low", "HEATING IS OFF", "BATTERY NEARLY EMPTY", "HEAT WILL NOT LAST", "TOO COLD OUTSIDE", "THE ROOM UNIT IS OUT", "NOT WARM ENOUGH", "AND NOTHING HEATS"): out.append("cold")
    if has("leak: ", "DRINKING TANK", "water stopped by the panel"): out.append("leak")
    if has("salt in the drinking water", "ultraviolet light has failed", "Untreated water may have passed", "untreated water could pass"): out.append("water")
    go = ((T.LIMITS or {}).get("leave_gust") or {}).get("straps"); gust = lambda v: W.mph(v.get("wind") or 0) + 1      # card 8, with straps, so that nobody is called for every breeze; 1: half a step of the sensor, rounded up
    if go and gust(new) >= go > gust(old) or has("STRONG WIND", "A STRAP IS LOOSE"): out.append("storm")
    if has("outside power needed", "low: plug in", "GIVES LESS THAN", "gives less than"): out.append("battery")
    if has("waste tank"): out.append("waste")
    if has("PLANTS WITHOUT WATER"): out.append("dry")
    if has("is not answering"): out.append("silent")
    if old.get("mode") and new.get("mode") and old["mode"] != new["mode"]: out.append("mode")
    return out


def awake():
    """Seconds since the start, sleep included. Windows, where only the tests run, has no such clock by that name."""
    return time.clock_gettime(time.CLOCK_BOOTTIME) if hasattr(time, "CLOCK_BOOTTIME") else time.monotonic()


class Bridge:
    """All the thinking, without cable, broker or clock. `publish(topic, text)` and `write(bytes)` are given from outside."""
    def __init__(self, publish, write, box=None, folder=None, up=awake, run=None):
        self.last_mode = self.up_heard = None; self.up, self.said, self.gusts, self.limits = up, W.Said(), {}, limits.load()      # `up` only counts upwards: no wrong or set clock makes an old answer young
        self.publish, self.write, self.box, self.dir = publish, write, M.Outbox(box), folder; self.last_put = {}; self.ticked = -1e9; self.v = {}; self.heard = None; self.told = {}; self.last_all = -1e9; self.lines = link.Lines(link.FROM_HOUSE); self.blind = self.started = None; self.backup_days = None; self.sent = {}; self.alive = None; self.full = False; self.prev = -1e9; self.hour = self.rest_u = self.flag_u = self.told_rest = None; self.box.box = [m for m in self.box.box if m["key"] != "rest"]; self.sign = Path(run or folder) / "rest" if run or folder else None
        try: young = self.sign is not None and abs(time.time() - self.sign.stat().st_mtime) < 60
        except OSError: young = False
        if young: self.rest_u = self.told_rest = self.up() - REST_S - SAY_S      # only this program has started again in the middle of a rest: the phones know, Home Assistant is down, and stays so while the word stands
        else: self.wake()
    def save(self, name, obj):
        """Whole or not at all, also when the plug is pulled."""
        if not self.dir: return
        f = Path(self.dir) / name; t = f.with_suffix(".new")
        try:
            with open(t, "w", encoding="utf-8") as h: json.dump(obj, h); h.flush(); os.fsync(h.fileno())
            os.replace(t, f); self.full = False
        except OSError: self.full = True                                    # a full disk must not stop the screens
    def wake(self):
        """Takes the sign away, so that Home Assistant starts again."""
        self.rest_u = self.flag_u = None
        try: self.sign and self.sign.unlink(missing_ok=True)
        except OSError: pass                                                 # it grows old by itself
    def rest(self, now, blind):
        """The controllers cut the server's power a few minutes after they say `server_rests`. Until then the history has to be closed and on the disk. This program and the computer stay up and listen: when the word goes away first, all comes back by itself.
        Which alarm ends the rest is decided there alone: staying up against the word would only mean a cut in the middle of writing."""
        u = self.up(); v = self.v
        if blind or v.get("server_rests") is not True:
            if self.rest_u is not None: self.box.box = [m for m in self.box.box if m["key"] != "rest"]; self.save("outbox.json", self.box.box); self.wake()
            return
        if self.rest_u is None: self.rest_u = u
        since = u - self.rest_u
        if since < REST_S: return
        if self.flag_u is None and since < REST_S + SAY_S:
            if self.told_rest != self.rest_u: self.told_rest = self.rest_u; self.last_put.pop("rest", None); self.put(now, "rest")
            if self.box.box: return                                          # everything that waits goes out first
        if self.flag_u is None or u - self.flag_u >= FLAG_S:
            self.flag_u = u
            try: self.sign and self.sign.write_text(f"{now:.0f}")
            except OSError: self.flag_u = None
    def forecast(self):
        """What is known about tonight, for the controllers, the worst of all sources; None: untold. Only with a number that a person has typed: a weather service alone can make it worse, never good.
        The pages want a new answer after 8 hours, before anybody goes to bed. Here it counts until 9 in the morning, TOLD_H at most, or the panel would wake sleepers at 4 because of a missing forecast."""
        u = self.up(); bad = lambda k: (*self.said.d.get(k, ()), None, None, None)[2] if len(self.said.d.get(k, ())) > 2 else None; g = lambda k: self.said.d[k][0] if k in self.said.d and 0 <= self.said.age(u, k) <= TOLD_H else None; most = lambda f, *x: None if x[0] is None else round(f(y for y in x if y is not None), 2)
        roof = [x for k, x in self.gusts.items() if k > u // 60 - 60]; out = self.v.get("t_out"); gust = most(max, g("s_gust"), g("n_gust"), bad("s_gust"), *roof)      # a forecast that the house itself has proved wrong goes out as what the house has measured
        return {"forecast_low": most(min, g("s_low"), g("n_low"), out, bad("s_low")), "forecast_high": most(max, g("s_high"), out, bad("s_high")), "forecast_gust": None if gust is None else round(gust * .44704, 2)}
    def clock(self, now):
        """The clock was set back: old times count from now, or everything would wait until the clock has caught up."""
        if now < self.prev - 1:
            self.last_all = -1e9; self.last_put = {}; self.sent = {}; self.heard = self.heard and min(self.heard, now); self.started = self.started and min(self.started, now); self.alive = self.alive and min(self.alive, now)
        self.prev = now
    def put(self, now, key):
        """An alarm that comes and goes tells people once in half an hour, not a hundred times a day."""
        if 0 <= now - self.last_put.get(key, -1e9) < (300 if key in ("emergency", "person") else 1800): return
        self.last_put[key] = now; self.box.put(now, key); self.save("outbox.json", self.box.box)
    def data(self, now, raw):
        self.clock(now)
        for line in self.lines.feed(raw):
            m = link.unpack(line)
            if m is not None and isinstance(m.get("alarms"), list): self.report(now, m)       # a line without the panel's alarm list is no report
    def report(self, now, m):
        new = {n: believable(n, m) for d in SIG.values() for n in d}
        if self.v:
            for k in news(self.v, new): self.put(now, k)
        elif new.get("emergency") or any(T.rule(a)[0] == T.DANGER for a in new["alarms"] or []):   # just started, in the middle of something bad
            for k in news({}, new): self.put(now, k)
        if new["alarms"] is None: new["alarms"] = []
        u = self.up()
        if self.up_heard is not None and u - self.up_heard > AWAY_S: self.said.forget("s", "t", "n")      # nobody knows whether the house has moved meanwhile
        self.up_heard = u
        if new["mode"]:                                                      # another place, or another trip: what was told no longer counts
            if new["mode"] == "TRAVEL" != self.last_mode: self.said.forget("s", "n")
            if self.last_mode == "TRAVEL" != new["mode"]: self.said.forget("s", "t", "n")
            self.last_mode = new["mode"]
        if new["wind"] is not None: m = int(u // 60); self.gusts[m] = max(self.gusts.get(m, 0), W.mph(new["wind"] + SIG["number"]["wind"]["step"] / 2)); self.gusts = {k: g for k, g in self.gusts.items() if k > m - 60}      # the upper edge of the sensor's step
        self.said.seen(u, new["t_out"], None if new["wind"] is None else W.mph(new["wind"] + SIG["number"]["wind"]["step"] / 2)); self.v, self.heard = new, now
    def tick(self, now, hour):
        """Once a second."""
        back = now < self.ticked; self.ticked = now; self.clock(now); own = [(T.SOON, "The server's disk is full", "Messages and history may be lost. The house does not need them.")] if self.full else []
        self.started = now if self.started is None else self.started; silent = now - (self.heard if self.heard is not None else self.started); blind = self.heard is None or silent > BLIND_S
        if silent > BLIND_S and not self.blind: self.put(now, "bus")
        self.blind = silent > BLIND_S
        say = {} if blind or self.heard is None else {topic(n): x for n, x in self.v.items()}
        out = {t: "None" if x is None else ("ON" if x else "OFF") if type(x) is bool else str(len(x)) if isinstance(x, list) else str(x) or "none" for t, x in say.items()}
        for n in SIG["list"]:
            if topic(n) in say: out[topic(n) + "/words"] = json.dumps({"words": (self.v[n] or [])[:12]})
        try: do = T.todo(self.v, None if self.heard is None and silent <= BLIND_S else silent, self.backup_days, hour, own=own, straps=self.said.get(self.up(), "s_straps") is True)
        except Exception as e: do = [{"level": T.SOON, "title": f"This list has a fault ({type(e).__name__})", "do": "Read the panel by the door.", "card": ""}]
        out["th01/house/todo"] = json.dumps({"level": max([x["level"] for x in do], default=0), "count": len(do), "list": do}); out["th01/house/hears"] = "OFF" if blind else "ON"
        if self.hour is not None and W.MORNING <= hour and (self.hour < W.MORNING or hour < self.hour and not back): self.said.drop(*W.OVER)      # last night's forecast is over
        self.hour = hour; u = self.up()
        seen = [g for k, g in self.gusts.items() if k > u // 60 - 60]
        for page, x in W.both(self.v, self.said, u, self.limits, seen and (max(seen), len(seen)), blind, hour).items(): out[f"th01/house/{page}"] = json.dumps(x, ensure_ascii=False)
        for k in (*W.TICKS, *W.NUMBERS): out[f"th01/house/said/{k}"] = self.said.show(u, k)
        every = now - self.last_all >= AGAIN_S
        for t, x in out.items():
            if every or (t not in SLOW and self.told.get(t) != x): self.publish(t, x)
        self.told = out
        if self.heard is not None or silent > BLIND_S: self.rest(now, blind)
        if every:
            if not blind:
                for k, x in self.forecast().items(): self.write(link.pack({k: x}))
            self.last_all = now; v = self.v; soc = [v[k] for k in ("soc_shunt_a", "soc_bms_a", "soc_shunt_b", "soc_bms_b") if v.get(k) is not None]
            self.save("look.json", {"at": self.heard, "mode": v.get("mode"), "alarms": (v.get("alarms") or [])[:12], "t_room": v.get("t_room"), "t_out": v.get("t_out"), "battery": min(soc) if soc else None, "fresh": v.get("level_fresh"), "waste": v.get("level_waste")})
    def ask(self, word):
        """What Home Assistant may say: a person's wish for a mode (the gateway checks again, and a hand on the knob wins), "GOT leak" when that message has been handed on, "ALIVE" once a minute, and "SAY ..." when somebody answers a question on the pages Sleep and Tow, which stays in this program, but for the three numbers of the forecast: they go on to the controllers (forecast)."""
        now = time.time()
        if word == "ALIVE": self.alive = now; self.save("ha-alive", now); return True
        if word.startswith("GOT "):
            if word[4:] in self.sent: del self.sent[word[4:]]; self.box.box = [m for m in self.box.box if m["key"] != word[4:]]; self.save("outbox.json", self.box.box)
            return True
        if word.startswith("SAY "): return self.said.hear(self.up(), word)
        if word in WORDS: self.write(link.pack({"server_ask": word})); return True
        return False
    def deliver(self, now, ready):
        """Hands waiting messages to Home Assistant, danger first, and again after a minute until it says GOT. `ready()` is true when the way to the phones is open."""
        due = [m for m in sorted(self.box.box, key=lambda m: (-M.TEXT[m["key"]][0], m["at"])) if not 0 <= now - self.sent.get(m["key"], -1e9) < 60]
        if due and ready():
            for m in due: self.sent[m["key"]] = now; M.Outbox([dict(m)]).send(now, lambda level, text: self.publish("th01/house/message", json.dumps({"key": m["key"], "level": level, "text": text})) or True)
    def app(self, now): return self.alive is not None and now - self.alive < 150


def open_serial(path):
    import termios, tty
    fd = os.open(path, os.O_RDWR | os.O_NOCTTY | os.O_NONBLOCK); tty.setraw(fd); a = termios.tcgetattr(fd); a[4] = a[5] = termios.B115200; termios.tcsetattr(fd, termios.TCSANOW, a); return fd


def get(url, timeout=8):
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r: return r.status < 400
    except (OSError, ValueError): return False


def main(cfg):
    import paho.mqtt.client as mqtt, select, signal
    folder = Path(cfg.get("folder", "/var/lib/th01")); f = folder / "outbox.json"; lock = threading.RLock(); fd = [None]
    try: box = [m for m in json.loads(f.read_text()) if m.get("key") in M.TEXT and all(isinstance(m.get(k), (int, float)) for k in ("at", "last", "count"))]
    except (OSError, ValueError, AttributeError, TypeError): box = []
    def write(b):
        try:
            if fd[0] is not None: os.write(fd[0], b)
        except OSError: pass
    c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="th01-bridge"); c.username_pw_set("gateway", Path(cfg["password_file"]).read_text().strip()); c.will_set("th01/house/bridge", "offline", 1, True)
    b = Bridge(lambda t, x: c.publish(t, x, 1 if t.endswith("message") else 0) and None, write, box, folder, run=cfg.get("run", "/run/th01-bridge"))
    def joined(client, *a): client.subscribe("ask/mode"); client.publish("th01/house/bridge", "online", 1, True); b.last_all = -1e9
    def heard(client, u, m):
        if not m.retain:                                                     # a word left lying on the broker is nobody's wish
            with lock: b.ask(m.payload[:40].decode("ascii", "replace"))
    c.on_connect, c.on_message = joined, heard; c.reconnect_delay_set(1, 10); c.connect_async(cfg.get("broker", "127.0.0.1"), int(cfg.get("port", 1883)), 20); c.loop_start()
    def outside():
        """Slow things with the internet, in a thread of their own, so that a hanging line holds up nothing."""
        t_beat = -1e9
        while True:
            up = None
            if cfg.get("beat_url") and time.time() - t_beat >= M.BEAT_S and M.beat(time.time(), b.heard) and b.app(time.time()): up = get(cfg["beat_url"]); t_beat = time.time() if up else time.time() - M.BEAT_S + 60
            if b.box.box:
                look = cfg.get("internet_check") or []                            # empty, as delivered: the messages only go to the screens, so nothing is waited for
                if not look: up = True
                elif up is None: up = any(reach(h) for h in look)
                with lock: b.deliver(time.time(), lambda: up and b.app(time.time()) and c.is_connected())
            time.sleep(cfg.get("outside_s", 20))
    def reach(h):
        try: socket.create_connection((h, 443), 5).close(); return True
        except OSError: return False
    threading.Thread(target=outside, daemon=True).start(); signal.signal(signal.SIGTERM, lambda *a: sys.exit(0)); t0 = 0; mark = Path(cfg.get("backup_mark", "/srv/th01/last-good"))
    note = os.environ.get("NOTIFY_SOCKET"); sd = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) if note else None      # systemd restarts this program when it stops saying that it is alive
    tell = lambda x: sd.sendto(x, note.replace("@", "\0", 1) if note[0] == "@" else note) if sd else None
    tell(b"READY=1")
    while True:
        try:
            if fd[0] is None: fd[0] = open_serial(cfg["serial"])
            if select.select([fd[0]], [], [], .5)[0]:
                raw = os.read(fd[0], 65536)
                if not raw: raise OSError("cable gone")
                with lock: b.data(time.time(), raw)
        except OSError:
            if fd[0] is not None: os.close(fd[0])
            fd[0] = None; time.sleep(1)
        if time.time() - t0 >= 1 or time.time() < t0:
            t0 = time.time(); tell(b"WATCHDOG=1")
            try: b.backup_days = max(0, (t0 - mark.stat().st_mtime) / 86400)
            except OSError: b.backup_days = None
            with lock: b.tick(t0, time.localtime().tm_hour)


if __name__ == "__main__": main(yaml.safe_load(Path(sys.argv[1]).read_text(encoding="utf-8")))
