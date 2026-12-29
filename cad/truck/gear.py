# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Wheels, bed, cab inside, mirrors and running gear of the concept truck. Every shape is judged by eye; sizes with a source stand in r1t.yaml. Under the bed and under the floor nothing is known: plain stand-ins."""
from shapes_t import *
from skin import WHEELS, HUB, y_side, y_cabin, z_top, kept, lower, cabin
TRACK, RAD, WIDE = 1709 / 2, 432.0, 275.0
RAIL, FLOOR = 1356, 891


def wheel():
    """Own axes: the axle is Y, the outside of the wheel looks to +Y, middle at the origin."""
    axis = lambda pts, r=0: revolve(Plane.XY * closed(pts, r), Axis.Y)
    w = WIDE / 2; tyre = axis([(273, -w + 12), (334, -w), (398, -w + 6), (RAD, -w + 34), (RAD, w - 34), (398, w - 6), (334, w), (273, w - 12), (273, w - 40), (273, -w + 40)], [6, 60, 22, 18, 18, 22, 60, 6, 0, 0])
    cut = []
    for y in (-52, 0, 52): cut.append(axis([(RAD - 9, y - 5), (RAD + 5, y - 5), (RAD + 5, y + 5), (RAD - 9, y + 5)]))
    for k in range(40):
        a = 9 * k
        for s in (-1, 1): cut.append(Rot(0, a + (4.5 if s > 0 else 0), 0) * Pos(RAD - 8, s * (w - 24), 0) * Rot(s * 14, 0, 0) * Box(34, 46, 11))
    tyre = tyre - Compound(children=cut); o = {"Tyre 275/65R20": (one(tyre), "TYRE")}
    barrel = axis([(238, -118), (272, -118), (272, w - 26), (262, w - 14), (238, w - 22)], [0, 0, 5, 4, 0]); disc = axis([(0, 62), (60, 62), (110, 78), (225, 96), (240, 96), (240, 116), (222, 116), (112, 99), (60, 92), (0, 92)], [0, 30, 60, 20, 0, 0, 10, 60, 30, 0])
    win = []
    for k in range(5):
        big = Rot(0, 0, 0) * closed([(94, -24), (206, -88), (232, -58), (232, 58), (206, 88), (94, 24)], [10, 16, 10, 10, 16, 10]); small = closed([(122, -6), (216, -19), (230, 0), (216, 19), (122, 6)], [3, 7, 12, 7, 3])
        for f, a in ((big, 72 * k), (small, 72 * k + 36)): win.append(Rot(0, a, 0) * extrude(Plane(origin=(0, 40, 0), x_dir=(1, 0, 0), z_dir=(0, 1, 0)) * f, 100))
        win.append(Rot(0, 72 * k + 36, 0) * Pos(70, 95, 0) * Rot(90, 0, 0) * Cylinder(15, 40))
    disc = one(disc - Compound(children=win)); face = one(disc & axis([(62, 80), (112, 87), (222, 104), (234, 104), (234, 130), (62, 130)]) - axis([(0, 0), (0, 89.6), (60, 89.6), (112, 96.5), (222, 113.5), (240, 113.5), (240, 0)])); disc = one(disc - face); o["Bright face of the spokes"] = (face, "SILVER"); o["Rim, 20 in, our own five-spoke drawing"] = (one(barrel + disc), "ALLOY")
    o["Wheel cap"] = (axis([(0, 92.05), (43, 92.05), (43, 98), (38, 102), (0, 103)]), "DARK"); o["Brake disc"] = (axis([(75, 2), (178, 2), (178, 32), (75, 32)]), "STEEL")
    cal = extrude(Plane(origin=(0, -14, 0), x_dir=(1, 0, 0), z_dir=(0, 1, 0)) * closed([(-95, 100), (95, 100), (82, 212), (0, 226), (-82, 212)], [8, 8, 22, 40, 22]), 60); slot = axis([(60, -1), (181, -1), (181, 35), (60, 35)]); o["Brake caliper"] = (one(Rot(0, 100, 0) * (cal - slot)), "ORANGE"); o["Hub"] = (axis([(0, -60), (72, -60), (72, 61.9), (0, 61.9)]), "STEEL")
    return o


def mirror_():
    """Door mirror of the side y > 0: 1122 out from the middle, the published width."""
    plan = above(closed([(2432, 893), (2432, 1122.5), (2520, 1122.5), (2642, 1035), (2642, 925), (2600, 893)], [18, 26, 70, 45, 25, 25]), 1346, 1494); view = front(closed([(885, 1340), (893, 1488), (1000, 1494), (1130, 1484), (1130, 1372), (1060, 1346)], [0, 30, 60, 38, 30, 40]), 2400, 2700); pod = one(plan & view)
    pod = soft(pod, [e for e in pod.edges() if e.bounding_box().size.X > 30 and e.length > 60], 20, 12, 6); glass = front(Pos(1008, 1424) * RectangleRounded(188, 104, 34), 2428, 2431.9)
    arm = extrude(Plane(origin=(BALL - 2560, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * closed([(888, 1318), (930, 1308), (1062, 1345.9), (960, 1345.9), (900, 1345.9)], [0, 12, 6, 0, 0]), 92)
    return {"Mirror housing, upper": (one(pod & box((2300, 2800), (800, 1200), (1408, 1600))), "PAINT"), "Mirror housing, lower": (one(pod & box((2300, 2800), (800, 1200), (1300, 1407))), "GLOSS"), "Mirror glass": (glass, "MIRROR"), "Mirror arm": (one(arm), "GLOSS")}


def handle(f, z):
    y = y_side(f, z); s = extrude(Plane(origin=(BALL - f, y + 1, z), x_dir=(1, 0, 0), z_dir=(0, 1, 0)) * RectangleRounded(212, 46, 22), 7); return one(soft(s, s.faces().sort_by(Axis.Y)[-1].edges(), 3) - kept("paint", lambda: lower(0)))


def bed():
    """Tub 1373 long at the rail, 1298 wide, 1275 between the wheel boxes, 465 deep. The hatch over the spare wheel is replaced by a floor with four openings for the hitch."""
    o = {}; t = 5; f0, f1, h = -1045, 328, 649
    tub = box((f0, f1), (-h - t, h + t), (FLOOR - t, RAIL - 34)) - box((f0 - 9, f1 - t), (-h, h), (FLOOR, 1500))
    for s in (-1, 1): tub += box((-420, 300), sorted((s * (h - 11.5), s * (h + 1))), (FLOOR - 1, FLOOR + 170), 0)
    posts = [box((f - 49, f + 49), (s * 130 - 61, s * 130 + 61), (800, 960)) for f in (230, -580) for s in (-1, 1)]
    o["Bed tub"] = (minus_(tub, posts), "DARK", 0)
    for i, y in enumerate((-590, -500, -410, -320, 320, 410, 500, 590)): o[f"Bed floor rib {i + 1}"] = (box((-1000, 260), (y - 20, y + 20), (FLOOR + .05, FLOOR + 5)), "DARK", 0)
    zc = lambda f, y: z_top(f, y)
    cap = lambda s: sheet_cap(s); o["Bed rail cover"] = (sheet_cap(1), "PLASTIC", 1)
    for i, f in enumerate((-820, 90)):
        ring = Pos(BALL - f, 742, RAIL + 15) * Rot(90, 0, 0) * Torus(22, 5) & box((f - 50, f + 50), (700, 790), (RAIL + 6, RAIL + 60)); base = Pos(BALL - f, 742, RAIL + 10) * Cylinder(27, 8); o[f"Tie-down ring {i + 1}"] = (one(ring + base), "STEEL", 1)
    o["Bed cover housing behind the cab"] = (soft_box((331, 540), (-652, 652), (1190, RAIL + 2), 14), "DARK", 0)
    o["Lamp strip in the bed"] = (box((-500, -100), (642, 648.9), (1225, 1245)), "LAMPWHITE", 1)
    return o


def minus_(s, cut):
    for q in cut: s = s - q
    return one(s)


def soft_box(f, y, z, r):
    b = box(f, y, z); return soft(b, b.edges(), r, r / 2)


def sheet_cap(s):
    q = push(sheet(lambda f, y: P(f, y, z_top(f, y) + 5), np.linspace(-1100, 340, 8), np.linspace(600, 900, 5)), (0, 0, -60)); q2 = push(sheet(lambda f, y: P(f, y, z_top(f, y) + .1), np.linspace(-1100, 340, 8), np.linspace(600, 900, 5)), (0, 0, -90))
    return one((q - q2) & above(closed([(-1035, 662), (322, 662), (322, 838), (-880, 830), (-1035, 800)], [12, 12, 20, 60, 20]), 1300, 1400))


def cab():
    o = {}; add = lambda n, s, fin, m=0: o.__setitem__(n, (one(s), fin, m))
    add("Cab floor", box((640, 2900), (-800, 800), (560, 590)), "CARPET")
    prof = side(closed([(2590, 860), (2520, 1010), (2505, 1150), (2580, 1205), (2780, 1240), (2960, 1240), (2960, 700), (2720, 700)], [30, 40, 25, 60, 40, 0, 0, 40]), -790, 790); add("Dashboard", prof, "SOFT"); add("Wood strip of the dashboard", box((2492, 2504.5), (-760, 760), (1080, 1125), 4), "WOOD")
    add("Middle screen", box((2452, 2470), (-205, 175), (1085, 1300), 8), "SCREEN"); add("Foot of the middle screen", box((2470.1, 2560), (-60, 40), (1150, 1200)) - prof, "GLOSS"); add("Screen behind the wheel", box((2478, 2492), (-535, -235), (1130, 1245), 6), "SCREEN"); add("Foot of that screen", box((2492.1, 2560), (-410, -360), (1150, 1190)) - prof, "GLOSS")
    pl = Plane(origin=P(2330, -385, 1110), z_dir=Vector(1, 0, .42)); ring = pl * Torus(178, 15); spoke = pl * (Box(330, 54, 20) + Pos(0, 0, -10) * Cylinder(62, 44)); spoke = spoke + pl * Pos(0, -80, 0) * Box(40, 170, 18) if False else spoke; add("Steering wheel", ring + spoke, "SOFT"); add("Steering column", rod((2362, -385, 1097), (2620, -385, 990), 34) - prof, "DARK")
    def seat(f, y, w):
        base = side(closed([(f - 40, 640), (f + 470, 660), (f + 490, 790), (f + 430, 835), (f, 780)], [30, 30, 50, 40, 60]), y - w / 2, y + w / 2); back = side(closed([(f + 70, 700), (f - 35, 690), (f - 205, 1330), (f - 180, 1375), (f - 110, 1375), (f - 60, 1290)], [40, 40, 25, 30, 30, 50]), y - w / 2, y + w / 2); return one(base + back)
    for s, n in ((-1, "driver"), (1, "passenger")):
        q = seat(1930, s * 385, 510); add(f"Front seat, {n}", soft(q, [e for e in q.edges() if e.length > 100 and e.bounding_box().size.Y < 1], 38, 26, 14), "SEAT"); h = side(closed([(1722, 1410), (1705, 1585), (1785, 1595), (1815, 1500), (1800, 1410)], [25, 25, 25, 30, 25]), s * 385 - 140, s * 385 + 140); add(f"Head rest, {n}", soft(h, [e for e in h.edges() if e.bounding_box().size.Y < 1], 24, 12), "SEAT"); [add(f"Rod {i} of the head rest, {n}", rod((1752, s * 385 + v, 1376), (1752, s * 385 + v, 1409), 7), "STEEL") for i, v in ((1, -70), (2, 70))]
    q = seat(1010, 0, 1330); add("Rear bench", soft(q, [e for e in q.edges() if e.length > 100 and e.bounding_box().size.Y < 1], 38, 26, 14), "SEAT")
    for i, y in enumerate((-430, 0, 430)): h = side(closed([(805, 1378), (790, 1520), (860, 1530), (885, 1378)], [15, 25, 25, 15]), y - 130, y + 130); add(f"Rear head rest {i + 1}", soft(h, [e for e in h.edges() if e.bounding_box().size.Y < 1], 22, 12), "SEAT")
    add("Middle console", soft_box((1560, 2480), (-118, 118), (591, 860), 22), "SOFT"); add("Lid of the console", soft_box((1560, 1900), (-112, 112), (861, 900), 14), "WOOD"); add("Rear wall lining", box((625, 645), (-740, 740), (600, 1330)), "SOFT")
    add("Inside mirror", box((2235, 2262), (-120, 120), (1660, 1725), 10), "GLOSS"); add("Gear tunnel lining", box((331, 800), (-825.5, 825.5), (590, 612)), "DARK") if False else None
    return {k: v for k, v in o.items() if v}


def under():
    """Stand-ins: battery pack, rails, drive units, arms. ASSUMED in every size."""
    o = {}; add = lambda n, s, fin, m=0: o.__setitem__(n, (one(s), fin, m))
    add("Battery pack, stand-in", soft_box((640, 2820), (-760, 760), (308, 470), 18), "DARK")
    for n, a, b in (("rear", -995, 560), ("front", 2970, 3990)): add(f"Frame rail, {n}, stand-in", box((a, b), (470, 550), (640, 744), 10, Axis.X), "BLACK", 1)
    add("Rear cross-member, stand-in", box((-1000, -930), (-469.9, 469.9), (650, 740)), "BLACK")
    for n, w in (("rear", 0), ("front", 3449)):
        add(f"Drive unit, {n}, stand-in", soft_box((w - 190, w + 190), (-300, 300), (334, 610), 60), "DARK"); add(f"Drive shaft, {n}", rod((w, 300.1, 432), (w, 794, 432), 22), "STEEL", 1)
        arm = side(closed([(w - 60, 392), (w + 60, 392), (w + 60, 336), (w - 60, 336)], 12), 330, 720); add(f"Lower arm, {n}", arm, "DARK", 1); add(f"Air spring, {n}, stand-in", rod((w - 95, 603, 397), (w - 95, 603, 640 if n == "rear" else 820), 52), "RUBBER", 1)
    add("Tow receiver, 2 in", box((-1078, -1010.1), (-38, 38), (560, 636)) - box((-1200, -1015), (-25.4, 25.4), (572.6, 623.4)), "BLACK"); add("Number plate, blank", box((-1151.5, -1148.6), (-152, 152), (672, 824)), "PLATE")
    add("Antenna", side(closed([(752, 1835), (752, 1908), (758, 1923), (800, 1921), (905, 1868), (922, 1835)], [0, 8, 6, 30, 30, 0]), -22, 22) - box((700, 950), (-40, 40), (1700, 1846.2)), "GLOSS")
    add("Spoiler over the back window", side(closed([(690, 1819), (560, 1813), (506, 1798), (512, 1788), (600, 1735), (604, 1760)], [0, 20, 4, 4, 0, 0]), -560, 560) - side(closed([(590, 1600), (1200, 1600), (1200, 1900), (700, 1900), (612, 1819)], 0), -700, 700) - kept("cab", lambda: cabin(0)), "GLOSS")
    return o


if __name__ == "__main__":
    import time, json; from pathlib import Path
    W = Path(__file__).resolve().parents[2] / "_scratch/truck/view"; W.mkdir(parents=True, exist_ok=True); [f.unlink() for f in W.glob("gear_*.stl")]; L = []; t = time.time(); w = wheel(); i = 0
    def put(q, fin):
        global i; f = W / f"gear_{i:03d}.stl"; i += 1; export_stl(q, str(f), tolerance=.6, angular_tolerance=.14); L.append([f.name, fin])
    for n, (s, fin) in w.items():
        print(n, s.is_valid, round(s.volume / 1e6, 2), len(s.faces()))
        for f in WHEELS:
            for k in (1, -1): put(Pos(BALL - f, k * TRACK, HUB) * (s if k > 0 else Rot(0, 0, 180) * s), fin)
    print("wheels", round(time.time() - t), "s")
    for g in (mirror_(), bed(), cab(), under()):
        for n, v in g.items():
            s, fin, m = (*v, 1)[:3]; print(f"{n:42s} {s.is_valid} {len(s.solids())}", [round(x) for x in (*s.bounding_box().min, *s.bounding_box().max)]); put(s, fin); m and put(flip(s), fin)
    for f, z in ((1040, 1183), (2100, 1166)): h = handle(f, z); put(h, "PAINT"); put(flip(h), "PAINT")
    (W / "gear.json").write_text(json.dumps(L)); print(round(time.time() - t), "s")
