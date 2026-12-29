# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""The two outdoor climate units on their uprights at the rear wall: mount, warm trays with foam, cords and boot, one drain through the wall into the sink's drain, foot joints, refrigerant pipes, gutter over the rear door, drip cap. Plan axes. Sizes and sources: cad/route/outdoor_units.yaml. PROVISIONAL, design stage.
"""
import math
import yaml
from build123d import Circle, Face, FilletPolyline, Line, Location, Plane, Polyline, Pos, RegularPolygon, Rot, Shell, Solid, ThreePointArc, Torus, Vector, Wire, extrude, make_face, sweep
from spec import ROOT, Model
from models.ceiling_water import cube, one, slope, straight
from models.shapes import Group, at_z, box, group, pipe, rod, soft
D = group("outdoor_units"); A0 = (0, 0, 0); NAMES = ("lower", "upper"); WHO = ("rooms", "garden")
U, P, T, J = D["upright"], D["post"], D["tray"], D["joint"]
STUB = 0 if D["arm"]["stub_y"][0] < U["y"][0] else 1      # the upright whose posts stand in stubs beside its arms
C12 = group("climate_draft12")      # what climate asked after draft 12


def hexagon(across, h, at, axis="z"): return Pos(*at) * {"z": Rot(0, 0, 0), "x": Rot(0, 90, 0), "y": Rot(-90, 0, 0)}[axis] * extrude(RegularPolygon(across / 2, 6, major_radius=False), h)
def tube(b, t, axis): i = "xyz".index(axis); return cube(b) - cube([(v + (-1 if k % 2 == 0 else 1)) if k // 2 == i else v + (t if k % 2 == 0 else -t) for k, v in enumerate(b)])


def wall_bolts():
    """[(y, z)] of all six bolts through the rear wall's outer skin."""
    return [(y, z) for y in U["y"] for z in D["wall_bolt"]["z"]]


def posts(): return [(x, y) for x in P["x"] for y in P["y"]]


def units(g):
    q = D["unit"]; (x0, x1), (y0, y1) = q["x"], q["y"]; t, W, H = x1 - x0, y1 - y0, q["z"][0][1] - q["z"][0][0]; r = q["fan"]; cy, cz = r + 40, H / 2 + 8; at = lambda x, y, z: [(x0 + x, y0 + y, u[0] + z) for u in q["z"]]; f = q["foot"]; fz = f["high"]
    body = soft(box(t, W, H - fz), 14, lambda e: abs((e @ 1 - e @ 0).Z) > H * .8); body = soft(body, 4, at_z(H - fz)) - rod(r + 4, 120, (t - 119, cy, cz - fz), "x")
    for i in range(16): body -= box(6, 170, 8, (t - 4, W - 200, 60 + i * 22))
    g.add("HPM-4101", "Outdoor climate unit, housing", body, at(0, 0, fz), "FIN-QO-CERAMIC", kg=q["kg"] - 2, label="ASSUMED"); grid = rod(r + 3, 4, axis="x") - rod(r - 3, 6, (-1, 0, 0), "x") + rod(26, 4, axis="x")
    for k in range(1, 9): R = 26 + (r - 26) * k / 9; grid += rod(R + 1.5, 3, axis="x") - rod(R - 1.5, 5, (-1, 0, 0), "x")
    for k in range(8): grid += Rot(45 * k, 0, 0) * box(3, 4, r - 18, (0, -2, 18))
    g.add("HPM-4102", "Outdoor climate unit, grille", grid, at(t - 4.2, cy, cz), "FIN-QO-PIPEDARK", kg=.4, label="ASSUMED", points={"middle": (0, 0, 0)}); fan = rod(38, 40, axis="x")
    for k in range(3): fan += Rot(120 * k, 0, 0) * Pos(18, 0, 30) * Rot(0, 0, 32) * box(4, 120, r - 48, (-2, -60, 0))
    g.add("HPM-4103", "Outdoor climate unit, fan", fan, at(t - 62, cy, cz), "FIN-QO-DARK", kg=.8, label="ASSUMED", points={"middle": (0, 0, 0)})
    w, s = f["wide"], f["side"]; foot = box(t, w, fz - .2) - box(t + 2, w - 2 * s, fz, (-1, s, f["t"]))
    for x in P["x"]: foot -= rod(J["sleeve"][0] / 2 + .3, 20, (x - x0, w / 2, -5))
    g.add("HPM-4104", "Outdoor climate unit, foot, outline", foot, [p for y in P["y"] for p in at(0, y - y0 - w / 2, 0)], "FIN-QO-ZINC", kg=.4, label="ASSUMED")


def mount(g):
    """Two welded uprights with arms and struts, bolts, pads, sleeves, caps, eight posts with their bolts: shell's list, items 1 to 5."""
    (X0, X1), (z0, z1), s, t = U["x"], U["z"], U["side"] / 2, U["t"]; a, b, bo = D["arm"], D["wall_bolt"], P["bolt"]; (h, w, st), (e1, e0) = a["strut"]["size"], a["strut"]["ends"]; levels = D["levels"]
    for i, y in enumerate(U["y"]):
        m = tube([X0, X1, y - s, y + s, z0, z1], t, "z"); stubbed = i == STUB
        for L in levels:
            m = m + tube([X1, a["to_x"], y - s, y + s, L - 2 * s, L], t, "x")
            u, v = Vector(e1[0], y, L + e1[1]), Vector(e0[0], y, L + e0[1]); d = (v - u).normalized(); pl = Plane(origin=u - d * 60, x_dir=(0, 1, 0), z_dir=d); l = (v - u).length + 120
            outer, inner = (extrude(pl * make_face(Polyline((-p, -q), (p, -q), (p, q), (-p, q), close=True)), l) for p, q in ((h / 2, w / 2), (h / 2 - st, w / 2 - st))); m = m + ((outer - inner) & cube([X1, a["to_x"], y - s - 1, y + s + 1, L - 400, L - 2 * s]))
            if stubbed:
                for x in P["x"]: m = m + tube([x - s, x + s, a["stub_y"][0], a["stub_y"][1], L - 2 * s, L], t, "y")
        for z in b["z"]: m -= rod(b["hole"] / 2, 60, (X0 - 5, y, z), "x")
        for x, py in posts():
            if (py == P["y"][1]) != (i == 1): continue
            for L in levels: m -= rod(P["hole"] / 2, 2 * s + 10, (x, py, L - 2 * s - 5)); m -= rod(bo["hole"] / 2, 60, (x - 30, py, L - bo["below"]), "x") if stubbed else rod(bo["hole"] / 2, 60, (x, py - 30, L - bo["below"]), "y")
        g.add(f"HPM-420{i + 1}", f"Upright of the outdoor units with two arms and struts, welded, {('door side', 'corner side')[i]}{', with four stubs' if stubbed else ''}, provisional", one(m), [A0], "FIN-QO-ALU", "aluminium")
    W = wall_bolts(); (wd, wt), (hd, hh), (sd, sl) = b["washer"], b["head"], b["sleeve"]; g.add("HPM-4203", "Wall bolt of an upright, M8 x 55, with washer", rod(b["d"] / 2, b["long"], (-b["long"], 0, 0), "x") + rod(wd / 2, wt, (-wt, 0, 0), "x") + hexagon(hd, hh, A0, "x"), [(X1 + wt, y, z) for y, z in W], "FIN-QO-STEEL", "stainless", points={"tip": (-b["long"], 0, 0)})
    c = U["cap"]; g.add("HPM-4204", "Sleeve in an upright round a wall bolt", rod(sd / 2, sl, axis="x") - rod(b["hole"] / 2, sl + 2, (-1, 0, 0), "x"), [(X0 + t, y, z) for y, z in W], "FIN-QO-STEEL", "stainless", points={"end": A0})
    pw, ph, pt = b["pad"]; pad = lambda lo, hi: box(pt, pw, hi - lo, (0, -pw / 2, lo)) - rod(b["hole"] / 2, 9, (-3, 0, 0), "x"); x = D["skin_x"] + .1; y = U["y"][0]; g.add("HPM-4205", "Plastic pad behind an upright at a wall bolt", pad(-ph / 2, ph / 2), [(x, y, z) for z in b["z"][1:]], "FIN-QO-LID", "polyethylene"); g.add("HPM-4206", "Plastic pad behind an upright over the floor's edge angle", pad(.2, ph / 2), [(x, y, b["z"][0])], "FIN-QO-LID", "polyethylene")
    i = s - t - .1; plug = box(2 * i, 2 * i, c, (-i, -i, 0)); level = levels[0] - s, levels[1] - s; g.add("HPM-4207", "Plastic cap in the end of upright, arm or stub", plug, [(X0 + s, y, z) for y in U["y"] for z in (z0, z1 - c)] + [Location((a["to_x"] - c, y, z), (0, 90, 0)) for y in U["y"] for z in level] + [Location((x, a["stub_y"][0] + c, z), (90, 0, 0)) if STUB == 0 else Location((x, a["stub_y"][1] - c, z), (-90, 0, 0)) for x in P["x"] for z in level], "FIN-QO-BLACK", kg=.011, label="ASSUMED")
    # posts: own zero at the arm's upper face
    r, (rd, rt), (pd, pt) = P["d"] / 2, P["ring"], J["plate"]; top = P["above"]; post = rod(r, P["below"] + top - pt, (0, 0, -P["below"])) - rod(r - P["t"], P["below"] + top - pt - J["plug"] + 1, (0, 0, -P["below"] - 1)) + (rod(rd / 2, rt) - rod(r - 1, rt + 2, (0, 0, -1))) + rod(pd / 2, pt, (0, 0, top - pt)) - rod(bo["d"] / 2 + .05, 60, (0, 0, top - 27)) - rod(J["pin"]["d"] / 2 + .05, 60, (-30, 0, top - J["pin"]["down"]), "x")
    for n, y, ax, words in ((4211, P["y"][0], "yx"[STUB == 0], "door side"), (4212, P["y"][1], "yx"[STUB == 1], "corner side")):
        at = [(x, y, L) for x in P["x"] for L in levels]; lo = tuple(-30 if k == ax else -bo["below"] if k == "z" else 0 for k in "xyz"); g.add(f"HPM-{n}", f"Post under a foot of an outdoor unit, with ring, plate and plug, {words}", post - rod(bo["hole"] / 2, 60, lo, ax), at, "FIN-QO-STEEL", "stainless")
        L_, half = bo["long"], U["side"] / 2; off = lambda v: tuple(v if k == ax else -bo["below"] if k == "z" else 0 for k in "xyz"); s1 = rod(bo["d"] / 2, L_, off(-half - 1.6), ax) + rod(8, 1.5, off(-half - 1.6), ax) + hexagon(13, 5.3, off(-half - 6.9), ax) + rod(8, 1.5, off(half + .1), ax) + hexagon(13, 8, off(half + 1.6), ax); g.add(f"HPM-{n + 2}", f"Bolt M8 x 60 across a post, with nut and washers, {words}", s1, at, "FIN-QO-STEEL", "stainless")


def feet(g):
    """What lies between post and unit: two rubber rings, washer, sleeve, bolt, and the rubber hat over the collar. Own zero at the post's top."""
    ft = D["unit"]["foot"]["t"]; r, (so, si), rb, wa = J["plate"][0] / 2, J["sleeve"], J["rubber"], J["washer"]; at = [(x, y, L + P["above"]) for x, y in posts() for L in D["levels"]]; hole = so / 2 + .2; top = 2 * rb + ft
    g.add("HPM-4221", "Rubber ring under and over a unit's foot", rod(r, rb - .1) - rod(hole, rb + 2, (0, 0, -1)), [(x, y, z + d) for x, y, z in at for d in (.05, rb + ft + .05)], "FIN-QO-SEAL", "rubber"); g.add("HPM-4222", "Steel washer over a unit's foot, wider than its slot", rod(r, wa) - rod(si / 2, wa + 2, (0, 0, -1)), [(x, y, z + top) for x, y, z in at], "FIN-QO-STEEL", "stainless")
    g.add("HPM-4223", "Sleeve in a unit's foot, sets the squeeze", rod(so / 2, top - .1) - rod(si / 2, top + 2, (0, 0, -1)), [(x, y, z + .05) for x, y, z in at], "FIN-QO-STEEL", "stainless"); l = top + wa; (sd, sl, so_) = J["split"]; tip = l + J["nut"] + J["over"]; zp = l + J["nut"] + so_; g.add("HPM-4224", "Stud M8 in a post's head for a unit's foot", rod(4, tip + J["stud_down"], (0, 0, -J["stud_down"])) - rod(sd / 2 + .1, 60, (-30, 0, zp), "x") - rod(J["pin"]["d"] / 2 + .05, 60, (-30, 0, -J["pin"]["down"]), "x"), at, "FIN-QO-STEEL", "stainless", points={"tip": (0, 0, -J["stud_down"])}); g.add("HPM-4227", "Spring pin 3 through post, plug and stud, flush", rod(J["pin"]["d"] / 2, P["d"], (-P["d"] / 2, 0, -J["pin"]["down"]), "x"), at, "FIN-QO-STEEL", "stainless"); g.add("HPM-4226", "Low nut M8 on the washer over a unit's foot, glued", hexagon(13, J["nut"], (0, 0, l + .02)) - rod(4.02, 20, (0, 0, l - 5)), at, "FIN-QO-STEEL", "stainless"); g.add("HPM-4228", "Split pin 2 through the stud over the nut", rod(sd / 2, sl, (-sl / 2, 0, zp), "x"), at, "FIN-QO-STEEL", "stainless")
    d, t, up = J["hat"]; z = T["collar"]["z"] - P["above"] + up; g.add("HPM-4225", "Rubber hat on a post over the tray's collar", rod(d / 2, t) - rod(P["d"] / 2 + .1, t + 2, (0, 0, -1)), [(x, y, q + z) for x, y, q in at], "FIN-QO-SEAL", "rubber")


def outline(which, inset=0.0):
    """Corners of the tray seen from above, `inset` inside its outer edge."""
    (x0, x1), (y0, y1), (a, b), i = T["x"], T["y"], T["tongue"][which], inset; xt = T["tongue_x"]; return [(xt + i, a + i), (x0 + i, a + i), (x0 + i, y0 + i), (x1 - i, y0 + i), (x1 - i, y1 - i), (x0 + i, y1 - i), (x0 + i, b - i), (xt + i, b - i)]


def prism(pts, z0, z1): return Pos(0, 0, z0) * extrude(make_face(Polyline(*pts, close=True)), z1 - z0)


def over_floor(which, low, n=24, R=700):
    """Everything over the tray's floor: many flat faces that rise from the spout by T["fall"], 80 high at their edge."""
    x, y = T["spout"][which]; c = [(x + R * math.cos(2 * math.pi * k / n), y + R * math.sin(2 * math.pi * k / n)) for k in range(n)]; lo = [(*p, low + T["fall"] * R) for p in c]; hi = [(*p, low + 100) for p in c]; f = lambda *p: Face(Polyline(*p, close=True).wire()); a = (x, y, low)
    return Solid(Shell([f(lo[k], lo[(k + 1) % n], a) for k in range(n)] + [f(lo[k], lo[(k + 1) % n], hi[(k + 1) % n], hi[k]) for k in range(n)] + [f(*hi)]))


def under_rim(L):
    """Everything below the slanting rim."""
    (y0, y1), (a, b) = T["y"], T["rim"]; k = (b - a) / (y1 - y0); side = [(y0 - 9, L - 60), (y1 + 9, L - 60), (y1 + 9, L + a - 9 * k), (y0 - 9, L + b + 9 * k)]; return extrude(Plane.YZ.offset(4800) * make_face(Polyline(*side, close=True)), 420)


def floor_z(which, x, y): sx, sy = T["spout"][which]; return D["levels"][which == "upper"] + T["under"] + T["fall"] * math.hypot(x - sx, y - sy)


def cord_way(which):
    """The cord under the sloping floor. More corners in every run, one of them where it passes the spout nearest, so that it stays under the sheet within 0.6."""
    d = D["cord"]["d"]; sx, sy = T["spout"][which]; q = D["cord"][which]; z = lambda x, y: round(floor_z(which, x, y) - T["sheet"] - d / 2 - .4, 3); way = [(*q[0], z(*q[0]))]
    for (a, b), (u, v) in zip(q, q[1:]):
        l = math.hypot(u - a, v - b); t = ((sx - a) * (u - a) + (sy - b) * (v - b)) / l ** 2; 
        near = [t] if min(t, 1 - t) * l > 60 else []; marks = [0, *near, 1]; more = [p + (e - p) * j / n for p, e in zip(marks, marks[1:]) for n in [int((e - p) * l // 80) + 1] for j in range(1, n)]
        way += [(x, y, z(x, y)) for x, y in ((a + p * (u - a), b + p * (v - b)) for p in sorted(near + more + [1]))]
    straight_on = lambda a, b, c: (Vector(*b) - Vector(*a)).get_angle(Vector(*c) - Vector(*b)) < .02      # a corner that is none has no bend
    return [q for i, q in enumerate(way) if not (0 < i < len(way) - 1 and straight_on(way[i - 1], q, way[i + 1]))]


def trays(g):
    s, i, n, c, S = T["sheet"], T["side"], T["notch"], T["collar"], T["sump"]; co = D["cord"]; r = co["d"] / 2; (bo, bi), w = D["boot"]["pipe"], D["wall_pipe"]
    for k, which in enumerate(NAMES):
        L = D["levels"][k]; low = L + T["under"]; rim = under_rim(L); O, M, I = outline(which), outline(which, i), outline(which, i + s); hollow = prism(I, low - 40, low + 90) & over_floor(which, low); body = prism(M, low - 40, low + 90) & over_floor(which, low - s) & rim; sx, sy = T["spout"][which]
        cut = [cube([*n["x"], T["y"][1] - i - s - 5, T["y"][1] + 1, L + n["z"], L + 200])]; metal = body - hollow; foam = (prism(O, L + .05, low + 90) & rim) - body
        for x, y in posts(): metal = metal - rod(c["d"] / 2 - s / 2, 90, (x, y, L)) + (rod(c["d"] / 2, c["z"] - .05, (x, y, L + .05)) - rod(c["d"] / 2 - s, 99, (x, y, L - 5))); foam -= rod(c["d"] / 2, 60, (x, y, L - 5))
        if which == "lower":
            a0, a1, b0, b1 = S["box"]; f = S["foam"]; W = w["way"]; hole = straight((4822, sy, W[0][2] - .4), (4841, sy, W[0][2] + .2), bo / 2 + .1); ring = rod(w["ring"][0] / 2, a0 - .1 - T["tongue_x"] - 3, (T["tongue_x"] + 3, sy, 249.8), "x")
            metal = metal - cube([a0 + s, a1 - s, b0 + s, b1 - s, S["floor"], low + 20]) + (cube([a0, a1, b0, b1, S["floor"], low + 3]) - cube([a0 + s, a1 - s, b0 + s, b1 - s, S["floor"] + s, low + 30]) - hollow) - hole; foam = foam + cube([*f[:4], f[4], L + .05]) - cube([a0, a1, b0, b1, S["floor"], low + 20]) - ring - straight((4822, sy, W[0][2] - .4), (4841, sy, W[0][2] + .2), bo / 2 + .8)
            g.add("HPM-4231", "Rubber ring round the drain pipe in the lower tray's spout", ring - hole, [A0], "FIN-QO-SEAL", "rubber")
        else: cl = low - C12["boot"]["collar_to"]; metal = metal - rod(bi / 2 - .8, 40, (sx, sy, low - 20)) + (rod(bi / 2 - .2, cl, (sx, sy, low - cl)) - rod(bi / 2 - .8, 200, (sx, sy, low - 150))); metal = metal - rod(bi / 2 - .8, 200, (sx, sy, low - 150)); foam -= rod(bo / 2 + .1, 60, (sx, sy, L - 10)) + rod(D["boot"]["cable"] / 2 + .2, 60, (sx + C12["boot"]["cable_middle"], sy, L - 10))
        cord = pipe(cord_way(which), co["d"], 0, 8); foam -= pipe(cord_way(which), co["d"] + .2, 0, 8); small = []
        for key, words in (("thermostat", "Thermostat of the {} tray, under its sheet, outline"), ("cut_out", "Cut-out at 60 °C of the {} tray, reset by hand, outline"), ("fuse", "Heat fuse of about 80 °C of the {} tray, outline")): q = co[key]; x, y = q["at"]; a, b, h = q["size"]; z = floor_z(which, x - a / 2, y + b / 2) - s - h - .4; p = cube([x - a / 2, x + a / 2, y - b / 2, y + b / 2, z, z + h]); foam -= cube([x - a / 2 - .1, x + a / 2 + .1, y - b / 2 - .1, y + b / 2 + .1, z - .1, z + h + 3]); small.append((words.format(which), p))
        for q in cut: metal, foam = metal - q, foam - q
        low_eye, h = co["eye"], co["eye"]["size"]; (x, y), (u, v), (m, o) = low_eye["spout"][which], low_eye["notch"], low_eye["contact"]; f = floor_z(which, u + h[0], v + h[1]) + .6
        small += [(f"Thermometer near the {which} tray's spout, outline", cube([x, x + h[0], y, y + h[1], floor_z(which, x + h[0], y + h[1]) + .6, floor_z(which, x + h[0], y + h[1]) + .6 + h[2]])), (f"Thermometer at the {which} tray's notch, outline", cube([u, u + h[0], v, v + h[1], f, f + h[2]])), (f"Water contact {low_eye['under']} under the {which} tray's notch, outline", cube([m, m + h[0], o, o + h[1], L + n["z"] - low_eye["under"], L + n["z"] - low_eye["under"] + h[2]]) + cube([m, m + h[0], o + h[1] - 1, o + h[1] + 5.2, L + n["z"] - low_eye["under"] + 4, L + n["z"] - low_eye["under"] + h[2]]))]
        b = 4240 + 10 * k; g.add(f"HPM-{b}", f"Warm tray under the {which} outdoor unit, provisional", one(metal), [A0], "FIN-QO-ALU", "aluminium"); f1 = one(foam); g.add(f"HPM-{b + 1}", f"Foam round and under the {which} warm tray", f1, [A0], "FIN-QO-LINER", kg=round(f1.volume * 35e-9, 3), label="ASSUMED"); g.add(f"HPM-{b + 2}", f"Heating cord under the {which} tray's floor, 5 mm, with earthed braid", cord, [A0], "FIN-QO-BLACK", kg=.33, label="ASSUMED", points={"start": cord_way(which)[0]})
        for j, (words, p) in enumerate(small): g.add(f"HPM-{b + 3 + j}", words, p, [A0], "FIN-QO-BLACK", kg=.02, label="ASSUMED", level="L1")
    q, c = D["boot"], C12["boot"]; x, y = T["spout"]["upper"]; (z0, z1), sl, (t0, t1), (r0, r1), (s0, s1) = c["z"], c["sleeve"], c["turns"]["z"], c["ring"]["z"], c["slot"]["z"]; top = D["levels"][1] + T["under"] - s - .05; h = q["side"] / 2; e = q["cable"] / 2; cm = c["cable_middle"]; si = sl["inside"] / 2; so = si + sl["wall"]
    g.add("HPM-4261", "Pipe from the upper tray's spout down into the lower tray, ends in open air", rod(bo / 2, top - q["pipe_to"], (x, y, q["pipe_to"])) - rod(bi / 2, 900, (x, y, 200)), [A0], "FIN-QO-PIPE", "polyethylene"); g.add("HPM-4264", "Aluminium sleeve on that pipe's end, slides up 20 with the boot to free the lower tray", rod(so, sl["to"] - sl["from"], (x, y, sl["from"])) - rod(si, 900, (x, y, 200)), [A0], "FIN-QO-ALU", "aluminium")
    end = c["cable"]["z"][1] - s - 2; tail = one(rod(e, end - (t0 + t1) / 2, (x + cm + .1, y, (t0 + t1) / 2)) + Pos(x, y, (t0 + t1) / 2) * Torus(cm + .1, e)); room = lambda k, a, b: rod(e + k, b - a, (x + cm + .1, y, a)); f = cube([x - h, x + h, y - h, y + h, z0, z1]) - rod(bo / 2 + .1, 900, (x, y, 200)) - rod(so + .05, sl["to"] + .1 - 200, (x, y, 200)) - room(.1, t0 - 1, z1 + 9) - rod(cm + e + .3, t1 - t0 + .6, (x, y, t0 - .3))
    slot = cube([x + bo / 2 + .2, x + h - .1, y - c["slot"]["wide"] / 2, y + c["slot"]["wide"] / 2, s0, s1 + 9]); plug = one((slot & cube([0, 9999, 0, 9999, s0 + .1, s1 - .1])) - room(.1, 0, 999)); f = one(f - cube([x, x + h + 1, y - c["slot"]["wide"] / 2 - .1, y + c["slot"]["wide"] / 2 + .1, s0, s1 + 9])); ring = one(cube([x - h, x + h, y - h, y + h, r0 + .1, r1 - .05]) - rod(bo / 2 + .1, 900, (x, y, 200)) - room(.1, 0, 999))
    for n, words, v in (("4262", "Foamed boot round that pipe, slides up 20 with sleeve and cable", f), ("4265", "Loose foam plug in the boot's slot, lets the cable bulge", plug), ("4266", "Soft split foam ring over the boot, comes out first", ring)): g.add(f"HPM-{n}", words, v, [A0], "FIN-QO-LINER", kg=max(round(v.volume * 35e-9, 3), .001), label="ASSUMED")
    g.add("HPM-4263", "Thin heating cable down the boot, one turn round the sleeve, limits itself, 10 W/m", tail, [A0], "FIN-QO-BLACK", kg=.05, label="ASSUMED")


def drain(g):
    """One pipe for both trays, through the wall and the sink cupboard into the sink's drain."""
    q = D["wall_pipe"]; way = [tuple(v) for v in q["way"]]; e = D["tee"]; r = q["d"] / 2; ex, ey = e["at"]; mx, my, za, zb, rb = e["sink"]; keep = pipe([(mx, my, za + 60), (mx, my, za), (ex, ey, zb), (ex, ey, -60)], e["drain"] + .2, 0, rb); v = pipe(way, q["d"], (q["d"] - q["bore"]) / 2, q["bend"]); solid = pipe(way, q["d"] + .1, 0, q["bend"]); W = Group("WAT")
    g.add("HPM-4271", "Drain pipe of both warm trays through the wall into the sink's drain, provisional", one(v - keep), [A0], "FIN-QO-PIPE", "polyethylene", points={"start": way[0]}); a, b, z = way[0], way[1], (way[0][2] + way[1][2]) / 2; h = q["sleeve"] / 2; x0, x1 = 4676.1, D["skin_x"] - .1; zm = 247; ym = way[0][1]
    ta, tb = (x1, ym + 21, way[0][2]), (x0, ym + 21, way[1][2]); foam = cube([x0, x1, ym - h, ym + h, zm - h, zm + h]) - solid - straight(ta, tb, 2.7); foam -= rod(2.7, 4, (x0 - 2, ym + 21, way[1][2]), "x"); g.add("HPM-4272", "Foam sleeve of the drain pipe in the rear wall", one(foam), [A0], "FIN-QO-LINER", kg=round(foam.volume * 35e-9, 3), label="ASSUMED"); g.add("HPM-4273", "Thin heating cable along the drain pipe in the wall, limits itself, 10 W/m", straight((x1 - 2, ym + 21, way[0][2]), (x0 + 2, ym + 21, way[1][2]), 2.5), [A0], "FIN-QO-BLACK", kg=.02, label="ASSUMED")
    on = lambda a, b, t: tuple(Vector(*a) + (Vector(*b) - Vector(*a)) * t); t = D["dry_trap"]; f = lambda y: on(way[2], way[3], (way[2][1] - y) / (way[2][1] - way[3][1])); W.add("WST-4201", "Lying dry trap of the warm trays' drain, outline, provisional", one(straight(f(t["y"][0]), f(t["y"][1]), t["d"] / 2) - solid), [A0], "FIN-QO-PIPEDARK", kg=.12, label="ASSUMED", level="L1")
    t = D["backwater"]; f = lambda x: on(way[3], way[4], (way[3][0] - x) / (way[3][0] - way[4][0])); W.add("WST-4202", "Backwater valve of the warm trays' drain, outline, provisional", one(straight(f(t["x"][0]), f(t["x"][1]), t["d"] / 2) - solid), [A0], "FIN-QO-PIPEDARK", kg=.12, label="ASSUMED", level="L1")
    end, before = way[-1], way[-2]; u = (Vector(*before) - Vector(*end)).normalized(); s = rod(e["d"] / 2, e["z"][1] - e["z"][0], (ex, ey, e["z"][0])) + straight(tuple(Vector(*end) - u * 8), tuple(Vector(*end) + u * 22), r + 4) - keep - solid; W.add("WST-4203", "Branch where that drain joins the sink's drain, outline, provisional", one(s), [A0], "FIN-QO-PIPEDARK", kg=.08, label="ASSUMED", level="L1")
    g.add("HPM-4274", "Cap in the lower tray's spout for road and storage", rod(q["bore"] / 2 - .4, q["cap"], axis="x") + rod(q["bore"] / 2 + 2, 3, (q["cap"], 0, 0), "x"), [(way[0][0] - q["cap"] + .8, ym, way[0][2] - .1)], "FIN-QO-SAFETY", kg=.01, label="ASSUMED", points={"middle": A0}, states={"home": [None]}); return W


def pair(part):
    """{kind: way} of one pair of pipes: each beside the pair's middle by its share of "apart"."""
    w, a = C12["ways"][part], D["pipes"]["sizes"]["apart"]; return {k: [(x, y + s * a * v, z + s * a * u) for (x, y, z), (v, u) in zip(w["points"], w["beside"])] for s, k in ((-1, "liquid"), (1, "gas"))}


def loop(kind):
    """Middle line of the garden pair's long loop over the upper unit: quarter turn, straight toward the door, half turn in a slanting plane that comes nearer to the wall, straight back. One pipe lies inside the other."""
    w = C12["ways"]["coil"]; (y, z), l, (xa, xb) = w["middle"], w["straight"], w["x"]; r = w["radius"] + D["pipes"]["sizes"]["apart"] * (1 if kind == "gas" else -1); c = math.sqrt(.5)
    return [ThreePointArc((xa, y + r, z), (xa, y + r * c, z - r * c), (xa, y, z - r)), Line((xa, y, z - r), (xa, y - l, z - r)), ThreePointArc((xa, y - l, z - r), ((xa + xb) / 2, y - l - math.hypot(r, (xb - xa) / 2), z), (xb, y - l, z + r)), Line((xb, y - l, z + r), (xb, y, z + r))]


def along(edges, d):
    """Rod of diameter d along edges that follow each other."""
    path = Wire(edges); return one(sweep(Plane(origin=edges[0] @ 0, z_dir=edges[0] % 0) * Circle(d / 2), path=path))


def lines():
    """{(whose, kind): (function of the outer diameter that gives the whole run as one solid, first point)}."""
    b = C12["bend"]; A, B, R = pair("garden to coil"), pair("garden from coil"), pair("rooms"); return {**{("garden", k): (lambda d, k=k: along([*FilletPolyline(*A[k], radius=b[k]).edges(), *loop(k), *FilletPolyline(*B[k], radius=b[k]).edges()], d), A[k][0]) for k in A}, **{("rooms", k): (lambda d, k=k: one(pipe(R[k], d, 0, b[k])), R[k][0]) for k in R}}


def refrigerant(g):
    """Both pairs of pipes, side by side in one plane through every corner, each in its foam."""
    q = D["pipes"]; Z = q["sizes"]; a = Z["apart"]; n = 4281; room = []
    for (k, kind), (run, start) in lines().items():
        d = Z[kind]; c = one(run(d) - run(d - 2 * Z["wall"])); whole = run(d + 2 * Z["wrap"]); f = one(whole - run(d + .02)); room.append(whole); size = {"gas": "3/8", "liquid": "1/4"}[kind]; whose = {"garden": "garden's", "rooms": "rooms'"}[k]
        g.add(f"HPM-{n}", f"Copper pipe {size} in of the {whose} climate unit, {kind}, one bent line; joints open until a technician has agreed", c, [A0], "FIN-QO-COPPER", "copper", points={"start": start}); g.add(f"HPM-{n + 1}", f"Foam round that pipe, {k} {kind}", f, [A0], "FIN-QO-DARK", kg=round(f.volume * 35e-9, 3), label="ASSUMED", points={"start": start}); n += 2
    v = q["valves"]
    for i, z in enumerate(v["z"]):      # the pipes end 40 inside the cover
        s = soft(cube([v["x"][0], v["x"][1], *v["y"], *z]), 10, lambda e: abs((e @ 0).Y - v["y"][0]) > 9 and abs((e @ 1).Y - v["y"][0]) > 9)
        for w in room: s = s - w
        g.add(f"HPM-429{(1, 9)[i]}", "Service valves under their cover on an outdoor unit's corner side, outline of the room for them", one(s), [A0], "FIN-QO-CERAMIC", kg=.3, label="ASSUMED", level="L1")
    # clips: a strap round both pipes, screwed to the wall
    r = Z["gas"] / 2 + Z["wrap"]; k = q["clip"]; t, w = k["t"], k["wide"]; G, W = (C12["ways"][n]["points"] for n in ("garden from coil", "rooms")); m = a + r + .3
    def clip(lo, hi, out): return box(out + t, hi - lo + 2 * t, w, (0, lo - t, 0)) - box(out, hi - lo, w + 2, (-1, lo, -1)) + box(t, 14, w, (0, lo - t - 14, 0)) + box(t, 14, w, (0, hi + t, 0))
    x = D["skin_x"] + 1.7; hug = lambda mid: one(clip(-m, m, mid + r + .3 - x) - box(mid + r + .3 - x, 2 * m, w + 2, (-.01, -m, -1)))
    g.add("HPM-4293", "Clip round the rooms unit's pair of refrigerant pipes", hug(W[4][0]), [Location((x, W[4][1], z)) for z in k["rooms_z"]], "FIN-QO-ZINC", "steel"); g.add("HPM-4292", "Clip round the garden unit's pair of refrigerant pipes", hug(G[1][0]), [Location((x, G[1][1], z)) for z in k["garden_z"]], "FIN-QO-ZINC", "steel")
    zr = lambda y: W[2][2] + (W[3][2] - W[2][2]) * (y - W[2][1]) / (W[3][1] - W[2][1]); x = D["skin_x"] + 1.3; flat = lambda mid: one(clip(-m - .4, m + .4, mid + r + .3 - x) - box(mid + r + .3 - x, 2 * m + .8, w + 2, (-.01, -m - .4, -1)))
    g.add("HPM-4294", "Clip round the pipes over the rear door", flat(W[3][0]), [Location((x, y - w / 2, zr(y)), (-90, 0, 0)) for y in k["rooms_y"]], "FIN-QO-ZINC", "steel"); L = C12["ways"]["coil"]; z = L["middle"][1]
    for i, (mid, up) in enumerate(zip(L["x"], (-L["radius"], L["radius"]))): g.add(f"HPM-429{(7, 0)[i]}", f"Clip round the garden pair's loop, {('lower', 'upper')[i]} run", flat(mid), [Location((x, k["coil_y"] - w / 2, z + up), (-90, 0, 0))], "FIN-QO-ZINC", "steel")
    b = D["boot"]; h = b["side"] / 2 + .2; bx, by = T["spout"]["upper"]; x = D["skin_x"] + 1.7; out = bx + h - x; s = box(out + t, 2 * h + 2 * t, w, (0, -h - t, 0)) - box(out, 2 * h, w + 2, (-1, -h, -1)) + box(t, 14, w, (0, -h - t - 14, 0)); g.add("HPM-4298", "Clip that holds the boot on the wall, one foot on the door side", one(s - box(out, 2 * h, w + 2, (-.01, -h, -1))), [(x, by, v) for v in b["clip_z"]], "FIN-QO-ZINC", "steel")


def plugs(g):
    """Foam in both refrigerant holes, each cable alone in it, and a plate outside with a rubber bush for each cable: electronics/power/rear_boxes.yaml. The cables themselves: models/power_bay.py."""
    q = D["pipes"]; k = q["plug"]; X0, X1 = 4676.1, D["skin_x"]; r = q["sizes"]["wrap"]; W = yaml.safe_load((ROOT / "electronics/power/rear_boxes.yaml").read_text(encoding="utf-8")); wall, over = k["bush"]; n = 4330
    for i, w in enumerate(("garden", "rooms")):
        a, b, c, d = W["holes"][w]["hole"]; P_ = pair({"garden": "garden to coil", "rooms": "rooms"}[w]); fill = [pipe(P_[m][:3], q["sizes"][m] + 2 * r + .4, 0, C12["bend"][m]) for m in P_]
        s = cube([X0, X1 - .05, a + .1, b - .1, c + .1, d - .1]); e = k["plate"]; x = X1 + .05; pl = cube([x, x + k["t"], a - e, b + e, c - e, d + e])
        for v in fill: s, pl = s - v, pl - v
        for what, (y, z) in W["holes"][w]["cables"].items():
            h = W["cables"][what]["d"] / 2; s, pl = s - rod(h + .05, 200, (X0 - 9, y, z), "x"), pl - rod(h + wall + .05, 200, (X0 - 9, y, z), "x"); n += 1
            g.add(f"HPM-{n}", f"Rubber bush of one cable in the {w} plate outside, {what.replace('_', ' ')}", rod(h + wall, k["t"] + over, (x, y, z), "x") - rod(h + .05, 90, (x - 9, y, z), "x"), [A0], "FIN-QO-SEAL", "rubber")
        g.add(f"HPM-430{1 + 3 * i}", f"Foam round the {w} pipes and cables in the rear wall", one(s), [A0], "FIN-QO-LINER", kg=round(s.volume * 35e-9, 3), label="ASSUMED"); g.add(f"HPM-430{2 + 3 * i}", f"Plate on sealant outside round the {w} pipes", one(pl), [A0], "FIN-QO-ALU", "aluminium")


def soft_edges(g):
    """Rubber on the arms' ends and on the trays' rear edge: they stand at the height of a head."""
    q = D["soft"]; l, a, b = q["lip"], q["ahead"], q["back"]; x = D["arm"]["to_x"]; h = U["side"] / 2; s = cube([x - b, x + a, -h - l, h + l, -2 * h - l, -.05]) - cube([x - b - 1, x + .1, -h - .1, h + .1, -2 * h - .1, 9]); g.add("HPM-4311", "Soft cover on an arm's end", soft(s, 1.5, lambda e: (e @ 0).X > x + a - .01 and (e @ 1).X > x + a - .01), [(0, y, L) for y in U["y"] for L in D["levels"]], "FIN-QO-SEAL", "rubber")
    w, h = q["bead"]; x = T["x"][1] - T["side"]
    for i, L in enumerate(D["levels"]): s = (under_rim(L + h) & cube([x - w + 2, x + 2, T["y"][0] + 12, T["y"][1] - 12, L, L + 99])) - under_rim(L + .05); g.add(f"HPM-431{2 + i}", f"Rubber bead on the {NAMES[i]} tray's rear edge", one(s), [A0], "FIN-QO-SEAL", "rubber")


def sheets(g):
    q = D["gutter"]; (y0, y1), (x0, x1), t, h = q["y"], q["x"], q["t"], q["deep"]; m, half = (x0 + x1) / 2, (x1 - x0) / 2; a, b = (m, y0, q["z"]), (m, y1, q["z"] - q["fall"] * (y1 - y0)); s = slope(a, b, half, 0, h) - slope((m, y0 + t, a[2] - q["fall"] * t), (m, y1 + 9, q["z"] - q["fall"] * (y1 + 9 - y0)), half - t, -t, h + 9)
    s = s + cube([x0, x0 + t, y0, y1, q["z"] + 2, q["z"] + h + q["back"]]); g.add("HPM-4295", "Gutter under the pipes over the rear door, falls to the corner side", one(s), [A0], "FIN-QO-ALU", "aluminium")
    q = D["drip_cap"]; X, z, t = D["skin_x"] + .1, q["z"], q["t"]; xo = q["out"]; f = q["fall"]; pts = [(X, z + q["up"]), (X, z - t), (xo - t, z - f - t), (xo - t, z - f - 12), (xo, z - f - 12), (xo, z - f), (X + t, z), (X + t, z + q["up"])]
    s = extrude(Plane(origin=(0, q["y"][0], 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * make_face(Polyline(*pts, close=True)), -(q["y"][1] - q["y"][0])); g.add("HPM-4296", "Drip cap on the wall over the gap behind the outdoor units", one(s), [A0], "FIN-QO-ALU", "aluminium")


def model(p):
    g = Group("CLI"); units(g); mount(g); feet(g); trays(g); w = drain(g); refrigerant(g); plugs(g); sheets(g); soft_edges(g); return Model("outdoor_units", g.parts + w.parts, ("travel", "home"))
