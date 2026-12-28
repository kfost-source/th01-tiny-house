# SPDX-License-Identifier: GPL-3.0-or-later
"""Two cuts for the air exchanger high in the side walls, floor plan 5 on frame 1: outlet in the sun wall, x 50 to 190, z 2,055 to 2,250; intake in the far wall beside the hood's opening. Foam and both skins gone over the whole cut, which is harder than interior's ducts. Every road and storm case; skin stress and core shear within 300 mm of each cut, and the lowest safety of both side walls. SIMULATED on cells of 100 mm.
Run: python sim/deck-shell/air_cuts.py [none | asked | lower | large | forward] [gone] [filled] [strip] [mesh]          3 to 5 minutes each"""
import sys
import numpy as np
import shell_house as H

OUT = ["sun", 50, 190, 2055, 2250]
BIG = ["sun", 50, 190, 1980, 2250]          # climate's larger slot, 140 x 130 with its top 25 lower (gate3/climate-leak-paper 2f2bdfe3)
WAYS = {"none": {}, "asked": {"outlet": OUT, "intake": ["far", 90, 340, 2300, 2440]}, "lower": {"outlet": OUT, "intake": ["far", 90, 310, 2300, 2395]}, "large": {"outlet": BIG, "intake": ["far", 90, 310, 2215, 2395]}, "forward": {"outlet": BIG, "intake": ["far", 60, 280, 2215, 2395]}}
SPOT = {"outlet": ("sun", 120, 2115), "intake": ("far", 200, 2305)}

if __name__ == "__main__":
    way = next((a for a in sys.argv[1:] if a in WAYS), "asked"); gone = "gone" in sys.argv; H.use("short"); H.use("plan5"); H.use("frame1"); C = H.C; C["openings"].update({k: ["filled" if "filled" in sys.argv else v[0], *v[1:]] for k, v in WAYS[way].items()})          # filled: the same cells with nothing cut, for a fair comparison
    whole = H.build
    def build(*a, **k): m = whole(*a, **k); m.O = {n: v for n, v in m.O.items() if v[0] != "filled"}; return m
    H.build = build
    if "strip" in sys.argv: C["openings"]["lines"] = ["filled", 326.7, 343.3, 2235, 2275]          # three cells across the 50 mm of wall between intake and hood
    dx, dz = C["house_zero"], C["house_floor"]; low, best = {}, {}
    for m, cs in H.situations(int(next((a for a in sys.argv[1:] if a.isdigit()), 100)), slots=True, fail=H.ALL_GLUE if gone else (), **H.lean()):
        c = np.array([np.mean([m.xyz[i] for i in e[2]], 0) for e in m.el]); w = np.array([e[0] for e in m.el]); x, z = c[:, 0] - dx, c[:, 2] - dz
        for n, (f, lift) in cs.items():
            u = H.touch(m, f, lift) if m.contact else m.solve(f, lift); S = m.forces(u)
            for k, v in H.judge(m, u).items():
                if k[0].startswith(("sun", "far", "roof")) and v[0] < low.get(k, (99,))[0]: low[k] = (v[0], n, *v[1:2])
            for p, (wall, a, b) in SPOT.items():
                q = (w == wall) & (np.hypot(x - a, z - b) < 300)
                for o, face in ((0, "outer or inner skin a"), (3, "skin b")):
                    s = S[q][:, o:o + 3]; k = np.hypot((s[:, 0] - s[:, 1]) / 2, s[:, 2]) + abs(s[:, 0] + s[:, 1]) / 2; i = k.argmax()
                    if k[i] > best.get((p, face), (0,))[0]: best[p, face] = (k[i], n, [round(float(v)) for v in (x[q][i], z[q][i])])
                v = np.hypot(S[q][:, 6], S[q][:, 7]); i = v.argmax()
                if v[i] > best.get((p, "core shear"), (0,))[0]: best[p, "core shear"] = (v[i], n, [round(float(v_)) for v_ in (x[q][i], z[q][i])])
    print(f"{way}, " + ("all glue gone" if gone else "glue whole")); [print(f"  {p}, {f}: {v[0]:.3g} MPa in {v[1]}, at x, z {v[2]}") for (p, f), v in best.items()]
    [print(f"  {a} {b}: safety {v[0]:.2f} in {v[1]}, at {v[2]}") for (a, b), v in sorted(low.items(), key=lambda q: q[1][0])[:7]]
