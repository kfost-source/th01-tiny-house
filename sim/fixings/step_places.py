# SPDX-License-Identifier: GPL-3.0-or-later
"""First look at the hard points of two folding steps (reports/gate-4/quick-to-move-briefs.md, branch gate4/quick-to-move): the floor in the front doorway, outside the frame's rail and with a bare edge at the door hole, and the rear wall beside the glass door. Model of garden_floor.py, bolts pull 1 kN each, so the shares are per kN. SIMULATED; the loads in hand() are CALCULATED from ASSUMED places.
Run: python sim/fixings/step_places.py [mesh] [words]          under a minute each"""
import sys
import garden_floor as G
FRONT = dict(box=(500, 2500, 1400, 2146), hole=(1040, 1946, 2126, 2146), rail=(1798, 1848), cover=None, clamp=True); XS = (1180, 1806); IN, OUT = 1950, 2110          # floor plate, bolts: inner and outer row
FAR = dict(box=(1100, 2146, 500, 1700), hole=(1100, 1460, 500, 1700), rail=None, cover=None, clamp=True, top=.8); SUN = dict(box=(0, 1060, 500, 1700), hole=(700, 1060, 500, 1700), rail=None, cover=None, clamp=True, top=.8)


def front(rows, h, kn=1., tp=6.): return G.run([((x, y), kn) for x in XS for y in rows], plates=[(1100, 1886, 1900, 2126)], h=h, tp=tp, **FRONT)[0]


def rear(wall, y, p, h): return G.run([((y, z), -.5) for z in (1050, 1130)], plates=[(*p, 1010, 1170)], h=h, tp=5., **wall)[0]


def hand():
    """kN on one floor bolt with 1.5 in it; tread load 2 kN, rail 890 N at 0.9 m, treads to 800 outside the folded step's face (y 2,240)."""
    gap = (OUT - IN) / 1000; mid = (IN + OUT) / 2000
    return {"a person on the outer tread, legs in the air, pull on the inner row": 3 * (2.24 + .8 - mid) / gap / 2 - 3 / 4, "890 N at the rail towards the house, nobody on the step": 1.335 * .9 / gap / 2}


JOBS = {"front floor, inner row pulls": lambda h: front((IN,), h), "front floor, outer row pulls": lambda h: front((OUT,), h), "front floor, outer row pressed": lambda h: front((OUT,), h, -1.),
        "rear wall far side, bolts y 1,482": lambda h: rear(FAR, 1482, (1465, 1580), h), "rear wall sun side, bolts y 640": lambda h: rear(SUN, 640, (570, 695), h)}
if __name__ == "__main__":
    h = float(next((a for a in sys.argv[1:] if a.isdigit()), 25)); words = [a for a in sys.argv[1:] if not a.isdigit()]
    for k, v in hand().items(): print(f"{k}: {v:.1f} kN") if not words else None
    for n, f in JOBS.items():
        if not words or any(w in n for w in words): print(f"{n}, mesh {h:.0f}: " + "; ".join(f"{k.lower()} {v[0]:.2f} at {v[1][0]:.0f}, {v[1][1]:.0f}" for k, v in f(h).items()), flush=True)
