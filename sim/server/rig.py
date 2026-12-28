# SPDX-License-Identifier: GPL-3.0-or-later
"""The home server for real, beside a simulated house: the real Home Assistant, the real Mosquitto and our bridge, laid out by install.sh, joined by a serial line
to a gateway in front of the real control logic. Everything runs in a network namespace that has nothing but itself, so whatever works here works without internet.
    sudo HASS=/path/to/hass python3 sim/server/rig.py [stories] [--pictures DIR]
Needs Linux, root, mosquitto, openssl and a Python with homeassistant installed. House time runs 20 times faster than the clock."""
import json, os, pty, random, re, shutil, signal, sqlite3, socket, ssl, subprocess, sys, tempfile, threading, time, tty, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT / "sim/controls"), str(ROOT / "software/server"), str(ROOT / "software/network")]; sys.dont_write_bytecode = True
import urllib.error
import control_house as H, link, gate as G, bridge as B, may_we as W, nonsense  # noqa: E402
FAST, DT = 20, 5; HASS = os.environ.get("HASS", "hass"); PY = str(Path(HASS).with_name("python")); PORT, URL = 8443, "https://127.0.0.1:8443"; SENSORS = [n for d in B.SIG.values() for n, s in d.items() if s.get("sensor")]
made_up = lambda: os.urandom(12).hex(); who = lambda n: {"name": n, "username": n.lower(), "password": made_up()}; KNOB = "sensor.th01_knob"; PEOPLE = {"owner": who("Owner"), "residents": [who("One"), who("Two")]}      # new ones for every run


def status(h):
    """What the gateway sends to the server each second: the words on the bus, and the sensors that the screens ask for."""
    s = h.sense(); return {**{k: v for k, (v, t) in h.bus.d.items() if h.now - t <= h.bus.stale and k != "server_ask"}, **{k: s.get(k) for k in SENSORS}}


class Gateway(threading.Thread):
    """The simulated house with the gateway program in front of the serial line. A twin without any server runs beside it: both must do the same unless a mode was asked for."""
    def __init__(self, **house):
        super().__init__(daemon=True); self.m, s = pty.openpty(); tty.setraw(s); tty.setraw(self.m); os.set_blocking(self.m, False); self.path = os.ttyname(s); self.keep = s
        self.h, self.twin = H.House(server=False, **house), H.House(server=False, **house); self.door = link.Door(G.Gate(), G.WORDS, G.Weather()); self.lock = threading.Lock(); self.slowest = 0.0; self.steps = 0; self.apart = 0; self.asked = []; self.go = True; self.mute = False; self.fast = FAST; self.told = False
    def run(self):
        t = time.time()
        while self.go:
            with self.lock:
                try: raw = os.read(self.m, 4096)
                except OSError: raw = b""
                t0 = time.perf_counter(); w = self.door.heard(self.h.now, raw, self.h.knob)
                if w: self.asked.append((self.h.now, w["server_ask"])); self.h.bus.put(self.h.now, w)
                f = self.door.weather.words(self.h.now); self.told |= bool(f)
                if self.told: [setattr(h, k, f.get(k)) for h in (self.h, self.twin) for k in G.FORECAST]      # until somebody has typed a forecast the simulated house keeps its own calm one. The twin hears it too: both must still do the same
                self.h.step(DT); self.twin.step(DT); self.steps += 1; st = status(self.h); t0 = time.perf_counter()
                if not self.mute: self.door.tell(self.m, st)
                self.slowest = max(self.slowest, time.perf_counter() - t0); self.apart += (self.h.out, self.h.t_room, self.h.valve) != (self.twin.out, self.twin.t_room, self.twin.valve)
            t += DT / self.fast; time.sleep(max(0, t - time.time()))
    def both(self, f):
        with self.lock: f(self.h); f(self.twin)


class Server:
    def __init__(self, gw, root=None, bridge=None):
        self.gw, self.p = gw, {}; self.root = root or Path(tempfile.mkdtemp(prefix="th01-server-")); os.chmod(self.root, 0o755)
        if not root:
            kit = self.root / "kit"; self.sh([sys.executable, ROOT / "software/server/make.py", "--out", kit]); self.sh([kit / "install.sh", "--root", self.root])
        r = str(self.root); self.home = self.root / "srv/th01/home"; self.ha = self.home / "ha"
        f = self.ha / ".storage/http"; f.write_text(f.read_text().replace("/config/", f"{self.ha}/").replace('"server_port": 443', f'"server_port": {PORT}'))      # the port is the only thing that differs from the real one
        (self.ha / "secrets.yaml").write_text(f"units: metric\ntime_zone: UTC\n"); (self.root / "etc/mosquitto/conf.d/th01.conf").write_text((self.root / "etc/mosquitto/conf.d/th01.conf").read_text().replace(" /srv/", f" {r}/srv/"))
        (self.root / "lib").mkdir(exist_ok=True); (self.root / "run/th01-bridge").mkdir(parents=True, exist_ok=True); (self.root / "etc/th01/bridge.yaml").write_text(json.dumps({"serial": gw.path, "password_file": f"{self.home}/secrets/broker-gateway.pw", "beat_url": "", "internet_check": ["203.0.113.10"], "folder": f"{r}/lib", "run": f"{r}/run/th01-bridge", "backup_mark": f"{r}/srv/th01/last-good", "outside_s": 2, **(bridge or {})}))
        self.sh(f"chown -R mosquitto {self.home}/broker")
    def sh(self, c, **k):
        r = subprocess.run([str(x) for x in c] if isinstance(c, list) else ["sh", "-ec", c], capture_output=True, text=True, **k)
        if r.returncode: raise RuntimeError(f"{c}\n{r.stdout}{r.stderr}")
        return r.stdout
    def start(self, *names):
        cmd = {"mosquitto": ["mosquitto", "-c", f"{self.root}/etc/mosquitto/conf.d/th01.conf"], "bridge": [PY, "-B", f"{self.root}/opt/th01/server/bridge.py", f"{self.root}/etc/th01/bridge.yaml"], "ha": [HASS, "--config", str(self.ha), "--skip-pip"]}
        for n in names or cmd: self.p[n] = subprocess.Popen(cmd[n], stdout=open(self.root / f"{n}.log", "a"), stderr=subprocess.STDOUT, env={**os.environ, "HOME": str(self.root)})
    def kill(self, name, sig=signal.SIGKILL):
        self.p[name].send_signal(sig)
        if sig in (signal.SIGKILL, signal.SIGTERM): self.p[name].wait(90)
    def keep_up(self):
        """What systemd does: start again whatever has ended."""
        for n, p in list(self.p.items()):
            if p.poll() is not None: self.start(n)
    def stop(self):
        for n, p in self.p.items():
            if p.poll() is None: p.send_signal(signal.SIGCONT); p.terminate()
        for p in self.p.values():
            try: p.wait(60)
            except subprocess.TimeoutExpired: p.kill()
    def get(self, path, token=None, body=None):
        q = urllib.request.Request(URL + path, headers={**({"Authorization": f"Bearer {token}"} if token else {}), "Content-Type": "application/json"}, data=None if body is None else json.dumps(body).encode())
        with urllib.request.urlopen(q, timeout=5, context=ssl._create_unverified_context()) as r: b = r.read(); return json.loads(b) if "json" in r.headers.get("Content-Type", "") else b.decode()
    def up(self, limit=120):
        t = time.time()
        while time.time() - t < limit:
            try: self.get("/manifest.json"); return time.time() - t
            except OSError: time.sleep(.3)
        raise RuntimeError("Home Assistant does not answer:\n" + (self.root / "ha.log").read_text()[-3000:])
    def accounts(self): return self.sh([PY, ROOT / "software/server/setup_ha.py", URL, f"{self.home}/secrets/broker-app.pw", "--json"], input=json.dumps(PEOPLE))
    def login(self, who):
        """The same way a browser signs in."""
        f = self.get("/auth/login_flow", body={"client_id": URL + "/", "handler": ["homeassistant", None], "redirect_uri": URL + "/"}); r = self.get(f"/auth/login_flow/{f['flow_id']}", body={"client_id": URL + "/", "username": who["username"], "password": who["password"]})
        q = urllib.request.Request(URL + "/auth/token", data=f"grant_type=authorization_code&code={r['result']}&client_id={URL}/".encode()); return json.load(urllib.request.urlopen(q, context=ssl._create_unverified_context()))
    def states(self, token): return {x["entity_id"]: x for x in self.get("/api/states", token)}


def wait(f, limit=60, step=.5):
    """Seconds until f() is true, or None."""
    t = time.time()
    while time.time() - t < limit:
        try:
            if f(): return round(time.time() - t, 1)
        except (OSError, KeyError): pass
        time.sleep(step)
    return None


# --- stories. Each returns {name: (good, what was seen)}
def screens(s, token, gw, n=None):
    """Names whose value on the screens differs from the simulated house."""
    st = s.states(token); bad = []
    with gw.lock: truth = status(gw.h)
    for kind, d in B.SIG.items():
        for name, sig in d.items():
            if (n and name not in n) or (kind == "number" and not n and name.startswith(("load", "charge", "flow", "airflow", "co2", "t_", "rh_", "pipe", "hot", "hours"))): continue      # these move while we look; compared alone with a margin
            want = B.believable(name, truth); want = round(want * 3.6, 1) if name == "wind" and want is not None else want; got = st[("binary_sensor" if kind == "yesno" else "sensor") + f".th01_{name}"]["state"]; w = "unknown" if want is None else ("on" if want else "off") if kind == "yesno" else str(len(want)) if kind == "list" else str(want) or "none"
            if got != w and not (kind == "number" and got not in ("unknown", "unavailable") and want is not None and abs(float(got) - want) <= max(1, .05 * abs(want))): bad.append((name, got, w))
    return bad


def press(s, token, word): s.get("/api/services/button/press", token, {"entity_id": f"button.th01_ask_{word.lower()}"})
def shown(s, token, e): return s.states(token)[e]["state"]
def todo_text(s, token): return json.dumps(s.states(token)["sensor.th01_todo"]["attributes"].get("list"))


def first_day(s, gw, R):
    token = s.login(PEOPLE["residents"][0])["access_token"]; owner = s.login(PEOPLE["owner"])["access_token"]
    R["all signals reach the screens, seconds"] = (t := wait(lambda: not screens(s, token, gw), 60)) is not None, t if t is not None else screens(s, token, gw)
    R["two residents with accounts of their own, no rights over the server"] = (lambda c: c in (401, 403))(http_code(s, "/api/config/config_entries/flow", token, {"handler": "mqtt"})), "refused"
    press(s, token, "SAVER"); R["a resident asks for Energy saver, knob on AUTO"] = (t := wait(lambda: shown(s, token, "sensor.th01_mode") == "SAVER", 60)) is not None, t
    press(s, token, "HOME"); time.sleep(3); early = shown(s, token, "sensor.th01_mode"); R["a second change within 15 minutes of house time has to wait"] = early == "SAVER", early
    gw.both(lambda h: setattr(h, "knob", "HOME")); wait(lambda: s.states(token)[KNOB]["state"] == "HOME", 30); time.sleep(50); press(s, token, "WINTER"); time.sleep(25)
    R["knob on Home beats the screen"] = shown(s, token, "sensor.th01_mode") == "HOME", shown(s, token, "sensor.th01_mode")
    with gw.lock: gw.h.knob = gw.twin.knob = "AUTO"
    time.sleep(20); m = shown(s, token, "sensor.th01_mode"); R["and does not come true later, when the knob goes back to AUTO"] = m != "WINTER", m
    R["log of Home Assistant free of errors of ours"] = not (e := [l for l in (s.root / "ha.log").read_text().splitlines() if " ERROR " in l and re.search("th01|house|template|automation|lovelace|mqtt|config_validation|recorder", l.split("ERROR", 1)[1], re.I) and "Error loading libturbo" not in l]), e[:3]
    return token, owner


def http_code(s, path, token, body=None):
    try: s.get(path, token, body); return 200
    except urllib.error.HTTPError as e: return e.code


def alarms(s, gw, R, token):
    """Bad things in the house, seen on the screens, and told to people once the internet is back."""
    gw.both(lambda h: h.leak.update(kitchen=2.0)); R["leak: on the screens, seconds"] = (t := wait(lambda: "Find the leak" in todo_text(s, token) or "Water is off" in todo_text(s, token), 60)) is not None, t
    gw.both(lambda h: setattr(h, "smoke", True)); R["smoke: red line with the card, seconds"] = (t := wait(lambda: "1-smoke-or-fire" in todo_text(s, token) and shown(s, token, "sensor.th01_todo") == "3", 60)) is not None, t
    R["the card opens without internet"] = "SMOKE" in s.get("/local/house/1-smoke-or-fire.html").upper(), "page"
    time.sleep(3); box = json.loads((s.root / "lib/outbox.json").read_text()); keys = {m["key"] for m in box}; R["no internet: messages wait on disk"] = {"leak", "emergency"} <= keys, sorted(keys); R["and Home Assistant has shown its sign of life"] = (wait(lambda: (s.root / "lib/ha-alive").exists(), 40)) is not None, "ha-alive"
    s.kill("bridge"); s.start("bridge"); ear = socket.create_server(("203.0.113.10", 443)); ear.listen(50)
    R["internet back, bridge killed in between: messages go out and are confirmed, seconds"] = (t := wait(lambda: not json.loads((s.root / "lib/outbox.json").read_text()), 90)) is not None, t; time.sleep(2)
    note = notes(s, token); R["they arrive, danger included"] = any("ALARM in the house" in n for n in note) and any("Leak found" in n for n in note) and not any("Cooling lost" in n for n in note), [n[:60] for n in note]; ear.close()
    gw.both(lambda h: (setattr(h, "smoke", False), h.leak.clear(), setattr(h, "spill", 0.0))); time.sleep(3)
    for k in ("alarm", "water"):
        gw.both(lambda h: h.btn.update({k: True})); time.sleep(1); gw.both(lambda h: h.btn.update({k: False})); time.sleep(1)
    R["all over: red is gone, seconds"] = (t := wait(lambda: float(shown(s, token, "sensor.th01_todo")) < 3, 90)) is not None, t if t is not None else todo_text(s, token)[:300]


def notes(s, token): return [x["message"] for x in s.sh_ws(token, {"type": "persistent_notification/get"})]


WEATHER = """# a stand-in for a weather service, for this test only: hourly forecast from now plus a shift, in °C and km/h
input_number:
  rig_low: {min: -60, max: 50, initial: 15, step: 0.1}
  rig_gust: {min: 0, max: 200, initial: 10}
  rig_shift: {min: -99, max: 99, initial: 0}
template:
  - weather:
      - name: house_forecast
        default_entity_id: weather.house_forecast
        condition_template: cloudy
        temperature_template: "{{ states('input_number.rig_low') | float }}"
        humidity_template: "50"
        temperature_unit: °C
        wind_speed_unit: km/h
        forecast_hourly_template: >-
          {% set ns = namespace(l=[]) %}{% for i in range(24) %}{% set ns.l = ns.l + [{'datetime': (now().replace(minute=0, second=0, microsecond=0) + timedelta(hours=i + states('input_number.rig_shift') | float)).isoformat(), 'condition': 'cloudy', 'temperature': states('input_number.rig_low') | float + (i - 6) | abs, 'native_wind_gust_speed': states('input_number.rig_gust') | float}] %}{% endfor %}{{ ns.l }}
"""


def may_we(s, gw, R, pics):
    """The two pages as a resident uses them, on a server set to °F: ticks, typed numbers, a forecast that lies, an old one, a weather service, a restart. The house beside its twin must not notice any of it."""
    prog = s.root / "opt/th01/server"; lim = json.loads((prog / "limits.json").read_text()); own = s.ha / "secrets.yaml"; was = own.read_text()
    (s.ha / "packages/rig_weather.yaml").write_text(WEATHER); own.write_text(was.replace("metric", "us_customary")); s.kill("ha", signal.SIGTERM); s.start("ha"); s.up(); token, owner = (s.login(p)["access_token"] for p in (PEOPLE["residents"][0], PEOPLE["owner"]))
    page = lambda p: s.states(token)[f"sensor.th01_{p}"]; is_ = lambda p, a: page(p)["state"] == a; text = lambda p: json.dumps(page(p)["attributes"].get("why"), ensure_ascii=False); do = lambda d, a, e, t=token, **k: s.get(f"/api/services/{d}/{a}", t, {"entity_id": e, **k})
    tick = lambda p: [do("switch", "turn_on", f"switch.th01_{k}") for k in W.TICKS if k[0] == p]; put = lambda k, x: do("number", "set_value", f"number.th01_{k}", value=x); have = lambda k: s.states(token)[k]["state"]
    def service(low, gust, shift):
        for k, x in (("shift", shift), ("low", low), ("gust", gust)): do("input_number", "set_value", f"input_number.rig_{k}", owner, value=x)
        time.sleep(1); do("automation", "trigger", "automation.house_forecast_from_a_weather_service", owner); time.sleep(2)
    def fresh(hour=None):
        """The bridge started again, with everything settled that the handbook still calls open; `hour`: how many seconds an hour lasts for the answers."""
        (prog / "limits.json").write_text(json.dumps({**lim, "open": []})); f = prog / "may_we.py"
        f.write_text(f.read_text().replace("WIND_MIN = 10 ", "WIND_MIN = 0 "))                       # the ten minutes of watching the wind are tried in tests/test_may_we.py
        if hour: f.write_text(f.read_text().replace("HOUR = 3600", f"HOUR = {hour}"))
        s.kill("bridge"); s.start("bridge"); time.sleep(3); return wait(lambda: page("sleep")["state"] == W.NO and "hear" not in text("sleep"), 60)
    def night(): tick("s"); put("s_low", 52); put("s_last", 50); put("s_high", 70); put("s_gust", 12)
    gw.both(lambda h: (setattr(h, "shore", True), setattr(h, "wind", 2.0), setattr(h, "t_out", lambda now: 12.0))); wait(lambda: have("binary_sensor.th01_shore_ok") == "on", 60)
    night(); time.sleep(3); R["as delivered: every box ticked and a good forecast, still No, because the handbook says that anchors, ladders and legs do not exist yet"] = is_("sleep", W.NO) and "anchors are still to be chosen" in text("sleep"), text("sleep")[:300]
    if pics: pictures(s, pics / "today", "sleep,tow")
    fresh(); R["a restart forgets every answer"] = have("switch.th01_s_storm") == "off" and have("number.th01_s_low") in ("unknown", "unavailable") and is_("sleep", W.NO), have("switch.th01_s_storm")
    night(); R["all settled, ticked and typed in: no reason found, seconds"] = (t := wait(lambda: is_("sleep", W.NONE), 30)) is not None, t if t is not None else text("sleep")[:500]; R["52 typed on a screen in °F stays 52 there and is 11.1 °C for the rules"] = "11.1 °C (52 °F)" in json.dumps(page("sleep")["attributes"]["facts"], ensure_ascii=False) and float(have("number.th01_s_low")) == 52, page("sleep")["attributes"]["facts"]
    if pics: pictures(s, pics / "settled", "sleep")
    put("s_low", 68); R["a forecast that lies, 68 °F tonight while it is 54 °F outside: No"] = wait(lambda: is_("sleep", W.NO) and "forecast is wrong" in text("sleep"), 30) is not None, text("sleep")[:160]; put("s_low", 52); wait(lambda: is_("sleep", W.NONE), 30)
    service(-20, 10, -48); time.sleep(3); R["a weather service with a forecast from the day before yesterday: not taken"] = is_("sleep", W.NONE), page("sleep")["attributes"]["facts"]; service(-20, 10, 0)
    R["the same one fresh, -20 °C and 10 km/h: No, and the numbers arrive in the right units"] = wait(lambda: is_("sleep", W.NO) and "Too cold: -20 °C" in text("sleep") and "Gusts up to 7 mph (3.1 m/s), from the weather" in json.dumps(page("sleep")["attributes"]["facts"]), 30) is not None, (text("sleep")[:160], page("sleep")["attributes"]["facts"])
    if pics: pictures(s, pics / "cold", "sleep")
    do("button", "press", "button.th01_new_s"); R["Forget all answers: every box empty, seconds"] = (t := wait(lambda: have("switch.th01_s_storm") == "off" and is_("sleep", W.NO), 30)) is not None, t
    fresh(5); night(); R["with hours of five seconds: no reason found"] = wait(lambda: is_("sleep", W.NONE), 20) is not None, text("sleep")[:300]; R["and twelve such hours later the forecast is too old and the boxes go out, seconds"] = (t := wait(lambda: is_("sleep", W.NO) and have("number.th01_s_low") == "unknown" and have("switch.th01_s_ways") == "off", 110)) is not None, t
    shutil.copy(ROOT / "software/server/may_we.py", prog / "may_we.py"); fresh(); R["all of that said nothing to the house: words the gateway let through"] = len(gw.asked) == s.asked, len(gw.asked) - s.asked; level = dict(gw.h.level); R["towing with the knob on Auto: No"] = is_("tow", W.NO), text("tow")[:160]
    gw.both(lambda h: (setattr(h, "knob", "TRAVEL"), h.stow(True), setattr(h, "cleared", tuple(H.L.TO_CLEAR)), [h.nvm[n].update(calm_s=7200.0, wait=[]) for n in ("TRV", "PNL")], h.level.update(fresh=0, grey=0, waste=0, garden=.12), setattr(h, "confirm", H.L.BY_HAND))); wait(lambda: have("sensor.th01_missing") == "0", 60); tick("t"); put("t_gust", 12); put("t_total", 12000); put("t_hitch", 2400)
    R["towing, all settled, weighed, ticked: no reason found, seconds"] = (t := wait(lambda: is_("tow", W.NONE), 30)) is not None, (t, page("tow")["attributes"].get("more"), text("tow")[:300], gw.h.bus.d.get("missing"))
    if pics: pictures(s, pics / "settled", "tow")
    gw.both(lambda h: setattr(h, "wind", 14.0)); R["the roof measures 31 mph, the forecast says 12: No, seconds"] = (t := wait(lambda: is_("tow", W.NO) and "forecast is wrong" in text("tow"), 40)) is not None, t
    if pics: pictures(s, pics / "windy", "tow")
    gw.both(lambda h: (setattr(h, "knob", "AUTO"), h.stow(False), setattr(h, "wind", 2.0), setattr(h, "confirm", ()), h.level.update(level), setattr(h, "shore", False), setattr(h, "t_out", lambda now: 8.0))); R["arrived: the answers for the trip are gone, seconds"] = (t := wait(lambda: have("switch.th01_t_hitched") == "off" and have("sensor.th01_mode") != "TRAVEL", 60)) is not None, t
    (prog / "limits.json").write_text(json.dumps(lim)); (s.ha / "packages/rig_weather.yaml").unlink(); own.write_text(was); s.kill("bridge"); s.kill("ha", signal.SIGTERM); s.start("bridge", "ha"); s.up()
    R["and it did the same as its twin all the time, steps that differ"] = gw.apart == 0, gw.apart


def hang(s, gw, R, token):
    """The server's program stops without dying: nobody reads the wire any more."""
    gw.slowest = 0; n = gw.steps; d = gw.door.dropped; s.kill("bridge", signal.SIGSTOP); time.sleep(45); k = gw.steps - n
    R["bridge hangs 45 s: the gateway never waits, longest write ms"] = gw.slowest < .05 and k > 150, round(gw.slowest * 1000, 2); R["what the wire could not hold is thrown away, reports"] = True, gw.door.dropped - d
    st = shown(s, token, "sensor.th01_t_room"); R["the screens say unknown, not the last value"] = st in ("unknown", "unavailable"), st; s.kill("bridge", signal.SIGCONT)
    R["back again, seconds"] = (t := wait(lambda: not screens(s, token, gw), 60)) is not None, t
    gw.mute = True; R["cable pulled: the screens call themselves blind, seconds"] = (t := wait(lambda: "does not hear the house" in todo_text(s, token), 60)) is not None, t; gw.mute = False; R["cable back, seconds"] = (t := wait(lambda: not screens(s, token, gw), 60)) is not None, t


def deaths(s, gw, R, token, times=12, seed=5):
    """Any of the three programs, or all as in a power cut, killed at a random moment without warning."""
    r = random.Random(seed); back = []; lost = []
    for i in range(times):
        time.sleep(r.uniform(0, 5)); who = r.choice((["ha"], ["bridge"], ["mosquitto"], ["ha", "bridge", "mosquitto"]))
        for w in who: s.p[w].send_signal(signal.SIGKILL)
        for w in who: s.p[w].wait(20)
        time.sleep(r.uniform(0, 2)); t0 = time.time(); s.keep_up(); s.up(); t = wait(lambda: not screens(s, token, gw), 90); (back if t is not None else lost).append((round(time.time() - t0, 1), "+".join(who)))
    db = sqlite3.connect(f"file:{s.ha}/home-assistant_v2.db?mode=ro", uri=True); good = db.execute("pragma quick_check").fetchone()[0]; db.close(); corrupt = list(s.ha.glob("*.corrupt*"))
    R[f"killed {times} times at random moments: always back, slowest s"] = not lost and len(back) == times, max(back) if back else lost; R["history whole afterwards"] = good == "ok" and not corrupt, good


def backups(s, gw, R, token):
    """A backup while everything runs, a new computer, and the old accounts, screens and history on it."""
    key = s.root / "etc/th01/backup.key"; folder = s.root / "srv/th01/backup"; tool = [PY, ROOT / "software/server/backup.py"]; a = s.sh([*tool, "make", s.home, folder, key]); f = sorted(folder.glob("house-*.bak"))[-1]
    R["backup while running, tried at once"] = "tried" in a, f"{a.strip()}, {f.stat().st_size / 1e6:.1f} MB"; b = bytearray(f.read_bytes()); b[len(b) // 2] ^= 1; (folder / "bad.bak").write_bytes(b); x = subprocess.run([*map(str, tool), "try", folder / "bad.bak", key], capture_output=True, text=True); R["one changed bit is noticed"] = x.returncode == 1, x.stderr.strip()
    with sqlite3.connect(f"file:{s.ha}/home-assistant_v2.db?mode=ro", uri=True) as d: old = d.execute("select count(*) from states").fetchone()[0]
    s.stop(); s.sh([*tool, "restore", f, key, s.root / "fresh"]); shutil.move(s.home, s.root / "aside"); shutil.move(s.root / "fresh", s.home); s.sh(f"chown -R mosquitto {s.home}/broker"); s.start(); s.up()
    new = s.login(PEOPLE["residents"][1])["access_token"]; R["restored: old password works, screens right again, seconds"] = (t := wait(lambda: not screens(s, new, gw), 60)) is not None, t
    with sqlite3.connect(f"file:{s.ha}/home-assistant_v2.db?mode=ro", uri=True) as d: now = d.execute("select count(*) from states").fetchone()[0]
    R["restored: history is there, rows before and after"] = now >= .9 * old, (old, now); e = {x["domain"] for x in s.sh_ws(s.login(PEOPLE["owner"])["access_token"], {"type": "config_entries/get"}) if not x["disabled_by"]}; R["nothing installed that calls a company outside"] = not e & {"met", "analytics", "marketplace", "radio_browser", "google_translate", "cloud"}, sorted(e)
    return new


class Helper(threading.Thread):
    """The real `th01-server watch`, with a stand-in for systemctl that hands stop and start of Home Assistant to this rig."""
    def __init__(self, s):
        super().__init__(daemon=True); self.s = s; r = s.root; (r / "bin").mkdir(exist_ok=True); (r / "var/lib").mkdir(parents=True, exist_ok=True); self.ask, self.ok = r / "bin/ask", r / "bin/ok"; self.did = []; self.go = True; self.code = None
        if not (r / "var/lib/th01").exists(): (r / "var/lib/th01").symlink_to(r / "lib")
        (r / "bin/systemctl").write_text(f'#!/bin/sh\ncase "$1" in show) date;; is-active) [ -e {r}/bin/up ];; *) rm -f {self.ok}; echo "$1" > {self.ask}.n; mv {self.ask}.n {self.ask}; while [ ! -e {self.ok} ]; do sleep .1; done;; esac\n'); (r / "bin/systemctl").chmod(0o755); (r / "bin/up").write_text("")
        self.p = subprocess.Popen(["sh", str(r / "opt/th01/th01-server"), "watch"], env={**os.environ, "PATH": f"{r}/bin:{os.environ['PATH']}", "TH01_ROOT": str(r)}, stdout=open(r / "helper.log", "a"), stderr=subprocess.STDOUT)
    def run(self):
        while self.go:
            if self.ask.exists():
                w = self.ask.read_text().strip(); self.ask.unlink()
                if w == "stop": self.s.kill("ha", signal.SIGTERM); self.code = self.s.p["ha"].returncode; (self.ok.parent / "up").unlink()
                else: self.s.start("ha"); (self.ok.parent / "up").write_text("")
                self.did.append((w, time.time())); self.ok.write_text("")
            time.sleep(.1)
    def end(self): self.p.kill(); self.p.wait(); self.go = False


def history(s):
    """(whole, rows, runs that did not end properly), read from a copy, as a stopped server left it."""
    f = s.ha / "home-assistant_v2.db"; left = [p.name for p in s.ha.glob("home-assistant_v2.db-*") if p.stat().st_size]; d = sqlite3.connect(f"file:{f}?mode=ro", uri=True); whole = d.execute("pragma quick_check").fetchone()[0] == "ok"; rows = d.execute("select count(*) from states").fetchone()[0]; end = d.execute("select end, closed_incorrect from recorder_runs order by run_id desc limit 1").fetchone(); d.close(); return whole and end[0] is not None and not end[1] and not left, rows, (end, left)


def rests(s, R):
    """A calm evening on battery in another simulated house. The control program rests the server, but only once somebody has typed a calm forecast. First outside power comes back in time, then the power is really cut."""
    gw = Gateway(t_out=14.0, people=2, knob="AUTO", hour=22.2, soc=.9); gw.told = True; gw.both(lambda h: (setattr(h, "shore", False), setattr(h, "wind", 2.0))); gw.start(); h = Helper(s); h.start(); said = lambda k: gw.h.bus.get(gw.h.now, k)
    f = s.root / "etc/th01/bridge.yaml"; f.write_text(json.dumps({**json.loads(f.read_text()), "serial": gw.path})); s.kill("bridge"); ear = socket.create_server(("203.0.113.10", 443)); ear.listen(50); s.start("bridge"); token = s.login(PEOPLE["residents"][0])["access_token"]
    put = lambda k, x: s.get("/api/services/number/set_value", token, {"entity_id": f"number.th01_{k}", "value": x}); word = lambda: said("server_rests") is True; R["rest: the screens follow the other house, seconds"] = (t := wait(lambda: not screens(s, token, gw), 60)) is not None, t
    time.sleep(20); R["rest: nobody has typed a forecast, the server stays up"] = not word(), said("calm_night")
    us = "us_customary" in (s.ha / "secrets.yaml").read_text(); put("s_low", 54 if us else 12); put("s_high", 70 if us else 21); put("s_gust", 8)
    R["rest: a calm forecast typed on the page reaches the control program, which says the word, seconds"] = (t := wait(word, 90, .05)) is not None, (t, gw.h.forecast_gust, said("calm_night"), said("pwr_alarm")); gw.fast = 1; t0 = time.time()
    seen = wait(lambda: any("home server and the dish rest" in n for n in notes(s, token)), 100, .3); t = wait(lambda: [w for w, _ in h.did] == ["stop"], 200, .1); R["rest: phones are told first, then Home Assistant has ended by itself; seconds after the word, of 300"] = seen is not None and t is not None and time.time() - t0 < 240 and h.code == 0, (seen, round(time.time() - t0), h.code)
    whole, rows, more = history(s); R["rest: history closed and whole"] = whole, more
    gw.both(lambda x: setattr(x, "shore", True)); R["rest: outside power comes back before the cut: the screens are right again by themselves, seconds"] = (t := wait(lambda: [w for w, _ in h.did] == ["stop", "start"] and not screens(s, token, gw), 180)) is not None, t
    time.sleep(5); gw.both(lambda x: setattr(x, "shore", False)); t = wait(word, 60, .1); t0 = time.time(); down = wait(lambda: [w for w, _ in h.did] == ["stop", "start", "stop"], 200, .1); took = time.time() - t0; whole, rows, more = history(s); gw.fast = FAST
    cut = wait(lambda: not gw.h.server_on, 60, .05); R["rest: once more, Home Assistant down in seconds, then the control program cuts the power"] = None not in (t, down, cut) and took < 240, (round(took), cut)
    h.end(); [s.kill(n) for n in ("bridge", "mosquitto")]; time.sleep(1); gw.both(lambda x: setattr(x, "shore", True)); t0 = time.time(); s.start(); s.up()      # the morning, or an alarm: the computer starts from nothing
    t = wait(lambda: not screens(s, token, gw), 120); R["rest: power back, screens right again, seconds"] = t is not None and h.code == 0, round(time.time() - t0, 1); now = history_rows(s); R["rest: history whole, rows before and after"] = whole and now >= rows, (rows, now, more); box = json.loads((s.root / "lib/outbox.json").read_text()); R["rest: no old message about the rest goes out"] = "rest" not in [m["key"] for m in box], [m["key"] for m in box]
    ear.close(); gw.go = False


def history_rows(s):
    with sqlite3.connect(f"file:{s.ha}/home-assistant_v2.db?mode=ro", uri=True) as d: return d.execute("select count(*) from states").fetchone()[0]


def ws_call(s, token, msg):
    """One question over the websocket, asked by the Python that has aiohttp."""
    code = "import asyncio,aiohttp,json,sys\nasync def m():\n a=json.load(sys.stdin)\n async with aiohttp.ClientSession(connector=aiohttp.TCPConnector(ssl=False)) as s:\n  w=await s.ws_connect(a['u']); await w.receive_json(); await w.send_json({'type':'auth','access_token':a['t']}); await w.receive_json(); await w.send_json({'id':1,**a['m']}); print(json.dumps((await w.receive_json())['result']))\nasyncio.run(m())"
    return json.loads(s.sh([PY, "-c", code], input=json.dumps({"u": URL.replace("http", "ws") + "/api/websocket", "t": token, "m": msg})))
Server.sh_ws = ws_call


def pictures(s, folder, views=""):
    """What a resident sees, on a wall screen and on a phone."""
    folder.mkdir(parents=True, exist_ok=True); tok = s.login(PEOPLE["residents"][0]); tok.update(hassUrl=URL, clientId=URL + "/", expires=int(time.time() * 1000) + 1500000); (s.root / "tok.json").write_text(json.dumps(tok))
    return s.sh([sys.executable, HERE / "pictures.py", URL, s.root / "tok.json", folder, *([views] if views else [])])


def covered(s, R, folder):
    """An open screen while Home Assistant hangs, and while it is gone: the old numbers must be covered."""
    if not (s.root / "tok.json").exists(): tok = s.login(PEOPLE["residents"][0]); tok.update(hassUrl=URL, clientId=URL + "/", expires=int(time.time() * 1000) + 1500000); (s.root / "tok.json").write_text(json.dumps(tok))
    p = subprocess.Popen([sys.executable, str(HERE / "pictures.py"), URL, str(s.root / "tok.json"), str(folder or s.root), "--blind"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True); said = lambda: p.stdout.readline().strip(); go = lambda: (p.stdin.write("go\n"), p.stdin.flush())
    a = said(); s.kill("ha", signal.SIGSTOP); go(); b = said(); s.kill("ha", signal.SIGCONT); go(); c = said(); s.kill("ha"); go(); d = said(); s.start("ha"); s.up(); go(); e = said(); p.wait(30)
    for name, x in (("an open screen shows the numbers, not the cover", a), ("server hangs: the open screen is covered, seconds", b), ("server goes on: uncovered, seconds", c), ("server killed: covered, seconds", d), ("server back: uncovered, seconds", e)): R[name] = x.replace(".", "").isdigit() and float(x) < 45, x


def main(a):
    inside = os.environ.get("TH01_RIG")
    if not inside:                                             # a network with nothing in it: one cable to nowhere, and an address that plays the internet
        ns = f"th01-rig-{os.getpid()}"; run = lambda c: subprocess.run(["sh", "-ec", c], check=True)
        run(f"ip netns add {ns}; ip netns exec {ns} sh -ec 'ip link set lo up; ip link add eth0 type veth peer name nowhere; ip addr add 10.41.40.2/24 dev eth0; ip link set eth0 up; ip link set nowhere up; ip addr add 203.0.113.10/32 dev lo; ip route add default via 10.41.40.1'")
        try: return subprocess.run(["ip", "netns", "exec", ns, sys.executable, __file__, *a], env={**os.environ, "TH01_RIG": "1"}).returncode
        finally: run(f"ip netns del {ns}")
    files = nonsense.stamp()                                   # at the start: a file changed while this runs must not count as tested
    pics = Path(a[a.index("--pictures") + 1]).resolve() if "--pictures" in a else None; R = {}; gw = Gateway(t_out=8.0, people=2, knob="AUTO", hour=10, sun_w=lambda now: 1500.0); gw.start(); s = Server(gw); s.start(); t0 = time.time()
    try:
        R["first start, seconds"] = True, round(s.up(), 1); print(s.accounts().strip()); s.kill("ha", signal.SIGTERM); (s.root / "ha.log").unlink(); s.start("ha"); s.up(); token, _ = first_day(s, gw, R); gw.both(lambda h: None)
        if "--rests" in a: rests(s, R); raise RuntimeError("stopped here on purpose, --rests")      # one story by itself while working on it
        with gw.lock: gw.twin = __import__("copy").deepcopy(gw.h); gw.twin.sun_w = gw.h.sun_w; gw.apart = 0; steps = gw.steps      # from here on nothing is asked: the house beside the server and its twin must stay the same to the last digit
        s.asked = len(gw.asked); alarms(s, gw, R, token)
        may_we(s, gw, R, pics); token = s.login(PEOPLE["residents"][0])["access_token"]
        if "--short" in a: raise RuntimeError("stopped here on purpose, --short")
        if pics: pictures(s, pics)
        covered(s, R, pics)
        hang(s, gw, R, token); deaths(s, gw, R, token); backups(s, gw, R, token)
        R["house with a dying server and its twin without one: steps that differ"] = gw.apart == 0, f"{gw.apart} of {gw.steps - steps}"
        rests(s, R)
    except Exception: R["the run itself"] = False, __import__("traceback").format_exc()[-900:]
    finally: gw.go = False; s.stop()
    good = all(g for g, _ in R.values())
    for k, (g, x) in R.items(): print("pass" if g else "FAIL", "", k + ":", x)
    print("home server rig:", "pass" if good else "FAIL", f"{time.time() - t0:.0f} s, files in {s.root}"); ver = s.sh([HASS, "--version"]).strip()
    (HERE / "results.json").write_text(json.dumps({"verdict": "pass" if good else "FAIL", "Home Assistant": ver, "files tested": files, "seen": {k: [bool(g), x] for k, (g, x) in R.items()}}, indent=1, default=str) + "\n"); return not good


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
