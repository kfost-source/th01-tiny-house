# SPDX-License-Identifier: GPL-3.0-or-later
"""What floor and roof carry round plumbing's new holes, floor plan 5 on frame 1, all road and storm cases, glue whole and gone: the heater's drain at 67/1,690, its second way at 440/1,667, the front dirty tank's vents beside 565/1,590 and the rear dirty tank's overflow, up at 4,330/500, down at 4,330/180; the rooms unit's own drain at 4,440/110; the frost drains' at 4,560/110; the rear tank's vent through the roof at 4,376/104. Skin stress within 200 mm of each and core shear in the four cells of 100 mm round each, without the hole. SIMULATED. House axes, mm.
Run: python sim/deck-shell/floor_holes.py [gone] [18000 or 11000]          2 to 4 minutes"""
import sys
import numpy as np
import shell_house as H

HOLES = {"heater's drain": ("floor", 67, 1690), "front tank's vents": ("floor", 565, 1590), "heater's second way": ("floor", 440, 1667), "overflow up": ("floor", 4330, 500), "overflow down": ("floor", 4330, 180), "rooms unit's drain": ("floor", 4440, 110), "frost drains": ("floor", 4560, 110), "tank's vent": ("roof", 4376, 104)}
WALL = {"garden's outlet": ("sun", 1586, 392)}          # x, height over the floor; asked by garden and plumbing, 2026-12-29

if __name__ == "__main__":
    gone = "gone" in sys.argv; H.use("short"); H.use("plan5"); H.use("frame1"); H.C["skin"]["E"] = float(next((a for a in sys.argv[1:] if a.isdigit()), 18000)); dx = H.openings()["power bay"][2] - 3046; best = {}
    for m, cs in H.situations(100, slots=True, fail=H.ALL_GLUE if gone else (), **H.lean()):
        c = np.array([np.mean([m.xyz[i] for i in e[2]], 0) for e in m.el]); w = np.array([e[0] for e in m.el]); x, y = c[:, 0] - dx, c[:, 1] + 1073
        P = {k: (w == p) & (np.hypot(x - a, y - b) < 200) for k, (p, a, b) in HOLES.items()}
        d = {k: np.where(w == p, np.hypot(x - a, y - b), 1e9) for k, (p, a, b) in HOLES.items()}; four = {k: v <= np.sort(v)[3] for k, v in d.items()}
        for n, (f, lift) in cs.items():
            S = m.forces(H.touch(m, f, lift) if m.contact else m.solve(f, lift))
            for p, q in P.items():
                assert q.any(), (p, sorted(set(w)))
                for o, face in ((0, "face a"), (3, "face b")):
                    s = S[q][:, o:o + 3]; k = np.hypot((s[:, 0] - s[:, 1]) / 2, s[:, 2]) + abs(s[:, 0] + s[:, 1]) / 2; i = k.argmax()
                    if k[i] > best.get((p, face), (0,))[0]: best[p, face] = (k[i], s[i].round(1).tolist(), n, [round(float(v)) for v in (x[q][i], y[q][i])])
                q = four[p]; v = np.hypot(S[q][:, 6], S[q][:, 7]); i = v.argmax()
                if v[i] > best.get((p, "core shear"), (0,))[0]: best[p, "core shear"] = (v[i], [], n, [round(float(v_)) for v_ in (x[q][i], y[q][i])])
    print(f"skin {H.C['skin']['E'] / 1000:g} GPa, " + ("all glue gone" if gone else "glue whole")); [print(f"  {p}, {f}: {v[0]:.3g} MPa {v[1]} in {v[2]}, at {v[3]}") for (p, f), v in best.items()]
