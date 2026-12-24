# SPDX-License-Identifier: GPL-3.0-or-later
"""How much of the sun that enters the garden's window and the skylight stays inside the closed garden of floor plan B?

Run with the toolset loaded:  python sim/moisture/sun_in_garden.py     (needs the weather files; about 1 minute)
Same Radiance scene as sim/daylight/layout_daylight.py. Compares the light passing the garden's front and end planes with the light
coming in through the glass. Visible light only; near-infrared passes leaves more easily, so the real share is lower. SIMULATED.
"""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
sys.argv = [sys.argv[0]]
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "daylight"))
import layout_daylight as L  # noqa: E402
Y = L.Y; c = L.PLANS[0]; case = Y.CASES[c]; g = case["box"]["root trays, vines above"]; H = Y.H
case["win"] = [("gwin" if w[1] == "y0" and w[2] < (g[0] + g[1]) / 2 < w[3] else w[0], *w[1:]) for w in case["win"]]
win = {w[0]: w for w in case["win"] if w[0] in ("gwin", "sky")}; Z0 = 0.72; e = .004


def grid(a, b, n): return a + (b - a) * (np.arange(n) + .5) / n


def plane(axis, at, u, v, sign, n=(10, 8)):
    out = []
    for i in grid(*u, n[0]):
        for j in grid(*v, n[1]): out.append((at, i, j, sign, 0, 0) if axis == "x" else (i, at, j, 0, sign, 0) if axis == "y" else (i, j, at, 0, 0, sign))
    return out


w, s = win["gwin"], win["sky"]; X, YY, ZZ = (g[0], g[1]), (0.0, g[3]), (Z0, H)
S = {  # name: (points facing the light that is counted, area)
    "in garden window": (plane("y", e, w[2:4], w[4:6], -1), (w[3] - w[2]) * (w[5] - w[4])), "in sky": (plane("z", H - e, s[2:4], s[4:6], 1), (s[3] - s[2]) * (s[5] - s[4])),
    "in sky over the garden": (plane("z", H - e, s[2:4], (s[4], g[3]), 1), (s[3] - s[2]) * (g[3] - s[4])),
    "front out": (plane("y", g[3] - .01, X, ZZ, -1, (14, 10)), (X[1] - X[0]) * (H - Z0)), "front back": (plane("y", g[3] - .01, X, ZZ, 1, (14, 10)), (X[1] - X[0]) * (H - Z0))}
for n, at, sg in (("end 1", X[0] + .01, 1), ("end 2", X[1] - .01, -1)):
    S[n + " out"] = (plane("x", at, YY, ZZ, sg, (6, 10)), g[3] * (H - Z0)); S[n + " back"] = (plane("x", at, YY, ZZ, -sg, (6, 10)), g[3] * (H - Z0))
pts = np.array([p for q, _ in S.values() for p in q]); cut = np.cumsum([0] + [len(q) for q, _ in S.values()]); L.ALL = lambda _: (pts, 0, 0)

if __name__ == "__main__":
    L.POOL = ThreadPoolExecutor(8); R = {}; F = {k: L.trace(c, k, True, L.OPT, slice(0, len(pts)), "heat") for k in win}
    for k, name in (("gwin", "garden window"), ("sky", "sky")):
        M = np.vstack([f.result() for f in F[k]]); R[name] = {}
        for site in ("Denver", "Seattle", "Atlanta"):
            d = Y.weather(site); E = M @ Y.skies(site, d); mon = d.local.dt.month.values
            for lab, q in (("year", mon > 0), ("summer", np.isin(mon, (6, 7, 8))), ("winter", np.isin(mon, (12, 1, 2)))):
                m = E[:, q].mean(axis=1); f = {n: float(m[cut[i]:cut[i + 1]].mean() * a) for i, (n, (_, a)) in enumerate(S.items())}
                net = sum(f[n + " out"] - f[n + " back"] for n in ("front", "end 1", "end 2"))
                if k == "sky": direct_room = f["in sky"] - f["in sky over the garden"]; stay = 1 - (net + direct_room) / f["in sky"]      # what falls beside the garden never was in it
                else: stay = 1 - net / f["in garden window"]
                R[name][f"{site} {lab}"] = round(stay, 3)
    print(json.dumps(R, indent=1)); (HERE / "sun_in_garden.json").write_text(json.dumps(R, indent=1))
