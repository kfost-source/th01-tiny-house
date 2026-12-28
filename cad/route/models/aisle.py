# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""The aisle on the road: flush load rings in their floor plates, stop bars at both ends of the folded rear steps, two crates with tub and cans on them, straps. At home: tub and cans in the entrance cupboard. Also the bath's curtain and the two air slots in the side walls. Plan axes. Sizes and sources: cad/route/aisle.yaml. PROVISIONAL.
"""
from build123d import Location, Plane, Polyline, Pos, Torus, Wire, extrude, make_face
from spec import Model
from models.ceiling_water import cube, one
from models.shapes import Group, box, group, places, rod, soft
D = group("aisle"); A0 = [(0, 0, 0)]


def rings(g):
    q = D["rings"]; p, c = q["plate"], q["cup"]; e = .02; z1 = p["top"] - e; z0 = z1 - p["t"]; r = c["d"] / 2; h = p["side"] / 2; b = q["bolts"] / 2
    front = [v for v in q["at"] if v[0] < 4400]; rear = [v for v in q["at"] if v[0] >= 4400]; hole = rod(r + .05, 40, (0, 0, -30)); bolts = [rod(4.05, 40, (0, s * b, -30)) for s in (-1, 1)]
    s = cube([-h, h, -h, h, z0, z1]) - hole
    for v in bolts: s = s - v
    g.add("STR-4301", "Plate of a load ring under the floor's top skin, provisional", one(s), [(x, y, 0) for x, y in front], "FIN-ALU-MILL", "aluminium"); u, w = p["rear_x"]; x = rear[0][0]
    g.add("STR-4302", "Plate of a load ring for the crates under the floor's top skin, provisional", one(cube([u - x, w - x, -h, h, z0, z1]) - hole), [(x, y, 0) for x, y in rear], "FIN-ALU-MILL", "aluminium")
    d, t = c["ring"]; cup = rod(r, c["deep"], (0, 0, -c["deep"])) - rod(r - c["t"], c["deep"], (0, 0, -c["deep"] + c["t"])); g.add("STR-4303", "Flush load ring in its cup", one(cup + Pos(0, 0, -c["deep"] + c["t"] + t / 2 - .1) * Torus(d / 2, t / 2) - rod(2, 9, (0, 0, 9))), [(x, y, 0) for x, y in q["at"]], "FIN-QO-STEEL", kg=.35, label="ASSUMED")


def floor_room():
    """What rings and plates take out of the floor."""
    q = D["rings"]; p, c = q["plate"], q["cup"]; h = p["side"] / 2; out = []
    for x, y in q["at"]:
        u, w = p["rear_x"] if x >= 4400 else (x - h, x + h); out += [cube([u, w, y - h, y + h, p["top"] - .02 - p["t"], p["top"] - .02]), rod(c["d"] / 2, 60, (x, y, -c["deep"]))]
        if x < 4400: out += [rod(4.05, 60, (x, y + s * q["bolts"] / 2, -16)) for s in (-1, 1)]
    return out


def stops(g, B):
    q = D["stops"]; t, c, f = q["tube"], q["corner"], q["foot"]; ys = sorted({y for x, y in D["rings"]["at"]}); rx = {"front": D["rings"]["at"][0][0], "rear": D["rings"]["at"][2][0]}; n = 4310; r = D["rings"]["cup"]["d"] / 2
    for which, way in (("front", 1), ("rear", -1)):      # way: toward the packet
        x0, x1, y0, y1, z0, z1 = B[f"stop bar of the folded steps, {which}"]; at = c["t"] + .05; high = c["high"][which]; s = cube([x0, x1, y0 + at, y1 - at, .05, z1]) - cube([x0 + t, x1 - t, y0, y1, t, z1 - t]); X = rx[which]; far = X - way * f["side"] / 2; near = x0 if way > 0 else x1; lo, hi = sorted((far, near)); w = f["side"] / 2; bolts = []; rt, rh = f["rib"]
        for y in ys:
            s = s + cube([lo, hi, y - w, y + w, .05, f["t"]]) - rod(r + .5, 9, (X, y, -.5))
            for k in (-1, 1): a = sorted((y + k * (r + .5), y + k * (r + .5 + rt))); s = s + cube([lo, hi, *a, .05, rh]) - rod(4.3, 9, (X, y + k * 45, 0)); bolts.append((X, y + k * 45, f["t"] + .05))
        g.add(f"STR-{n + 1}", f"Stop bar of the folded steps, {which}, with two feet, road only", one(s), A0, "FIN-QO-ALU", "aluminium", states={"home": [None]}); face = x1 if way > 0 else x0; corners = []
        for ya, k in ((y0, 1), (y1, -1)):
            leg = cube([*sorted((face - way * (x1 - x0), face + way * c["along"])), *sorted((ya, ya + k * c["t"])), .05, high]) + cube([*sorted((face - way * c["t"], face - way * .02)), *sorted((ya, ya + k * c["long"])), z1 + .05, high]); corners.append(one(leg))
        for i, v in enumerate(corners): g.add(f"STR-{n + 2 + i}", f"Corner that holds the folded steps, {which} bar, {('garden', 'kitchen')[i]} side, road only", v, A0, "FIN-QO-ALU" if which == "front" else "FIN-QO-ZINC", "aluminium" if which == "front" else "steel", states={"home": [None]})
        g.add(f"STR-{n + 4}", f"Screw M8 of a foot of the {which} stop bar, road only", rod(3.95, 18, (0, 0, -18)) + rod(6.4, 6), bolts, "FIN-QO-STEEL", "stainless", states={"home": [None] * 4}); n += 10


def load(g, B):
    q = D["crates"]; x0, x1, y0, y1, z0, z1 = q["box"]; w = (y1 - y0) / 2 - 1; t, l = q["t"], q["lid"]; L = x1 - x0; pick = lambda e: abs((e @ 1 - e @ 0).normalized().Z) > .999
    s = soft(box(L, w, z1 - z0 - l), 18, pick) - box(L - 2 * t, w - 2 * t, z1, (t, t, t)); at = [(x0, y0, .05), (x0, y1 - w, .05)]; g.add("STR-4331", "Crate behind the folded steps, road only", s, at, "FIN-QO-LINER", kg=q["kg"], label="ASSUMED", states={"home": [None, None]}); g.add("STR-4332", "Lid of a crate, road only", soft(box(L, w, l - .2), 18, pick), [(x, y, z1 - l + .05) for x, y, _ in at], "FIN-QO-PALE", kg=.4, label="ASSUMED", states={"home": [None, None]})
    a, h = D["tub"], B["rinse tub, folded"]; r = a["road"]
    flat = soft(box(r[1] - r[0], r[3] - r[2], r[5] - r[4] - .1), 12); stand = lambda b: Location((b[0], b[2], b[5]), (0, 90, 0)); g.add("STR-4333", "Rinse tub, folded; at home on edge in the entrance cupboard, on the road flat on the crates", flat, [(r[0], r[2], r[4] + .05)], "FIN-QO-TANKTYPED", kg=a["kg"], label="ASSUMED", states={"home": [stand(h)]})
    a, h = D["cans"], B["folding cans for rinse water"]; r = a["road"]; t = (r[5] - r[4]) / 2; can = soft(box(r[1] - r[0], r[3] - r[2], t - .1), 8); g.add("STR-4334", "Folding can for rinse water, folded, used once", can, [(r[0], r[2], r[4] + .05 + i * t) for i in (0, 1)], "FIN-QO-LINER", kg=a["kg"], label="ASSUMED", states={"home": [stand([h[0] + i * t, 0, h[2], 0, 0, h[5]]) for i in (0, 1)]})
    q = D["straps"]; ys = sorted({y for _, y in D["rings"]["at"]})
    for i, (k, words) in enumerate((("steps", "Strap over the folded steps, road only"), ("crates", "Strap over the crates and what lies on them, road only"))):
        P = [(x, z) for x, z in q[k]]; line = Polyline(*P); long = line.length; band = extrude(Plane.XZ * make_face(Wire(line.edges()).offset_2d(q["t"] / 2)), q["wide"] / 2, both=True); g.add(f"STR-433{5 + i}", words, one(band), [(0, y, 0) for y in ys], "FIN-QO-BLACK", kg=round(q["kg_m"] * long / 1000, 3), label="ASSUMED", states={"home": [None, None]})


def curtain(g, b):
    q = D["curtain"]; x = (b[0] + b[1]) / 2; r = q["rail"] / 2; zr = b[5] - r; g.add("LIN-4301", "Rail of the bath's curtain in the wall's opening", rod(r, b[3] - b[2], (x, b[2], zr), "y"), A0, "FIN-QO-ALU", kg=q["kg"]["rail"], label="ASSUMED"); a, e = q["open"]; n = q["waves"] * 2; h = (b[1] - b[0]) / 2 - q["t"]
    P = [(x + (h if i % 2 else -h), a + (e - a) * i / n) for i in range(n + 1)]; c = extrude(make_face(Wire(Polyline(*P).edges()).offset_2d(q["t"] / 2)), zr - r - .1 - b[4]); g.add("LIN-4302", "Curtain of the bath in place of a door, drawn open; cloth that puts itself out, its class still open", one(Pos(0, 0, b[4]) * c), A0, "FIN-QO-PALE", kg=q["kg"]["cloth"], label="ASSUMED")


def slots(g):
    q = D["slots"]; t, k, bl = q["plate"], q["fall"], q["blade"]
    for i, (n, v) in enumerate((n, v) for n, v in q.items() if isinstance(v, dict) and "side" in v):
        x0, x1 = v["x"]; (z0, z1), (a, b), (c, d) = v["cut"], v["out"], v["in"]; sun = v["side"] == "sun"; Y = lambda lo, hi: sorted((-lo, -hi)) if sun else [2146 + lo, 2146 + hi]; e = .1; W = [x0 + e, x1 - e]      # lo, hi: depth from the room's face outward, 0 to 137
        inner = [z for z in ((z0, c), (d, z1)) if z[1] - z[0] > 1][0]; outer = [z for z in ((z0, a), (b, z1)) if z[1] - z[0] > 1][0]; pts = [(e, z0 + e), (137, z0 + e), (137, z0 + e + t), (e, z0 + e + t + k)]
        floor = extrude(Plane(origin=(x0 + e, 0 if sun else 2146, 0), x_dir=(0, -1 if sun else 1, 0), z_dir=(-1, 0, 0) if sun else (1, 0, 0)) * make_face(Polyline(*pts, close=True)), (x1 - x0 - 2 * e) * (-1 if sun else 1))
        g.add(f"WLL-430{1 + 3 * i}", f"Box in the wall for the {n}: closes the inner skin beside the duct, floor falls outward", one(cube([*W, *Y(e, e + t), inner[0] + e, inner[1]]) + floor), A0, "FIN-GFRP-GREY", "glass_fibre_profile"); g.add(f"WLL-430{2 + 3 * i}", f"Cover flush with the wall's weather side beside the slot, {n}", cube([*W, *Y(137 - t, 137), outer[0], outer[1] - e]), A0, "FIN-SKIN-WHITE", kg=.08, label="ASSUMED")
        zs = [z for z in [a + k + t + 6 + j * bl["pitch"] for j in range(40)] if z < b - (bl["snow"] if n == "bed air intake" else 4)]
        if n == "bed air intake": zs += [z for z in [b - bl["snow"] + j * bl["close"] for j in range(20)] if z < b - 2]
        s = cube([x0 + e, x0 + 3, *Y(137 - bl["deep"], 136.9), a + k + t, b - e]) + cube([x1 - 3, x1 - e, *Y(137 - bl["deep"], 136.9), a + k + t, b - e])
        for z in zs: s = s + cube([x0 + 1, x1 - 1, *Y(137 - bl["deep"], 136.9), z, z + bl["t"]])
        g.add(f"WLL-430{3 + 3 * i}", f"Blades inside the slot, {n}, nothing proud of the wall", one(s), A0, "FIN-QO-LID", "polyethylene")
    q = q["strip"]; g.add("WLL-4307", "Glass-fibre strip glued on the inner skin between air intake and hood", cube([q["x"][0] + .1, q["x"][1], 2146 - .05 - q["t"], 2146 - .05, *q["z"]]), A0, "FIN-GFRP-GREY", "glass_fibre_profile")


def model(p):
    B, _ = places(D); g, s = Group("INT"), Group("SHL"); rings(g); stops(g, B); load(g, B); curtain(g, B["bath curtain"]); slots(s); return Model("aisle", g.parts + s.parts, ("travel", "home"))
