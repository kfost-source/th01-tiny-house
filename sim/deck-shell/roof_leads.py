# SPDX-License-Identifier: GPL-3.0-or-later
"""What the shell carries in two places, floor plan 5 on frame 1, all road and storm cases, glue whole and gone: (1) the door wall's top edge and the roof's edge at x 3,200, where wiring wants to cut the corner for the roof leads (47 mm wide, box of 60 x 100 below it), 154 mm behind the hatch; (2) the rear wall between glass door and corner, where the outdoor units hang. Skin stress and core shear without the new parts. SIMULATED.
Run: python sim/deck-shell/roof_leads.py [gone] [18000 or 11000]"""
import sys
import numpy as np
import shell_house as H

if __name__ == "__main__":
    gone = "gone" in sys.argv; H.use("short"); H.use("plan5"); H.use("frame1"); H.C["skin"]["E"] = float(next((a for a in sys.argv[1:] if a.isdigit()), 18000)); O = H.openings(); dx = O["power bay"][2] - 3046; dz = O["power bay"][4] - 2350; best = {}
    for m, cs in H.situations(100, slots=True, fail=H.ALL_GLUE if gone else (), **H.lean()):
        c = np.array([np.mean([m.xyz[i] for i in e[2]], 0) for e in m.el]); w = np.array([e[0] for e in m.el]); x, y, z = c[:, 0] - dx, c[:, 1], c[:, 2] - dz
        P = {"door wall over and behind the hatch": (w == "far") & (x > 3060) & (x < 3350) & (z > 2250), "roof's edge there": (w == "roof") & (x > 3060) & (x < 3350) & (y > 950), "rear wall within 150 mm of the meltwater hole": (w == "rear") & (abs(y - 778) < 150) & (abs(z - 247) < 150), "rear wall beside the glass door, z 0 to 1,000": (w == "rear") & (y > 1460 - 1073) & (z > 0) & (z < 1000)}
        for n, (f, lift) in cs.items():
            S = m.forces(H.touch(m, f, lift) if m.contact else m.solve(f, lift))
            for p, q in P.items():
                assert q.any(), p
                for o, face in ((0, "face a"), (3, "face b")):
                    s = S[q][:, o:o + 3]; k = np.hypot((s[:, 0] - s[:, 1]) / 2, s[:, 2]) + abs(s[:, 0] + s[:, 1]) / 2; i = k.argmax()
                    if k[i] > best.get((p, face), (0,))[0]: best[p, face] = (k[i], s[i].round(1).tolist(), n, [round(float(v)) for v in (x[q][i], y[q][i] + 1073, z[q][i])])
                v = np.hypot(S[q][:, 6], S[q][:, 7]); i = v.argmax()
                if v[i] > best.get((p, "core shear"), (0,))[0]: best[p, "core shear"] = (v[i], [], n, [round(float(v_)) for v_ in (x[q][i], y[q][i] + 1073, z[q][i])])
    print(f"skin {H.C['skin']['E'] / 1000:g} GPa, " + ("all glue gone" if gone else "glue whole")); [print(f"  {p}, {f}: {v[0]:.3g} MPa {v[1]} in {v[2]}, at {v[3]}") for (p, f), v in best.items()]
