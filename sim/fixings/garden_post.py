# SPDX-License-Identifier: GPL-3.0-or-later
"""The garden front's front post beside the first ring of the long garden tanks, on floor plate 1 (8 mm): 5.6 kN together where garden/floor_points.py allows 5.3 by rule of thumb. The spot itself in solid elements, with the post's hard bolt on either side, its other bolt gone, and the ring moved. Model, limits and mesh correction: garden_floor.py. SIMULATED with CalculiX.
Run: python sim/fixings/garden_post.py [mesh in mm] [runs at once]"""
import sys
from concurrent.futures import ThreadPoolExecutor
import garden_floor as Q

POST, RING = 2.7, 2.9                                # kN with 1.5: interior's bolt with its neighbour gone; plumbing's ring with the other strap lost
BOX = dict(box=(1100, 2440, 0, 1400), plates=Q.PLATES[:2])
REST = [(b, kn / len(B)) for kn, B in Q.G for b in B if b[0] < 2440 and b not in ((1700, 775), (1900, 775))]          # narrow tank, drinking tank, tray foot
CASES = {
    "ring at x 1,700 alone": [((1700, 775), RING)],
    "post's rear bolt alone": [((1630, 825), POST)],
    "both, post's rear bolt pulled, front bolt gone": [((1630, 825), POST), ((1700, 775), RING)],
    "both, and every other pull on plate 1 at full value": [((1630, 825), POST), ((1700, 775), RING), *REST],
    "the same, both rings at full value": [((1630, 825), POST), ((1700, 775), RING), ((1900, 775), RING), *REST],
    "ring moved to x 1,760, every other pull": [((1630, 825), POST), ((1760, 775), RING), *REST],
}


def used(loads, h):
    """Share of the allowed half strength in the foam within 300 mm of the pair, upper half of the floor, times the mesh correction 1.22; and the same beside the rail."""
    best, use, P, kind, s = Q.run(loads, h=h, **BOX); f = kind == "FOAM"; near = f & (abs(P[:, 0] - 1680) < 300) & (P[:, 1] > 500) & (P[:, 2] > 60); rail = f & (P[:, 1] < 420)
    return 1.22 * use[near].max(), P[near][use[near].argmax()].round(), use[rail].max(), max(use[kind == k].max() for k in ("TOP", "BOT", "PLATE") if (kind == k).any())


if __name__ == "__main__":
    a = [int(q) for q in sys.argv[1:]]; h = a[0] if a else 45
    with ThreadPoolExecutor(a[1] if len(a) > 1 else 2) as ex:
        for n, (u, p, r, m) in zip(CASES, ex.map(lambda q: used(q, h), CASES.values())): print(f"mesh {h}: {n}: foam at the pair {u:.2f} of the allowed half strength (x {p[0]:.0f}, y {p[1]:.0f}, z {p[2]:.0f}), beside the rail {r:.2f}, skins and plate {m:.2f}", flush=True)
