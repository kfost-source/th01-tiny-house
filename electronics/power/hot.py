# SPDX-License-Identifier: GPL-3.0-or-later
"""Strict saver mode in hot weather: how long does the battery keep one room unit and the fresh-air fan running?   python electronics/power/hot.py
Room unit kWh/day at the machine come from the climate thread (SIMULATED there, not yet reviewed). Everything else as in size.py."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import size as Z

COOL = {"Phoenix": (5.0, 9.5), "Atlanta": (2.6, 5.0)}      # kWh/day, room unit held at 28 C
STRETCH = {"Phoenix, darkest": ("Phoenix", 5.9, 5.0), "Phoenix, most cooling for its sun": ("Phoenix", 7.7, 9.2), "Phoenix, most cooling of all": ("Phoenix", 8.2, 9.6),
           "Atlanta, darkest": ("Atlanta", 3.3, 2.6), "Atlanta, most cooling for its sun": ("Atlanta", 5.1, 5.0), "Atlanta, most cooling of all": ("Atlanta", 7.2, 5.9)}      # sun kWh/m2/day flat, load kWh/day; climate thread, simulated, in review
ALARM = dict(watch_w=1.0, siren_w=6.0, siren_h=4, hours=96, wh=154, usable=.8, kg=1.6)      # ASSUMED: sensor, radio and 12.8 V 12 Ah lithium iron phosphate pack
ROOF = 6                                                    # panels; the house now plans six
USE = {"new battery": .8, "battery aged to 80%": .64}      # share of nominal down to 20% charge


def load_w(cool):                                           # W from the battery, both halves: strict mode, 15 L/s fan inside the essentials, room unit through its inverter
    e = Z.ess_half(); k = {a: v * 1000 / 24 / .93 for a, v in Z.SAVER_W["strict"].items()}
    a = e["A"] + k["server_and_radio"] + k["lights_devices"] / 2 + Z.INV["zero_w"] / 2 + cool * 1000 / 24 / .93; b = e["B"] + k["pumps"] + k["lights_devices"] / 2 + k["cooking"] + Z.INV["zero_w"] / 2
    return a, b


def dark(cool, use):
    """No solar at all, from full. alone: until half A, which feeds the room unit, reaches 20%. moved: the room unit is switched to the fuller half in time."""
    a, b = load_w(cool); cap = Z.B["packs"] * Z.B["pack_kwh"] * .98 * use * 1000
    return dict(alone_h=cap / 2 / a, moved_h=cap / (a + b))


def sunny(city, cool, use, share=1.0, months=(6, 7, 8), sun=None, alone=False):
    """Every 72-hour stretch of three summers, from full, hour by hour, both halves shared by hand, or alone: half A with its 2 roof and 4 ground panels, nobody helping. share: part of the solar that still works."""
    import numpy as np
    H, Y = Z.house(); f = Y[city, "full"]; eff = Z.P["power"]["solar_efficiency"]["value"]; roof = ROOF * Z.PV["w"] / 1000; ground = 8 * Z.PV["w"] / 1000
    pv = share * eff * (roof * f.flat.values + ground * f.tilt50.values) / 1000 * .98; mon = f.month.values; cap = Z.B["packs"] * Z.B["pack_kwh"] * use; ld = sum(load_w(cool)) / 1000 / .98
    ok = np.isin(mon, months); st = np.array([i for i in range(len(f) - 72) if ok[i] and ok[i + 72]]); x = np.full(len(st), cap); low = x.copy(); dead = np.full(len(st), 999.)
    if alone:
        pv = share * eff * Z.PV["w"] / 1000 * (2 * f.flat.values + 4 * f.tilt50.values) / 1000 * .98; cap = cap / 2; ld = load_w(cool)[0] / 1000 / .98; x = np.full(len(st), cap); low = x.copy()
    if sun:                                                 # only real stretches within 5% of this daily sun
        day = np.array([f.flat.values[i:i + 72].sum() for i in st]) / 3000; keep = abs(day / sun - 1) < .05; st, x, low, dead = st[keep], x[keep], low[keep], dead[keep]
    for h in range(72):
        x = np.minimum(cap, x + pv[st + h] - ld); low = np.minimum(low, x); dead = np.where((x <= 0) & (dead > 900), h + 1, dead)
    d3 = np.array([f.flat.values[i:i + 72].sum() for i in st]) / 3000
    return dict(stretches=len(st), darkest_flat_kwh_m2_day=d3.min(), darkest_solar_kwh_day=np.array([pv[i:i + 72].sum() for i in st]).min() / 3, load_kwh_day=ld * 24, pass_pct=100 * (dead > 900).mean(), shortest_h=min(dead.min(), 72), lowest_left_pct=100 * max(low.min(), 0) / cap)


def alarm():
    need = ALARM["watch_w"] * ALARM["hours"] + ALARM["siren_w"] * ALARM["siren_h"]
    return dict(need_wh=need, usable_wh=ALARM["wh"] * ALARM["usable"], ok=need <= ALARM["wh"] * ALARM["usable"])


if __name__ == "__main__":
    R = {"alarm battery": alarm()}; print(R)
    for n, (c, s, q) in STRETCH.items():
        x = R[n] = dict(load_w=sum(load_w(q)), no_sun={u: dark(q, k) for u, k in USE.items()}, solar={f"{u}, {w}": sunny(c, q, k, sh, sun=s) for u, k in USE.items() for w, sh in (("all solar", 1.), ("half solar", .5))} | {f"{u}, half A alone, {w}": sunny(c, q, k, sh, sun=s, alone=True) for u, k in USE.items() for w, sh in (("all solar", 1.), ("half solar", .5))})
        print(n, round(x["load_w"]), "W", {u: [round(float(v), 1) for v in d.values()] for u, d in x["no_sun"].items()}, {u: (d["stretches"], round(float(d["shortest_h"])), round(float(d["lowest_left_pct"]))) for u, d in x["solar"].items()})
    for c, r in COOL.items():
        for q in r:
            for u, k in USE.items():
                R[f"{c}, room unit {q} kWh/day, {u}"] = dict(load_w=sum(load_w(q)), no_sun=dark(q, k), all_solar=sunny(c, q, k), half_solar=sunny(c, q, k, .5))
    s = json.dumps(R, indent=1, default=lambda x: round(float(x), 2)); (Path(__file__).resolve().parent / "hot.json").write_text(s + "\n", encoding="utf-8")
    for n, x in R.items():
        if "all_solar" in x: print(n, "| load W", round(x["load_w"]), "|", {k: round(float(v), 1) for k, v in x["no_sun"].items()}, "\n   all", {k: round(float(v), 1) for k, v in x["all_solar"].items()}, "\n   half", {k: round(float(v), 1) for k, v in x["half_solar"].items()})
