# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Drinking water pipes in their closed channel over the aisle, their covers, tees, frost valves with their corner box and funnels, pressure tank; hoses for the water of the climate units; angles, hatch and tray of the air exchanger; one lift-out wall in each garden tank. Plan axes.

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
    for o, a, b in zip(line, line[1:], line[2:]): s = s + (Plane(origin=a, z_dir=Vector(*a) - Vector(*o)) * Sphere(r) + straight(a, b, r))      # the ball's poles lie inside the pipes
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
    """What the shelf over the bath gives: the end piece beside it, the tray with its drip and the empty room round the exchanger down to the hatch."""
    d, e = covers(); b = Q["exchanger_tray"]["box"]; h = D["carrier"]["hatch"]["box"]; a = D["carrier"]["angles"]
    return [cube([b_ + (-.3 if i % 2 == 0 else .3) for i, b_ in enumerate(q)]) for q in (d["bath wall"], e["bath"], b, [*h, 2090, 2450], [a["x"][0][0], a["x"][1][1], *a["y"], a["z"][0], 2450])]


def sheet_cuts():
    """Openings in the two shower sheets inside the corner box: {part of the bath: [x0, x1, y0, y1, z0, z1]}."""
    o = D["corner_box"]["opening"]; return {"SHW-4003": [o["x"][0] - 9, o["x"][1], 30, 45, *o["z"]], "SHW-4004": [30, 45, o["y"][0] - 9, o["y"][1], *o["z"]]}


def pipes(g):
    o, b, f = W["outside_mm"], D["pipe"], W["foam_mm"]; names = {"cold": (3601, "Cold drinking water from the water bay over the aisle to the front corner", "h"), "cold_kitchen": (3602, "Cold drinking water to the sink", "t"), "hot": (3603, "Hot water of 43 °C from the front corner over the aisle to the sink", "t")}; drawn = {}
    for k, (n, words, size) in names.items():
        q = [tuple(v) for v in W[k]]; d = o[size]; w = b["wall"][size]
        if k == "cold_kitchen": q[0] = (q[0][0], q[0][1] + o["h"] / 2 + .1, q[0][2])      # its tee on the high point joins them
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
    return drawn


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
    d = drop["kitchen"]; room = [q - cube([d[1] - 4.5, d[1] + 5, d[3] - .7, d[3] + 5, d[4] - 5, 2420]) for q in room]      # narrow back along the free edge, where the enamelled sheet behind ends
    outer["lid"] = cube([*cap[:4], D["lid_from"], cap[5]]); outer |= {f"cover {k}": cube(b) for k, b in drop.items()}
    lx = D["gutter_lip"]["x"]; a, b = Q["hoses"]["rooms unit"], Q["hoses"]["garden unit"]; w = drop["water bay"]; zc = lambda y: a[1][2] + (a[2][2] - a[1][2]) * (a[1][1] - y) / (a[1][1] - a[2][1]); lz = zc(w[3])
    holes = {"cover water bay": [cube([lx[0] - .3, lx[1] + .3, w[3] - 5, w[3] + 5, lz - 9.6, lz + 8.2]), straight(tuple(a[1]), tuple(a[2]), 8)], "cover kitchen": [straight(tuple(b[0]), tuple(b[1]), 8)]}
    words = {"end bath": (3633, "End of the channel at the bath, over the cold and hot drop", 0), "end kitchen": (3634, "End of the channel at the kitchen", 1), "end water bay": (3635, "End of the channel at the water bay", 0), "bay": (3636, "Channel over the aisle, crossing to the water bay", 0), "sink": (3637, "Channel over the aisle, crossing to the kitchen, steel near the hob", 1), "far": (3631, "Closed channel over the aisle, long piece", 0), "near": (3632, "Closed channel over the aisle, piece near the hob, steel", 1), "lid": (3638, "Raised lid over both air inlets", 0), "cover bath wall": (3641, "Cover of both pipes on the bath wall", 0), "cover kitchen": (3642, "Cover of pipes and hose behind the hob's end", 1), "cover water bay": (3643, "Cover of the cold pipe in the water bay", 0)}; before = []
    order = ["bay", "sink", "near", "far", "end bath", "end kitchen", "end water bay", "lid", "cover bath wall", "cover kitchen", "cover water bay"]
    for k in order:
        s = outer[k]; n, w, steel = words[k]
        for q in room + before + holes.get(k, []): s = s - q
        before.append(outer[k]); g.add(f"FRS-{n}", w, one(s), [A0], "FIN-QO-FIREPALE", kg=round(one(s).volume * 1e-9 * (7850 * D["steel_share"] if steel else 2700), 3))      # painted; densities as in params
    b = worktop_hole(); t = D["collar"]["t"]; z = W["covers"]["kitchen"][4] + D["collar"]["high"]; y = y1 + .0; s = cube([b[0], b[1], b[2], y, z - 78, z]) - cube([b[0] + t, b[1] - t, b[2] + t, y + 1, z - 79, z + 1]); g.add("FRS-3644", "Collar of the hole in the worktop, 10 high", s, [A0], "FIN-QO-STEEL", "stainless")


def fitting(at, arms, minus):
    """Outline of a tee or cross: a sleeve along each arm (direction, pipe's outer diameter, length), less the pipes themselves."""
    w = D["tee"]["wall"]; u, d, l = arms[0]; s = straight(at, tuple(Vector(*at) + Vector(*u).normalized() * l), d / 2 + w)
    if not any(Vector(*a).normalized().dot(Vector(*b).normalized()) < -.99 for a, _, _ in arms for b, _, _ in arms): s = Pos(*at) * Sphere(max(d for _, d, _ in arms) / 2 + w) + s      # an elbow needs the ball, a straight run does without
    for u, d, l in arms[1:]: s += straight(at, tuple(Vector(*at) + Vector(*u).normalized() * l), d / 2 + w)
    for m in minus: s = s - m
    return one(s)


def tees(g, drawn):
    """One fitting at each foot and at both high points; where the pipe onward has no place yet, a short closed stub."""
    o, l = W["outside_mm"], D["tee"]["arm"]; h, t = o["h"], o["t"]; body = {k: pipe(q, d + .1, 0, D["pipe"]["bend"]) for k, (q, d) in drawn.items()}; C, H, K = (list(map(tuple, W[k])) for k in ("cold", "hot", "cold_kitchen")); to = lambda a, b: tuple(Vector(*b) - Vector(*a)); up, X, Y = (0, 0, 1), (1, 0, 0), (0, 1, 0); less_x, less_y = (-1, 0, 0), (0, -1, 0); w = D["corner_box"]["ways"]; box_pipes = [joined([tuple(v) for v in w[k]], d / 2 + .05) for k, d in (("DV-110", h), ("DV-111", t))]
    hot_at = (*W["air_inlets"]["hot"], H[-5][2]); cold_at = C[3]
    rows = [("the cold pipe in the front corner, stub toward shower and heater", C[-1], [(to(C[-1], C[-2]), h, l), (to(*w["DV-110"][:2]), h, l), ((-1, 1, 0), h, 24)]), ("the hot pipe in the front corner, stub toward the shower", H[0], [(to(H[0], H[1]), t, l), (to(*w["DV-111"][:2]), t, l), ((-1, 1, 0), t, 24)]),
            ("the cold pipe on the bath wall, stub toward the basin", C[7], [(up, h, l), (to(C[7], C[8]), h, l), (less_x, t, 22)]), ("the hot pipe on the bath wall, stub toward the basin", H[-10], [(up, t, l), (to(H[-10], H[-11]), t, l), (less_x, t, 22)]),
            ("the cold pipe's high point with its air inlet", cold_at, [(to(cold_at, C[2]), h, l), (to(cold_at, C[4]), h, l), (to(K[0], K[1]), t, 22), (up, 8, 13.4)]), ("the hot pipe's high point with its air inlet", hot_at, [(X, t, l), (less_x, t, l), (up, 8, 13.4)]),
            ("the cold pipe under the sink, stub toward the tap", tuple(K[-1][:2]) + (K[-1][2] + 12,), [(up, t, l), ((0, 0, -1), t, 11.9), (less_y, t - .6, 22)]), ("the hot pipe under the sink, stub toward the tap", tuple(H[-1][:2]) + (H[-1][2] + 12,), [(up, t, l), ((0, 0, -1), t, 11.9), (less_y, t - .6, 22)])]
    done = []
    for i, (words, at, arms) in enumerate(rows): done.append(fitting(at, arms, [*body.values(), *box_pipes])); g.add(f"FRS-{3691 + i}", f"Fitting on {words}, outline", done[-1], [A0], "FIN-QO-STEEL", kg=.06, label="ASSUMED", level="L1")
    for q in g.parts:      # the foam gives way to the fittings and to the pipes of the front corner
        if q.description.startswith("Foam round"):
            for m in [*done, *box_pipes]: q.shape = q.shape - m
            q.shape = one(q.shape)
    return body


def corner(g, body):
    """Both front frost valves in their box over the shower tray, open to the gap behind the sheets: plumbing.yaml corner_drain."""
    b, c = P["corner_drain"]["box"], D["corner_box"]; t, f = c["sheet"], P["corner_drain"]["foam_mm"]; a, y, z = D["valve"]["front"]; bends = {k: [tuple(v) for v in c["ways"][k]] for k in c["ways"]}; outs = {k: [tuple(v) for v in c["outlets"][k]] for k in c["outlets"]}; o, w = W["outside_mm"], D["pipe"]["wall"]; k = c["knobs"]; fit = []
    for i, (n, size, kind) in enumerate((("DV-110", "h", "cold"), ("DV-111", "t", "hot"))):
        q = bends[n]; r = o[size] / 2; s = joined(q, r) - joined(q, r - w[size]) - body[kind]; g.add(f"FRS-{3604 + i}", f"Pipe from the {kind} foot in the front corner to its frost valve", one(s), [A0], "FIN-QO-PIPE", "polyethylene"); x, v, top = q[-1]
        g.add(f"FRS-{3651 + i}", f"Frost valve {n} in the front corner, outline", box(a, y, z, (x - a / 2, v - y / 2, top - z - .1)), [A0], "FIN-QO-ZINC", kg=.3, label="ASSUMED", level="L1"); e = joined(outs[n], 8) - joined(outs[n], 6.5); g.add(f"FRS-{3659 + i}", f"Outlet of {n}, ends in open air over the shower tray", one(e), [A0], "FIN-QO-PIPE", "polyethylene")
        ax, zk = k[n]["axis"], k[n]["z"]; at = (x + a / 2 + .1, v, zk) if ax == "x" else (x, v + y / 2 + .1, zk); face = (b[1] if ax == "x" else b[3]) + .3; l = face - at[0 if ax == "x" else 1]; s = rod(4, l + 1, at, ax) + rod(k["d"] / 2, k["out"], (face, v, zk) if ax == "x" else (x, face, zk), ax); g.add(f"FRS-{3671 + i}", f"Knob of {n} in the shower's front corner", s, [A0], "FIN-QO-BUTTON", kg=.05, label="ASSUMED"); fit += [rod(4.3, l + 2, at, ax), joined(outs[n], 8.2)]
    shell = cube(b) - cube([b[0] - 1, b[1] - t, b[2] - 1, b[3] - t, b[4] + t, b[5] - t]); lining = cube([b[0], b[1] - t - .05, b[2], b[3] - t - .05, b[4] + t + .05, b[5] - t - .05]) - cube([b[0] - 1, b[1] - t - f, b[2] - 1, b[3] - t - f, b[4] + t + f, b[5] - t - f])
    for m in fit: shell, lining = shell - m, lining - m
    g.add("FRS-3673", "Box of the front corner's frost valves, sealed against the shower", one(shell), [A0], "FIN-QO-LID", "polyethylene"); s = one(lining); g.add("FRS-3674", f"Foam in that box on the shower's side, {f:g} thick", s, [A0], "FIN-QO-LINER", kg=round(s.volume * 30e-9, 3), label="ASSUMED"); q = c["shield"]; g.add("FRS-3675", "Shield round both outlets, open below", cube(q) - cube([q[0] + t, q[1] - t, q[2] + t, q[3] - t, q[4] - 1, q[5] + 1]), [A0], "FIN-QO-LID", "polyethylene"); g.add("FRS-3676", "Frost sensor TS-107 of the front corner, outline", rod(4, 20, (*c["sensor"][:2], c["sensor"][2] - 10)) + cube([c["sensor"][0] - 2, c["sensor"][0] + 2, c["sensor"][1], c["sensor"][1] + 11.95, c["sensor"][2] - 4, c["sensor"][2] + 4]), [A0], "FIN-QO-BLACK", kg=.02, label="ASSUMED", level="L1")


def level(g, n, words, at): g.add(n, f"Level contact high in the funnel of the {words}, outline", box(*D["contact"], at), [A0], "FIN-QO-BLACK", kg=.05, label="ASSUMED", level="L1")


def kitchen(g, body):
    """Frost valves under the sink, their funnel with splash plate, lying trap and backwater valve, and the branch into the sink's drain."""
    F, q, V = D["funnel"], P["indoor_funnels"]["kitchen"], D["kitchen_valves"]; t = F["t"]; o, w = W["outside_mm"]["t"], D["pipe"]["wall"]["t"]; a, c, z = D["valve"]["side"]
    for i, (n, kind, k) in enumerate((("DV-108", "cold", "cold_kitchen"), ("DV-109", "hot", "hot"))):
        s = tuple(W[k][-1]); x, y = V[n]; way = [(s[0], s[1], s[2] - .1), (s[0], s[1], s[2] - 7.5), (x, y, V["top"] + 7.5), (x, y, V["top"] + .1)]; m = pipe(way, o, w, 7.5); g.add(f"FRS-{3606 + i}", f"Pipe from the {kind} foot under the sink to its frost valve", one(m), [A0], "FIN-QO-PIPE", "polyethylene"); g.add(f"FRS-{3655 + i}", f"Frost valve {n} under the sink, outline", box(a, c, z, (x - a / 2, y - c / 2, q["outlet_z"])), [A0], "FIN-QO-ZINC", kg=.3, label="ASSUMED", level="L1")
    x, y = q["at"]; b = [*q["box"], q["rim_z"] - F["high"], q["rim_z"]]; s = cube(b) - cube(less(b, t, (5,))) - rod(8, 10, (x, y, b[4] - 5)); u = D["splash"]
    for v in (b[2], b[3] - t): s += cube([u["x"] - 4, u["x"] + u["t"] + 4, v, v + t, b[5] - 1, b[5] + 8])      # two ears that hold the splash plate
    ears = cube([u["x"] - .05, u["x"] + u["t"] + .05, b[2] - 1, b[3] + 1, u["z"][0] - .1, b[5] + 20]); g.add("FRS-3654", "Funnel under the frost valves of the kitchen", one(s - ears), [A0], "FIN-QO-LID", "polyethylene"); g.add("FRS-3679", "Splash plate between the frost valves and the garden unit's hose", cube([u["x"], u["x"] + u["t"], b[2] + t + .1, b[3] - t - .1, *u["z"]]) + cube([u["x"], u["x"] + u["t"], b[2] + .1, b[3] - .1, *[u["z"][0], b[5] + 8]]), [A0], "FIN-QO-LID", "polyethylene"); k = D["contact"]; level(g, "FRS-3677", "kitchen", (b[1] - t - k[0] - .1, b[2] + t + .1, b[5] - k[2]))
    line = [tuple(v) for v in q["line"]]; line = [(x, y, b[4] - .2), (x, y, b[4] - 17), *line[1:]]; line[2:] = [(a, c, min(z, line[1][2] - F["fall"] * (abs(a - line[1][0]) + abs(c - line[1][1])))) for a, c, z in line[2:]]; E = [tuple(v) for v in D["sink_drain"]["way"]]; r = D["sink_drain"]["d"] / 2; dr = straight(*E, r + .1); solid = joined(line, 16.05)
    g.add("WST-3602", "Line behind the kitchen's funnel into the sink's drain", one(joined(line, 16) - joined(line, 14) - straight(line[0], line[1], 14) - dr), [A0], "FIN-QO-PIPE", "polyethylene", points={"start": line[0]}); a, c = line[2], line[3]; on = lambda v: tuple(Vector(*a) + (Vector(*c) - Vector(*a)) * ((a[1] - v) / (a[1] - c[1])))
    for n, words, d in (("3603", "Lying dry trap", D["lying_trap"]), ("3604", "Backwater valve", D["backwater_valve"])): g.add(f"WST-{n}", f"{words} behind the kitchen's funnel, outline", one(straight(on(d["y"][0]), on(d["y"][1]), d["d"] / 2) - solid), [A0], "FIN-QO-PIPEDARK", kg=.12, label="ASSUMED", level="L1")
    v = (Vector(*E[1]) - Vector(*E[0])).normalized(); j = Vector(*E[0]) + v * (Vector(*line[-1]) - Vector(*E[0])).dot(v); u = (Vector(*line[-2]) - j).normalized(); s = straight(tuple(j - v * 32), tuple(j + v * 32), r + 4) + straight(tuple(j), tuple(j + u * 45), 20) - straight(tuple(j - v * 40), tuple(j + v * 40), r + .1) - solid; g.add("WST-3605", "Branch where that line joins the sink's drain, outline", one(s), [A0], "FIN-QO-PIPEDARK", kg=.08, label="ASSUMED", level="L1")


def water_bay(g, c):
    """The rooms unit's own funnel, hole and stub, and the pressure tank."""
    q, H = D["rooms_funnel"], Q["own_hole"]; x, y = H["at"]; s, h, top = q["side"] / 2, q["high"], H["rim_z"]; b = [x - s, x + s, y - s, y + s, top - h, top]; t = D["funnel"]["t"]; r = q["stub"] / 2
    c.add("HPM-3665", "Own funnel of the rooms unit's water in the water bay", cube(b) - cube(less(b, t, (5,))) - rod(r - 1.8, 10, (x, y, b[4] - 5)), [A0], "FIN-QO-LID", "polyethylene"); c.add("HPM-3666", "Stub of that funnel through its own hole in the floor, ends in an open drop", rod(r, b[4] - .1 - H["stub_end_z"], (x, y, H["stub_end_z"])) - rod(r - 1.8, 400, (x, y, H["stub_end_z"] - 1)), [A0], "FIN-QO-PIPE", "polyethylene"); k = D["contact"]; level(c, "HPM-3678", "rooms unit", (b[1] - t - k[0] - .1, b[2] + t + .1, top - k[2]))
    q = D["pressure_tank"]; x, y = q["at"]; r = q["d"] / 2; z0, z1 = q["z"]; g.add("FRS-3657", "Pressure tank AC-101, 8 L, water flows through", soft(rod(r, z1 - z0), 40, lambda e: at_z(0)(e) or at_z(z1 - z0)(e)) + rod(15, 40, (0, 0, -40)) + rod(13, 70, (-35, 0, -30), "x"), [(x, y, z0)], "FIN-QO-CERAMIC", kg=2.7, label="SOURCED", level="L1", points={"foot": (0, 0, -40)})
    strap = rod(r + 1.6, 25) - rod(r + .1, 27, (0, 0, -1)); strap += box(60, y - 2.4 - r + 3, 25, (-30, -(y - 2.4), 0)) - rod(r + .1, 27, (0, 0, -1)); g.add("FRS-3658", "Strap that holds the pressure tank to the sun wall, outline", one(strap), [(x, y, z) for z in q["strap_z"]], "FIN-QO-STEEL", "stainless", level="L1")
    for i, (n, b) in enumerate(D["tapes"].items()): x = (b[0] + b[1]) / 2; y = (b[2] + b[3]) / 2; g.add(f"FRS-{3661 + i}", f"Dish under the pipes' foot, {n}", cube(b) - cube(less(b, 1.5, (5,))) - cube([b[0] + 1.5, b[1] - 1.5, b[2] + 1.5, b[3] - 1.5, b[5] - 1, b[5] + 1]), [A0], "FIN-QO-LID", "polyethylene"); g.add(f"FRS-{3646 + i}", f"Leak tape in that dish, {n}", cube([b[0] + 6, b[1] - 6, y - 7, y + 7, b[4] + 1.6, b[4] + 3]), [A0], "FIN-QO-YELLOW", kg=.03, label="ASSUMED", level="L1")


def condensate(g):
    """Two separate hoses, one for each climate unit, each open at its top and over its own funnel; a gutter under the one that crosses to the sun side."""
    a, b = ([tuple(v) for v in Q["hoses"][k]] for k in ("rooms unit", "garden unit"))
    for n, q, words in ((3661, a, "rooms' climate unit, to its own funnel in the water bay"), (3664, b, "garden's climate unit, to the kitchen's funnel")): g.add(f"HPM-{n}", f"Hose for the water of the {words}, 14 outside, 10 inside", one(pipe(q, 14, 2, 12)), [A0], "FIN-QO-PIPE", "polyethylene", points={"start": q[0]})
    x = 4405.25; h = 10.25; k = (a[2][2] - a[1][2]) / (a[2][1] - a[1][1]); p = lambda y, u=x: (u, y, a[1][2] + k * (y - a[1][1])); lx, ly = D["gutter_lip"]["x"], D["gutter_lip"]["y"]; c = sum(lx) / 2; w = (lx[1] - lx[0]) / 2; y0, y1 = covers()[0]["water bay"][3] + .1, a[1][1] + 12
    s = slope(p(y0), p(y1), h, 9, 7) - slope(p(y0 + T), p(y1 + 5), h - T, 9 - T, 8) + slope(p(ly, c), p(y0 + T, c), w, 9, 7) - slope(p(ly - 2, c), p(y0 + 3, c), w - T, 9 - T, 8) - pipe(a, 14.2, 0, 12); g.add("HPM-3662", "Gutter under the rooms unit's hose, falls to the water bay", one(s), [A0], "FIN-QO-ALU", "aluminium")


def exchanger(g, u):
    """What carries the air exchanger, its tray on hooks, the shelf's hatch below: reports/gate-3/garden-flap.md."""
    k, q = D["carrier"], Q["exchanger_tray"]; x0, x1, y0, y1, z0, z1 = q["box"]; x, y, zd = q["drips_at"]; t, d, r = D["exchanger_tray"]["sheet"], D["exchanger_tray"]["drip"], D["exchanger_tray"]["hook"] / 2; A = k["angles"]; ya, yb = A["y"]; za, zb = A["z"]; ta = A["t"]
    def bowl(i, up, top):
        """Four slopes down to the drip, upright sides, flat top."""
        c = [(x0 + i, y0 + i), (x1 - i, y0 + i), (x1 - i, y1 - i), (x0 + i, y1 - i)]; h = [z0 + up + q["fall"] * ((u - x) ** 2 + (v - y) ** 2) ** .5 for u, v in c]; low = [(*k, z) for k, z in zip(c, h)]; high = [(*k, top) for k in c]; a = (x, y, z0 + up); f = lambda *p: Face(Polyline(*p, close=True).wire())
        return Solid(Shell([f(low[j], low[(j + 1) % 4], a) for j in range(4)] + [f(low[j], low[(j + 1) % 4], high[(j + 1) % 4], high[j]) for j in range(4)] + [f(*high)]))
    legs = [(A["x"][0][0], 1), (A["x"][1][1], -1)]; w = A["x"][0][1] - A["x"][0][0]; mid = [a + s * ta / 2 for a, s in legs]; hooks = [(m, v, s) for m in mid for v, s in zip(k["hooks_y"], (-1, 1))]; zh = z1 - 5; stub = lambda m, v, s, rr: rod(rr, 5, (m, v if s > 0 else v - 5, zh), "y")
    tray = bowl(0, 0, z1) - bowl(t, t, z1 + 1) + rod(d / 2, z0 + 1 - zd, (x, y, zd)) - rod(d / 2 - t, 60, (x, y, zd - 1))
    for m, v, s in hooks: tray -= stub(m, v, s, r + .3)
    g.add("HPM-4061", "Tray under the air exchanger on four hooks, drips into the shower pan", one(tray), [A0], "FIN-QO-ALU", "aluminium", points={"drip": (x, y, zd)})
    ang = [cube([min(a, a + s * ta), max(a, a + s * ta), ya, yb, za, zb - .1]) + cube([min(a, a + s * w), max(a, a + s * w), ya, yb, zb - .1 - ta, zb - .1]) for a, s in legs]
    for i, s in enumerate(ang): g.add(f"HPM-{4065 + i}", f"Angle 30 x 30 x 3 under the ceiling that carries the air exchanger, {('step', 'garden')[i]} side", s, [A0], "FIN-QO-ALU", "aluminium")
    H = k["hangers"]; top = 2391
    for i, (a, s) in enumerate(legs):      # beside the upright leg, a foot on the exchanger with a rubber bush between
        f = a + s * (ta + .1); lo = top + H["bush"] + .2; v = H["wide"] / 2; hang = box(H["t"], 2 * v, zb - ta - .6 - lo, (min(f, f + s * H["t"]), -v, lo)) + box(H["foot"], 2 * v, H["t"], (min(f, f + s * H["foot"]), -v, lo)); g.add(f"HPM-{4067 + i}", f"Hanger of the air exchanger, outline of the maker's {('flange', 'bracket')[i]}", hang, [(0, y, 0) for y in H["y"]], "FIN-QO-ZINC", "steel", level="L1"); m = f + s * H["foot"] / 2; g.add(f"HPM-{4069 + i}", "Rubber bush under a hanger of the air exchanger", rod(9, H["bush"]), [(m, y, top + .1) for y in H["y"]], "FIN-QO-SEAL", "rubber")
    g.add("HPM-4071", "Hook that holds the tray, comes off by hand", rod(r, za - .1 - zh, (0, 0, zh)) + rod(r, 3.2, (0, 0, zh), "y"), [Location((m, v, 0), (0, 0, 0 if s > 0 else 180)) for m, v, s in hooks], "FIN-QO-STEEL", "stainless", points={"top": (0, 0, za - .1)}); c = k["contact"]; g.add("HPM-4072", "Water contact in the exchanger's tray, warning only, outline", cube(c), [A0], "FIN-QO-BLACK", kg=.02, label="ASSUMED", level="L1")
    h = k["hatch"]; b, p = h["box"], h["play"]; s = cube([b[0] + p, b[1] - p, b[2] + p, b[3] - p, 2100, 2100 + h["t"]]) - rod(d / 2 + 3, 40, (x, y, 2090)); u.add("STR-4018", "Lift-out hatch in the shelf under the air exchanger, nothing is stored on it", s, [A0], "FIN-QO-PALE", kg=round((b[1] - b[0]) * (b[3] - b[2]) * 4.3e-6, 2), label="ASSUMED"); l, w, k3 = h["catch"]; o = h["pivot"]; u.add("STR-4020", "Turn catch under the hatch, screwed to the shelf", box(w, l, k3, (-w / 2, -w / 2, 0)) + rod(5, 3, (0, 0, -3)), [Location((x_, y_, 2099.8 - k3), (0, 0, a_)) for x_ in h["catch_x"] for y_, a_ in ((b[2] - o, 0), (b[3] + o, 180))], "FIN-QO-STEEL", "stainless")


def linen(u):
    """Closed strip beside the linen cabinet for both pipes, with two openings that nothing can cover."""
    s = D["linen_strip"]; x0, x1 = s["x"]; t = s["t"]; y = 499.8; o, k = s["openings"], s["grille"]; xm = (x0 + x1) / 2; w, L = o["wide"], o["long"]; gap = [straight(tuple(a), tuple(b), r) for k_, r in (("cold", 14.6), ("hot", 7)) for a, b in zip(W[k_], W[k_][1:])]; f = box(x1 - x0, t, 431.8, (x0, y - t, 0)) - box(w, t + 2, L, (xm - w / 2, y - t - 1, o["front_z"]))
    for q in gap: f = f - q
    u.add("STR-4016", "Closed strip beside the linen cabinet, front, for both pipes, with its lower opening", one(f), [A0], "FIN-QO-PALE", kg=.11, label="ASSUMED"); a, b = o["top_y"]; u.add("STR-4017", "Closed strip beside the linen cabinet, top, with its upper opening", box(x1 - x0, y - 41, 18, (x0, 41, 432)) - box(w, b - a, 20, (xm - w / 2, a, 431)), [A0], "FIN-QO-BATHFLOOR", kg=.23, label="ASSUMED")
    e, n, d, q = 4, k["bars"], k["bar"], k["t"]; g = box(w + 2 * e, L + 2 * e, q) - box(w, L, q + 2, (e, e, -1))      # lies in x, y; bars across; the rail stands 20 above its middle
    for i in range(n): g += box(w + 2, d, q, (e - 1, e + (i + 1) * L / (n + 1) - d / 2, 0))
    for v in (0, L + 2 * e - 3): g += box(3, 3, k["rail"] + 3, ((w + 2 * e - 3) / 2, v, 0))
    g += box(3, L + 2 * e, 3, ((w + 2 * e - 3) / 2, 0, k["rail"])); u.add("STR-4019", "Grille with a rail 20 ahead over an opening of the linen strip", g, [Location((xm - w / 2 - e, a - e, 450.1)), Location(Plane(origin=(xm + w / 2 + e, y + .1, o["front_z"] - e), x_dir=(-1, 0, 0), z_dir=(0, 1, 0)))], "FIN-QO-DARK", "aluminium")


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
    g, c, u = Group("WAT"), Group("CLI"), Group("INT"); body = tees(g, pipes(g)); channel(g); corner(g, body); kitchen(g, body); water_bay(g, c); condensate(c); exchanger(c, u); tank_walls(g); linen(u)
    for q in g.parts + c.parts + u.parts: q.description += "" if "provisional" in q.description else ", provisional"      # DEC-066: on paper until the trials with water, frost and shaking
    return Model("ceiling_water", g.parts + c.parts + u.parts, ("travel", "home"))
