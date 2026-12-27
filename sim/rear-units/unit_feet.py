# SPDX-License-Identifier: GPL-3.0-or-later
"""What each foot of an outdoor unit has to carry on shell's uprights (unit_arms.py): the list the maker's data must answer. Road loads with 1.5, a storm of 45 m/s once; all four posts in place, then any one post of the upper unit open. CALCULATED.
Report: reports/gate-3/tray-fit.md. python sim/rear-units/unit_feet.py (5 seconds)"""
import numpy as np
import unit_arms as A


def feet(s, best=None):
    best = {} if best is None else best
    for kind, L in (("road", A.CASES.items()), ("storm", [(w, w) for w in ("away", "against", "to the door side", "to the sun side")])):
        for n, v in L:
            for side in (1, -1) if kind == "road" else (1,):
                A.push(s, "road" if kind == "road" else "wind", v, side); u = s.solve(None)[0]
                for name, i, j, q in s.bars:
                    if name != "post": continue
                    h = np.linalg.norm(s.at[j] - s.at[i]); a, b = u[6 * i:6 * i + 6], u[6 * j:6 * j + 6]; EI = q["E"] * q["Iy"]; pull = q["E"] * q["A"] / h * (b[2] - a[2])
                    x = 12 * EI / h ** 3 * (b[0] - a[0]) - 6 * EI / h ** 2 * (a[4] + b[4]); y = 12 * EI / h ** 3 * (b[1] - a[1]) + 6 * EI / h ** 2 * (a[3] + b[3])
                    for k, f in (("pull", pull), ("push", -pull), ("side", np.hypot(x, y))):
                        if f > best.get((kind, k), (0,))[0]: best[kind, k] = (float(f), n)
    return best


if __name__ == "__main__":
    print("all posts, N:", {k: round(v[0]) for k, v in feet(A.build(**A.CHOSEN)).items()}); w = {}
    for l in ((1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1)): feet(A.build(**A.CHOSEN, lost=l), w)
    print("one post open, N:", {k: round(v[0]) for k, v in w.items()})
