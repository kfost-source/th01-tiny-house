# SPDX-License-Identifier: GPL-3.0-or-later
"""Roof of the shorter gooseneck: snow of 1.9 kPa (SAF-29), 1 kN on 300 x 300 mm beside the skylight, and wind lifting the panels. SIMULATED. Sag is measured between the two side walls and against the straight line between them.
Run: python sim/deck-shell/roof_load.py [mesh in mm]"""
import sys
import numpy as np
import shell_house as H
P = H.P; SNOW, SPAN = 1.9e-3, 2 * P["side"]
LIFT = {"45 m/s, wind factor 1.7": .5 * 1.225 * 45 ** 2 * 1.7e-6, "45 m/s, wind factor 2.5": .5 * 1.225 * 45 ** 2 * 2.5e-6}


def sag(m, u):
    X = np.array(m.xyz[:m.nshell]); on = np.where(abs(X[:, 2] - P["roof"]) < 1)[0]; w = {}
    for i in on: w.setdefault(round(X[i, 0], 1), []).append((X[i, 1], u[6 * i + 2], i))
    worst = (0, 0, 0)
    for x, q in w.items():
        q.sort(); (a, ua, _), (b, ub, _) = q[0], q[-1]
        for y, uz, i in q: worst = max(worst, (float(ua + (ub - ua) * (y - a) / (b - a) - uz), x, round(float(y))))
    return worst


def main(h):
    old = H.C["openings"]["skylight"]
    for tag, sky, core, add, rim in (("1,870 x 1,070 mm, as in the model so far", old, None, 0, 0), ("1,943 x 966 mm", ["roof", 1640, 3583, 40, 1006], None, 0, 0), ("the same, 2 mm more glass fibre on both faces, 200 mm wide along its two long sides and past the ends", ["roof", 1640, 3583, 40, 1006], None, 2, 200)):
        H.C["openings"]["skylight"] = sky; k = H.lean(); ex = k["extra"]; o = H.openings()["skylight"]
        k["extra"] = lambda w, s, t: (add, add) if add and w == "roof" and o[1] - 300 < s < o[2] + 300 and (0 < o[3] - t < rim or 0 < t - o[4] < rim) else ex(w, s, t)
        m = H.build(h, legs=[f"{a} {b}" for a in ("front", "rear") for b in ("sun", "far")], slots=True, **k); own = H.parked(m)[0]["parked"][0]; d0 = np.zeros_like(own)
        X = np.array(m.xyz[:m.nshell]); mid = ((o[1] + o[2]) / 2, (o[4] + P["side"]) / 2); one = d0.copy(); ix = np.where((abs(X[:, 2] - P["roof"]) < 1) & (abs(X[:, 0] - mid[0]) < 150) & (abs(X[:, 1] - max(mid[1], o[4] + 150)) <= 160))[0]
        for i in ix: one[6 * i + 2] -= 1000 / len(ix)
        for n, f, g in (("snow 1.9 kPa", H.pressure(m, {"roof": -SNOW}), 1), ("snow twice", H.pressure(m, {"roof": -2 * SNOW}), 1), ("1 kN on 300 x 300 mm", one, 1), *((f"lift, {n}", H.pressure(m, {"roof": v}), 1) for n, v in LIFT.items())):
            s, x, y = sag(m, m.solve(f)); R = {q: v for q, v in H.judge(m, m.solve(own + f)).items() if q[0].startswith("roof")}; (a, b), v = min(R.items(), key=lambda q: q[1][0])
            print(f"skylight {tag}; {n}: sag {s:.1f} mm = 1/{SPAN / max(s, .01):.0f} at x {x:.0f}, y {y}; lowest {v[0]:.2f}, {a}, {b}, at {v[1]}", flush=True)
    H.C["openings"]["skylight"] = old


if __name__ == "__main__": H.use("short"); main(float(next((a for a in sys.argv if a.isdigit()), 70)))
