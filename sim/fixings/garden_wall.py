# SPDX-License-Identifier: GPL-3.0-or-later
"""Sun wall under the garden window's rear end and behind the dosing machine, and the machine's two feet on floor plates 2 and 3. Asked by garden (gate3/garden-tank-stand 5755752c, section 6) and by the machine's holder (gate3/machine-hold a5ed6229, DEC-089). Model of garden_floor.py, the wall seen as a floor: x along the house, second number the height z. Over the wheel cover (x under 4,153) the wall ends at z 172, taken as a free edge. Share of what is allowed. SIMULATED.
Run: python sim/fixings/garden_wall.py [mesh in mm] [words of the runs wanted]          one after the other, up to 4 GB each"""
import sys
import garden_floor as G
COVER, HOLE = (2233, 4153, 172), (2600, 3100, 800, 1100)
RACK = (3000, 3235, 590, 790); TRAYS = (2990, 3110, 485, 585)          # rack's lower plate; the tray rail's last plate, cut to end under it
SHOES = [(3135, 3385, 190, 530), (4042, 4292, 190, 530)]          # dosing machine: 250 x 340 round its bolts; 18 clear of the wall's lower edge over the wheel cover, 60 of the rack's plate
MIDDLE = (3260, 4167); BOLTS = [(-27, 306), (27, 306), (-27, 383), (27, 383)]
UPPER = [(2860, 3040, 2305, 2395), (3085, 3235, 2305, 2425)]


def rack(way=-1): return [((3050, 705), .16), ((3117, 690), 2.69), ((3117, 690 + way * 51), -1.84), ((3050, 530), .73), ((3188, 750), .17)]          # rack and gutter, tray rail, side wall 1


def shoe(m, hard=3, one=1.455, rest=1.0):
    """One screw open, the hardest at everything it sees (pull and shear, 1.46 kN) taken as straight pull, the two others at 1.0 (ASSUMED, more than the frame gives)."""
    return [((m + dx, z), one if i == hard else rest) for i, (dx, z) in enumerate(BOLTS) if i != (hard + 2) % 4]


def wall(loads, plates, h, x=(2600, 3700)): return G.run(loads, box=(*x, 0, 1100), plates=plates, h=h, cover=COVER, hole=HOLE if x[0] < 3100 else None, rail=None, clamp=True, top=.8, tp=5.)


def rear_fine(screws, h, tp):
    """The same rear foot in a smaller piece of floor, clamped all round, over the pipes' holes: for finer cells."""
    return G.run([(p, k) for p, k in zip([(a, b) for a in (4137, 4197) for b in (670, 710)], screws) if k], box=(3850, 4600, 400, 1000), plates=G.PLATES[3:], h=h, hole=G.PIPES[:1], cover=None, rail=None, clamp=True, tp=tp)


def front_fine(screws, h):
    """The front foot with the glass front's rear post and the tray's foot in a smaller piece of plate 2, clamped all round."""
    return G.run([(p, k) for p, k in zip([(a, b) for a in (3231, 3291) for b in (670, 710)], screws) if k] + [((3120, 825), -1.3), ((3218, 825), 2.9), ((2990, 780), .56)], box=(2800, 3700, 430, 1130), plates=[(2800, 3391, 430, 925)], h=h, cover=None, rail=None, clamp=True, tp=6.)


def feet(where, screws, h):
    """Floor with every neighbour's pull; the machine's foot by its screws, one of four open."""
    x = {"front": (3231, 3291), "rear": (4137, 4197)}[where]; at = [(a, b) for a in x for b in (670, 710)]; rest = [q for q in (G.FORE if where == "front" else G.REAR) if q[0] not in at and q[0][0] > 2480]          # plate 2 begins at x 2,480
    return G.run(rest + [(p, k) for p, k in zip(at, screws) if k], h=h, **(dict(box=(2400, 3700, 0, 1400), plates=G.PLATES[2:3], tp=6., firm=(2400, 3400, 252, 420), core="pvc80") if where == "front" else dict(G.B, hole=G.PIPES, tp=4.)))


JOBS = {"rack's upper bolt 1.4 kN, plate from x 3,085": lambda h: G.run([((2900, 2345), .4), ((3000, 2345), .4), ((3117, 2335), 1.4), ((3129, 2394), .11), ((3209, 2394), .11)], plates=UPPER, firm=G.LINTEL, core="pvc80", h=h, **G.WINDOW),
        "rack's lower bolt, load down, with the tray rail and the front shoe": lambda h: wall(rack(-1) + shoe(3260), [RACK, TRAYS, SHOES[0]], h),
        "rack's lower bolt, load up, with the tray rail and the front shoe": lambda h: wall(rack(1) + shoe(3260, 2), [RACK, TRAYS, SHOES[0]], h),
        "rear shoe alone": lambda h: wall(shoe(4167), SHOES[1:], h, (3700, 4640)),
        "fine rear shoe in a small piece of wall": lambda h: G.run(shoe(4167), box=(3950, 4400, 0, 700), plates=SHOES[1:], h=h, cover=COVER, rail=None, clamp=True, top=.8, tp=5.),
        "fine rack's lower bolt with the front shoe in a small piece of wall": lambda h: G.run(rack(-1) + shoe(3260), box=(2850, 3500, 100, 950), plates=[RACK, TRAYS, SHOES[0]], h=h, cover=COVER, hole=(2850, 3100, 800, 950), rail=None, clamp=True, top=.8, tp=5.),
        "front foot, 3.1 kN by three screws, hardest 2.02": lambda h: feet("front", (0, .54, .54, 2.02), h),
        "front foot, hardest screw 2.6 and 0.25 on two": lambda h: feet("front", (0, .25, .25, 2.6), h),
        "rear foot, 3.1 kN by three screws, hardest 2.02": lambda h: feet("rear", (0, .54, .54, 2.02), h),
        "rear foot, hardest screw 2.6 and 0.25 on two": lambda h: feet("rear", (0, .25, .25, 2.6), h),
        "fine front foot, hardest 2.6 of 3.1": lambda h: front_fine((0, .25, .25, 2.6), h), "fine front foot, hardest 2.02 of 3.1": lambda h: front_fine((0, .54, .54, 2.02), h),
        "fine rear foot, hardest 2.02 of 3.1": lambda h: rear_fine((0, .54, .54, 2.02), h, 4.), "fine rear foot, hardest 2.6 of 3.1": lambda h: rear_fine((0, .25, .25, 2.6), h, 4.),
        "foot of 3.4 front, hardest 2.9": lambda h: front_fine((0, .25, .25, 2.9), h), "foot of 3.4 rear, plate of 6, hardest 2.9": lambda h: rear_fine((0, .25, .25, 2.9), h, 6.),
        "foot of 3.4 front with all of plate 2, hardest 2.9": lambda h: feet("front", (0, .25, .25, 2.9), h),
        "fine rear foot, plate of 6, hardest 2.6 of 3.1": lambda h: rear_fine((0, .25, .25, 2.6), h, 6.)}


if __name__ == "__main__":
    h = float(next((a for a in sys.argv[1:] if a.isdigit()), 20)); words = [a for a in sys.argv[1:] if not a.isdigit()]
    for n, f in JOBS.items():
        if not words or any(w in n for w in words): print(f"{n}, mesh {h:.0f}: " + "; ".join(f"{k.lower()} {v[0]:.2f} at x {v[1][0]:.0f}, {v[1][1]:.0f}" for k, v in f(h)[0].items()), flush=True)
