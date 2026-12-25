# SPDX-License-Identifier: GPL-3.0-or-later
"""The wind steps for driving: what the lightest house wheel keeps in a side gust from its worst direction (square, 20, 40 or 60 degrees from ahead), up in 0.5 s, held 4 s, steering held still, on a straight road and in a bend with the wind pushing outward. Tyre give as in tipping.py. SIMULATED.
bad: 4,950 kg, 70 mm off centre, 50 mm higher. several troubles at once: bad, with springs at 1.4 Hz and a quarter more wind force than measured on the lorry (ASSUMED).
Run with the toolset loaded:  python sim/towing/wind_steps.py     writes results/wind_steps.{txt,json}"""
import numpy as np
import brake_turn as K, compare_cases as C, gooseneck as Q, layout_final as A, run_all as R, side_wind as S, tipping as T
from loads import props
CASES = {"likely house, 5,373 kg, 24 mm off": (dict(), 1), "bad: 4,950 kg, 70 mm off, 50 mm higher": (dict(kg=4950, off=.07, up=.05), 1), "bad, 165 mm wider track, centred": (dict(kg=4950, off=0, wide=T.ROOM), 1), "several troubles at once": (dict(kg=4950, off=.07, up=.05, hz=1.4), 1.25)}
ROADS = ((88, 0), (72, 0), (72, .15), (56, 0), (56, .15), (48, 0), (48, .15)); GUSTS = (8, 9, 10, 11, 12, 14, 16); WAYS = (0, 20, 40, 60)


def main():
    ov, zh = C.setup(C.C["trailers"][S.NAME]); K.RIGS = K.NEW[:1]; M = K.Rigs(("rear",), [("dry", v) for v in (88, 72, 56, 48)]); A.use("short"); out, res, js = [], {}, []; say = lambda s: (print(s), out.append(s))
    for c, (o, f) in CASES.items():
        q = {**T.BASE, **o}; t = props(T.items(q["kg"], q.get("battery")), q["ax"]); t["z"] += q["up"]; g = Q.rig(t, q["ax"], A.SHORT, tk=dict(overhang=ov))
        for v, b in ROADS:
            for w in GUSTS:
                for a in WAYS:
                    j = {**Q.job(f"{c}|{v}|{b}|{w}|{a}", g, t, v / 3.6, **({"hold": dict(amp=M.amp(S.NAME, "rear", "dry", v, b), ramp=2.0)} if b else {})), "zh": zh, "hz2": q["hz"], "T": 10}; j["track2"] += q["wide"] - 2 * (q["give"] + q["off"])
                    j["sidewind"] = dict(speed=w, start=6.0, rise=.5, hold=4.0, sign=-1, ahead=a, table=S.lorry, side=S.SIDE * f, roof=S.ROOF * f, height=S.PRESS); js.append(j)
    print(len(js), "runs"); o = R.chrono(js); say("Share of its load that the lightest wheel keeps, worst direction (degrees from ahead in brackets), gusts of " + ", ".join(map(str, GUSTS)) + " m/s")
    for c in CASES:
        for v, b in ROADS:
            r = []
            for w in GUSTS: x = {a: max(0.0, float(np.array(o[f"{c}|{v}|{b}|{w}|{a}"]["hist"])[:, 7].min())) for a in WAYS}; a = min(x, key=x.get); r.append((x[a], a, x[0]))
            res[f"{c}|{v}|{b}"] = r; say(f"{c}, {v} km/h ({v / 1.609:.0f} mph), {'bend of 0.15 g' if b else 'straight'}: " + " / ".join(f"{x:.0%} ({a})" for x, a, _ in r))
    K.save("wind_steps", out, res)


RULE = ((6, 55, 45, .15), (8, 50, 30, .15), (9, 45, 25, .15), (10, 40, 25, .15), (12, 30, 25, .10))      # forecast gust up to, m/s; straight, bend, mph; side pull in the bend


def rule(floor=()):
    """The reviewer's stricter rule, each row with the gust as forecast and 1.3 times as strong (ASSUMED: forecast error, bridges, banks). Also for other battery places: name in tipping.FLOOR and its axle place."""
    ov, zh = C.setup(C.C["trailers"][S.NAME]); K.RIGS = K.NEW[:1]; mph = lambda v: round(v * 1.609); V = sorted({mph(v) for r in RULE for v in r[1:3]}); M = K.Rigs(("rear",), [("dry", v) for v in V]); A.use("short"); out, res, js = [], {}, []; say = lambda s: (print(s), out.append(s)); cs = {c: CASES[c] for c in list(CASES) if "wider" not in c}
    for b, a in floor:
        for n in ("bad: 4,950 kg, 70 mm off, 50 mm higher", "several troubles at once"): cs[f"{b}, {n}"] = ({**CASES[n][0], "battery": b, "ax": a}, CASES[n][1])
    for c, (o, f) in cs.items():
        q = {**T.BASE, **o}; t = props(T.items(q["kg"], q.get("battery")), q["ax"]); t["z"] += q["up"]; g = Q.rig(t, q["ax"], A.SHORT, tk=dict(overhang=ov))
        for w, s, bd, pull in RULE:
            for v, b in ((s, 0), (bd, pull)):
                for u in (1, 1.3):
                    j = {**Q.job(f"{c}|{w}|{b}|{u}", g, t, mph(v) / 3.6, **({"hold": dict(amp=M.amp(S.NAME, "rear", "dry", mph(v), b), ramp=2.0)} if b else {})), "zh": zh, "hz2": q["hz"], "T": 10}; j["track2"] += q["wide"] - 2 * (q["give"] + q["off"])
                    j["sidewind"] = dict(speed=w * u, start=6.0, rise=.5, hold=4.0, sign=-1, ahead=20, table=S.lorry, side=S.SIDE * f, roof=S.ROOF * f, height=S.PRESS); js.append(j)
    print(len(js), "runs"); o = R.chrono(js); say("What the lightest house wheel keeps, gust from 20 degrees ahead: straight / bend with the gust as forecast; then with 1.3 times the gust")
    for c in cs:
        for w, s, bd, pull in RULE:
            x = [max(0.0, float(np.array(o[f"{c}|{w}|{b}|{u}"]["hist"])[:, 7].min())) for u in (1, 1.3) for b in (0, pull)]; res[f"{c}|{w}"] = x; say(f"{c}, up to {w} m/s, {s} / {bd} mph ({pull} g): {x[0]:.0%} / {x[1]:.0%}; {x[2]:.0%} / {x[3]:.0%}")
    K.save("wind_rule" + ("_floor" if floor else ""), out, res)


if __name__ == "__main__":
    import sys
    rule() if "rule" in sys.argv else main()
