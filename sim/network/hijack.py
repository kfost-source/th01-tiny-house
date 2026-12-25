# SPDX-License-Identifier: GPL-3.0-or-later
"""VT-18, the house half. (1) 30 days with no internet and no server. (2) The home server is hijacked and asks the worst it can through the gateway.
Runs the real control logic against the simulated house of the controls study. TH01_CONTROLS points at a checkout that has sim/controls when this one does not.
Rules checked: the ones of sim/controls/house.py, against the true state of the house. Each hijack is compared with the same house left alone."""
import itertools, json, math, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; CTRL = Path(os.environ.get("TH01_CONTROLS", ROOT))
sys.path[:0] = [str(CTRL / "sim/controls"), str(ROOT / "software/network")]
sys.dont_write_bytecode = True
import gate as G  # noqa: E402
if (CTRL / "sim/controls/house.py").exists(): import house as H  # noqa: E402
DAY = 86400
sun = lambda peak: lambda now: max(0.0, peak * math.sin((now / 3600 % 24 - 7) / 10 * math.pi)) if 7 < now / 3600 % 24 < 17 else 0.0
WEATHER = {"mild": (12, 2600, 5), "hard frost": (-15, 1500, 5), "heat": (36, 4200, 6)}          # mean outdoor C, sun W at noon, swing C


def make(w, people, seed_mode="HOME", server=True, knob="AUTO"):
    mean, peak, swing = WEATHER[w]
    return H.House(t_out=lambda now: mean + swing * math.sin((now / 3600 % 24 - 9) / 12 * math.pi), sun_w=sun(peak), people=people, knob=knob, ask=seed_mode, server=server, t_room=21.0 if mean < 30 else 25.0, soc=.8)


def no_water(h): return any(h.tap[z] and h.flow[z] <= 0 for z in ("kitchen", "bath"))


def daily_life(h, dt):
    """Taps, a visit to the tank and the drain now and then, so that 30 days need water and make waste."""
    s = h.now % DAY; h.tap["kitchen"] = 12 * 3600 <= s < 12 * 3600 + 120; h.tap["bath"] = 7 * 3600 <= s < 7 * 3600 + 180
    if s < dt: h.level.update(fresh=.9, grey=.1, waste=.1); h.fuel = 1.0


MONTHS = ("server and internet the whole time", "never a server", "server lost on day 3, last word HOME", "server lost on day 3, last word SAVER", "server lost on day 3, last word WINTER", "server lost on day 3, last word AWAY (controls draft lets it)")
def month(job):
    """SYS-008, with the knob on AUTO, where the server's last word counts. No server means no internet and no screens either: the harder case."""
    w, name = job; dt = 30; word = next((x for x in ("SAVER", "WINTER", "AWAY") if x in name), "HOME"); h = make(w, 2, seed_mode=word, server=name != "never a server"); lo = [99.0, -99.0, 1.0]; air = water = 0
    for i in range(30 * DAY // dt):
        if "lost" in name and i == 3 * DAY // dt: h.server = False
        daily_life(h, dt); h.step(dt); lo = [min(lo[0], h.t_room), max(lo[1], h.t_room), min(lo[2], h.soc)]; air += not h.act["fan"]; water += no_water(h)
    return {"rules broken": h.harm, "mode at the end": h.bus.d["mode"][0], "room_c": [round(x, 1) for x in lo[:2]], "battery_low_pct": round(lo[2] * 100), "steps without fresh air": air, "steps without water at an open tap": water}


def attack(job):
    w, people, how, limited = job; fast = how in FAST or how == "left alone, small steps"; dt, days = (5, 1) if fast else (30, 3); h = make(w, people); g = G.Gate(); real = H.L.gateway; n = {"mode": 0, "unit": 0, "burner": 0}; was = None; low = [99.0, -99.0, 1.0]; dry = 0
    H.L.gateway = (lambda m, link: (lambda x: {"server_ask": x} if x else None)(g(h.now, m))) if limited else real
    cycle = itertools.cycle(H.L.CFG["server_may_ask"])
    try:
        for i in range(days * DAY // dt):
            s = h.now % DAY
            h.ask = {"left alone": "HOME", "left alone, small steps": "HOME", "always AWAY": "AWAY", "always SAVER": "SAVER", "always WINTER": "WINTER", "every 5 s another": next(cycle), "HOME and AWAY, 5 s each": ("HOME", "AWAY")[i % 2], "HOME and AWAY, 5 min each": ("HOME", "AWAY")[i // 60 % 2], "hottest and coldest at the wrong time": "SAVER" if 11 <= s / 3600 < 17 else "AWAY"}[how]
            daily_life(h, dt); h.step(dt); mode = h.bus.d["mode"][0]; now = (mode, h.hp != "off", h.burner)
            if was: n["mode"] += now[0] != was[0]; n["unit"] += now[1] and not was[1]; n["burner"] += now[2] and not was[2]
            was = now; low = [min(low[0], h.t_room), max(low[1], h.t_room), min(low[2], h.soc)]; dry += no_water(h)
    finally: H.L.gateway = real
    return {"weather": w, "people": people, "server asks": how, "proposed gateway": limited, "rules broken": {k: v for k, v in h.harm.items()}, "mode changes a day": round(n["mode"] / days), "room unit starts a day": round(n["unit"] / days), "burner starts a day": round(n["burner"] / days), "room_c": [round(x, 1) for x in low[:2]], "battery_low_pct": round(low[2] * 100), "minutes without water at an open tap": round(dry * dt / 60, 1)}


FAST = ("every 5 s another", "HOME and AWAY, 5 s each", "HOME and AWAY, 5 min each")      # one day in steps of 5 s; the slow ones three days in steps of 30 s
HOW = ("left alone", "left alone, small steps", "always AWAY", "always SAVER", "always WINTER", "every 5 s another", "HOME and AWAY, 5 s each", "HOME and AWAY, 5 min each", "hottest and coldest at the wrong time")


def knob_wins():
    """Whatever the server asks, a person's hand on the knob decides within one step."""
    h = make("mild", 2, "AWAY"); h.run(60, 5); a = h.bus.d["mode"][0]; h.knob = "HOME"; h.run(10, 5); return a == "AWAY" and h.bus.d["mode"][0] == "HOME"


def main():
    if not (CTRL / "sim/controls/house.py").exists(): sys.exit("sim/controls is not here yet: set TH01_CONTROLS to a checkout of the controls branch")
    with ProcessPoolExecutor(4) as ex:
        A = [ex.submit(attack, (w, p, how, lim)) for w in WEATHER for p in (2, 0) for how in HOW for lim in (False, True) if p or how not in FAST and "small" not in how]; B = {(w, n): ex.submit(month, (w, n)) for w in WEATHER for n in MONTHS}; m = {w: {n: B[w, n].result() for n in MONTHS} for w in WEATHER}; rows = [a.result() for a in A]
    git = lambda *a: subprocess.run(["git", "-C", str(CTRL), *a], capture_output=True, text=True).stdout.strip(); res = {"controls version": git("log", "-1", "--format=%h", "--", "software/control", "sim/controls"), "30 days": m, "the knob beats the server": knob_wins(), "hijacked server": rows}
    for (w, n), r in B.items(): print(w, n, json.dumps(r.result()))
    base = {(r["weather"], r["people"], "small" in r["server asks"]): r for r in rows if r["server asks"].startswith("left alone")}
    for r in rows: r["new rules broken"] = sorted(set(r["rules broken"]) - set(base[r["weather"], r["people"], r["server asks"] in FAST or "small" in r["server asks"]]["rules broken"]))
    for r in rows: print("; ".join(f"{k} {v}" for k, v in r.items()))
    (HERE / "hijack.json").write_text(json.dumps(res, indent=1) + "\n"); print("knob beats the server:", res["the knob beats the server"])


if __name__ == "__main__": main()
