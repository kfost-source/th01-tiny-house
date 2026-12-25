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
        q = {**T.BASE, **o}; t = props(A.load(q["kg"]), 5.67); t["z"] += q["up"]; g = Q.rig(t, 5.67, A.SHORT, tk=dict(overhang=ov))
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


if __name__ == "__main__": main()
