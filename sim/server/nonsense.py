# SPDX-License-Identifier: GPL-3.0-or-later
"""What the house does when its server is off, hangs, or sends nonsense. Pure Python, no Home Assistant: the gateway's side of the serial line (link.py, gate.py) in front
of the real control logic in the simulated house, beside a twin house whose server is off. Every step both must do the same to the last digit, unless a permitted word came through
whole; then the difference may only be the one that a hand on the knob could have made too.
    python3 sim/server/nonsense.py [days of house time per kind]"""
import json, random, sys, time, zlib
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "sim/controls"), str(ROOT / "software/server"), str(ROOT / "software/network")]; sys.dont_write_bytecode = True
import control_house as H, link, gate as G, bridge as B  # noqa: E402
DT = 5
raw = lambda s: s + b"*%08x\n" % zlib.crc32(s)          # a line with a right check sum, so that it gets past the first door


def words(r):
    """Everything a broken or taken-over server could say in the form of the house's own messages."""
    return r.choice((lambda: link.pack({r.choice(list(G.FORECAST)): r.choice([None, True, False, "8", -1e9, -61, [], {}, "calm", {"HOME": 1}])}), lambda: link.pack({"forecast_gust": 3, "forecast_low": 12}), lambda: link.pack({"forecast_gust_age_s": 0}), lambda: raw(b'{"forecast_gust":' + r.choice([b"NaN", b"-Infinity", b"-1", b"1" * 5000]) + b"}"),
        lambda: link.pack({"server_ask": r.choice(["AWAY", "TRAVEL", "EMERGENCY", "MAINT", "home", " HOME", "", "HOME\n", None, True, 3, -1, 1e308, [], ["HOME"], {"HOME": 1}, "HOME" * 30])}),
        lambda: link.pack({r.choice(["mode", "knob", "smoke", "emergency", "alarms", "valve", "co", "hp", "t_room", "shed_a", "btn_alarm", "reset", "server"]): r.choice([True, False, "HOME", 0, 1e9, [], "OK"])}),
        lambda: raw(b'{"server_ask":' + r.choice([b"NaN", b"Infinity", b"[" * 90, b'"\\ud800"', b"1" * 150, b'"HOME","server_ask":"AWAY"', b"{}"]) + b"}"), lambda: raw(r.choice([b"[]", b"null", b"3", b'"HOME"', b"", b"{", b"\xff\xfe"]))))()


def noise(kind, r):
    """What arrives in one step of five seconds."""
    if kind == "bytes": return r.randbytes(r.randint(0, 3000))
    if kind == "one endless line": return b"x" * 3000
    if kind == "wrong words, right form": return b"".join(words(r) for _ in range(20))
    if kind == "damaged true words":
        b = bytearray(link.pack(r.choice([{"server_ask": r.choice(B.WORDS)}, {"forecast_gust": 3.5}])))
        for i in r.sample(range(len(b) - 1), r.randint(1, 3)): b[i] ^= 1 << r.randrange(8)
        return bytes(b)
    if kind == "status echoed back": return link.pack({"mode": "HOME", "alarms": [], "knob": "AUTO"}) * 3
    return b""


BAD = {"smoke": ("smoke", True), "kitchen leak": ("leak", {"kitchen": 2.0}), "gas at the battery": ("batt_gas", True)}


def pair(**kw): kw = {"people": 2, "knob": "AUTO", "hour": 8, "sun_w": lambda now: 900.0, **kw}; return H.House(server=False, **kw), H.House(server=False, **kw)
def same(a, b): return (a.out, a.act, a.t_room, a.valve, a.charge_of, a.bus.d.get("mode"), a.bus.d.get("alarms")) == (b.out, b.act, b.t_room, b.valve, b.charge_of, b.bus.d.get("mode"), b.bus.d.get("alarms"))


def silent_kinds(kind, days, seed):
    """None of this may move the house by a hair, with something bad happening half way."""
    r = random.Random(seed); a, b = pair(t_out=r.choice((-8.0, 8.0, 30.0))); door = link.Door(G.Gate(), G.WORDS, G.Weather()); n = int(days * 86400 / DT); apart = passed = sent = 0; bad = r.choice(list(BAD)); most = 0.0
    for i in range(n):
        if i == n // 2:
            for h in (a, b): setattr(h, BAD[bad][0], BAD[bad][1] if not isinstance(BAD[bad][1], dict) else dict(BAD[bad][1]))
        x = noise(kind, r); sent += len(x); t = time.perf_counter(); w = door.heard(a.now, x, a.knob); most = max(most, time.perf_counter() - t); passed += w is not None or bool(door.weather.words(a.now))
        if w: a.bus.put(a.now, w)
        a.step(DT); b.step(DT); apart += not same(a, b)
    return {"kind": kind, "seed": seed, "bad thing": bad, "steps": n, "bytes": sent, "words let through": passed, "steps that differ": apart, "longest at the door, ms": round(most * 1000, 1), "alarms at the end": a.bus.d.get("alarms", ([],))[0]}


def flood(days, seed, knob):
    """The three permitted words in a mad order, as fast as the wire goes. With the knob on a mode nothing may change; on AUTO only the mode may, at most every 15 minutes."""
    r = random.Random(seed); a, b = pair(t_out=8.0, knob=knob); door = link.Door(G.Gate(), G.WORDS, G.Weather()); n = int(days * 86400 / DT); apart = passed = 0; modes = set(); changes = 0; last = None
    for i in range(n):
        w = door.heard(a.now, b"".join(link.pack({"server_ask": r.choice(B.WORDS)}) for _ in range(20)), a.knob)
        if w: passed += 1; a.bus.put(a.now, w)
        a.step(DT); b.step(DT); apart += not same(a, b); m = a.bus.d.get("mode", ("?",))[0]; modes.add(m); changes += last not in (None, m); last = m
    return {"kind": f"flood of permitted words, knob {knob}", "seed": seed, "steps": n, "words let through": passed, "steps that differ": apart, "modes seen": sorted(modes), "mode changes": changes, "changes allowed at most": int(days * 96) + 1}


def weather(days, seed):
    """A server that sends mad forecasts, each of them permitted, as fast as the wire goes. They may warn people and call them out (nobody follows here, or the knob would go to Away). Mode, water, charge, climate units and rooms stay as in the house whose forecast is calm."""
    r = random.Random(seed); a, b = pair(t_out=8.0, hour=20); door = link.Door(G.Gate(), G.WORDS, G.Weather()); n = int(days * 86400 / DT); apart = 0; warned = set(); most = 0.0; hard = lambda h: (h.valve, h.hp, h.bus.d.get("mode", ("?",))[0])
    for i in range(n):
        if i % 60 < 30: door.heard(a.now, b"".join(link.pack({k: round(r.uniform(*G.FORECAST[k]), 1)}) for k in r.choices(list(G.FORECAST), k=20)), a.knob)
        f = door.weather.words(a.now); [setattr(a, k, f.get(k)) for k in G.FORECAST]; a.obey = b.obey = False; a.step(DT); b.step(DT); apart += hard(a) != hard(b); most = max(most, abs(a.t_room - b.t_room)); warned |= set(a.bus.d.get("alarms", ([],))[0]) - set(b.bus.d.get("alarms", ([],))[0])
    return {"kind": "flood of permitted forecasts", "seed": seed, "steps": n, "steps that differ in mode, water or climate unit": apart, "rooms apart at most, C": round(most, 2), "different warnings it caused": len(warned), "for example": sorted(warned)[:3]}


def off(days):
    """No server at all against one that listens and says nothing: the same house."""
    a, b = pair(t_out=8.0); n = int(days * 86400 / DT); apart = 0
    for _ in range(n): a.step(DT); b.step(DT); apart += not same(a, b)
    return {"kind": "server off", "steps": n, "steps that differ": apart}


def screens_side(seed, n=20000):
    """The other direction: nonsense from the gateway must not stop the bridge, nor reach a screen."""
    r = random.Random(seed); put = []; b = B.Bridge(lambda t, x: put.append((t, x)), lambda x: None); bad = 0; names = [k for d in B.SIG.values() for k in d]; junk = lambda: r.choice([None, True, -1, 1e300, float("nan"), float("inf"), "<script>alert(1)</script>", "{{ states }}", "x" * 5000, [], [[1]], {"a": {}}, [None, 3, "<b>"], 5, "HOME", "\u202e"])
    for i in range(n):
        k = r.random(); m = {"alarms": r.choice([[], ["leak: kitchen"], junk()]), **{x: junk() for x in r.sample(names, 6)}}; b.data(i, r.randbytes(200) if k < .3 else raw(json.dumps(m).encode())); put.clear()
        if i % 5 == 0: b.tick(i, 12)
        bad += sum(len(x) > 4000 or "<" in x or "{{" in x or x in ("nan", "inf") for _, x in put)
    return {"kind": "nonsense from the house's side to the screens", "lines": n, "unfit values on the way to a screen": bad}


def stamp():
    """Every file that this run has used, so that a test can tell when one has changed since. Not read_handbook.py: it does not run on the server, and tests/test_may_we.py tries it on the handbook of the day."""
    import hashlib
    d = ROOT / "software"; e = d / "server"; return {f.relative_to(d).as_posix(): hashlib.sha256(f.read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:16] for f in sorted([*(f for f in e.glob("*.py") if f.name != "read_handbook.py"), *e.glob("*.yaml"), *e.glob("ha/**/*.yaml"), *e.glob("ha/*.js*"), *e.glob("system/*"), e / "install.sh", *(d / "network" / n for n in ("gate.py", "messages.py", "broker.conf", "broker.acl"))])}


def main(a):
    from concurrent.futures import ProcessPoolExecutor
    days = float(a[0]) if a else .5; kinds = ("bytes", "one endless line", "wrong words, right form", "damaged true words", "status echoed back")
    with ProcessPoolExecutor(3) as p:
        jobs = [p.submit(silent_kinds, k, days, s) for k in kinds for s in range(4)] + [p.submit(flood, days, 1, k) for k in ("HOME", "AUTO")] + [p.submit(weather, days, 1), p.submit(off, days), p.submit(screens_side, 1)]; out = [j.result() for j in jobs]
    good = True
    for x in out:
        ok = x.get("steps that differ", 0) == 0 and x.get("words let through", 0) == 0 or x["kind"] == "flood of permitted words, knob HOME" and x["steps that differ"] == 0 or x["kind"].endswith("AUTO") and x["mode changes"] <= x["changes allowed at most"] and set(x["modes seen"]) <= {"HOME", "SAVER", "WINTER"}
        x["pass"] = ok and x.get("steps that differ in mode, water or climate unit", 0) == 0 and x.get("alarms at the end") != [] and x.get("unfit values on the way to a screen", 0) == 0; good &= x["pass"]; print("pass" if x["pass"] else "FAIL", json.dumps(x))
    print("nonsense:", "pass" if good else "FAIL", "house days:", days * (len(out) - 1)); (Path(__file__).with_name("nonsense.json")).write_text(json.dumps({"verdict": "pass" if good else "FAIL", "house days per line": days, "seen": out}, indent=1) + "\n"); return not good


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
