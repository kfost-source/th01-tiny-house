# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Drinking water pipes in their closed channel over the aisle, their covers, frost valves and funnels; hose, cup and can for the water of the climate units; tray under the air exchanger; one lift-out wall in each garden tank. Plan axes.

Ways: water/plumbing/plumbing.yaml. Sizes chosen here: cad/route/ceiling_water.yaml. PROVISIONAL, design stage.
"""
import json
import yaml
from build123d import Face, Location, Plane, Polyline, Pos, Shell, Solid, Sphere, Vector, extrude, make_face
from spec import ROOT, Model
from models.shapes import Group, at_z, box, group, pipe, rod, rounded, soft
D = group("ceiling_water"); P = yaml.safe_load((ROOT / "water/plumbing/plumbing.yaml").read_text(encoding="utf-8")); W, Q = P["ceiling_way"], P["caught_water"]; T = D["sheet"]
TANKS = yaml.safe_load((ROOT / "cad/route/garden_pipes.yaml").read_text(encoding="utf-8")); WALLS = json.loads((ROOT / "water/plumbing/garden_walls.json").read_text(encoding="utf-8"))["tanks"]; NOTCHES = {"sun": 1, "leaf": 2, "root": 1}; NOTCH = (30, 15)      # notches as in garden_walls.py
A0 = (0, 0, 0)


def cube(b): return box(b[1] - b[0], b[3] - b[2], b[5] - b[4], (b[0], b[2], b[4]))
def less(b, t, open_=()): return [v if i in open_ else v + (t if i % 2 == 0 else -t) for i, v in enumerate(b)]
def one(s): return max(s.solids(), key=lambda q: q.volume)
def straight(a, b, r): v = Vector(*b) - Vector(*a); return Plane(origin=a, z_dir=v) * rod(r, v.length)


def joined(line, r):
    """Straight pieces with a ball at each corner."""
    s = straight(line[0], line[1], r)
    for a, b in zip(line[1:], line[2:]): s = s + Pos(*a) * Sphere(r) + straight(a, b, r)
    return s


def slope(a, b, half, under, over, grow=0):
    """Solid along a sloping line that runs along x or y: `half` to each side, `under` and `over` the line. grow: longer at both ends."""
    i = 0 if abs(a[0] - b[0]) > abs(a[1] - b[1]) else 1; a, b = sorted((a, b), key=lambda q: q[i]); k = (b[2] - a[2]) / (b[i] - a[i]); u, v = a[i] - grow, b[i] + grow; z = lambda q: a[2] + k * (q - a[i])
    side = [(u, z(u) - under), (v, z(v) - under), (v, z(v) + over), (u, z(u) + over)]; pl = Plane((0, 0, 0), x_dir=(1, 0, 0), z_dir=(0, 1, 0)) if i == 0 else Plane((0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)); m = a[1 - i]
    f = [(p, -q) for p, q in side] if i == 0 else side; return extrude(pl.offset(m - half) * make_face(Polyline(*f, close=True)), 2 * half)


def covers():
    """Outer boxes of the three drops and of the end pieces: {name: [x0, x1, y0, y1, z0, z1]}."""
    c, e = W["covers"], W["channel"]["ends"]; s = D["shelf_side_x"]; a, k, w = c["bath wall"], c["kitchen"], c["water bay"]; y0, y1 = D["crossing_y"]; col = D["collar"]["high"]
    drop = {"bath wall": [s, 1180, a[2] - T, a[3] + T, a[4], e["bath"][4]], "kitchen": [k[0] - T, k[1] + .1 + T, k[2] - T, y1, k[4] + col - D["collar"]["lap"], e["kitchen"][4]], "water bay": [w[0], w[1], w[2], w[3], w[4], e["water bay"][4]]}
    end = {"bath": [s, e["bath"][1], a[2] - T, e["bath"][3], *e["bath"][4:]], "kitchen": [e["kitchen"][0] - D["end_under"], drop["kitchen"][1], e["kitchen"][2], y1, *e["kitchen"][4:]], "water bay": [e["water bay"][0] - D["end_under"], w[1], *e["water bay"][2:]]}
    return drop, end


def worktop_hole():
    """The one hole behind the sink for both pipes and the hose, plan axes, open to the wall: [x0, x1, y0, y1]."""
    b = covers()[0]["kitchen"]; t = D["collar"]["t"] + D["collar"]["play"]; return [b[0] - t, b[1] + t, b[2] - t, b[3] + 20]


def shelf_cuts():
    """What the shelf over the bath gives: the end piece beside it and the tray under the exchanger with its drip."""
    d, e = covers(); b = Q["exchanger_tray"]["box"]; x, y, _ = Q["exchanger_tray"]["drips_at"]
    return [cube([b_ + (-.3 if i % 2 == 0 else .3) for i, b_ in enumerate(q)]) for q in (d["bath wall"], e["bath"], b)] + [rod(D["exchanger_tray"]["drip"] / 2 + 3, 60, (x, y, b[4] - 50))]


def pipes(g):
    o, b, f = W["outside_mm"], D["pipe"], W["foam_mm"]; names = {"cold": (3601, "Cold drinking water from the water bay over the aisle to the basin", "h"), "cold_kitchen": (3602, "Cold drinking water to the sink", "t"), "hot": (3603, "Hot water of 43 °C from the shower's line over the aisle to the sink", "t")}; drawn = {}
    for k, (n, words, size) in names.items():
        q = [tuple(v) for v in W[k]]; d = o[size]; w = b["wall"][size]
        if k == "cold_kitchen": q[0] = (q[0][0], q[0][1] + o["h"] / 2 + .1, q[0][2])      # its tee on the high point is still to be drawn
        drawn[k] = (q, d); g.add(f"FRS-{n}", words, pipe(q, d, w, b["bend"]), [A0], "FIN-QO-PIPE", "polyethylene", points={"start": q[0]})
    n = 3611
    for k, (q, d) in drawn.items():
        for a, c in zip(q, q[1:]):
            v = Vector(*c) - Vector(*a); cut = D["foam"]["off_corner"]
            if v.length < D["foam"]["shortest"] + 2 * cut or k == "hot" and (min(a[2], c[2]) < 2200 or min(a[1], c[1]) < 960): continue
            u = v.normalized() * cut; p, e = tuple(Vector(*a) + u), tuple(Vector(*c) - u); s = straight(p, e, d / 2 + f - .1) - straight(tuple(Vector(*a)), c, d / 2 + .05)
            if k == "cold":
                h, dh = drawn["hot"]      # where the hot pipe passes, the foam is thinner
                for x, y in zip(h, h[1:]): s -= straight(x, y, dh / 2 + .3)
            if v.Z < -1000 and k != "hot" and a[0] > 4000: p = a      # the foam goes through the worktop with the pipe
            g.add(f"FRS-{n}", f"Foam round the {'hot' if k == 'hot' else 'cold'} pipe, straight piece {n - 3610}", one(s), [A0], "FIN-QO-LINER", kg=round(s.volume * 30e-9, 3), label="ASSUMED"); n += 1
    for i, (k, (x, y)) in enumerate(W["air_inlets"].items()):
        z = 2358.5; s = box(26, 26, 63.5, (x - 13, y - 13, z)); s = s - straight(*[tuple(v) for v in W["hot"][5:7]], 13) if k == "hot" else s; g.add(f"FRS-{3608 + i}", f"Air inlet on the {k} pipe's high point, outline", one(s), [A0], "FIN-QO-STEEL", kg=.1, label="ASSUMED", level="L1")


def channel(g):
    """Closed channel in seven pieces and three covers, one hollow inside: each outer piece less everything inside and less the pieces before it."""
    c = W["channel"]; h, un, ov = c["wide"] / 2, c["under"], c["over"]; (la, lb), (wa, wb), (ka, kb) = [[tuple(v) for v in l] for l in c["lines"]]; y0, y1 = D["crossing_y"]; drop, end = covers(); cap = c["cap"]
    at = lambda a, b, y: (a[0], y, a[2] + (b[2] - a[2]) / (b[1] - a[1]) * (y - a[1])); lb = (end["bath"][1] - .5, lb[1], lb[2]); wa, kb = at(wb, wa, y0), at(ka, kb, y1); xs = D["steel_from_x"]; m = (xs, la[1], lb[2] + (la[2] - lb[2]) * (xs - lb[0]) / (la[0] - lb[0]))
    outer = {"far": slope(m, lb, h, un, ov), "near": slope(la, m, h, un, ov), "bay": slope(wa, wb, h, un, ov), "sink": slope(ka, kb, h, un, ov)}
    room = [slope(la, lb, h - T, un - T, ov - T, 3), slope(at(wa, wb, y0 + T), at(wa, wb, wb[1] + 20), h - T, un - T, ov - T), slope(at(ka, kb, ka[1] - 20), at(ka, kb, y1 - T), h - T, un - T, ov - T)]
    for k, b in end.items(): outer[f"end {k}"] = cube(b)
    e = end["bath"]; m1 = (e[0] + e[1]) / 2; under = lambda up: slope((m1, e[2], e[4] + up), (m1, e[3], e[4] + up + D["bath_end_rise"]), 50, 60, 0, 5); low = under(0); outer["end bath"] = outer["end bath"] - low; room += [cube(less(e, T)) - under(T), cube([e[0] + T, 1180 - T, e[2] + T, 899, 2100, e[4] + 5])]; e = end["kitchen"]; d = drop["kitchen"]; room += [cube(less(e, T, (3,))), cube([d[0] + T, d[1] - T, d[2] + T, d[3], d[4] - 1, e[4] + 5])]
    e = end["water bay"]; d = drop["water bay"]; room += [cube(less(e, T)), cube([d[0] + T, d[1] - T, d[2] + T, d[3] - T, d[4] - 1, e[4] + 5])]
    e = drop["bath wall"]; room.append(cube([e[0] + T, 1181, e[2] + T, e[3] - T, e[4] - 1, 2100])); room.append(cube([e[0] + T, 1180 - T, e[2] + T, e[3] - T, 2099, e[5] + 5])); room.append(cube(less([*cap[:4], D["lid_from"], cap[5]], T)))
    outer["lid"] = cube([*cap[:4], D["lid_from"], cap[5]]); outer |= {f"cover {k}": cube(b) for k, b in drop.items()}
    lx = D["gutter_lip"]["x"]; v = [tuple(q) for q in Q["hoses"]["rooms unit"]][2:4]; lz = v[1][2]; holes = [rod(8, 60, (4406, 2090, 1937.5), "y"), cube([lx[0] - .3, lx[1] + .3, 2095, drop["kitchen"][2] + 5, lz - 9.6, lz + 7.2]), straight(tuple(Q["hoses"]["garden unit"][0]), tuple(Q["hoses"]["garden unit"][-1]), 8)]
    words = {"end bath": (3633, "End of the channel at the bath, over the cold and hot drop", 0), "end kitchen": (3634, "End of the channel at the kitchen", 1), "end water bay": (3635, "End of the channel at the water bay", 0), "bay": (3636, "Channel over the aisle, crossing to the water bay", 0), "sink": (3637, "Channel over the aisle, crossing to the kitchen, steel near the hob", 1), "far": (3631, "Closed channel over the aisle, long piece", 0), "near": (3632, "Closed channel over the aisle, piece near the hob, steel", 1), "lid": (3638, "Raised lid over both air inlets", 0), "cover bath wall": (3641, "Cover of both pipes on the bath wall", 0), "cover kitchen": (3642, "Cover of pipes and hose behind the hob's end", 1), "cover water bay": (3643, "Cover of the cold pipe in the water bay", 0)}; before = []
    order = ["bay", "sink", "near", "far", "end bath", "end kitchen", "end water bay", "lid", "cover bath wall", "cover kitchen", "cover water bay"]
    for k in order:
        s = outer[k]; n, w, steel = words[k]
        for q in room + before + (holes if k == "cover kitchen" else []): s = s - q
        before.append(outer[k]); g.add(f"FRS-{n}", w, one(s), [A0], "FIN-QO-FIREPALE", kg=round(one(s).volume * 1e-9 * (7850 if steel else 2700), 3))      # painted; densities as in params
    b = worktop_hole(); t = D["collar"]["t"]; z = W["covers"]["kitchen"][4] + D["collar"]["high"]; y = y1 + .0; s = cube([b[0], b[1], b[2], y, z - 78, z]) - cube([b[0] + t, b[1] - t, b[2] + t, y + 1, z - 79, z + 1]); g.add("FRS-3644", "Collar of the hole in the worktop, 10 high", s, [A0], "FIN-QO-STEEL", "stainless")


def frost(g):
    F = D["funnel"]; t = F["t"]
    for i, (k, q) in enumerate(P["indoor_funnels"].items()):
        x, y = q["at"]; b = [*q["box"], q["rim_z"] - F["high"], q["rim_z"]]; line = [tuple(v) for v in q["line"]]; line = [(x, y, b[4] - .2), (x, y, b[4] - 17), *line[1:]]
        if k == "kitchen": a, c = line[-2:]; u = D["kitchen_line_end"]; line[-1] = tuple(m + (n - m) * u for m, n in zip(a, c))
        g.add(f"FRS-{3651 + i}", f"Frost valves DV-{'110 and 111 under the basin' if k == 'basin' else '108 and 109 under the sink'}, outline", box(40, 40, 75, (x - 20, y - 20, q["outlet_z"])), [A0], "FIN-QO-ZINC", kg=.3, label="ASSUMED", level="L1")
        s = cube(b) - cube(less(b, t, (5,))) - rod(8, 10, (x, y, b[4] - 5)); g.add(f"FRS-{3653 + i}", f"Funnel under the frost valves of the {k}", s, [A0], "FIN-QO-LID", "polyethylene")
        yield k, line


def drains(g):
    for i, (k, line) in enumerate(frost(g)):
        line[2:] = [(a, c, min(z, line[1][2] - D["funnel"]["fall"] * (abs(a - line[1][0]) + abs(c - line[1][1])))) for a, c, z in line[2:]]; s = joined(line, 16) - joined(line, 14) - straight(line[0], line[1], 14)
        g.add(f"WST-{3601 + i}", f"Line behind the {k}'s funnel, dry trap and backwater valve still to be drawn", one(s), [A0], "FIN-QO-PIPE", "polyethylene", points={"start": line[0]})


def condensate(g):
    H = {k: [tuple(v) for v in q] for k, q in Q["hoses"].items()}; a, b = H["rooms unit"], H["garden unit"]; b = b + [(b[-1][0], b[-1][1], a[4][2] - 10)]
    b[-1] = (*b[-1][:2], a[4][2]); s = pipe(a, 14, 2, 12) - straight(b[-1], b[-2], 5)
    g.add("HPM-3661", "Hose for the water of both climate units, 14 outside, 10 inside", one(s), [A0], "FIN-QO-PIPE", "polyethylene", points={"start": a[0]}); g.add("HPM-3664", "Branch of that hose from the garden's climate unit", max((pipe(b, 14, 2, 8) - pipe(a, 14.1, 0, 12)).solids(), key=lambda q: q.volume), [A0], "FIN-QO-PIPE", "polyethylene", points={"start": b[0]}); v = a[1:4]
    for i, (p, q) in enumerate(zip(v, v[1:])):
        q = (q[0], min(q[1], 2106.5), p[2] + (q[2] - p[2]) * (min(q[1], 2106.5) - p[1]) / (q[1] - p[1])); m = lambda s, z=0: (4405.25, s[1], s[2] + z); s = slope(m(p), m(q), 10.25, 9, 7); far = lambda y: (4405.25, y, p[2] + (q[2] - p[2]) / (q[1] - p[1]) * (y - p[1]))
        if i == 0: s = s - slope(m(p), m(q), 10.25 - T, 9 - T, 8, 5)
        else: lx, ly = D["gutter_lip"]["x"], D["gutter_lip"]["y"]; c = (lx[0] + lx[1]) / 2; hw = (lx[1] - lx[0]) / 2; k = lambda y: (c, *far(y)[1:]); s = s - slope(far(p[1] - 5), far(q[1] - T), 10.25 - T, 9 - T, 8) + slope(k(q[1] - T), k(ly), hw, 9, 7) - slope(k(q[1] - 3), k(ly + 2), hw - T, 9 - T, 8)      # its end is closed beside a lip that reaches into the cover
        s = s - pipe(a, 14.2, 0, 12); g.add(f"HPM-{3662 + i}", f"Gutter under that hose, piece {i + 1}", one(s), [A0], "FIN-QO-ALU", "aluminium")
    c, w = Q["cup"], D["cup"]["wall"]; b = c["box"]; sp = [tuple(v) for v in c["spout"]]; co = [tuple(v) for v in c["coupling"]]; cut = straight(sp[0], sp[1], 9.5); x = less(b, w, (5,)); low = [(co[0][0], co[0][1], b[4] + .0), *co[1:]]
    s = cube(b) - cube(x) - rod(8, 10, (co[0][0], co[0][1], b[4] - 5)) - cut; g.add("HPM-3665", "Cup in the sink cupboard that takes the hose's water", one(s), [A0], "FIN-QO-LID", "polyethylene"); s = straight(*sp, 9.5) - straight(*sp, 7.5) - cube([b[0] + w, b[1], b[2], b[3], b[4], b[5]]); g.add("HPM-3666", "Spout of the cup, runs over into the kitchen's funnel", one(s), [A0], "FIN-QO-PIPE", "polyethylene")
    k = D["can"]; b = Q["can"]["box"]; t = k["wall"]; low[-1] = (low[-1][0], b[3] - 5, low[-1][2]); bend = pipe(low, 20, 2, 11); solid = pipe(low, 20.2, 0, 11); air = [(b[0] + 18, b[3] - 15, b[5] - 5), (b[0] + 18, b[3] - 15, c["vent_top"]), (b[0] + 18, c["box"][2] + 12, c["vent_top"])]
    s = Pos(b[0], b[2], b[4]) * (rounded(b[1] - b[0], b[3] - b[2], b[5] - b[4], 12) - Pos(t, t, t) * rounded(b[1] - b[0] - 2 * t, b[3] - b[2] - 2 * t, b[5] - b[4] - 2 * t, 10)) - solid - pipe(air, 10.2, 0, 11) - rod(k["mouth"] / 2, 10, ((b[0] + b[1]) / 2, b[2] + 60, b[5] - 5))
    g.add("HPM-3667", "Can of 9 L for the water from the air, slides out", one(s), [A0], "FIN-QO-LID", "polyethylene"); g.add("HPM-3668", "Bend from the cup into the can, coupling still to be chosen", bend, [A0], "FIN-QO-PIPEDARK", "polyethylene", points={"start": low[0]}); g.add("HPM-3669", "Air hose of the can, ends over the cup", pipe(air, 10, 1.5, 11), [A0], "FIN-QO-PIPE", "polyethylene", points={"start": air[0]})
    g.add("HPM-3670", "Cap of the can", soft(rod(k["mouth"] / 2 + 5, 14), 2, at_z(14)), [((b[0] + b[1]) / 2, b[2] + 60, b[5] + .1)], "FIN-QO-DARK", kg=.03, label="ASSUMED", points={"middle": (0, 0, 0)})


def exchanger_tray(g):
    q = Q["exchanger_tray"]; x0, x1, y0, y1, z0, z1 = q["box"]; x, y, zd = q["drips_at"]; t, d = D["exchanger_tray"]["sheet"], D["exchanger_tray"]["drip"]
    def bowl(i, up, top):
        """Four slopes down to the drip, upright sides, flat top."""
        c = [(x0 + i, y0 + i), (x1 - i, y0 + i), (x1 - i, y1 - i), (x0 + i, y1 - i)]; h = [z0 + up + q["fall"] * ((u - x) ** 2 + (v - y) ** 2) ** .5 for u, v in c]; low = [(*k, z) for k, z in zip(c, h)]; high = [(*k, top) for k in c]; a = (x, y, z0 + up); f = lambda *p: Face(Polyline(*p, close=True).wire())
        return Solid(Shell([f(low[j], low[(j + 1) % 4], a) for j in range(4)] + [f(low[j], low[(j + 1) % 4], high[(j + 1) % 4], high[j]) for j in range(4)] + [f(*high)]))
    s = bowl(0, 0, z1) - bowl(t, t, z1 + 1) + rod(d / 2, z0 + 1 - zd, (x, y, zd)) - rod(d / 2 - t, 60, (x, y, zd - 1)); g.add("HPM-4061", "Tray under the air exchanger, drips into the shower pan", one(s), [A0], "FIN-QO-ALU", "aluminium", points={"drip": (x, y, zd)})


def tank_walls(g):
    p, e = D["pegs"], D["ears"]; a = p["side"]
    for i, (k, w) in enumerate(WALLS.items()):
        x0, x1 = w["x"]; z0, z1 = w["z"]; y = w["wall_y"]; t = 5; L = x1 - x0; s = box(L, t, z1 - z0, (0, -t / 2, 0)); n = NOTCHES[k]; top = TANKS["tanks"][k]["box"][5]
        for j in range(n): s -= box(NOTCH[0], t + 2, NOTCH[1], (L * (j + 1) / (n + 1) - NOTCH[0] / 2, -t / 2 - 1, 0))
        for z in p["z"]:
            for u in (-1, L - a - 1): s -= box(a + 2, t + 2, a + 6, (u, -t / 2 - 1, z - z0 - 30 - 3))
        for u in (e["from_edge"], L - e["from_edge"] - e["wide"]): s += box(e["wide"], e["t"], top - z1 + 1 - .5, (u, -e["t"] / 2, z1 - z0 - 1))
        g.add(f"FRS-{3681 + i}", f"Lift-out wall in the {k} tank, against slow sloshing, provisional", s, [(x0, y, z0)], "FIN-QO-LID", "polyethylene")
        at = [(u, v, z) for z in p["z"] for u in (x0 - 1, x1 + 1 - a) for v in (y - t / 2 - p["play"] - a, y + t / 2 + p["play"])]; g.add(f"FRS-{3685 + i}", f"Peg that holds the wall of the {k} tank", box(a, a, a), at, "FIN-QO-LID", "polyethylene")


def model(p):
    g, c, u = Group("WAT"), Group("CLI"), Group("INT"); pipes(g); channel(g); drains(g); condensate(c); exchanger_tray(c); tank_walls(g); s = D["linen_strip"]; x0, x1 = s["x"]; t = s["t"]; y = 499.8; gap = [straight(tuple(a), tuple(b), r) for k, r in (("cold", 14.6), ("hot", 7)) for a, b in zip(W[k], W[k][1:])]
    f = box(x1 - x0, t, 431.8, (x0, y - t, 0)); [f := f - q for q in gap]; u.add("STR-4016", "Closed strip beside the linen cabinet, front, for both pipes", one(f), [A0], "FIN-QO-PALE", kg=.12, label="ASSUMED"); u.add("STR-4017", "Closed strip beside the linen cabinet, top", box(x1 - x0, y - 41, 18, (x0, 41, 432)), [A0], "FIN-QO-BATHFLOOR", kg=.25, label="ASSUMED")
    for q in g.parts + c.parts + u.parts: q.description += "" if "provisional" in q.description else ", provisional"      # weight, cooling after a leak and frost valves are still being mended by plumbing
    return Model("ceiling_water", g.parts + c.parts + u.parts, ("travel", "home"))
