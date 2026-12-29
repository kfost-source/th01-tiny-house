# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""The garden's feed tank on its wall stand in the rear corner, with pump, filter, lamp, valves and pipes, and the welded sheet under the whole garden. Plan axes.

Places: garden/feed_tank.py (DEC-079). Sizes chosen here: cad/route/feed_tank.yaml. The sheet is drawn cut out round every foot that stands on it; built, it runs on under them and lifts them by its own thickness.
"""
import importlib.util, sys
from math import atan2, degrees, hypot
from build123d import Box, Pos, Rot
from spec import ROOT, Model
from models import shell_points
from models.ceiling_water import cube, joined, one, straight
from models.shapes import Group, box, group, pipe, rod
D = group("feed_tank"); sys.path.insert(0, str(ROOT / "garden")); _s = importlib.util.spec_from_file_location("feed_tank_places", ROOT / "garden/feed_tank.py"); T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T); sys.path.pop(0)
shapes_c = group("climate_draft12"); A0 = [(0, 0, 0)]; W = {n: v for n, v in shell_points.D["inner"]["plates"].items() if n.startswith("garden tank")}; AL, PE, LID = ("FIN-QO-ALU", "aluminium"), ("FIN-QO-PIPE", "polyethylene"), ("FIN-QO-LID", "polyethylene")


def square(b, t, axis):
    """Square tube in box b along x or y."""
    c = list(b); lo, hi = (2, 4) if axis == "x" else (0, 4); e = 0 if axis == "x" else 2
    for i in (lo, hi): c[i] += t; c[i + 1] -= t
    c[e] -= 1; c[e + 1] += 1; return cube(b) - cube(c)


def screws(name, r):
    """Rods of radius r through every bolt's place of one of shell's wall plates."""
    v = W[name]; s = None
    for u, z in v["bolts"]:
        q = rod(r, 40, (u, -9, z), "y") if v["wall"] == "sun" else rod(r, 40, (4645, u, z), "x"); s = q if s is None else s + q
    return s


def tank(g):
    k = D["screw"]; h = k["hole"] / 2
    x0, x1, y0, y1, z0, z1 = b = T.TANK["box"]; w = T.TANK["wall"]; (ox, oy), (dx, dy) = T.HOLES; p = T.PAN
    g.add("DOS-4301", "Garden's feed tank, 25 L", one(cube(b) - cube([x0 + w, x1 - w, y0 + w, y1 - w, z0 + w, z1 + 1]) - rod(11.1, 99, (ox, oy, z0 - 9)) - rod(8, 99, (dx, dy, z0 - 9))), A0, *LID); sx, sy, _ = T.LINES["suction"][0]
    for i, (a, c) in enumerate(((p[0] + 2, sx - .05), (sx + .05, p[1]))): g.add(f"DOS-{4302 + i}", f"Lid of the feed tank, half {i + 1}", one(cube([a, c, y0, y1, z1 + .05, z1 + 3]) - rod(6.6, 20, (sx, sy, z1 - 5))), A0, *LID)
    g.add("DOS-4304", "Spill pan under the feed tank", one(cube(p) - cube([p[0] + 1, p[1] - 1, p[2] + 1, p[3] - 1, p[4] + 1, p[5] + 1]) - rod(11.1, 99, (ox, oy, p[4] - 9)) - rod(8, 99, (dx, dy, p[4] - 9))), A0, *AL)
    r = square(T.RAIL, D["square"]["rail"], "x"); s = r + cube(T.PLATE) + cube(T.STRUT)
    for q in T.LEDGE: s += cube(q)
    for q in T.CROSS: s += square(q, D["square"]["cross"], "y")
    g.add("DOS-4305", "Stand of the feed tank, one welded frame on two walls", one(s - rod(11.2, 99, (ox, oy, 880)) - screws("garden tank ledge", h) - screws("garden tank rail", h)), A0, *AL)
    (x, y, z), (_, v, u) = T.TIE; long = hypot(v - y, u - z); tie = Pos(x, (y + v) / 2, (z + u) / 2) * Rot(degrees(atan2(u - z, v - y)), 0, 0) * Box(2, long - 14, 20) + cube(T.TAB) + cube([x - 1, x + 1, 1, 14, z1 * 0 + T.TAB[4] + 20, T.TAB[5]]); g.add("DOS-4306", "Flat tie from the stand's free corner up to the sun wall", one(tie - cube(T.RAIL) - cube(T.STRUT) - screws("garden tank tie and first straps", h)), A0, *AL)
    q = D["strap"]; t, e = q["t"], q["gap"]; s = box(x1 - x0 + 2 * (e + t), y1 - y0 + 2 * (e + t), q["wide"], (x0 - e - t, y0 - e - t, 0)) - box(x1 - x0 + 2 * e, y1 - y0 + 2 * e, 99, (x0 - e, y0 - e, -9))
    for u, w_ in zip(q["screws"], (12, -12 - t)): s += box(24 + 2 * t, t, q["wide"], (u - 12 - t, .3, 0)) + box(t, y0 - e - t - .2, q["wide"], (u + w_, .3, 0))      # a foot flat on the wall and a web to the strap
    for u in q["screws"]: s = s - rod(h, 6, (u, -2, q["wide"] / 2), "y")
    hd, hh = k["head"]; deep = k["into"]
    for n, name, front, words in ((4308, "garden tank ledge", 4, "ledge"), (4309, "garden tank rail", 3, "rail's plate")):
        v = W[name]; on = v["wall"] == "sun"; b = rod(k["d"] / 2 - .1, front + deep + 1, (0, -deep, 0), "y") + rod(hd / 2, hh, (0, front + .02, 0), "y") if on else rod(k["d"] / 2 - .1, front + deep + 1, (-front - 1, 0, 0), "x") + rod(hd / 2, hh, (-front - hh - .02, 0, 0), "x"); g.add(f"DOS-{n}", f"Bolt M6 of the stand's {words}", b, [(u, 0, z) if on else (4676, u, z) for u, z in v["bolts"]], "FIN-QO-STEEL", "stainless")
    first, second = W["garden tank tie and first straps"]["bolts"], W["garden tank second straps"]["bolts"]; b = lambda front, hh: rod(k["d"] / 2 - .1, front + deep + 1, (0, -deep, 0), "y") + rod(hd / 2, hh, (0, front + .02, 0), "y")
    g.add("DOS-4310", "Bolt M6 of the stand's tie", b(3, hh), [(u, 0, z) for u, z in first if u == 4427], "FIN-QO-STEEL", "stainless"); g.add("DOS-4329", "Screw M6 with a flat head, strap of the feed tank", b(1.1, 1.5), [(u, 0, z) for u, z in first + second if u != 4427], "FIN-QO-STEEL", "stainless")
    g.add("DOS-4307", "Strap that holds the feed tank to the sun wall", s, [(0, 0, v - q["wide"] / 2) for v in T.STRAPS], "FIN-QO-STEEL", "stainless")


def pipes(g):
    k = D["bore"]; way = [tuple(v) for v in T.DOWN]; down = pipe(way, 22, 0, 12); over = straight(*T.OVER, 11); inner = straight(*T.OVER, k["down"] / 2); f = T.FLAP; flap = cube(f); bay = pipe(way, k["down"], 0, 12); parts = sorted((down - bay - flap - over).solids(), key=lambda s: -s.volume); parts = sorted(parts[:2], key=lambda s: -s.bounding_box().max.Z); b = D["basket"]; ox, oy = T.HOLES[0]; top = T.OVER[0][2]
    g.add("DOS-4311", "Standpipe of the feed tank's overflow", over - inner, A0, *PE); g.add("DOS-4312", "Basket round the overflow's edge, mesh, outline", rod(b["across"] / 2, b["high"] + 6, (ox, oy, top - 6)) - rod(b["across"] / 2 - b["t"], b["high"] + 6, (ox, oy, top - 5)) - rod(11.05, 20, (ox, oy, top - 9)), A0, "FIN-QO-STEEL", kg=.03, label="ASSUMED", level="L1")
    t0 = [tuple(v) for v in T.TAILS[0]]; t1, t2, t3 = ([tuple(v) for v in w] for w in T.TAILS[1:]); dr = k["drain"] / 2; solid = {n: joined(w, 6.5) - joined(w, dr) for n, w in (("a", t0), ("b", t1), ("c", t2), ("d", t3))}
    g.add("DOS-4313", "Down pipe of the feed tank, upper piece", one(parts[0]), A0, *PE); g.add("DOS-4314", "Down pipe of the feed tank, lower piece, ends in the frost drains' hole", one(parts[1]), A0, *PE); g.add("DOS-4315", "Dry flap in the down pipe, outline", flap, A0, "FIN-QO-DARK", kg=D["kg"]["flap"], label="ASSUMED", level="L1")
    full = down; v6, v7 = T.DRAIN, T.FEEDDRAIN; cut = [cube(v6), cube(v7)]
    for i, (n, words, minus) in enumerate((("a", "Pipe from the feed tank to its hand valve", []), ("b", "Pipe from that valve into the down pipe", [full]), ("c", "Pipe from the feed line to its hand valve", [joined(T.LINES["last piece"], 8)]), ("d", "Pipe from that valve to the other's tail", [joined(t1, 6.5)]))):
        s = solid[n]
        for m in cut + minus: s = s - m
        g.add(f"DOS-{4316 + i}", words, one(s), A0, *PE)
    w = D["kg"]
    for i, (words, b_) in enumerate((("Hand valve HV-106, empties the feed tank", v6), ("Hand valve HV-107, empties the feed line", v7))): g.add(f"DOS-{4321 + i}", f"{words}, outline", cube(b_), A0, "FIN-QO-ZINC", kg=w["valve"], label="ASSUMED", level="L1")
    for i, b_ in enumerate(T.SWITCH): g.add(f"DOS-{4323 + i}", f"End switch of hand valve HV-10{6 + i}, outline", cube(b_), A0, "FIN-QO-DARK", kg=w["switch"], label="ASSUMED", level="L1")


def feed(g):
    k, w, F, L = D["bore"], D["kg"], T.FEED, {n: [tuple(v) for v in p] for n, p in T.LINES.items()}; c = D["clip"]
    body = [(4331, "pump P-501", "Pump P-501 over the feed tank's water", "pump"), (4332, "air inlet VB-501", "Air inlet valve VB-501", "air inlet"), (4333, "filter F-501", "Filter F-501 of the feed line", "filter"), (4334, "lamp UV-501", "Lamp UV-501 under the filter", "lamp"), (4335, "hand valve HV-105", "Hand valve HV-105 of the top-up", "valve"), (4336, "top-up valve XV-104", "Top-up valve XV-104", "top-up valve")]; B = {n: cube(F[n]) for _, n, _, _ in body}
    for n, key, words, kg in body: b = F[key]; g.add(f"DOS-{n}", f"{words}, outline", B[key] + cube([(b[0] + b[1]) / 2 - 10, (b[0] + b[1]) / 2 + 10, .1, b[2] + .1, (b[4] + b[5]) / 2 - 15, (b[4] + b[5]) / 2 + 15]), A0, "FIN-QO-DARK" if key.startswith(("pump", "lamp")) else "FIN-QO-ZINC", kg=w[kg], label="ASSUMED", level="L1")
    for i, (key, words, d, bore) in enumerate((("suction", "Suction line of pump P-501, through the lid", 13, k["suction"]), ("feed", "Feed line from the pump to the filter", 16, k["feed"]), ("link", "Feed line between filter and lamp", 16, k["feed"]), ("last piece", "Feed line from the lamp to the machine's shut-off valve", 16, k["feed"]), ("top-up", "Top-up branch with its open mouth over the lid", 13, k["top_up"]))):
        s = joined(L[key], d / 2) - joined(L[key], bore / 2)
        for n in B: s = s - B[n]
        g.add(f"DOS-{4341 + i}", words, one(s), A0, *PE)
    x, y, z = T.HIGH; g.add("DOS-4346", "High float LS502 on the standpipe, outline", rod(10, 24, (x, y, z - 12)) + box(x - 10 - 4452 - 11.05 + 3, 8, 6, (4452 + 11.05, y - 4, z - 40)) + box(8, 8, 36, (x - 15, y - 4, z - 40)) , A0, "FIN-QO-DARK", kg=w["float"], label="ASSUMED", level="L1")


def sheet(g):
    q = T.TRAY; (x0, x1), (y0, y1) = q["x"], q["y"]; f0, f1, fy = q["front"]; wx, wy = q["wheel"]; r, t = q["rim"], q["t"]; ground = [(x0, wx, 42), (wx, x1, wy)]
    s = cube([x0, wx, 42, y1, .05, .05 + t]) + cube([x0, wx, y0, 42 + t, 2.1, 2.1 + t]) + cube([x0, wx, 42, 42 + t, .05, 2.1 + t]) + cube([wx - 1, x1, wy, y1, .05, .05 + t]) + cube([f0, f1, y1 - 1, fy, .05, .05 + t])
    v = shapes_c["floor_gap"]; (g0, g1), (h0, h1) = v["x"], v["y"]; inn = h0 - .05
    s = s - cube([f0 - 1, g1 + .1, inn, 900, 0, 1]); s += cube([f0, g1 + .1 + t, inn - t, inn, .05, r]) + cube([g1 + .1, g1 + .1 + t, inn - t, fy, .05, r])
    g.add("SHV-4302", "Front angle of that sheet, closes the garden's floor gap up to the covers; its foot of 15 under the sheet still to be drawn", cube([g0, g1, h0, h1, .05, v["z"][1]]), A0, *AL)
    for b in ([g1 + .1, f1, fy - t, fy], [x0, f0 + t, y1 - t, y1], [f1 - t, x1, y1 - t, y1], [f0, f0 + t, y1 - t, inn], [f1 - t, f1, y1 - t, fy], [x1 - t, x1, wy, y1], [wx - t, x1, wy, wy + t]): s += cube([*b, .05, r])
    for b in ([x0, wx, y0, y0 + t], [x0, x0 + t, y0, y1], [wx - t, wx, y0, wy + t]): s += cube([*b, 2.1, r])
    s += cube([x0, x0 + t, 42, y1, .05, r]) + cube([wx - t, wx, 42, wy + t, .05, r])
    for x, y, k in T.SLEEVES: s = s + rod(k, r - .05, (x, y, .05)) - rod(k - t, 999, (x, y, -99))
    g.add("SHV-4301", "Sheet under the whole garden, rim 100, welded in one piece", one(s), A0, "FIN-QO-LID", "polyethylene")


def around_feet(keep, more):
    """Cuts the sheet out round every part that stands on the floor or passes it: built, the sheet runs on under the feet."""
    own = next(q for q in more if q.number.endswith("SHV-4301-A")); (x0, x1), (y0, y1) = T.TRAY["x"], T.TRAY["y"]; r = T.TRAY["rim"]; s = own.shape
    for q in keep + more:
        if q is own or q.number[5:8] == "SHL": continue
        for a in q.at:
            if a is None: continue
            t = q.shape.moved(a); b = t.bounding_box()
            if b.min.X < x1 and b.max.X > x0 and b.min.Y < T.TRAY["front"][2] and b.max.Y > y0 and b.min.Z < r and b.max.Z > .05: s = s - t
    own.shape = one(s)


def model(p):
    g = Group("GRW"); tank(g); pipes(g); feed(g); sheet(g); return Model("feed_tank", g.parts)
