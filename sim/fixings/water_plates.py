# SPDX-License-Identifier: GPL-3.0-or-later
"""Plumbing's plates for the water treatment in the rear corner, sun wall and rear wall, with the garden tank's ledge and strap plates and the dosing machine's rear shoe pulling at the same time. Every bolt of a strip pulls with the full load of the hardest one, straight out, which is more than one open bolt gives. Model of garden_floor.py, all plates as thick as the strips. SIMULATED; share of what is allowed near each plate.
Run: python sim/fixings/water_plates.py [mesh] [words]          about a minute each"""
import sys
import garden_floor as G
import garden_wall as W
STRIPS = {780: .64, 640: .64, 490: .22, 230: .22}; X = (4440, 4600)
LEDGE = [((x, 908), .28) for x in (4440, 4490, 4550, 4600)]; TANK = [(4410, 4630, 870, 945), (4397, 4477, 1000, 1370)]          # garden tank, small_parts.py; four bolts, places along x ASSUMED
STRAP = [((4427, 1225), .3), ((4427, 1275), .3), ((4445, 1020), .1), ((4445, 1160), .1)]


def near(r, plates):
    _, use, P, kind, _ = r; out = {}
    for n, (a, b, c, d) in plates.items():
        q = (P[:, 0] > a - 35) & (P[:, 0] < b + 35) & (P[:, 1] > c - 30) & (P[:, 1] < d + 30); out[n] = {k.lower(): round(float(use[q & (kind == k)].max()), 2) for k in ("FOAM", "TOP", "PLATE") if (q & (kind == k)).any()}
    return out


def sun(one, h, tp=3., half=40, X=X):
    own = {f"strip z {z}": (4410, 4630, z - (half if z > 600 else 40), z + (half if z > 600 else 40)) for z in STRIPS if not (one and z > 600)} | ({"one plate z 600 to 820": (4410, 4630, 600, 820)} if one else {})
    return near(G.run([((x, z), k) for z, k in STRIPS.items() for x in X] + LEDGE + STRAP + W.shoe(4167), box=(3900, 4676, 0, 1450), plates=[*own.values(), *TANK, W.SHOES[1]], h=h, tp=tp, cover=W.COVER, rail=None, clamp=True, top=.8), own | {"garden's ledge": TANK[0], "dosing machine's shoe": W.SHOES[1]})


def rear(h): p = (80, 230, 440, 570); return near(G.run([((y, z), .46) for y in (120, 190) for z in (480, 530)], box=(0, 700, 100, 900), plates=[p], h=h, tp=4., cover=None, rail=None, clamp=True, top=.8), {"rear plate": p})


def upper(h, tp):
    """Strips 1 and 2 with the garden tank's ledge in a small piece of wall, for finer cells."""
    own = {f"strip z {z}": (4410, 4630, z - 40, z + 40) for z in (780, 640)}
    return near(G.run([((x, z), k) for z, k in STRIPS.items() if z > 600 for x in X] + LEDGE, box=(4230, 4676, 450, 1090), plates=[*own.values(), TANK[0]], h=h, tp=tp, cover=None, rail=None, clamp=True, top=.8), own | {"garden's ledge": TANK[0]})


LATE = (4440, 4610)          # plumbing's place of fa05604c, 20 from the plate's end
JOBS = {"four strips of 3": lambda h: sun(False, h), "one plate of 3 for strips 1 and 2": lambda h: sun(True, h), "all plates of 5, for the shoe": lambda h: sun(False, h, 5.), "fine, strips of 3": lambda h: upper(h, 3.), "fine, strips of 4": lambda h: upper(h, 4.), "rear wall": rear,
        "bolts at 4,610, strips 100 high": lambda h: sun(False, h, half=50, X=LATE), "bolts at 4,610, strips 110 high": lambda h: sun(False, h, half=55, X=LATE), "bolts at 4,610, one plate": lambda h: sun(True, h, X=LATE), "bolts at 4,610, strips of 3": lambda h: sun(False, h, X=LATE)}

if __name__ == "__main__":
    h = float(next((a for a in sys.argv[1:] if a.isdigit()), 22)); words = [a for a in sys.argv[1:] if not a.isdigit()]
    for n, f in JOBS.items():
        if not words or any(w in n for w in words): print(f"{n}, mesh {h:.0f}: {f(h)}", flush=True)
