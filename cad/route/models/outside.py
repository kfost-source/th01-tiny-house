# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Roof panels on their glass-fibre strips with wires, outdoor units, wheels, all lamps and reflectors, number plate and the garden window's frame, in the plan's axes. Sizes: cad/route/outside.yaml.

Wheels and window frame take the place of the outlines CHA-AXL-1002, CHA-AXL-1003 and SHL-WIN-2001.
"""
import math
from build123d import Align, Axis, RegularPolygon, Cylinder, Location, Plane, Polyline, Pos, Rot, extrude, make_face, revolve
from spec import Model
from models import openings, places as holes, trailer
from models.shapes import Group, at_z, box, front, group, pipe, places, rod, rounded, soft
D = group("outside"); BACK = (0, 0, 180); LESS = ("TH01-CHA-AXL-1002-A", "TH01-CHA-AXL-1003-A", "TH01-SHL-WIN-2001-A")


def roof(g, B, top):
    """top: height of the roof's outer skin."""
    q = D["roof"]; h, w, s, G = q["hat"], q["wire"], q["side"], q["glue"]; own = {n: b for n, b in B.items() if n.startswith("roof panel")}; z0 = top + q["over"]; L = max(own["roof panel far 1"][1] - own["roof panel far 1"][0], 0); W = own["roof panel far 1"][3] - own["roof panel far 1"][2]
    def at(b, x, y, z):          # from a panel's own axes: long side along x
        return Location((b[0] + x, b[2] + y, z)) if b[1] - b[0] > b[3] - b[2] else Location((b[1] - y, b[2] + x, z), (0, 0, 90))
    a, c = h["ends"]; n = h["n"]; gap = (L - 2 * c) / (n - 3); lines = [a] + [c + gap * i for i in range(n - 2)] + [L - a]; t, H, u, f = h["t"], h["high"], h["top"], h["foot"]; o = u / 2 + f; zp = z0 + H + G["t"]
    prof = [(-o, 0), (-u / 2, 0), (-u / 2, H - t), (u / 2, H - t), (u / 2, 0), (o, 0), (o, t), (u / 2 + t, t), (u / 2 + t, H), (-u / 2 - t, H), (-u / 2 - t, t), (-o, t)]; hat = extrude(Plane.XZ * make_face(Polyline(*prof, close=True)), -(W - 8)); P = list(own.values())
    g.add("SOL-4001", "Roof panel 430 W, thin and flexible", rounded(L, W, q["t"], 12), [at(b, 0, 0, zp) for b in P], "FIN-QO-CELLS", kg=q["kg"] - .4, label="CALCULATED"); bx, by, bz = q["box"]; g.add("SOL-4002", "Junction box on the panel", soft(rounded(bx, by, bz, 6), 2, at_z(bz)), [at(b, L / 2 - bx / 2, 24, zp + q["t"]) for b in P], "FIN-QO-BLACK", kg=.4, label="ASSUMED")
    g.add("SOL-4003", "Glass-fibre strip under a roof panel, part of the roof", hat, [at(b, x, 4, z0) for b in P for x in lines], "FIN-GFRP-GREY", "glass_fibre_profile"); g.add("SOL-4004", "Glue line under a roof panel", box(G["wide"], W - 20, G["t"] - .05), [at(b, x - G["wide"] / 2, 10, z0 + H + .02) for b in P for x in lines], "FIN-GLUE-BLACK", "glue")
    wired = [b for n, b in own.items() if n not in q["no_wires"]]; low = z0 + .2; g.add("SOL-4005", "Low strip on the roof that holds the wires' ends", box(L - 8, s["wide"], s["t"]), [at(b, 4, y, low) for b in wired for y in (-s["beside"] - s["wide"], W + s["beside"])], "FIN-GFRP-GREY", "glass_fibre_profile")
    wide = [(x + y) / 2 for x, y in zip(lines[1:-1], lines[2:-1])]; e = w["out"]; zt = zp + q["t"] - low - s["t"]
    for num, d, xs in (("SOL-4006", w["d"], wide[1:-1]), ("SOL-4007", w["end"], [wide[0], wide[-1]])):
        r = d / 2; wire = pipe([(0, 0, 0), (0, e - 2, zt), (0, e + W + 2, zt), (0, 2 * e + W, 0)], d, 0, 6) + box(14, 16, 7, (-7, -10, -r - .1)) + box(14, 16, 7, (-7, 2 * e + W - 6, -r - .1))
        g.add(num, f"Steel wire of {d} mm over a roof panel, with its two ends", wire, [at(b, x, -e, low + s["t"] + r + .15) for b in wired for x in xs], "FIN-QO-STEEL", "stainless")


def units(g, bs, trays):
    q = D["unit"]; b = bs[0]; W, H = b[3] - b[2], b[5] - b[4]; T = q["deep"]; dx = b[1] - 4 - T; r = q["fan"]; cy, cz = r + 40, H / 2 + 8; at = lambda x, y, z: [(dx + x, u[2] + y, u[4] + z) for u in bs]; fz = q["foot"][0]
    body = soft(box(T, W, H - fz), 14, lambda e: abs((e @ 1 - e @ 0).Z) > H * .8); body = soft(body, 4, at_z(H - fz)) - rod(r + 4, 120, (T - 119, cy, cz - fz), "x")
    for i in range(16): body -= box(6, 170, 8, (T - 4, W - 200, 60 + i * 22))
    g.add("HPM-4101", "Outdoor climate unit, housing", body, at(0, 0, fz), "FIN-QO-CERAMIC", kg=q["kg"] - 2, label="ASSUMED"); grid = rod(r + 3, 4, axis="x") - rod(r - 3, 6, (-1, 0, 0), "x") + rod(26, 4, axis="x")
    for k in range(1, 9): R = 26 + (r - 26) * k / 9; grid += rod(R + 1.5, 3, axis="x") - rod(R - 1.5, 5, (-1, 0, 0), "x")
    for k in range(8): grid += Rot(45 * k, 0, 0) * box(3, 4, r - 18, (0, -2, 18))
    g.add("HPM-4102", "Outdoor climate unit, grille", grid, at(T - 4.2, cy, cz), "FIN-QO-PIPEDARK", kg=.4, label="ASSUMED", points={"middle": (0, 0, 0)}); fan = rod(38, 40, axis="x")
    for k in range(3): fan += Rot(120 * k, 0, 0) * Pos(18, 0, 30) * Rot(0, 0, 32) * box(4, 120, r - 48, (-2, -60, 0))
    g.add("HPM-4103", "Outdoor climate unit, fan", fan, at(T - 62, cy, cz), "FIN-QO-DARK", kg=.8, label="ASSUMED", points={"middle": (0, 0, 0)}); g.add("HPM-4104", "Outdoor climate unit, foot", box(T + 10, 42, fz - .2) - box(T + 12, 36, fz, (-1, 3, 4)), [p for y in (90, W - 132) for p in at(-5, y, 0)], "FIN-QO-ZINC", kg=.4, label="ASSUMED")
    a, w, t = q["arm"]; wall = holes_x(); reach = dx + T - wall; arm = box(reach, w, a) - box(reach + 2, w - 2 * t, a - t, (t, t, -.01)) + box(5, w, q["plate"], (0, 0, a - q["plate"])); g.add("HPM-4105", "Wall arm under an outdoor unit", arm, [(wall, u[2] + y, u[4] - a - .1) for u in trays for y in (96, W - 126)], "FIN-QO-ZINC", "steel")
    v = trays[0]; X, Y, s = v[1] - v[0], v[3] - v[2], q["tray"]
    for i, (u, tr) in enumerate(zip(bs, trays)):
        Z = tr[5] - tr[4]; k = q["melt"]["fall"]; wedge = extrude(make_face(Polyline((0, s + k * Y), (Y + 1, s - k), (Y + 1, Z + 1), (0, Z + 1), close=True)), X - 2 * s); hollow = box(X - 2 * s, Y - 2 * s, Z, (s, s, s)) if i else Pos(s, s, 0) * Rot(0, 0, 90) * Rot(90, 0, 0) * wedge      # the lower one falls to its open far end
        g.add(f"HPM-411{i}", ("Sloping tray for the meltwater under the lower outdoor unit, open at its far end, provisional", "Drip tray of the upper outdoor unit")[i], box(X, Y, Z) - hollow, [(tr[0], tr[2], tr[4])], "FIN-QO-ZINC", kg=1, label="ASSUMED"); rows = [(y, u[4] - tr[4] - s - .2 - (0 if i else k * (tr[3] - u[2] - y))) for y in (93, W - 129)]
        for n, own in ((f"HPM-412{i}", rows if i else rows[:1]), ("HPM-4122", [] if i else rows[1:])):      # on the sloping tray the far pair is taller
            if own: h = own[0][1]; g.add(n, f"Rubber block under the {('lower', 'upper')[i]} outdoor unit" + (", far pair" if n.endswith("4122") else ""), box(40, 36, h), [(dx + x, u[2] + y, u[4] - .1 - h) for x in (10, T - 50) for y, _ in own], "FIN-QO-SEAL", "rubber")

    m = q["melt"]; w, l, r = m["cable"]; far = v[3] - 12; low = v[4] + s + r + .3 + m["fall"] * (12 + l); way = [(0, 0, 0), (0, l, -m["fall"] * l), (w, l, -m["fall"] * l), (w, 0, 0)]
    g.add("HPM-4131", "Heating cable in the meltwater tray, on only while a unit melts its frost, provisional", pipe(way, 2 * r, 0, 15), [((v[0] + v[1] - w) / 2, far - l, low)], "FIN-QO-BLACK", kg=.1, label="ASSUMED", points={"start": (0, 0, 0)}); u = bs[0]; g.add("HPM-4132", "Lip on the lower unit's lid, keeps water off the door side, provisional", box(T - 8, 1, m["lip"]), [(dx + 4, u[2] + 15, u[5] + .1)], "FIN-QO-ZINC", "steel")


def holes_x():
    H, body, _ = holes.openings(openings.D); return body["length"] + 137 + D["wall"]["proud"]      # outer face of the rear wall with the leg of the edge angle


def wheels(g, floor):
    q, w, a = D["wheel"], trailer.D["wheel"], trailer.F["axles"]; R, r, W = w["od"] / 2, w["rim"] / 2, w["wide"]; hub = [(x - 2437, 1073 + s * a["wheel_middle_y"], a["hub_z"] - floor, s) for x in a["hubs"] for s in (-1, 1)]; m = W / 2; rw = q["rim_wide"] / 2; gw, gd = q["groove"]
    shape = lambda pts: revolve(Plane.XZ * make_face(Polyline(*pts, close=True)), axis=Axis.Z)
    half = [(r + 2, rw - 14), (r + 20, rw + 6), (r + 60, m - 4), (r + 105, m), (R - 42, m - 6), (R - 12, m - 22), (R, m - 38)]; tyre = shape([(x, z) for x, z in half] + [(x, -z) for x, z in reversed(half)] + [(r + 14, -rw + 22), (R - 26, -rw + 6), (R - 26, rw - 6), (r + 14, rw - 22)])
    for z in (-54, -18, 18, 54): tyre -= Pos(0, 0, z - gw / 2) * (Cylinder(R + 1, gw, align=(Align.CENTER, Align.CENTER, Align.MIN)) - Cylinder(R - gd, gw + 2, align=(Align.CENTER, Align.CENTER, Align.MIN)))
    turn = lambda s: (90, 0, 0) if s < 0 else (-90, 0, 0)      # own z points away from the house
    at = [Location((x, y, z), turn(s)) for x, y, z, s in hub]; g.add("AXL-4001", "Tyre ST235/80R16, grooved", tyre, at, "FIN-QO-SEAL", kg=25.4, label="ASSUMED")
    t = q["sheet"]; ring = shape([(r, -rw), (r, -rw + 12), (r - 14, -rw + 22), (r - 14, rw - 22), (r, rw - 12), (r, rw), (r - 5, rw), (r - 5, rw - 14), (r - 22, rw - 26), (r - 22, -rw + 26), (r - 5, -rw + 14), (r - 5, -rw)])
    dish = shape([(q["hub"] / 2, 20), (110, 20), (140, 46), (r - 18, 30), (r - 18, 30 - t), (140, 46 - t), (113, 20 - t), (q["hub"] / 2, 20 - t)]); n = q["lugs"]
    for i in range(n): dish -= Rot(0, 0, 360 / n * i) * Pos(q["circle"] / 2, 0, 0) * Cylinder(8, 80); dish -= Rot(0, 0, 360 / n * (i + .5)) * Pos(154, 0, 30) * Cylinder(17, 80)
    g.add("AXL-4002", "Steel wheel with eight bolt holes", ring + dish, at, "FIN-QO-ENAMEL", kg=w["kg"] - 25.4 - 1.5, label="ASSUMED")
    cap = soft(rod(q["hub"] / 2 - 1, 62, (0, 0, -8)), 9, at_z(54)); g.add("AXL-4003", "Hub cap", cap, at, "FIN-QO-DARK", kg=.7, label="ASSUMED")
    nut = extrude(RegularPolygon(13, 6), 20) + rod(6, 26); g.add("AXL-4004", "Wheel nut", nut, [p * Rot(0, 0, 360 / n * i) * Location((q["circle"] / 2, 0, 20.1)) for p in at for i in range(n)], "FIN-QO-STEEL", kg=.1, label="ASSUMED", points={"tip": (0, 0, 26)})


def rear(g, B):
    q = D["lamp"]; bs = [B["tail lamp, sun side"], B["tail lamp, door side"]]; b = bs[0]; W, H = b[3] - b[2], b[5] - b[4]; hx, lx = q["housing"], q["lens"]
    g.add("GRD-4001", "Tail lamp, housing", soft(box(hx, W, H), 6, lambda e: abs((e @ 1 - e @ 0).X) > hx * .9), [(u[0], u[2], u[4]) for u in bs], "FIN-QO-BLACK", kg=.5, label="ASSUMED"); lens = lambda w: soft(box(lx, w, H - 14), 5, lambda e: abs((e @ 0).X - lx) < 1e-4 and abs((e @ 1).X - lx) < 1e-4)
    out = lambda y: [(u[0] + hx + .1, (u[2] + y) if i == 0 else (u[3] - y - (88 if y < 50 else 46)), u[4] + 7) for i, u in enumerate(bs)]; g.add("GRD-4002", "Tail lamp, red lens for tail, stop and turn", lens(88), out(6), "FIN-QO-LENSRED", kg=.2, label="ASSUMED"); g.add("GRD-4003", "Tail lamp, clear lens", lens(46), out(98), "FIN-QO-LENSCLEAR", kg=.1, label="ASSUMED")
    q = D["plate"]; b = B["number plate and lamp"]; W, H = b[3] - b[2], b[5] - b[4]; w, x, h = q["lamp"]; g.add("GRD-4011", "Number plate, blank", box(q["t"], W, H - h - 2), [(b[0], b[2], b[4])], "FIN-QO-CERAMIC", kg=.2, label="ASSUMED"); g.add("GRD-4012", "Lamp over the number plate", soft(box(x, w, h), 2, lambda e: abs((e @ 0).X - x) < 1e-4 and abs((e @ 1).X - x) < 1e-4), [(b[0], b[2] + (W - w) / 2, b[5] - h)], "FIN-QO-BLACK", kg=.1, label="ASSUMED")
    q = D["marker"]; b = B["rear marker lamps"]; x, w, h = q["size"]; ys = [b[2], b[3] - w] + [(b[2] + b[3] - w) / 2 + d for d in (-250, 0, 250)]; g.add("GRD-4021", "Red marker lamp at the rear", soft(box(x, w, h), 6, lambda e: abs((e @ 0).X - x) < 1e-4 and abs((e @ 1).X - x) < 1e-4), [(b[0], y, b[4] + 1) for y in ys], "FIN-QO-LENSRED", kg=.06, label="ASSUMED")


def lights(g, B, _):
    """Flat lamps and reflectors on the long sides, 6 proud, and two clearance lamps on the front wall, which the plan does not have as blocks."""
    q = D["side_lights"]; both = lambda n: [B[f"{n}, {s} side"] for s in ("sun", "door")]; pill = lambda b, h: soft(box(b[1] - b[0], b[3] - b[2], h), 1.5, lambda e: abs((e @ 1 - e @ 0).Y) > b[3] - b[2] - .01); at = lambda bs, z=0: [(b[0], b[2], b[4] + z) for b in bs]
    a = both("front side lamp"); g.add("GRD-4031", "Amber side marker lamp, front", pill(a[0], a[0][5] - a[0][4]), at(a), "FIN-QO-LENSAMBER", kg=.1, label="ASSUMED"); a = both("front side reflector"); g.add("GRD-4032", "Amber side reflector, front", pill(a[0], a[0][5] - a[0][4]), at(a), "FIN-QO-LENSAMBER", kg=.1, label="ASSUMED")
    a = both("rear side lamp and reflector"); h = a[0][5] - a[0][4]; r = q["reflector_high"]; g.add("GRD-4033", "Red side reflector, rear", pill(a[0], r), at(a), "FIN-QO-LENSRED", kg=.05, label="ASSUMED"); g.add("GRD-4034", "Red side marker lamp, rear", pill(a[0], h - r - 1), at(a, r + 1), "FIN-QO-LENSRED", kg=.05, label="ASSUMED")
    c = q["front"]; w = c["y"][0][1] - c["y"][0][0]; g.add("GRD-4035", "Amber clearance lamp on the front wall", soft(box(c["out"], w, c["z"][1] - c["z"][0]), 4, lambda e: abs((e @ 0).X) < 1e-4 and abs((e @ 1).X) < 1e-4), [(c["x"] - c["out"], y[0], c["z"][0]) for y in c["y"]], "FIN-QO-LENSAMBER", kg=.06, label="ASSUMED")


def window(g, p):
    H, body, _ = holes.openings(openings.D); o = H["garden window"]; (u0, u1), (v0, v1) = o["u"], o["v"]; w, h = u1 - u0, v1 - v0; sh = lambda k: p["shell"][k]["value"]; T = sh("wall_skin_outside") + sh("wall_core") + sh("wall_skin_inside"); x, G, ring, slab = openings.D["bought"], openings.G, openings.ring, openings.slab
    b = T - x["room_side"]; a = b - x["deep"]; e0, e1 = x["fit"], x["fit"] + x["sight"]; e = e1 - x["bite"]; pack = G["outer"]["garden"] + G["thin"] + 2 * G["gap"] + G["inner"]["laminated"]; y = a + (x["deep"] - pack) / 2; end = y + pack; c = e1 - D["window"]["bead"]; at = [(u0, -T, v0)]
    g.add("WIN-4001", "Frame of the garden window, white plastic", ring(w, h, e0, e1, a, b) - slab(w, h, e, y - 3, b + 1) - slab(w, h, c, end + 3, b + 1), at, "FIN-QO-LID", kg=14, label="ASSUMED"); g.add("WIN-4002", "Bead that holds the garden window's glass, room side", ring(w, h, c + .2, e1, end + 3.1, b - 2), at, "FIN-QO-LID", kg=2, label="ASSUMED")
    g.add("WIN-4003", "Rubber at the garden window's glass", ring(w, h, e + .2, e1 - 1, y - 2.9, y - .1), at, "FIN-QO-SEAL", kg=.3, label="ASSUMED"); g.add("WIN-4004", "Rubber at the garden window's glass, room side", ring(w, h, e + .2, e1 - 1, end + .1, end + 2.9), at, "FIN-QO-SEAL", kg=.35, label="ASSUMED")


def covers(g):
    """Bay hatch and weather grilles over the holes in the walls."""
    H, body, _ = holes.openings(D); T = 137; W = body["width"]; q = D["hatch"]; (u0, u1), (v0, v1) = (H["bay hatch"][k] for k in "uv"); e = q["gap"]; w, h = u1 - u0 - 2 * e, v1 - v0 - 2 * e; t = q["t"]; lw, lh, lt = q["latch"]; at = Location((u1 - e, W + T, v0 + e), BACK)
    leaf = front(w, h, t, 3)
    for x in (90, w - 90 - lw): leaf -= box(lw + 1, lt + .3, lh + 1, (x - .5, -.1, 39.5))
    g.add("DOR-4001", "Bay hatch, leaf", leaf, [at], "FIN-SKIN-WHITE", kg=q["kg"], label="ASSUMED"); g.add("DOR-4002", "Bay hatch, flush latch", box(lw, lt, lh) - box(lw * .5, lt + 2, 5, (lw * .25, -1, lh / 2)), [at * Location((x, .1, 40)) for x in (90, w - 90 - lw)], "FIN-QO-STEEL", "stainless")
    s = q["seal"]; g.add("DOR-4003", "Bay hatch, rubber behind its edge", box(w, s, h) - box(w - 2 * s, s + 2, h - 2 * s, (s, -1, s)), [at * Location((0, t + .1, 0))], "FIN-QO-SEAL", kg=.5, label="ASSUMED")
    q = D["grille"]; b, t, f = q["border"], q["t"], D["wall"]["proud"]
    for i, n in enumerate(q["names"]):
        o = H[n]; (u0, u1), (v0, v1) = o["u"], o["v"]; w, h = u1 - u0 + 2 * b, v1 - v0 + 2 * b; s = front(w, h, t, 2); k = int((h - 2 * b + q["step"] - q["slot"]) // q["step"])
        for j in range(k): s -= Pos(b, -2, b + 1 + j * q["step"]) * Rot(-35, 0, 0) * box(w - 2 * b, 3 * t, q["slot"] * .8, (0, -t * .6, 0))
        g.add(f"WLL-401{i + 1}", f"Weather grille, {n}", max(s.solids(), key=lambda v: v.volume), [Location((u0 - b, -T - f - t, v0 - b)) if o["side"] == "sun" else Location((u1 + b, W + T + f + t, v0 - b), BACK)], "FIN-QO-LID", kg=round(w * h * 1.6e-6, 2), label="ASSUMED")


def model(p):
    B, _ = places(D); H, body, _ = holes.openings(openings.D); floor = 845; sh = lambda k: p["shell"][k]["value"]; top = 2440 + sh("roof_core") + sh("roof_skin_outside" if "roof_skin_outside" in p["shell"] else "wall_skin_outside") + sh("roof_skin_inside" if "roof_skin_inside" in p["shell"] else "wall_skin_inside")
    P, C, F, S = (Group(s) for s in ("PWR", "CLI", "CHA", "SHL")); roof(P, B, top); lights(F, B, body["length"]); units(C, [B["outdoor unit, rear"], B["outdoor unit, rear, upper"]], [B["drip tray, lower unit"], B["drip tray, upper unit"]]); covers(S); wheels(F, floor); rear(F, B); window(S, p)
    return Model("outside", P.parts + C.parts + F.parts + S.parts, ("travel", "home"))
