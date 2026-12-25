# SPDX-License-Identifier: GPL-3.0-or-later
"""How many times the wind force the parked house can take before no set of strap pulls and foot forces can hold it, for wind from any direction. CALCULATED.
The house is stiff. Straps only pull, feet only push and grip by friction. This finds the best possible sharing of the load, so it is an upper bound: the soft soil and the stiff house may share worse.
That is why it is also run with every strap held to its working load, two thirds of its breaking load. Weight and slope count once, only the wind is multiplied. m, kN.
Run: python sim/ground-anchors/hold.py"""
import math
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, str(Path(__file__).resolve().parent))
from anchors import BODIES, DECK, FLOOR, G, RAIL_Z, RHO, ROOF, ULT, WIDTH, WINDS, WORK, loads  # noqa: E402

LOW, OFF, HIGH, GUST = .30, .057, 1.6, .05      # height of rails, wheels and boxes that also catches wind; mass off the centre line; height of the mass; push off its middle, part of the length. ASSUMED, second from the interior study
PLACE = {   # along the house, m behind pin or ball: lower body; raised body; centre of mass; feet; three a side; eight a side; lengthwise straps
    "shorter gooseneck": ((2.30, 7.25), (-.15, 2.30), 4.69, (2.345, 6.90), (2.35, 4.65, 6.95), (2.35, 2.80, 3.25, 4.30, 4.65, 6.65, 6.80, 6.95), (2.35, 6.95)),
    "bumper-pull, longer tongue": ((2.30, 10.30), None, 6.77, (2.345, 10.15), (2.35, 5.45, 10.15), (2.35, 3.60, 4.60, 5.45, 6.50, 8.75, 9.40, 10.15), (2.35, 10.15))}


def straps(body, n, ends):
    """Hook point and pull direction of each strap, all at 45 degrees; the lengthwise ones stand on both rails at each end."""
    _, _, _, _, three, eight, end = PLACE[body]; c = math.sqrt(.5); out = [((x, .75 * s, RAIL_Z), (0, s * c, -c)) for x in ((), three, eight)[(0, 3, 8).index(n)] for s in (-1, 1)]
    return out + [((x, .75 * s, RAIL_Z), (d * c, 0, -c)) for x, d in zip(end, (-1, 1)) for s in (-1, 1)] * bool(ends)


def factor(body, v, n=0, ends=False, mu=.4, slope=0., cap=ULT, light=True, wind="severe", lose=None, step=15):
    """Lowest over the wind directions: (factor, wind direction in degrees, 0 on the front and 90 on the side). Slope in degrees falls with the wind."""
    lo, up, xg, feet, *_ = PLACE[body]; cs, cl = WINDS[wind]; q = .5 * RHO * v * v / 1e3; W = BODIES[body][3 if light else 2] * G / 1e3; L = lo[1] - (up or lo)[0]
    S = [s for i, s in enumerate(straps(body, n, ends)) if i != lose]; F = [(x, y, 0.) for x in feet for y in (-.75, .75)]
    side = [((lo[1] - lo[0]) * (ROOF - FLOOR + LOW), (lo[0] + lo[1]) / 2, (ROOF + FLOOR - LOW) / 2)] + ([((up[1] - up[0]) * (ROOF - DECK), (up[0] + up[1]) / 2, (ROOF + DECK) / 2)] if up else []); area = WIDTH * (ROOF - FLOOR + LOW)
    w6 = lambda p, f: np.concatenate([f, np.cross(p, f)]); worst = (9e9, 0)
    col = [w6(p, d) for p, d in S]; hi = [cap] * len(S)
    for p in F: col += [w6(p, (mu * .92 * math.cos(a), mu * .92 * math.sin(a), 1.)) for a in np.arange(8) * math.pi / 4]; hi += [None] * 8      # friction cone from inside: .92 is cos 22.5 degrees
    for deg in range(0, 360, step):
        a = math.radians(deg); u = np.array([math.cos(a), math.sin(a), 0]); t = math.radians(slope)
        for off in (-1, 1):
            wnd = sum((w6((x + off * GUST * L, 0, z), (0, q * cs * A * u[1], 0)) for A, x, z in side), np.zeros(6)) + w6((0, 0, (ROOF + FLOOR - LOW) / 2), (q * cs * area * u[0], 0, 0)) + w6(((lo[1] + (up or lo)[0]) / 2, 0, ROOF), (0, 0, q * cl * WIDTH * L))
            own = w6((xg, off * OFF, HIGH), W * (math.sin(t) * u - np.array([0, 0, math.cos(t)])))
            best = 0.
            for turn in (-1, 1):                 # only straps that pull against the wind count, and in wind across them the lengthwise pair that stops the house turning one way. Else opposite straps would pull against each other and press the feet down, which loose straps do not do
                on = [np.dot(d, u) < -.1 or (abs(np.dot(d, u)) <= .1 and np.cross(p, d)[2] * turn > 0 and abs(d[0]) > .1) for p, d in S]
                r = linprog([0.] * len(col) + [-1.], A_eq=np.column_stack([*col, wnd]), b_eq=-own, bounds=[(0, h if i >= len(S) or on[i] else 0) for i, h in enumerate(hi)] + [(0, None)], method="highs"); best = max(best, -r.fun if r.status == 0 else 0.)
            worst = min(worst, (best, deg))
    return worst


def lost(body, v, n, ends, **k): return min(factor(body, v, n, ends, lose=i, step=30, **k) for i in range(len(straps(body, n, ends))))


def main():
    show = lambda q: f"{q[0]:.2f} (wind {q[1]})"
    for b in PLACE:
        print(f"\n{b}, empty, severe wind factors")
        for v in (15, 20, 22): print(f"  {v} m/s, no anchors: dry {show(factor(b, v))}, wet {show(factor(b, v, mu=.2))}, full and dry {show(factor(b, v, light=False))}")
        for n, e in ((3, False), (3, True)):
            for word, k in (("dry, level", {}), ("wet, level", dict(mu=.2)), ("wet, 4 degrees down the wind", dict(mu=.2, slope=4)), ("ice 0.1, level", dict(mu=.1)), ("ice 0.05, 2 degrees", dict(mu=.05, slope=2))):
                print(f"  22 m/s, 3 a side{' and 2 at each end' if e else ''}, {word}: breaking load {show(factor(b, 22, n, e, **k))}, one lost {show(lost(b, 22, n, e, **k))}, working load {show(factor(b, 22, n, e, cap=WORK, **k))}, one lost {show(lost(b, 22, n, e, cap=WORK, **k))}", flush=True)
        for w in WINDS: print(f"  45 m/s, 8 a side and 2 at each end, {w}: dry {show(factor(b, 45, 8, True, wind=w))}, wet {show(factor(b, 45, 8, True, wind=w, mu=.2))}, one lost, wet {show(lost(b, 45, 8, True, wind=w, mu=.2))}, working load, wet {show(factor(b, 45, 8, True, wind=w, mu=.2, cap=WORK))}", flush=True)


if __name__ == "__main__": main()
