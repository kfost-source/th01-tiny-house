# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Body panels, glass, lamps and bumpers of the concept truck, cut out of the skins of skin.py. Every part is one solid."""
from skin import *
from skin import kept
FLOOR_ = 891
GAP = 2.0                              # half of the gap between two panels
def arch(w, grow=0, y=(-1300, 1300)):
    """Wheel opening, a smooth curve; grow: moved outward."""
    t = np.radians(np.linspace(-8, 188, 29)); x, z = 512 * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** .82, 432 + 526 * np.sign(np.sin(t)) * np.abs(np.sin(t)) ** .80; d = np.gradient(np.c_[x, z], axis=0); n = np.c_[d[:, 1], -d[:, 0]] / np.hypot(*d.T)[:, None]; q = np.c_[x, z] + grow * n + [w, 0]
    q = [tuple(map(float, v)) for v in q]; return side(make_face(Curve() + [Spline(*q), Polyline(q[-1], (q[-1][0], 100), (q[0][0], 100), q[0])]), *y)


CLAD = [(-1300, 100), (4600, 100), (4600, 800), (4290, 800), (3990, 742), (3890, 742), (3010, 742), (2925, 575), (560, 604), (440, 742), (-440, 742), (-560, 690), (-1080, 830), (-1300, 830)]
DLO = [(895, 1344), (925, 1728), (1185, 1776), (2215, 1768), (2923, 1303)]; DLO_R = [190, 45, 200, 40, 12]
FDOOR = [(1740, 100), (1743, 597), (1762, 961), (1728, 1325), (1722, 1500), (2836, 1500), (2836, 1302), (2876, 961), (2850, 574), (2850, 100)]
RDOOR = [(1360, 260), (1140, 605), (905, 975), (822, 1115), (785, 1269), (783, 1500), (1722, 1500), (1728, 1325), (1762, 961), (1743, 597), (1740, 100), (1360, 100)]
TUNNEL = [(285, 560), (285, 1010), (493, 1199), (795, 1207), (822, 1115), (905, 975), (1140, 605), (1140, 560)]
LAMP_F = [(3911, 1122), (3990, 1028), (4500, 1028), (4500, 1122)]; LAMP_R = [(-1300, 1123), (-812, 1123), (-775, 1150), (-775, 1227), (-1300, 1227)]
SPOT = (626, 985, 146, 313)            # upright lamps: middle, width, height
slab = lambda pts, r=0, g=0, y=(-1300, 1300): side(offset(closed(pts, r), g) if g else closed(pts, r), *y)
half = lambda a, b: box((-1400, 4700), (a, b), (0, 2100))
capsule = lambda w, h: RectangleRounded(w, h, min(w, h) / 2 - .01)


def minus(s, *t):
    for q in t: s = s - q
    return one(s)


def body(which=("paint", "lamps", "plastic", "cab")):
    """{name: (shape, finish, mirrored to the other side as well)}"""
    A, B = kept("paint", lambda: lower(0)), kept("paint_in", lambda: lower(-28, -28)); C, D = kept("clad2", lambda: lower(9, z0=372, nose=42, tail=22)), kept("clad_in", lambda: lower(-30, -30, nose=-20, tail=-25)); L0, L1 = kept("lamp", lambda: lower(1.5)), kept("lamp_in", lambda: lower(-14, -14)); E0 = kept("deep", lambda: lower(-24, -24))
    G, G6, G42 = kept("cab", lambda: cabin(0)), kept("cab_glass", lambda: cabin(-6)), kept("cab_in", lambda: cabin(-42)); cab_hole = kept("cab_hole", lambda: cabin(-55)); out = {}
    clad = slab(CLAD, [0, 0, 0, 0, 60, 0, 0, 40, 40, 0, 0, 60, 30, 0]); flare = [arch(w, 56) for w in WHEELS]; hole = [arch(w) for w in WHEELS]
    dark = clad + flare[0] + flare[1]                                    # everything that is not painted
    if {'paint'} & set(which): paint = one(A - B); paint = minus(paint, dark, box((-1053, 330), (-655, 655), (800, 1500)), cab_hole, box((-1300, 4500), (-1300, 1300), (0, 560)))
    if {'paint'} & set(which): paint = minus(paint, box((600, 2900), (-820, 820), (1200, 1500)))
    lampf, lampr = slab(LAMP_F, [30, 14, 0, 0]), slab(LAMP_R, [0, 20, 20, 20, 0]); frontb, rearb = slab(LAMP_F, [30, 14, 0, 0], 9), slab(LAMP_R, [0, 20, 20, 20, 0], 8)
    y, z, w, h = SPOT; spot = {g: [front(Pos(s * y, z) * capsule(w + g, h + g), 3900, 4500) for s in (1, -1)] for g in (4, 0, -26, -50)}
    if {'paint'} & set(which): paint = minus(paint, frontb, rearb, *spot[4])
    P1 = half(0, 1300)
    if "paint" in which:
        # painted panels
        hood = above(closed([(3005, -835), (3400, -862), (3900, -862), (4150, -815), (4500, -760), (4500, 760), (4150, 815), (3900, 862), (3400, 862), (3005, 835)], [30, 200, 200, 200, 0, 0, 200, 200, 200, 30]), 1135, 1500); hood_in = above(offset(closed([(3005, -835), (3400, -862), (3900, -862), (4150, -815), (4500, -760), (4500, 760), (4150, 815), (3900, 862), (3400, 862), (3005, 835)], [30, 200, 200, 200, 0, 0, 200, 200, 200, 30]), -2 * GAP), 1135, 1500)
        out["Hood"] = (common(paint, hood_in), "PAINT", 0); rest = minus(paint, hood)
        out["Front panel between the lamps"] = (minus(common(rest, box((4090 + GAP, 4500), (-1300, 1300), (560, 1500))), common(A, front(RectangleRounded(990, 128, 34).moved(Location((0, 932))), 4000, 4500)) - kept("press", lambda: lower(-5, -5))), "PAINT", 0)
        P1 = half(0, 1300)
        wing = one(rest & (box((2856, 4090 - GAP), (842, 1300), (560, 1500)) + box((4000, 4500), (700, 1300), (1125, 1500))) - slab(FDOOR, 0, GAP)); out["Front fender"] = (wing, "PAINT", 1); out["Cowl under the windscreen"] = (common(rest, box((2850, 3001), (-838, 838), (1150, 1500))), "PLASTIC", 0)
        out["Front door"] = (common(paint, P1, slab(FDOOR, 0, -GAP)), "PAINT", 1); out["Rear door"] = (common(paint, P1, slab(RDOOR, 0, -GAP)), "PAINT", 1)
        tun = [0, 0, 60, 0, 0, 0, 0, 0]; out["Gear tunnel door"] = (common(paint, P1, slab(TUNNEL, tun, -GAP)), "PAINT", 1)
        gate = front(closed([(-772, 836), (772, 836), (772, 1500), (-772, 1500)], [22, 22, 0, 0]), -1300, -1040); gate_in = front(closed([(-768, 840), (768, 840), (768, 1500), (-768, 1500)], [20, 20, 0, 0]), -1300, -1057)
        halves = sorted([s for s in ((A - B) & gate_in).cut(rearb).solids() if s.volume > 1e5], key=lambda s: s.center().Z); out["Tailgate, lower panel"] = (halves[0], "PAINT", 0); out["Tailgate, upper panel"] = (halves[-1], "PAINT", 0)
        E1 = kept("bone2", lambda: lower(-52, -44, round_=False, nose=-52, tail=-92)); E2 = kept("bone2_in", lambda: lower(-58, -50, round_=False, nose=-58, tail=-98)); bone = one(E1 - E2); bone = minus(bone, arch(0, 30), arch(3449, 30), box((-1062, 330), (-662, 662), (790, 1500)), box((560, 2960), (-840, 840), (1180, 1500)), box((-1300, 3900), (-1300, 1300), (0, 480)), box((3900, 4500), (-1300, 1300), (0, 792)), box((325, 546), (-660, 660), (1180, 1500)), box((-1300, -600), (-1300, 1300), (0, 640))); out["Inner body, stand-in"] = (bone, "BLACK", 0)
        out["Tailgate, inner panel"] = (one(kept("gate_in", lambda: lower(-31, -31)) & box((-1140, -1046), (-745, 745), (FLOOR_ - 34, 1344))), "DARK", 0)
        side_ = minus(common(paint, P1, box((-1300, 800), (0, 1300), (560, 1500))), gate, slab(RDOOR, 0, GAP), slab(TUNNEL, tun, GAP)); out["Bed side"] = (one(side_ & box((-1300, 800), (656, 1300), (0, 1500))), "PAINT", 1)
    if "lamps" in which:
        # lamps
        lens = one(L0 - L1); spots = spot[4]
        bar = minus(common(lens, lampf), *spots).solids() if False else (common_all(lens, lampf, spots)); bar = sorted(bar, key=lambda s: s.center().Y); out["Light bar, middle"] = (bar[1], "LAMPWHITE", 0); out["Light bar, end"] = (bar[2], "LAMPWHITE", 1)
        shellb = one(A - E0); rim = sorted((shellb & frontb).solids(), key=lambda s: -s.volume)[0]; rim = (rim - lampf); rim = [s for t in [rim - spots[0] - spots[1]] for s in t.solids() if s.volume > 2000]
        for i, s in enumerate(sorted(rim, key=lambda s: (round(abs(s.center().Y)), s.center().Z))): out[f"Black edge of the light bar {i + 1}"] = (s, "GLOSS", 0)
        proud, back = kept("proud", lambda: lower(9, 9)), kept("proud_in", lambda: lower(-22, -22)); sh = one(proud - back); a, b, c = spot[0][0], spot[-26][0], spot[-50][0]
        out["Upright lamp, housing"] = (one((sh & a) - b), "GLOSS", 1); out["Upright lamp, light ring"] = (one(((L0 - back) & b) - c), "LAMPWHITE", 1); inner = one((A - back) & c)
        leds = [front(Pos(y, z + dz) * RectangleRounded(58, 36, 11), 3900, 4500) for dz in (88, 34, -34, -88)]; out["Upright lamp, dark glass"] = (minus(inner, *leds), "GLOSS", 1)
        for i, q in enumerate(leds): out[f"Upright lamp, lens {i + 1}"] = (one((kept("lamp", None) - back) & q), "LED", 1)
        rl = sorted((common_all(lens, lampr, [box((-1300, 0), (770, 774), (0, 2000)), box((-1300, 0), (-774, -770), (0, 2000))])), key=lambda s: s.center().Y); strip = slab([(-1300, 1150), (-800, 1150), (-800, 1200), (-1300, 1200)])
        for n, s, m in (("Tail lamp in the tailgate", rl[1], 0), ("Tail lamp at the side", rl[2], 1)): out[n + ", red strip"] = (one(s & strip), "LAMPRED", m); v = (s - strip).solids(); [out.__setitem__(f"{n}, dark lens {('below', 'above')[i]}", (q, "REDGLASS", m)) for i, q in enumerate(sorted(v, key=lambda q: q.center().Z))]
    if "plastic" in which:
        # dark plastic: flares, sills, bumpers
        plastic = one(C - D); plastic = one(plastic & dark); plastic = minus(plastic, *hole, slab([(3900, 0), (3965, 372), (4080, 374), (4200, 402), (4370, 462), (4700, 462), (4700, 0)]), slab([(-1400, 0), (-1400, 592), (-1100, 592), (-505, 450), (-480, 0)]))
        side_s = common(plastic, P1)
        out["Under-tray, front"] = (one((side(closed([(4360, 455), (4200, 398), (4080, 370), (3965, 368), (3700, 322), (2825, 322), (2825, 314), (3702, 314), (3968, 359), (4082, 361), (4204, 389), (4360, 446)]), -1000, 1000) & kept("clad_in", None)) - box((2700, 3985), (640, 1100), (0, 900)) - box((2700, 3985), (-1100, -640), (0, 900))), "PLASTIC", 0)
        out["Front bumper"] = None; fb = common(plastic, box((3449, 4500), (-1300, 1300), (0, 1100))); rb = common(plastic, box((-1300, 0), (-1300, 1300), (0, 1100)))
        fb = common(fb, box((3985, 4500), (-1300, 1300), (0, 1100))); rb = common(rb, box((-1300, -560), (-1300, 1300), (0, 1100)))
        gloss = front(closed([(-880, 560), (-520, 548), (-430, 600), (430, 600), (520, 548), (880, 560), (930, 640), (900, 772), (-900, 772), (-930, 640)], [60, 50, 50, 50, 50, 60, 60, 40, 40, 60]), 4060, 4500); mesh = front(Pos(0, 734) * RectangleRounded(1210, 96, 24), 4060, 4500)
        chin = front(closed([(-600, 478), (-545, 540), (-440, 590), (440, 590), (545, 540), (600, 478), (566, 476), (520, 524), (430, 558), (-430, 558), (-520, 524), (-566, 476)]), 4000, 4500)
        out["Front bumper"] = (minus(fb, gloss, chin, mesh), "PLASTIC", 0) if len((fb - gloss - chin - mesh).solids()) == 1 else None
        if out["Front bumper"] is None:
            for i, s in enumerate(sorted((fb - gloss - chin - mesh).solids(), key=lambda s: -s.volume)[:4]): out[f"Front bumper {i + 1}"] = (s, "PLASTIC", 0)
        g = one(fb & gloss); hooks = [front(Pos(s * 500, 640) * RectangleRounded(150, 52, 16), 4060, 4500) for s in (1, -1)]; fogs = [front(Pos(s * 765, 752) * RectangleRounded(230, 22, 8), 3900, 4500) for s in (1, -1)]; out["Gloss panel in the front bumper"] = (minus(g, mesh, *hooks, *fogs), "GLOSS", 0); out["Slim lamp in the bumper"] = (one(kept("mesh", lambda: lower(0, nose=16)) - kept("mesh_in", lambda: lower(-12, nose=4)) & fogs[0]), "LAMPWHITE", 1); out["Tow hook"] = (front(Pos(500, 640) * RectangleRounded(112, 22, 10), 4030, 4322), "SILVER", 1); out["Skid plate under the nose"] = (one((fb & chin) - gloss), "SILVER", 0)
        deep = one(kept("clad2", None) - kept("clad_in", None)); m = one((kept("mesh", lambda: lower(0, nose=16)) - kept("mesh_in", lambda: lower(-12, nose=4))) & mesh)
        slots = [front(Pos(-570 + 57 * i + (28 if r % 2 else 0), 697 + 24.5 * r) * RectangleRounded(46, 14, 6.9), 4000, 4500) for r in range(4) for i in range(21 - r % 2)]; out["Grille mesh"] = (one(m - Compound(children=slots)), "PLASTIC", 0)
        silver = front(closed([(-800, 660), (-800, 742), (-420, 742), (-330, 668), (330, 668), (420, 742), (800, 742), (800, 660), (470, 640), (380, 600), (-380, 600), (-470, 640)], [30, 30, 40, 40, 40, 40, 30, 30, 40, 40, 40, 40]), -1300, -900)
        trim = one(kept("trim2", lambda: lower(9, z0=372, nose=42, tail=30)) - kept("trim_in2", lambda: lower(0, z0=360, nose=0, tail=12))); refl = [front(Pos(s * 630, 690) * RectangleRounded(190, 34, 12), -1300, -900) for s in (1, -1)]
        out["Silver band of the rear bumper"] = (minus(trim & silver, *refl), "SILVER", 0); out["Rear bumper"] = (minus(rb, one(trim & silver)), "PLASTIC", 0); out["Rear reflector"] = (one(trim & refl[0]), "LAMPRED", 1)
        for n, w in (("rear", 0), ("front", 3449)):
            s = common(side_s, box((-558 if w == 0 else 2860, 620 if w == 0 else 3983), (0, 1300), (0, 1100)), flare[0 if w == 0 else 1]); mark = box((3890, 4100), (700, 1300), (815, 925)); out[f"Flare, {n} wheel"] = (one(s - mark) if w else s, "PLASTIC", 1)
            if w: out["Side marker lamp"] = (one(s & mark), "AMBER", 1)
        for n, w in (("rear", 0), ("front", 3449)):
            ring = (arch(w, -3, (662, 1100)) & kept("bone", lambda: lower(-31, -31, tail=-70))) - arch(w, -9, (600, 1300)); wall = arch(w, -3, (656, 661.9)) - box((w - 210, w + 210), (600, 700), (0, 640)); out[f"Wheel well liner, {n}"] = (one(ring - box((w - 900, w + 900), (0, 1300), (0, 372))), "BLACK", 1); out[f"Wheel well wall, {n}"] = (one(wall - box((w - 900, w + 900), (0, 1300), (0, 372))), "BLACK", 1)
        sill = minus(common(side_s, box((500, 2960), (0, 1300), (0, 700))), *flare)
        for i, (n, q) in enumerate((("front door", slab(FDOOR, 0, -GAP)), ("rear door", slab([(1740, 100), (1743, 597), (1743, 900), (900, 900), (1140, 605), (1360, 260)], 0, -GAP)))): out[f"Sill cover, {n}"] = (one(sill & q), "PLASTIC", 1)
        cutr = slab([(1740, 100), (1743, 597), (1743, 900), (900, 900), (1140, 605), (1360, 260), (1470, 100)], 0, GAP); ends = sorted(((sill - cutr) - slab(FDOOR, 0, GAP)).solids(), key=lambda s: -s.volume)
        for i, s in enumerate([s for s in ends if s.volume > 5000]): out[f"Sill cover, piece {i + 1}"] = (s, "PLASTIC", 1)
    if "cab" in which:
        # glasshouse
        G = minus(G, A); glass = one(G - G6); frame = one(G - G42)
        dlo = slab(DLO, DLO_R); dlo_b = slab(DLO, DLO_R, 12); pil = slab([(1600, 1900), (1617, 1200), (1838, 1200), (1762, 1900)]); wind = front(closed([(-800, 1296), (800, 1296), (612, 1772), (-612, 1772)], [40, 40, 45, 45]), 2150, 3200); wind_b = front(offset(closed([(-800, 1296), (800, 1296), (612, 1772), (-612, 1772)], [40, 40, 45, 45]), 2), 2150, 3200)
        back = front(closed([(-735, 1385), (735, 1385), (590, 1742), (-590, 1742)], [40, 40, 45, 45]), 300, 760); back_b = front(offset(closed([(-735, 1385), (735, 1385), (590, 1742), (-590, 1742)], [40, 40, 45, 45]), 2), 300, 760)
        roof = above(closed([(1030, -545), (2215, -520), (2215, 520), (1030, 545)], 50), 1700, 1950); roof_b = above(offset(closed([(1030, -545), (2215, -520), (2215, 520), (1030, 545)], 50), 2), 1700, 1950); tail_r = above(closed([(660, -560), (1012, -555), (1012, 555), (660, 560)], 30), 1700, 1950); tail_b = above(offset(closed([(660, -560), (1012, -555), (1012, 555), (660, 560)], 30), 2), 1700, 1950)
        out["Windscreen"] = (one(glass & wind), "GLASS", 0); out["Back window"] = (one(glass & back), "GLASSDARK", 0); out["Roof glass"] = (one(glass & roof), "GLASSDARK", 0); out["Rear roof panel"] = (one(glass & tail_r), "GLOSS", 0)
        sg = one(glass & half(300, 1300)) & dlo; v = sorted((sg - slab([(1600, 1900), (1617, 1200), (1838, 1200), (1762, 1900)], 0, 3)).solids(), key=lambda s: -s.volume)[:2]; v.sort(key=lambda s: -s.center().X); out["Rear side window"] = (v[0], "GLASSDARK", 1); out["Front side window"] = (v[1], "GLASS", 1); out["Pillar cover between the doors"] = (one(sg & pil), "GLOSS", 1)
        out["Pillar lining between the doors"] = (one((kept("cab_lin", lambda: cabin(-10)) - G42) & half(300, 1300) & slab([(1540, 1900), (1560, 1200), (1890, 1200), (1820, 1900)]) & box((1400, 2000), (300, 1300), (1350, 1762))), "BLACK", 1)
        out["Window seal"] = (one(one(glass & half(300, 1300)) & slab(DLO, DLO_R, 11.4) - slab(DLO, DLO_R, .6) - out["Windscreen"][0]), "BLACK", 1)
        frame = minus(frame, dlo_b, wind_b, back_b, roof_b, tail_b); blackA = slab([(2232, 1900), (2232, 1772), (2960, 1296), (3400, 1200), (3400, 1900)]); af = (frame & blackA).solids(); pf = (frame - blackA).solids()
        for i, s in enumerate(sorted([s for s in pf if s.volume > 3e4], key=lambda s: -s.volume)): out[f"Cab frame {i + 1}"] = (s, "PAINT", 0)
        for i, s in enumerate(sorted([s for s in af if s.volume > 3e4], key=lambda s: -s.volume)): out[f"Windscreen frame {i + 1}"] = (s, "GLOSS", 0)
    return {k: v for k, v in out.items() if v}


def common_all(a, b, cut):
    r = a & b
    for q in cut: r = r - q
    return [s for s in r.solids() if s.volume > 3000]


if __name__ == "__main__":
    import sys, time, json; from pathlib import Path
    who = sys.argv[1]; t = time.time(); o = body((who,)); W = Path(__file__).resolve().parents[2] / "_scratch/truck/view"; W.mkdir(parents=True, exist_ok=True); [f.unlink() for f in W.glob(f"body_{who}_*.stl")]; L = []
    for i, (n, (s, fin, m)) in enumerate(o.items()):
        for k, q in enumerate([s, flip(s)] if m else [s]): f = W / f"body_{who}_{i:02d}_{k}.stl"; export_stl(q, str(f), tolerance=.6, angular_tolerance=.12); L.append([f.name, fin])
        print(f"{n:45s} {fin:9s} {s.volume / 1e6:8.2f} l {s.is_valid} {len(s.solids())}", [round(v) for v in (*s.bounding_box().min, *s.bounding_box().max)])
    (W / f"body_{who}.json").write_text(json.dumps(L)); print(round(time.time() - t), "s")
