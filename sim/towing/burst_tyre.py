# SPDX-License-Identifier: GPL-3.0-or-later
"""A house tyre bursts at speed (SAF-31). Shorter gooseneck, axles 5.67 m, battery behind the wheels, 5,670 kg, belongings at the rear wall, dry road, 3D model. SIMULATED.
The burst tyre keeps 20% of its load (separate torsion axles), 50% or all of it (leaf springs with an equalizer may press it down) and 10% of its side stiffness (ASSUMED); it drags with 0.3 of its load, or its wheel locks. Its neighbour on the same side takes the rest of the load. Three drivers steer back to the line; the truck rolls on, or brakes gently or hard.
Run with the toolset loaded:  python sim/towing/burst_tyre.py     writes results/burst_tyre.{txt,json}"""
import numpy as np
import brake_turn as K, compare_cases as C, layout_final as A, run_all as R, side_wind as S
NAME = S.NAME; SPEEDS = (88, 72, 56); PULLS = (0, .10, .15, .20); WHEELS = {"outer front": 0, "inner front": 1, "outer rear": 2, "inner rear": 3}     # left turn, so the right wheels are outside
DRAG = {"no burst": (None, .2), **{f"{n}, keeps {s:.0%}": (d, s) for s in (.2, .5, 1.0) for n, d in (("drags", .3), ("wheel locks", 9.0))}}; STOPS = {"rolls on": (0, 0), "gentle stop": (.2, .2), "hard stop": (.5, .5)}; WINDS = (0, 8, 12)
RATING = {"F": 1449, "G": 1851}                                             # kg a tyre: 3,195 and 4,080 lb, sim/gooseneck/inputs.yaml; G ASSUMED there


def main():
    K.RIGS = K.NEW[:1]; M = K.Rigs(("rear",), [("dry", v) for v in SPEEDS]); rear = C.C["trailers"][NAME]["rear"]; js, info, out, res = [], {}, [], {}; say = lambda s: (print(s), out.append(s)); g_, t, _, _ = M.b[NAME, "rear"]
    for v in SPEEDS:
        for g in PULLS:
            for w, i in WHEELS.items():
                for dn, (dr, share) in DRAG.items():
                    for sn, (tr, hb) in STOPS.items():
                        for wi in (WINDS if g in (0, .15) and v in (88, 72) and sn == "gentle stop" else (0,)):
                            if dr is None and i != 0: continue             # the same stop with four good tyres, to tell the burst from the driver
                            if not g and i % 2: continue                       # straight road: both sides alike
                            k = f"{v} km/h|{g:.2f} g|{wi} m/s|{sn}|{dn}|{w}"; info[k] = [f"{k}|{d}" for d in K.DRIVERS]
                            for d in K.DRIVERS:
                                q = M.job(f"{k}|{d}", NAME, "rear", "dry", v, M.amp(NAME, "rear", "dry", v, g) if g else 0.0, dict(start=6.0, truck=tr, trailer=[0 if n == i and dr is not None else hb for n in range(4)], set=True, cap=.9, low=True), d, T=16); g or q.pop("hold")
                                if dr is not None: q["burst"] = dict(time=5.0 + 1.0 * (g > 0), wheel=i, share=share, side=.1, drag=dr)
                                if wi: q["sidewind"] = dict(speed=wi, start=4.0, rise=.5, hold=60, sign=-1, table=S.lorry, side=S.SIDE, roof=S.ROOF, height=S.PRESS)
                                js.append(q)
    print(len(js), "runs"); o = R.chrono(js)
    for k, m in info.items():
        rs = []
        for x in m:
            h = np.array(o[x]["hist"]); s = h[:, 0] >= (6.0 if " 0.00" not in " " + k.split("|")[1] else 5.0)
            if float(k.split("|")[1][:4]): q = K.look(o[x], rear); off = max(abs(q["hitch"]), abs(q["rear"]))
            else: P = h[s, 9]; off = float(max(abs(P).max(), abs(P - rear * np.sin(h[s, 10])).max()))
            rs.append((off, bool(o[x]["folded"]), o[x]["highest_wheel_load"], float(np.degrees(abs(h[s, 1]).max()))))
        res[k] = dict(off=max(r[0] for r in rs), folded=any(r[1] for r in rs), load=max(r[2] for r in rs))
    each = t["axles"] / 4; say(f"Load of a house wheel at rest {each:.0f} kg, tyre ratings: " + ", ".join(f"{n} {k} kg" for n, k in RATING.items()) + f". Neighbour of a burst tyre, driving straight: {1.8 * each:.0f} kg = " + ", ".join(f"{1.8 * each / k:.2f} x {n}" for n, k in RATING.items()))
    say("Furthest from the line in m (room 0.55), worst of the wheels and drivers; ! out of the lane, F folded; then the highest load on one tyre over its load at rest")
    for k in dict.fromkeys(q.rsplit("|", 1)[0] for q in info): v = [res[q] for q in info if q.rsplit("|", 1)[0] == k]; f = max(q["off"] for q in v); say(f"{k:62} {f:.2f}{'!' if f > K.LANE else ''}{'F' if any(q['folded'] for q in v) else ''}  {max(q['load'] for q in v):.2f}")
    K.save("burst_tyre", out, res)


if __name__ == "__main__": main()
