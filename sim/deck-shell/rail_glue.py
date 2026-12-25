# SPDX-License-Identifier: GPL-3.0-or-later
"""The rail glue against the hardest twist, 13 kNm in the lower part, all fed in at the front and taken out by the two rails' up and down forces only: glue strips 50 to 100 mm wide, with and without the bolts. The worst way in, on purpose. SIMULATED, bare shell on springs; steps in the last line come from the whole house.
Run: python sim/deck-shell/rail_glue.py [mesh in mm]"""
import sys
import numpy as np
import shell_house as H
h = float(next((a for a in sys.argv[1:] if a.isdigit()), 90)); H.use("short"); O, Q, P, F, GL, C = H.C["openings"], H.C["patches"], H.P, H.F, H.GL, H.C
for q in ("deck", "wall_foot"): P[q] += 86
O["rear window"], O["door"] = ["rear", 690, 1450, 0, 1930], ["far", 889, 1795, 0, 2050]; Q["door"], Q["rear window"] = ["rear top"], ["front top", "rear top"]; C["tall_patches"] = {"rear window": 1000}
S = C["slots"]; BOLTS = [(C["bolts"]["x"], C["bolts"]["count"])] + list(zip(S["rail_x"], S["rail_count"])); GROUPS = {"bolts as drawn, 40 a side": BOLTS, "8 more a side near the front": BOLTS + [(2450, 4), (3000, 4)]}; K = C["bolts"]["k"]; LIM = GL["lap"] * GL["use"]


def run(width, bolts, kNm=13., loose=0.):
    """Lowest reserve of glue and bolts; loose: length of glue missing at the rails' front end, mm."""
    m = H.build(h, glue=0, bolts=False, **H.lean()); X = np.array(m.xyz[:m.nshell]); yn, yr = F["neck"]["y"], F["rail"]["y"]; f = np.zeros(6 * len(m.xyz)); m.ground = [q for q in m.ground if q[4] == "tiny"]
    for sg in (-1, 1):
        ix = np.where((abs(X[:, 1] - sg * yn) < 1) & (abs(X[:, 2] - P["deck"]) < 1) & (X[:, 0] < F["neck"]["x"][1] + 1))[0]; f[6 * ix + 2] += sg * kNm * 1e6 / 2 / yn / len(ix)
        ix = np.where((abs(X[:, 1] - sg * yr) < 1) & (abs(X[:, 2] - P["floor"]) < 1))[0]; x = X[ix, 0]; o = np.argsort(x); d = np.zeros(len(ix)); d[o] = np.gradient(x[o]); x0 = x.min()
        for i, a, xx in zip(ix, d, x):
            if xx - x0 >= loose: m.hold(int(i), (0, 0, -68), (.01, .01, GL["press"] * width / GL["thick"] * a), name=f"g{a * width:.1f}")
        for xb, n in bolts: m.hold(int(ix[np.argmin(abs(x - xb))]), (0, 0, -68), (.01, .01, n * K), name=f"b{n}")
    for i in ix[:1]: m.hold(int(i), (0, 0, -68), (100, 100, 0), name="keep")
    m.assemble(); R = m.reactions(m.solve(f)); g = [abs(q[2][2]) / float(q[0][1:]) for q in R if q[0][0] == "g"]; b = [abs(q[2][2]) / float(q[0][1:]) for q in R if q[0][0] == "b"]
    return LIM / max(g) if g else 99, H.C.get("bolt_limit", 3000) / max(b) if b else 99


if __name__ == "__main__":
    for w in (50, 75, 100):
        for n, B in {"no bolts": [], **GROUPS}.items(): a, b = run(w, B); print(f"strip {w} mm, {n}: glue {a:.2f}, bolts {b:.1f}", flush=True)
    for n, B in GROUPS.items(): print(f"no glue at all, {n}: bolts {run(50, B, loose=1e6)[1]:.2f}; first 500 mm of glue gone: glue {run(50, B, loose=500)[0]:.2f}, bolts {run(50, B, loose=500)[1]:.2f}", flush=True)
