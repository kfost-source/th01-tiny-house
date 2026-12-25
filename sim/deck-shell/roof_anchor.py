# SPDX-License-Identifier: GPL-3.0-or-later
"""Roof anchor for one person on a line: what a pull of 22.2 kN on a plate on the roof's centre line does to the roof, for both trailers. SIMULATED on plain skins with the 2 mm patch under the plate. N, mm.
Run: python sim/deck-shell/roof_anchor.py [short | bumper] [mesh in mm]"""
import sys
import numpy as np
import shell_house as H

PULL, LONG, WIDE, HIGH = 22200., 600, 160, 60       # break load asked; plate; height of the eye above the roof's middle: panel half 61 and little more, ASSUMED
PLACES = {"short": (900, 3500), "bumper": (4940, 9240)}      # between the two rows of panels, clear of skylight and crosswise panels


def main(body, h):
    H.use(body); P = H.P; four = [f"{a} {b}" for a in ("front", "rear") for b in ("sun", "far")]
    for x0 in PLACES[body]:
        k = H.lean(); ex = k["extra"]; k["extra"] = lambda w, s, t: (2, 2) if w == "roof" and abs(s - x0) < LONG / 2 + 50 and abs(t) < WIDE / 2 + 100 else ex(w, s, t)
        m = H.build(h, legs=four, slots=True, **k); X = np.array(m.xyz[:m.nshell]); ix = np.where((abs(X[:, 2] - P["roof"]) < 1) & (abs(X[:, 0] - x0) <= LONG / 2) & (abs(X[:, 1]) <= max(WIDE / 2, h * .6)))[0]
        base, _ = H.parked(m)[0]["parked"]
        for n, F in (("sideways", (0, PULL, 0)), ("along", (PULL, 0, 0)), ("down over the edge, 30 degrees", (0, PULL * .87, -PULL * .5)), ("straight up", (0, 0, PULL))):
            f = base.copy()
            for i in ix: m.push(f, int(i), np.array(F) / len(ix), (0, 0, 61 + HIGH))
            R = {q: v for q, v in H.judge(m, m.solve(f)).items() if q[0].startswith("roof")}; print(f"{body}, anchor at {x0}, {PULL / 1e3:.1f} kN {n}:", "; ".join(f"{a} {b} {v[0]:.2f} at {v[1]}" for (a, b), v in sorted(R.items(), key=lambda q: q[1][0])[:3]), flush=True)


if __name__ == "__main__": main(next(b for b in ("short", "bumper") if b in sys.argv), float(next((a for a in sys.argv if a.isdigit()), 80)))
