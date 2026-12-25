# SPDX-License-Identifier: GPL-3.0-or-later
"""Diesel heater of the shorter gooseneck: how far is each possible exhaust end from every way out, window that opens and fresh air intake?
Straight-line distances through the open air, to the nearest edge of the hole. Pipe ends at the outer edge of the floor, 500 mm above the road. CALCULATED from the places of plan.py."""
import math
import plan as P

W, T = P.K.W, 135; Z = 500 - P.E["floor"]; sides = {"sun": -T, "far": W + T}
# name: side, along (x, or y for the rear), height. The garden window is fixed. The intake for the bed's air is ASSUMED at its place in reports/gate-2/interior-short.md
HOLES = {"bath window": ("sun", 500, 1160, 940, 2100), "bed window, sun": ("sun", -2050, -1100, 1390, 2190), "bed window, door side": ("far", -1800, -850, 1390, 2190), "front door": ("far", *P.c["door"], 0, 2000),
         "kitchen window": ("far", 3790, 4376, 1000, 1860), "rear window": ("rear", 300, 1450, 900, 1930), "fresh air intake": ("sun", 200, 300, 2250, 2350)}


def far(x, side):
    """{hole: distance in m} from a pipe end at x on that side."""
    y, o = sides[side], {}; near = lambda a, lo, hi: max(lo - a, 0, a - hi)
    for k, (s, a, b, z0, z1) in HOLES.items():
        d = (near(x, a, b), y - sides[s]) if s != "rear" else (P.L + T - x, near(y, a, b)); o[k] = math.hypot(*d, near(Z, z0, z1)) / 1000
    return o


def best(side, x0, x1): return max((min(far(x, side).values()), x) for x in range(x0, x1 + 1, 10))


if __name__ == "__main__":
    P.run(); pipe = P.b["backup heater"]["box"]
    for side in sides:
        for name, x0, x1 in (("ahead of the wheels", 1200, 2150), ("anywhere", 0, P.L)):
            d, x = best(side, x0, x1); print(f"{side:4} {name:20} best x {x:5} nearest {d:.2f} m ", {k: round(v, 2) for k, v in sorted(far(x, side).items(), key=lambda q: q[1])[:4]})
    x = 2100; print("chosen: sun side, x", x, {k: round(v, 2) for k, v in sorted(far(x, "sun").items(), key=lambda q: q[1])}); print("exhaust straight to the sun edge", pipe[2] + T, "mm; intake to the door-side edge", W + T - pipe[3], "mm; heater to battery box", P.b["battery box"]["box"][0] - pipe[1], "mm")
