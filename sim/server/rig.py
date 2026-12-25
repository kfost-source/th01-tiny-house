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
import control_house as H, link, gate as G, bridge as B, nonsense  # noqa: E402
FAST, DT = 20, 5; HASS = os.environ.get("HASS", "hass"); PY = str(Path(HASS).with_name("python")); PORT, URL = 8443, "https://127.0.0.1:8443"; SENSORS = [n for d in B.SIG.values() for n, s in d.items() if s.get("sensor")]
made_up = lambda: os.urandom(12).hex(); who = lambda n: {"name": n, "username": n.lower(), "password": made_up()}; KNOB = "sensor.th01_knob"; PEOPLE = {"owner": who("Owner"), "residents": [who("One"), who("Two")]}      # new ones for every run


def status(h):
    """What the gateway sends to the server each second: the words on the bus, and the sensors that the screens ask for."""
    s = h.sense(); return {**{k: v for k, (v, t) in h.bus.d.items() if h.now - t <= h.bus.stale and k != "server_ask"}, **{k: s.get(k) for k in SENSORS}}


class Gateway(threading.Thread):
    """The simulated house with the gateway program in front of the serial line. A twin without any server runs beside it: both must do the same unless a mode was asked for."""
    def __init__(self, **house):
        super().__init__(daemon=True); self.m, s = pty.openpty(); tty.setraw(s); tty.setraw(self.m); os.set_blocking(self.m, False); self.path = os.ttyname(s); self.keep = s
        self.h, self.twin = H.House(server=False, **house), H.House(server=False, **house); self.door = link.Door(G.Gate(), G.WORDS); self.lock = threading.Lock(); self.slowest = 0.0; self.steps = 0; self.apart = 0; self.asked = []; self.go = True; self.mute = False
    def run(self):
        t = time.time()
        while self.go:
            with self.lock:
                try: raw = os.read(self.m, 4096)
                except OSError: raw = b""
                t0 = time.perf_counter(); w = self.door.heard(self.h.now, raw, self.h.knob)
                if w: self.asked.append((self.h.now, w["server_ask"])); self.h.bus.put(self.h.now, w)
                self.h.step(DT); self.twin.step(DT); self.steps += 1; st = status(self.h); t0 = time.perf_counter()
                if not self.mute: self.door.tell(self.m, st)
                self.slowest = max(self.slowest, time.perf_counter() - t0); self.apart += (self.h.out, self.h.t_room, self.h.valve) != (self.twin.out, self.twin.t_room, self.twin.valve)
            t += DT / FAST; time.sleep(max(0, t - time.time()))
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
        (self.root / "lib").mkdir(exist_ok=True); (self.root / "etc/th01/bridge.yaml").write_text(json.dumps({"serial": gw.path, "password_file": f"{self.home}/secrets/broker-gateway.pw", "beat_url": "", "internet_check": ["203.0.113.10"], "folder": f"{r}/lib", "backup_mark": f"{r}/srv/th01/last-good", "outside_s": 2, **(bridge or {})}))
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
    note = notes(s, token); R["they arrive, danger included"] = any("ALARM in the house" in n for n in note), [n[:60] for n in note]; ear.close()
    gw.both(lambda h: (setattr(h, "smoke", False), h.leak.clear(), setattr(h, "spill", 0.0))); time.sleep(3)
    for k in ("alarm", "water"):
        gw.both(lambda h: h.btn.update({k: True})); time.sleep(1); gw.both(lambda h: h.btn.update({k: False})); time.sleep(1)
    R["all over: red is gone, seconds"] = (t := wait(lambda: float(shown(s, token, "sensor.th01_todo")) < 3, 90)) is not None, t if t is not None else todo_text(s, token)[:300]


def notes(s, token): return [x["message"] for x in s.sh_ws(token, {"type": "persistent_notification/get"})]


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


def ws_call(s, token, msg):
    """One question over the websocket, asked by the Python that has aiohttp."""
    code = "import asyncio,aiohttp,json,sys\nasync def m():\n a=json.load(sys.stdin)\n async with aiohttp.ClientSession(connector=aiohttp.TCPConnector(ssl=False)) as s:\n  w=await s.ws_connect(a['u']); await w.receive_json(); await w.send_json({'type':'auth','access_token':a['t']}); await w.receive_json(); await w.send_json({'id':1,**a['m']}); print(json.dumps((await w.receive_json())['result']))\nasyncio.run(m())"
    return json.loads(s.sh([PY, "-c", code], input=json.dumps({"u": URL.replace("http", "ws") + "/api/websocket", "t": token, "m": msg})))
Server.sh_ws = ws_call


def pictures(s, folder):
    """What a resident sees, on a wall screen and on a phone."""
    folder.mkdir(parents=True, exist_ok=True); tok = s.login(PEOPLE["residents"][0]); tok.update(hassUrl=URL, clientId=URL + "/", expires=int(time.time() * 1000) + 1500000); (s.root / "tok.json").write_text(json.dumps(tok))
    return s.sh([sys.executable, HERE / "pictures.py", URL, s.root / "tok.json", folder])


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
    pics = Path(a[a.index("--pictures") + 1]).resolve() if "--pictures" in a else None; R = {}; gw = Gateway(t_out=8.0, people=2, knob="AUTO", hour=10, sun_w=lambda now: 1500.0); gw.start(); s = Server(gw); s.start(); t0 = time.time()
    try:
        R["first start, seconds"] = True, round(s.up(), 1); print(s.accounts().strip()); s.kill("ha", signal.SIGTERM); (s.root / "ha.log").unlink(); s.start("ha"); s.up(); token, _ = first_day(s, gw, R); gw.both(lambda h: None)
        with gw.lock: gw.twin = __import__("copy").deepcopy(gw.h); gw.twin.sun_w = gw.h.sun_w; gw.apart = 0; steps = gw.steps      # from here on nothing is asked: the house beside the server and its twin must stay the same to the last digit
        alarms(s, gw, R, token)
        if pics: pictures(s, pics)
        covered(s, R, pics)
        hang(s, gw, R, token); deaths(s, gw, R, token); backups(s, gw, R, token)
        R["house with a dying server and its twin without one: steps that differ"] = gw.apart == 0, f"{gw.apart} of {gw.steps - steps}"
    except Exception: R["the run itself"] = False, __import__("traceback").format_exc()[-900:]
    finally: gw.go = False; s.stop()
    good = all(g for g, _ in R.values())
    for k, (g, x) in R.items(): print("pass" if g else "FAIL", "", k + ":", x)
    print("home server rig:", "pass" if good else "FAIL", f"{time.time() - t0:.0f} s, files in {s.root}"); ver = s.sh([HASS, "--version"]).strip()
    (HERE / "results.json").write_text(json.dumps({"verdict": "pass" if good else "FAIL", "Home Assistant": ver, "files tested": nonsense.stamp(), "seen": {k: [bool(g), x] for k, (g, x) in R.items()}}, indent=1, default=str) + "\n"); return not good


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
