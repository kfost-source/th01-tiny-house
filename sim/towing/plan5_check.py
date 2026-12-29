# SPDX-License-Identifier: GPL-3.0-or-later
"""Towing check of the house on the road, rerun of 2026-12-29: final frame with hangers and knees (gate2/hanger-reserve cb97d395), floor plan 5 with the folding steps lying inside, solar panels on the roof only, weights of the shared numbers' revision 34, axles 5.61 m behind the pin and 20 mm either way. Do the speed and wind tables of reports/gate-2/sway-88.md still stand, what must the hitch scale show, and is moving 40 kg to the rear good?
layout_plan5.csv: written by make_plan5.py. Other totals: every part scaled alike, so the balance stays. Light case: no belongings, no water, no channel water.
CALCULATED (hitch) and SIMULATED (3D model) from ASSUMED weights, places, tyres, springs and trucks.
Run with the toolset loaded:  python sim/towing/plan5_check.py [hitch|sway|water|tip|wind|bends] [rear40]     writes results/plan5_<name>[_rear40].{txt,json}; rear40: with the 40 kg moved"""
import csv, json, sys
import numpy as np
from scipy.optimize import brentq
from scipy.stats import qmc
import brake_turn as K, compare_cases as C, gooseneck as Q, layout_final as A, linear as L, run_all as R, side_wind as S, tipping as T, wind_steps as W
from hitch_window import wave
from loads import props
AX, PIN, NAME = 5.61, 2.437, S.NAME; LIGHT, HEAVY, WARN = 5100, 5670, 5951; SHOWN, TRUE, LOW, FLOOR = 1225, 1250, .18, 1070 * .98      # kg on the scale, true kg with 2% error, least true share
ROWS = [(r["budget_line"], r["item"], float(r["kg"]), r["room_x_mm"], float(r["y_mm"]), float(r["above_road_mm"]) / 1e3, float(r["length_mm"]) / 1e3) for r in csv.DictReader(open(A.HERE / "layout_plan5.csv", encoding="utf-8"))]
CARGO = sum(r[2] for r in ROWS if r[0] == "cargo"); OUT = lambda g, n: g in ("cargo", "water") or n.startswith(("Water left in channels", "Wet root media"))
REAR40 = "rear40" in sys.argv; TAIL = "_rear40" if REAR40 else ""      # interior's proposal of 2026-12-29: 40 kg from room x 1,500 to 4,300. ASSUMED at 1.3 m height, same side
OFF = sum(r[2] * (r[4] - 1073) for r in ROWS) / sum(r[2] for r in ROWS) / 1e3                                           # m, centre of mass beside the middle, minus: sun side


def items(kg=HEAVY, light=False, move=(), add=()):
    """move: (kg of belongings, m behind the pin, m high) taken evenly from where they ride. add: the same, brought aboard on top."""
    out = []
    for g, n, m, x, _, z, ln in ROWS:
        if light and OUT(g, n): continue
        x, ln = ("axle", ln) if x == "axle" else A.place(g, n, float(x) / 1e3 + PIN, ln)
        out.append((m, x, z, ln))
    k = kg / sum(i[0] for i in out); out = [(m * k, x, z, ln) for m, x, z, ln in out]; cargo = [(r[2], float(r[3]) / 1e3 + PIN, r[5], r[6]) for r in ROWS if r[0] == "cargo"]; tot = sum(c[0] for c in cargo)
    for q, x, z in move: out += [(-q * c[0] / tot, *c[1:]) for c in cargo] + [(q, x, z, .6)]
    if REAR40: out += [(-40, 1.5 + PIN, 1.3, .6), (40, 4.3 + PIN, 1.3, .6)]
    return out + [(q, x, z, .6) for q, x, z in add]


def at(kg, share, a=AX, light=False):
    """Weight slid from the middle of the lower floor to its rear or front wall until the hitch carries this share."""
    it = items(kg, light); w = A.REAR - .4 if share < props(it, a)["frac"] else A.F + .4; f = lambda m: props(it + [(-m, A.MID, 1.3, .8 * (A.REAR - A.F)), (m, w, 1.3, .6)], a); return f(brentq(lambda m: f(m)["frac"] - share, 0, 3000))


def save(n, out, res): (R.OUT / f"plan5_{n}{TAIL}.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (R.OUT / f"plan5_{n}{TAIL}.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n")
def top(v): assert all(x == x for x in v), "unread run"; return max(v)
def start(): A.use("short"); Q.air(A.REAR); return [], {}, []
def ax_cases(kg, light): return {f"{kg} kg, planned": (kg, None, AX), f"{kg} kg, 18% on the hitch": (kg, LOW, AX), f"{kg} kg, {TRUE} kg on the hitch": (kg, TRUE / kg, AX), **{f"{kg} kg, 18%, axles {a:.2f}": (kg, LOW, a) for a in (5.59, 5.63)}}


def hitch():
    out, res, _ = start(); say = lambda s: (print(s), out.append(s)); fr, bed = (A.F + .4, 1.3), (1.0, 2.3)
    say(f"List {sum(r[2] for r in ROWS):.0f} kg, centre of mass {abs(OFF) * 1e3:.0f} mm to the {'sun' if OFF < 0 else 'door'} side. The scale may show at most {SHOWN} kg and must show at least 18.8% of the house")
    for kg, li in ((LIGHT, True), (HEAVY, False), (WARN, False)):
        for a in (5.59, AX, 5.63): p = props(items(kg, li), a); res[f"{kg}|{a}"] = p; ms = [(r[2], r[4]) for r in ROWS if not (li and OUT(r[0], r[1]))]; off = sum(m * (y - 1073) for m, y in ms) / sum(m for m, _ in ms); res[f"{kg}|off_mm"] = off; say(f"{kg} kg, axles {a:.2f} m: {p['tongue']:.0f} kg = {p['frac']:.1%}, centre {p['x']:.3f} m behind the pin, {p['z']:.2f} m high, {abs(off):.0f} mm to the {'sun' if off < 0 else 'door'} side; the scale must show {.188 * kg:.0f} to {SHOWN} kg{'  OVER' if p['tongue'] > SHOWN else ''}")
    p = props(items(), AX)["tongue"]
    for n, k in (("25 kg of the belongings at the front wall instead of their places", dict(move=[(25, *fr)])), ("25 kg of them on the bed deck", dict(move=[(25, *bed)])), ("25 kg more, brought to the front wall", dict(add=[(25, *fr)])), ("25 kg more, brought to the bed deck", dict(add=[(25, *bed)])), ("half the belongings, 50 kg, at the front wall: the OLD packing rule", dict(move=[(50, *fr)])), ("all belongings in the aisle by the wheels, 5.1 m behind the pin", dict(move=[(CARGO, 5.1, 1.2)])), ("all belongings at the rear wall", dict(move=[(CARGO, A.REAR - .4, 1.3)])), ("all belongings at the front wall", dict(move=[(CARGO, *fr)]))):
        q = props(items(**k), AX); res[n] = q; say(f"{HEAVY} kg, {n}: hitch {q['tongue'] - p:+.0f} kg, {q['tongue']:.0f} kg = {q['frac']:.1%}{'  OVER' if q['tongue'] > SHOWN else ''}")
    save("hitch", out, res)


def sway():
    out, res, js = start(); say = lambda s: (print(s), out.append(s)); cs = {**ax_cases(LIGHT, True), **ax_cases(HEAVY, False), f"WARNING CASE {WARN} kg, planned": (WARN, None, AX), f"WARNING CASE {WARN} kg, 18%": (WARN, LOW, AX)}; st = {}
    for n, (kg, sh, a) in cs.items(): t = st[n] = (props(items(kg, kg == LIGHT), a) if sh is None else at(kg, sh, a, kg == LIGHT), a); js += A.jobs(n, *t)
    for n in (f"{HEAVY} kg, planned", f"{HEAVY} kg, 18% on the hitch", f"{LIGHT} kg, 18% on the hitch"): js += A.nudges(n, *st[n], "88")
    o = R.chrono(js); X = qmc.scale(qmc.Sobol(8, seed=1).random(1024), A.LO, A.HI); say("Swing left after three cycles at 88 km/h, limit 5%: long bed / short bed / short bed with soft springs")
    for n, (t, a) in st.items():
        v = A.show(o, n)["88"]; res[n] = dict(hitch_kg=t["tongue"], share=t["frac"], left=v); extra = ""
        if f"{n}|long bed|nudge88" in o: gap = [L.sway(Q.rig(t, a, A.TR[tn][0]), R.SLOW)[0] - R.decay(o[f"{n}|{tn}|nudge88"], 3.2)["zeta"] for tn in A.HARD]; z = A.varied(t, a, X, R.SLOW); res[n]["sets"] = p = [float((z >= R.NEED + g).mean()) for g in gap]; extra = f"; of 1,024 sets of varied inputs pass {p[0]:.0%} with normal, {p[1]:.0%} with soft springs"
        say(f"{n}: hitch {t['tongue']:.0f} kg = {t['frac']:.1%}: " + " / ".join("UNREAD" if x != x else f"{x:.1%}" for x in v) + extra)
    save("sway", out, res)


def water():
    """Garden tanks at 25 L and leftovers in the others, ALL swinging together at one rate: 0.30 to 0.55 Hz without walls, 0.8 to 1.75 with one wall in each garden tank."""
    out, res, js = start(); say = lambda s: (print(s), out.append(s)); st = {}; HZ = dict(open=(.30, .35, .40, .42, .45, .50, .55), wall=(.8, 1.0, 1.2, 1.3, 1.4, 1.75)); at_x = dict(g=1.79, d=2.642, f=.44, r=4.105)
    for lab, l in (("nothing left", (0, 0, 0)), ("4 + 3 + 2 L", (4, 3, 2)), ("one degree out of level, 0.2 + 0.3 + 0.3 L", (.2, .3, .3)), ("two degrees out of level, 0.9 + 2 + 1.6 L", (.9, 2, 1.6)), ("both, 4.9 + 5 + 3.6 L", (4.9, 5, 3.6))):
        for kg in (LIGHT, HEAVY):
            for lb, sh in (("18%", LOW), ("the scale's lowest, 1,070 kg shown and 1,049 true", FLOOR / kg), ("planned", None)):
                t = at(kg, sh, light=kg == LIGHT) if sh else props(items(kg, kg == LIGHT), AX)
                for w, hzs in HZ.items():
                    g = sum(wave(q, .75, .16, 2 if w == "wall" else 1)[0] * q for q in (12, 8, 5)); m = g + sum(l); x = (g * at_x["g"] + l[0] * at_x["d"] + l[1] * at_x["f"] + l[2] * at_x["r"]) / m + PIN
                    for hz in hzs:
                        k = f"{lab}|{kg}|{lb}|{w}|{hz}"; st[k] = hz; u = 2 * np.pi * hz
                        for tn, (tk, h) in A.TR.items(): r = Q.rig(t, AX, tk, slosh=m, slosh_x=x); r.update(ks=m * u * u, cs=2 * .01 * m * u); js += [{**Q.job(f"{k}|{tn}|{kn}|88", r, t, R.SLOW, **kw), "T": 14, "hz2": h} for kn, (kw, _) in A.KINDS.items()]
    print(len(js), "runs"); o = R.chrono(js); say("Swing left at 88 km/h, limit 5%, worst truck and disturbance. Left in the drinking + front + rear waste tank, garden tanks at 12, 8 and 5 L")
    for k in dict.fromkeys(q.rsplit("|", 1)[0] for q in st): v = {q.rsplit("|", 1)[1]: top(A.show(o, q)["88"]) for q in st if q.startswith(k + "|")}; res[k] = v; say(f"{k.replace('|', ', ')}: " + " / ".join(f"{hz} Hz {x:.1%}" for hz, x in v.items()))
    save("water", out, res)


REAL = dict(off=.056, up=0, hz=1.75); BAD = dict(off=.073, up=.05, hz=1.75); MANY = dict(off=.073, up=.05, hz=1.4); GV = T.GIVE
def bend_rig(kg, c):
    ov, zh = C.setup(C.C["trailers"][NAME]); t = at(kg, LOW, light=kg == LIGHT) if c.get("low") else props(items(kg, kg == LIGHT), AX); t["z"] += c["up"]; g = Q.rig(t, AX, A.SHORT, tk=dict(overhang=ov))
    def job(k, v, secs=10, **kw): j = {**Q.job(k, g, t, v / 3.6, **kw), "zh": zh, "hz2": c["hz"], "T": secs}; j["track2"] -= 2 * (GV + c["off"]); return j
    return job, t


def tip():
    out, res, js = start(); say = lambda s: (print(s), out.append(s)); cs = {}
    for kg in (LIGHT, HEAVY, WARN):
        for n, c in (("as listed, 56 mm off", REAL), ("bad: 73 mm off, 50 mm higher", BAD), ("several troubles: bad and soft springs", MANY)): job, t = bend_rig(kg, c); cs[f"{kg} kg, {n}"] = t["z"]; js.append(job(f"{kg} kg, {n}", 88, 17, hold=dict(amp=.16, ramp=16.0)))
    o = R.chrono(js); say("Side pull that lifts a house wheel, slowly tightening bend at 88 km/h")
    for n, z in cs.items(): h = np.array(o[n]["hist"]); i = np.nonzero(h[:, 7] <= .01)[0]; res[n] = float(abs(h[i[0], 5])) if len(i) else None; say(f"{n}, centre {z:.2f} m high: {res[n]:.3f} g")
    save("tip", out, res)


# forecast gust m/s; straight mph; (bend mph, side pull g); (street corner mph, radius 15 m)
TABLE = ((6, 55, ((40, .15),), 10), (8, 50, ((30, .15),), 10), (9, 45, ((25, .15),), 10), (10, 40, ((25, .10),), 8), (12, 30, ((10, .10), (15, .10), (10, .05), (15, .05)), 5)); FALL = .02; SIDE = 4.95 * S.TOP + S.HIGH * 1.70; PLACES = {"wind far forward": None, "wind at the middle of the side": (4.95 * S.TOP * 4.774 + S.HIGH * 1.70 * 1.075) / SIDE}; SLOW = (5, 8, 10); AMPS = (.01, .02, .04, .06, .10, .16, .24, .34, .45)
EDGE = lambda v: max(6.0, 2 + 17 / (v * 1.609 / 3.6))                       # s until the slow turns have settled (three trailer lengths); the gust begins then


def wind():
    """Today's table, each cell: gust 1.3 times the forecast from 20 degrees ahead, road sloping 2% outward. The slope is a tighter bend, as in wind_steps.slope(); at 5 to 10 mph, where no steering gives that, it is a track narrower by twice 0.02 x the height."""
    out, res, js = start(); say = lambda s: (print(s), out.append(s)); mph = lambda v: v * 1.609; pull = lambda v: (mph(v) / 3.6) ** 2 / 15 / 9.81; cells = [(w, k, v, b) for w, s, bs, c in TABLE for k, v, b in (("straight", s, 0), *((f"bend {b:.2f} g", v, b) for v, b in bs), ("corner 15 m", c, pull(c)), *([("corner 12 m", c, pull(c) * 15 / 12)] if c == 10 else ()))]
    rigs = {f"{kg} kg, {n}": (*bend_rig(kg, c), f) for kg in (LIGHT, HEAVY) for n, c, f in (("as listed", REAL, 1), ("bad", BAD, 1), ("several troubles", MANY, 1.25), ("several troubles, 18% on the hitch", {**MANY, "low": 1}, 1.25))}; vs = sorted({v for _, _, v, _ in cells})
    o = R.chrono([job(f"{n}|{v}|{x}", mph(v), EDGE(v) + 1, hold=dict(amp=x, ramp=2.0)) for n, (job, _, _) in rigs.items() for v in vs for x in AMPS]); amp = {}
    for n in rigs:
        for v in vs:
            y = [0] + [0 if o[f"{n}|{v}|{x}"]["folded"] else abs(o[f"{n}|{v}|{x}"]["hist"][-1][5]) for x in AMPS]; m = next((i for i in range(1, len(y)) if y[i] <= y[i - 1]), len(y)); y = y[:m]
            for w, k, v2, b in cells:
                if v2 == v: want = b + FALL * (v not in SLOW); assert want < y[-1], (n, v, b, y); amp[n, v, b] = float(np.interp(want, y, (0, *AMPS)[:m]))
    for n, (job, t, f) in rigs.items():
        for w, k, v, b in cells:
            for pn, px in PLACES.items():
                j = job(f"{n}|{w}|{k}|{v}|{pn}", mph(v), EDGE(v) + 4, hold=dict(amp=amp[n, v, b], ramp=2.0)); j["track2"] -= 2 * FALL * t["z"] * (v in SLOW); j["rig"] = {**j["rig"], **({"aero_x": px} if px else {})}
                j["sidewind"] = dict(speed=1.3 * w, start=EDGE(v), rise=.5, hold=4.0, sign=-1, ahead=20, table=S.lorry, side=SIDE * f, roof=S.ROOF * f, height=S.PRESS); js.append(j)
    print(len(js), "runs"); o = R.chrono(js); say(f"What the lightest house wheel keeps of its load, side {SIDE:.1f} m2, gust 1.3 times the forecast, road sloping 2% outward, the worse of two places where the wind presses: 2.7 and 4.1 m behind the pin")
    def low(k):
        h = np.array(o[k]["hist"]); full = h[-1, 0] >= js_T[k] - .2; assert full or h[:, 7].min() <= .01 or h[-1, 0] >= js_T[k] - 2, (k, h[-1, 0]); return max(0.0, float(h[:, 7].min())), bool(full), float(np.degrees(abs(h[:, 6]).max()))
    js_T = {j["name"]: j["T"] for j in js}
    for n in rigs:
        for w, s, bs, c in TABLE:
            r = res[f"{n}|{w}"] = {f"{k} {v} mph": min(low(f"{n}|{w}|{k}|{v}|{pn}") for pn in PLACES) for w2, k, v, b in cells if w2 == w}; say(f"{n}, up to {w} m/s: " + "; ".join(f"{k} {x:.0%}{' TIPS' if le > 20 else ''}{'' if fu else ' (run ended early)'}" for k, (x, fu, le) in r.items()))
    save("wind", out, res)


def bends():
    """The braking tables that set the wet and dry bend speeds, with this house: rules() and dry() of brake_turn.py, written as plan5_*."""
    start(); K.NEW = ((NAME, AX),)
    for tag, f in (("", lambda load: props(items(HEAVY, move=[(CARGO, A.REAR - .4, 1.3)] if load == "rear" else ()), AX)), ("_light_18", lambda load: at(LIGHT, LOW, light=True)), ("_heavy_18", lambda load: at(HEAVY, LOW))):
        C.state = lambda d, a, load="planned", f=f: f(load); K.save = lambda n, out, res, tag=tag: save(n + tag, [f"plan 5 house{tag}: this heading counts, not the weight in the next line"] + out, res); K.rules(); K.dry()


if __name__ == "__main__":
    for f in [a for a in sys.argv[1:] if a != "rear40"] or ("hitch", "sway", "water", "tip", "wind", "bends"): globals()[f]()
