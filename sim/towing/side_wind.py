# SPDX-License-Identifier: GPL-3.0-or-later
"""How strong a side gust may be while towing (SAF-30). Shorter gooseneck, axles 5.67 m, battery behind the wheels, dry road, 3D model. SIMULATED.
The gust comes up in half a second and stays four seconds, as when leaving the shelter of a wood or a lorry. In a bend it blows toward the outside. Three drivers steer back to the line.
Side force and lift over the wind's angle: SOURCED, wind-tunnel tables of a small lorry and a double-decker coach (Araya Reyes et al. 2026, J. Wind Eng. Ind. Aerodyn. 277, 106578, tables A.7 and A.8; reference area 5 m2, divided here by length x height and length x width). That our house behaves like them is ASSUMED.
Run with the toolset loaded:  python sim/towing/side_wind.py     writes results/side_wind.{txt,json}; with "aids": what helps besides speed, results/side_wind_aids.{txt,json}"""
import sys
import numpy as np
import brake_turn as K, compare_cases as C, gooseneck as Q, layout_final as A, run_all as R
from loads import props
NAME, AX = "gooseneck, battery behind the wheels", 5.67
deg = (0, 5, 10, 15, 20, 25, 30, 35, 40)
lorry = [[d, y * 5 / (8.184 * 3.536), l * 5 / (8.184 * 2.672)] for d, y, l in zip(deg, (0, .565, 1.244, 2.038, 2.766, 3.333, 3.711, 4.193, 4.639), (.159, .279, .473, .546, .618, .718, .997, 1.257, 1.485))] + [[60, .8 * 60 / 40, .34], [90, 1.2, .34]]      # above 40 degrees: carried on in a straight line to 60, ASSUMED
coach = [[d, y * 5 / (13.816 * 4.179), l * 5 / (13.816 * 2.92)] for d, y, l in ((0, 0, 0), (5, 1.152, .021), (10, 2.353, .708), (15, 3.644, 1.41), (20, 4.955, 2.248), (25, 6.285, 3.203), (30, 7.491, 3.986), (35, 8.466, 4.258), (40, 8.765, 4.423), (45, 11.211, 3.992), (50, 13.006, 2.864), (60, 13.486, .533), (90, 13.844, 0))]
TOP, LOW, HIGH = 3.60, 4.676, 2.45                                          # roof with panels; length of the lower house and of the part over the truck, m
SIDE = LOW * TOP + HIGH * 1.70; ROOF = (LOW + HIGH) * 2.146; PRESS = (LOW * 2.85 * (TOP - 1.425) + HIGH * 1.70 * (TOP - .85)) / (LOW * 2.85 + HIGH * 1.70)     # side counted down to the road under the lower house, as in the tables; middle of the side's area
HOUSES = {"lightest, 4,950 kg": 4950, "heaviest, 5,670 kg": 5670}                  # lightest: likely 5,373 kg less 150 kg of belongings, water, and one standard error of the weight study, CALCULATED
SPEEDS = (88, 72, 56); GUSTS = (8, 10, 12, 14, 16, 18, 20); DRV = (None, *K.DRIVERS); BENDS = (0, .10, .15, .20)


def main():
    ov, zh = C.setup(C.C["trailers"][NAME]); K.RIGS = K.NEW[:1]; M = K.Rigs(("rear",), [("dry", v) for v in SPEEDS]); out, res, js, info = [], {}, [], {}; say = lambda s: (print(s), out.append(s)); A.use("short")
    say(f"Side {SIDE:.1f} m2, roof {ROOF:.1f} m2, wind presses {PRESS:.2f} m above the road")
    for hn, tot in HOUSES.items():
        t = props(A.load(tot, cargo_rear=1), AX); M.b[NAME, hn] = (Q.rig(t, AX, A.SHORT, tk=dict(overhang=ov)), t, zh, C.C["trailers"][NAME]["rear"]); say(f"{hn}: centre of mass {t['z']:.2f} m high")
        for tn, tb in (("small lorry", lorry), ("coach", coach)):
            for v in SPEEDS:
                M.y[NAME, hn, "dry", v] = M.y[NAME, "rear", "dry", v]
                for g in BENDS:
                    for w in GUSTS:
                        k = f"{hn}|{tn}|{v} km/h|{g:.2f} g|{w}"; info[k] = [f"{k}|{d}" for d in DRV]
                        for d in DRV: q = M.job(f"{k}|{d}", NAME, hn, "dry", v, M.amp(NAME, hn, "dry", v, g) if g else 0.0, dict(start=6.0, truck=0, trailer=0), d, T=12); g or q.pop("hold"); q["sidewind"] = dict(speed=w, start=6.0, rise=.5, hold=4.0, sign=-1, table=tb, side=SIDE, roof=ROOF, height=PRESS); js.append(q)
    print(len(js), "runs"); o = R.chrono(js); rear = C.C["trailers"][NAME]["rear"]
    for k, m in info.items():
        rs = []
        for x in m:
            h = np.array(o[x]["hist"]); s = h[:, 0] >= 6.0; g = float(k.split("|")[3][:4])
            if g: q = K.look({**o[x]}, rear); off = max(abs(q["hitch"]), abs(q["rear"]))
            else: P = h[s, 9]; T = P - rear * np.sin(h[s, 10]); off = float(max(abs(P).max(), abs(T).max()))
            one = (h[:, 0] >= 6.0) & (h[:, 0] <= 7.0); P0 = h[~s][-1]; rs.append((float(h[s, 7].min()), off, bool(o[x]["folded"]), float(P0[5]), float(abs(h[one, 9] - 0).max()) if not g else 0.0))
        res[k] = dict(wheel=min(r[0] for r in rs), held=rs[0][0], off=max(r[1] for r in rs[1:]), first_second=max(r[4] for r in rs), folded=any(r[2] for r in rs), g=rs[0][3])
    say("Each cell: share of its load that the lightest house wheel keeps, worst of steering held still and three drivers (in brackets: steering held still) / furthest from the line in m with a driver (these drivers do not lean into a steady wind, so this is too large); straight road also: shift in the first second. Gusts of " + ", ".join(map(str, GUSTS)) + " m/s")
    for k in {q.rsplit("|", 1)[0]: 0 for q in info}: say(f"{k:55} " + "  ".join(f"{max(0, res[f'{k}|{w}']['wheel']):3.0%} ({max(0, res[f'{k}|{w}']['held']):.0%})/{res[f'{k}|{w}']['off']:.2f}{'' if '0.00 g' not in k else ' ' + format(res[f'{k}|{w}']['first_second'], '.2f')}{'F' if res[f'{k}|{w}']['folded'] else ''}" for w in GUSTS))
    K.save("side_wind", out, res)


def aids():
    """What raises the gust at which a wheel lifts, for the lightest house, steering held still. An offset of the centre of mass is run as a narrower track on the side the wind pushes toward (the arm that counts), which is right for the moment of lifting only."""
    ov, zh = C.setup(C.C["trailers"][NAME]); K.RIGS = K.NEW[:1]; PT = ((88, 0), (72, .15)); M = K.Rigs(("rear",), [("dry", v) for v, _ in PT]); out, res, js = [], {}, []; say = lambda s: (print(s), out.append(s)); A.use("short"); rear = C.C["trailers"][NAME]["rear"]; G = np.arange(8, 22.1, .5)
    base = A.load(4950, cargo_rear=1); mid = A.MID; Y = 70                    # mm to the sun side with the battery there
    CS = {"battery on the sun side, 70 mm off centre": (base, Y, 0, .5, 0), "dosing machine and power bay on the door side, 24 mm off": (base, 24, 0, .5, 0), "exactly in the middle": (base, 0, 0, .5, 0),
          "70 mm, 100 kg moved from 2.0 to 0.5 m high": (base + [(-100, mid, 2.0, 1), (100, mid, .5, 1)], Y, 0, .5, 0), "70 mm, 100 kg more at 0.5 m high": (base + [(100, mid, .5, 1)], Y, 0, .5, 100), "70 mm, 120 kg of water in a full low tank": (base + [(120, 5.675, .45, .7)], Y, 0, .5, 120),
          "70 mm, 100 mm wider track": (base, Y, 100, .5, 0), "70 mm, 100 kg more, on the door side at 0.5 m, 0.9 m from the middle": (base + [(100, mid, .5, 1)], Y - 100 * 900 / 5050 - 70 * 100 / 5050, 0, .5, 100), "70 mm, gust comes up in 1.5 s instead of 0.5": (base, Y, 0, 1.5, 0), "70 mm, stiffer springs, 2.5 Hz": (base, Y, 0, .5, 0)}
    for c, (it, y, tr, rise, _) in CS.items():
        t = props(it, AX); M.b[NAME, c] = (Q.rig(t, AX, A.SHORT, tk=dict(overhang=ov)), t, zh, rear); res[c] = dict(kg=t["m"], z=t["z"])
        for v, g in PT:
            M.y[NAME, c, "dry", v] = M.y[NAME, "rear", "dry", v]
            for w in G:
                q = M.job(f"{c}|{v}|{w}", NAME, c, "dry", v, M.amp(NAME, c, "dry", v, g) if g else 0.0, dict(start=6.0, truck=0, trailer=0), None, T=10); g or q.pop("hold"); q["track2"] += (tr - 2 * y) / 1e3; q["hz2"] = 2.5 if "2.5 Hz" in c else 2.0
                q["sidewind"] = dict(speed=float(w), start=6.0, rise=rise, hold=4.0, sign=-1, table=lorry, side=SIDE, roof=ROOF, height=PRESS); js.append(q)
    print(len(js), "runs"); o = R.chrono(js); say("Lightest house, wind toward the heavy side: gust in m/s at which a wheel lifts, 88 km/h straight / 72 km/h in a 0.15 g bend")
    for c in CS:
        r = []
        for v, _ in PT: low = [float(np.array(o[f"{c}|{v}|{w}"]["hist"])[:, 7].min()) for w in G]; r.append(next((float(w) for w, x in zip(G, low) if x <= .0), None))
        res[c]["lift"] = r; say(f"{c}: {res[c]['kg']:.0f} kg, centre {res[c]['z']:.2f} m high: {r[0]} / {r[1]}")
    K.save("side_wind_aids", out, res)


if __name__ == "__main__": aids() if "aids" in sys.argv else main()
