# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Battery under the floor with its steel frame, cradles, fire floor, guard and gas pipes (DEC-055), in the plan's x and y and heights over the road.

Boxes from sim/floor-pack/dec-055.yaml with the lower heights of sim/floor-pack-road/lower_frame.yaml laid over them, both guards from guard_mg.yaml beside it (version 5), the rest from cad/route/floor_battery.yaml. PROVISIONAL until the runs of guard_mg5_run.py pass. Still to be drawn: bolts, studs and their threads, tab washers and wire locks of the sleeves, disc springs, sleeves in the tubes, welds, the shims that close the 0.5 mm between shoe and strip, catching shelves, flanges, bellows, clamps, jackets, cables with
their plugs, fuses, risers. The batteries are our own outline, not a maker's file. The cradle is a first idea.
"""
import math
import yaml
from build123d import Align, Box, Circle, Cylinder, FilletPolyline, Location, Plane, Polyline, Pos, RectangleRounded, Wire, extrude, make_face, sweep
from spec import HERE, ROOT, Model, Part, corner
MIN = (Align.MIN,) * 3
D = yaml.safe_load((HERE / "floor_battery.yaml").read_text(encoding="utf-8")); RAILS = [352, 1794]
def over(a, b): return {**a, **{k: over(a[k], v) if isinstance(v, dict) and isinstance(a.get(k), dict) else v for k, v in b.items()}}
S = yaml.safe_load((ROOT / "sim/floor-pack/dec-055.yaml").read_text(encoding="utf-8")); LOW = yaml.safe_load((ROOT / "sim/floor-pack-road/lower_frame.yaml").read_text(encoding="utf-8")); S = over(S, {k: LOW[k] for k in ("boxes", "gas_outlets", "rail_angles")}); B = S["boxes"]
B = {k: {**b, "y": RAILS if b.get("y") == "rails" else b["y"]} for k, b in B.items()}
M = yaml.safe_load((ROOT / "sim/floor-pack-road/guard_mg.yaml").read_text(encoding="utf-8")); G2 = M["battery_guard"]; B["guard"] = G2["box"]; S["pipe_low_point_guard"].update({k: {**S["pipe_low_point_guard"][k], **M["pipe_guard"][k]} for k in ("bar_rear", "post_rear", "post_cap")})
for _w in ("front", "rear"):
    if any(B[f"hanger_{_w}_{_i}"]["z"] != G2[f"{_w}_sleeves"]["z"] for _i in (1, 2, 3, 4)): raise ValueError("lower_frame.yaml and guard_mg.yaml give the sleeves different heights")
TRIM = [3421, 4]                           # cradle's rear plates end at this x beside a shoe, and the cut is at least this much wider than the shoe on each side; x from guard_mg.yaml, the width chosen here. Where less than 10 of plate would stay beside the cut, it runs on to the plate's edge


def box(x, y, z): return Pos(x[0], y[0], z[0]) * Box(x[1] - x[0], y[1] - y[0], z[1] - z[0], align=MIN)
def whole(n): return box(*(B[n][k] for k in "xyz"))
def hollow(n, axis):
    q = [B[n][k] for k in "xyz"]; t = B[n]["wall"]; return box(*q) - box(*[[v[0] - 1, v[1] + 1] if i == axis else [v[0] + t, v[1] - t] for i, v in enumerate(q)])
def run(points, r):
    """Round bar along the points, each bend on the radius of floor_battery.yaml."""
    path = FilletPolyline(*points, radius=D["pipe"]["bend"]); path = path if isinstance(path, Wire) else Wire(path.edges()); return sweep(Plane(origin=path @ 0, z_dir=path % 0) * Circle(r), path=path)


def pipe_points(i):
    """Middle line: down behind the battery, square to the sun side, down once more to pass under the rail, then back to the riser outside the rear wall."""
    g, q = S["gas_outlets"], D["pipe"]; y = g["y"][i]; k = list(map(list, g["pipe_middle_x_z"])); low, deep = k[-1][1], g["under_sun_rail"]["middle_z"]; t, u = g["turns_to_sun_at_x"][i], q["riser_y"][i]; (a, h), (b, l) = k[:2]; start = a + q["behind_outlet"]; k[0] = [start, h + (start - a) / (b - a) * (l - h)]
    return [(x, y, z) for x, z in k[:-1]] + [(t, y, low), (t, g["under_sun_rail"]["lowest_from_y"], deep), (t, u, deep), (sum(g["riser_x"]) / 2, u, deep)]


def bends(points):
    """Length of the pipe's middle line and the angle of each bend in degrees."""
    d = [[q - p for p, q in zip(a, b)] for a, b in zip(points, points[1:])]; n = [math.hypot(*v) for v in d]
    return sum(n), [math.degrees(math.acos(max(-1, min(1, sum(p * q for p, q in zip(a, b)) / u / v)))) for a, b, u, v in zip(d, d[1:], n, n[1:])]


def battery(i):
    m, q = S["module"], D["sockets"]; b, e = B[f"box_{i}"], B[f"battery_{i}"]; y0, z0, front = b["y"][0], b["z"][0], b["x"][0]; s = whole(f"box_{i}") + box([e["x"][1] - m["over_ears_x"], e["x"][1]], [y0 + a for a in m["ears_across"]], [b["z"][1] - 64, b["z"][1]])
    for a in (m["power"]["minus_across"], m["power"]["plus_across"]): s += box([front - m["sockets_ahead_of_box"], front + 5], [y0 + a - q["power"] / 2, y0 + a + q["power"] / 2], [z0 + m["power"]["height"] - q["power"] / 2, z0 + m["power"]["height"] + q["power"] / 2])
    for a in m["fluids_and_earth"]["across"]: s += box([front - q["port_out"], front + 5], [y0 + a - q["port"] / 2, y0 + a + q["port"] / 2], [z0 + m["fluids_and_earth"]["height"] - q["port"] / 2, z0 + m["fluids_and_earth"]["height"] + q["port"] / 2])
    out = m["outlet_behind_box"] + 5; return s + Plane((b["x"][1] - 5, y0 + m["outlet"]["across"], z0 + m["outlet"]["height"]), z_dir=(1, 0, 0)) * Pos(0, 0, out / 2) * Cylinder(S["gas_outlets"]["pipe_outside"] / 2, out)


def cradle(i):
    """Four plates joined by two cross pieces, two bearers, and webs beside the bolts of the battery's feet that carry the four blocks."""
    n = (2 * i - 1, 2 * i); f = B[f"cradle_plate_front_{n[0]}"]; s = whole(f"cradle_cross_front_{i}") + whole(f"cradle_cross_rear_{i}")
    for k in n:
        for w in ("front", "rear"): s += whole(f"cradle_plate_{w}_{k}")
    for k in n: q = B[f"cradle_bearer_{k}"]; x, y, z, t = q["x"], q["y"], q["z"], q["wall"]; s += box([x[0] - 1, x[1] + 1], y, z) - box(x, [y[0] + t, y[1] - t], [z[0] + t, z[1] - t])
    wide = S["cradle"]["web_under_block_wide"]
    for k in n:
        for w in ("front", "rear"): q = B[f"{w}_block_{k}"]; y = q["y"]; s += whole(f"{w}_block_{k}") + box(q["x"], [y[0], y[0] + wide] if k == n[0] else [y[1] - wide, y[1]], [f["z"][1] - 1, q["z"][0] + 1])
    for k in n: q = B[f"cradle_plate_rear_{k}"]; y = G2["shoes"]["y"][k - 1]; a, b = y[0] - TRIM[1], y[1] + TRIM[1]; a = q["y"][0] - 1 if a - q["y"][0] < 10 else a; b = q["y"][1] + 1 if q["y"][1] - b < 10 else b; s -= box([TRIM[0], q["x"][1] + 1], [a, b], [q["z"][0] - 1, q["z"][1] + 1])
    for k in n:
        for w in ("front", "rear"): h, q = B[f"hanger_{w}_{k}"], B[f"cradle_plate_{w}_{k}"]; s -= Pos(*(sum(h[a]) / 2 for a in "xy"), sum(q["z"]) / 2) * Cylinder(D["clear"]["M10"] / 2, q["z"][1] - q["z"][0] + 2)      # the studs of the sleeves
    return s


def guard():
    """Guard under the batteries, version 5: slotted sheet of 3 mm on twelve open runners, two closed boxes across it under the bolts, washers at each sleeve, blocks at the front ones and four shoes right under the rear strips. Bolts, shims, disc springs and the runners' drain holes are still to be drawn."""
    q, b = G2, B["guard"]; r, c, e = q["runners"], q["cross_flats"], q["side_flats"]; X, Y, zs = b["x"], b["y"], q["top_sheet"]["z"]; low = b["z"][0]; t = r["sheet"]; top = q["top_sheet"]["thick"]; k = q["top_sheet"]["slots"]; m = r["middles_y"]; h = r["width"] / 2; W = q["washers"]["size"]
    if abs(zs[1] - zs[0] - top) > 1e-6: raise ValueError("guard_mg.yaml gives the top sheet two thicknesses")
    slot = extrude(RectangleRounded(k["along_x"], k["across_y"], k["corner_radius"]), top + 2)
    s = box(X, Y, zs) - [Pos(k["x_from"] + i * k["every"] + k["along_x"] / 2, y, zs[0] - 1) * slot for y in ((a + d) / 2 for a, d in zip(m, m[1:])) for i in range(k["count"])]
    flats = [box(x, Y, [low, zs[0]]) for x in c["x"]]; sides = [box(e["x"], y, e["z"]) for y in e["y"]]; under = [box([a[1], d[0]], Y, [low, low + t]) for a, d in (c["x"][:2], c["x"][2:])]
    runs = [box(r["x"], v, z) for y in m for v, z in (([y - h, y - h + t], r["z"]), ([y + h - t, y + h], r["z"]), ([y - h, y + h], [low, low + t]))]
    x0, x1 = X[0], c["x"][0][0]; slant = extrude(Plane.XZ * make_face(Polyline((x0, zs[0]), (x1, low), (x1, low + t * 1.2), (x0 + t * 1.2, zs[0] + .5), (x0, zs[0] + .5), close=True)), Y[1] - Y[0]).moved(Location((0, Y[1], 0)))
    at = [[sum(B[f"hanger_{w}_{i}"][a]) / 2 for a in "xy"] for w in ("front", "rear") for i in (1, 2, 3, 4)]; washers = [box([x - W[0] / 2, x + W[0] / 2], [max(y - W[1] / 2, e["y"][0][1]), min(y + W[1] / 2, e["y"][1][0])], [zs[0] - W[2], zs[0]]) for x, y in at]
    a, d = q["blocks"]["size"]; blocks = [box([v["x"] - a / 2, v["x"] + a / 2], [y - d / 2, y + d / 2], v["z"]) for v in (q["blocks"]["front"],) for y in v["y"]] + [box(q["shoes"]["x"], y, q["shoes"]["z"]) for y in q["shoes"]["y"]]
    s = s + [slant, *flats, *sides, *under, *runs, *washers, *blocks]; s -= [Pos(x, y, sum(zs) / 2) * Cylinder(D["clear"]["M10" if i < 4 else "M8"] / 2, 30) for i, (x, y) in enumerate(at)] + [Pos(x, y, low) * Cylinder(10 if i < 4 else q["rear_bolts"]["hole_in_the_lower_strip"] / 2, 10) for i, (x, y) in enumerate(at)]; g = s.solids()
    if len(g) != 1: raise ValueError(f"the guard falls into {len(g)} pieces")
    return g[0]


def model(p=None):
    parts = []; y0, y1 = RAILS; steel = dict(finish="FIN-STEEL-ZINC", material="steel"); kg = D["weight_kg"]; ghost = lambda k, w, label="ASSUMED": dict(finish="FIN-SPACE-POWER", mass=w, mass_label=label, fidelity="L1")
    def add(n, name, shape, first=None, copies=(), point=None, **k):
        """The shape is cut where it stands; its own origin goes to the first box's low corner. copies: names of the boxes where it stands."""
        o = [B[first][a][0] for a in "xyz"] if first else (0, 0, 0); at = [Location(tuple(B[c][a][0] for a in "xyz")) for c in (copies or [first])] if first else [Location()]
        shape = Pos(*(-v for v in o)) * shape; parts.append(Part(f"TH01-PWR-BAT-{n}-A", name, shape, k.pop("finish"), at, points={"corner": point or corner(shape)}, **k))
    add(1001, "Battery MG RS230 11.8 kWh, our outline", battery(1), "box_1", ["box_1", "box_2"], **ghost(0, kg["battery"], "SOURCED"))
    add(1002, "Cross tube from rail to rail", hollow("cross_tube_front", 1), "cross_tube_front", ["cross_tube_front", "cross_tube_rear"], **steel)
    add(1003, "Side beam", hollow("side_beam_sun", 0), "side_beam_sun", ["side_beam_sun", "side_beam_door"], **steel); add(1004, "Crossbar behind the batteries", hollow("crossbar_rear", 1), "crossbar_rear", **steel)
    for n, k, y in ((1031, "crossbar_gusset_sun", 0), (1032, "crossbar_gusset_door", 1)): q = B[k]; a, b = q["x"]; add(n, "Gusset between crossbar and side beam, " + k.split("_")[-1] + " side", Pos(0, 0, q["z"][0]) * extrude(make_face(Polyline((a, q["y"][0]), (a, q["y"][1]), (b, q["y"][y]), close=True)), q["z"][1] - q["z"][0]), k, **steel)
    g, c, t = B["front_leg_1"], B["cross_tube_front"], D["strap"]["t"]; s = hollow("front_leg_1", 2) + box([c["x"][0], g["x"][1]], g["y"], [c["z"][1], c["z"][1] + t]) + box([c["x"][0], g["x"][0] + 1], g["y"], [c["z"][0] - t, c["z"][0]])
    for y in (g["y"][0], g["y"][1] - t): s += box([c["x"][1], g["x"][0] + 1], [y, y + t], [c["z"][0] - 1, c["z"][1] + 1])
    f = B["front_foot_1"]; x, y = f["x"], f["y"]; k = D["foot_corner"]; foot = Pos(sum(x) / 2, sum(y) / 2, sum(f["z"]) / 2) * extrude(make_face(Polyline(*[(a * (u - c), b * (v - d)) for u, v in [((x[1] - x[0]) / 2, (y[1] - y[0]) / 2)] for a, b, c, d in ((1, 1, k, 0), (1, 1, 0, k), (1, -1, 0, k), (1, -1, k, 0), (-1, -1, k, 0), (-1, -1, 0, k), (-1, 1, 0, k), (-1, 1, k, 0))], close=True)), f["z"][1] - f["z"][0])
    foot = Pos(0, 0, f["z"][0] - foot.bounding_box().min.Z) * foot; h = B["hanger_front_1"]; mid = [sum(h[a]) / 2 for a in "xy"]
    add(1026, "Foot welded into a front leg, thread M10 for the sleeve's stud", foot - Pos(*mid, sum(f["z"]) / 2) * Cylinder(D["hanger_hole"] / 2, 20), "front_foot_1", [f"front_foot_{i}" for i in (1, 2, 3, 4)], **steel)
    add(1005, "Leg on the front cross tube, with gussets and straps", s, "front_leg_1", [f"front_leg_{i}" for i in (1, 2, 3, 4)], **steel)
    for n, i, twin in ((1006, 1, "rear_strip_3"), (1014, 2, "rear_strip_4")):      # the foot stands beside the strip, once on this side, once on the other
        g = B[f"rear_strip_{i}"]; f = B[f"rear_foot_{i}"]; s = whole(f"rear_strip_{i}") + box(g["doubler"]["x"], g["y"], g["doubler"]["z"]) + box(f["x"], f["y"], f["z"]); h = B[f"hanger_rear_{i}"]; s -= Pos(*(sum(h[a]) / 2 for a in "xy"), f["z"][0]) * Cylinder(D["hanger_hole"] / 2, 2 * D["foot_thread"])
        for y in (g["y"][0], g["y"][1] - D["strap"]["rib"]): s += box(g["ribs_x"], [y, y + D["strap"]["rib"]], g["ribs_z"])
        add(n, f"Strip on the rear crossbar with ribs and foot, side {'one' if i == 1 else 'two'}", s, f"rear_strip_{i}", [f"rear_strip_{i}", twin], **steel)
    add(1013, "Cradle of a battery, first idea", cradle(1), "box_1", ["box_1", "box_2"], **steel)
    for n, w in ((1015, "front"), (1017, "rear")):      # round, with two flats for a spanner; the rear one takes M10 from above and M8 from below
        k = f"hanger_{w}_1"; h = B[k]; x, y = (sum(h[a]) / 2 for a in "xy"); z = h["z"]; flats = D["sleeve_flats"]; s = Pos(x, y, sum(z) / 2) * (Cylinder((h["x"][1] - h["x"][0]) / 2, z[1] - z[0]) & Box(flats, 99, 99))
        if w == "front": s -= Pos(x, y, sum(z) / 2) * Cylinder(D["hanger_hole"] / 2, 99)
        else: s -= Pos(x, y, z[1]) * Cylinder(D["hanger_hole"] / 2, 2 * D["rear_sleeve"]["from_above"]); s -= Pos(x, y, z[0]) * Cylinder(4, 2 * (z[1] - z[0] - D["rear_sleeve"]["from_above"]) + .02)
        add(n, f"Threaded sleeve, {z[1] - z[0]:.0f} high, {'M10 right through' if w == 'front' else 'M10 from above, M8 from below'}", s, k, [f"hanger_{w}_{i}" for i in (1, 2, 3, 4)], **steel)
    add(1016, "Corner plate at the front tube", whole("corner_plate_sun_top"), "corner_plate_sun_top", [f"corner_plate_{a}_{b}" for a in ("sun", "door") for b in ("top", "bottom")], **steel)
    J, K = S["fire_floor_joint"], S["fire_floor_at_the_rear_knees"]; bx, by, bz = (B["fire_floor"][a] for a in "xyz"); step = sum(bz) / 2; lo = J["lower_board_ends_y"]; board = box(bx, by, [step, bz[1]]) + box(bx, lo, [bz[0], step])
    add(1007, "Fire floor, main board, steel and board as one block, lower layer 20 narrower on each side", board, "fire_floor", point=(bx[0], by[0], step), **ghost(0, board.volume * D["strip_kg_m3"] * 1e-9)); g = guard(); add(1008, "Guard under the batteries, version 5, slotted sheet on twelve runners, shoes under the rear strips", g, "guard", finish="FIN-STEEL-ZINC", mass=kg["guard"], mass_label="CALCULATED")
    A, H = S["rail_angles"], S["axle_hangers"]; inner = H["inner_faces_y"]; w, l = A["web_leg"], A["tube_leg"]      # each angle: a leg on the hanger and a leg along the tube's side. The door side is the sun side turned half round
    s = [box(w["x"][i], w["y"], w["z"]) + box(l["x"][i], l["y"], l["z"]) for i in range(4)]; q = A["rib"]; zr = q["z"]
    for i in range(4): a, o = w["x"][i], w["y"][1]; c = l["x"][i][0] if i % 2 == 0 else l["x"][i][1]; d = -40 if i % 2 == 0 else 40; s[i] += Pos(0, 0, zr[0]) * extrude(make_face(Polyline((c, o), (c + d, o), (c, o + 40), close=True)), zr[1] - zr[0])
    for n, k, name in ((1009, 0, "ahead of the tube"), (1010, 1, "behind the tube")):
        o = (w["x"][k][0], w["y"][0], l["z"][0]); g = Pos(*(-v for v in o)) * s[k]; m = 1 - k
        at = [Location((w["x"][i][0], *o[1:])) for i in (k, k + 2)] + [Location((w["x"][i][1], 2146 - o[1], o[2]), (0, 0, 180)) for i in (m, m + 2)]      # turned round, the front one becomes the other tube side's
        parts.append(Part(f"TH01-PWR-BAT-{n}-A", f"Steel angle at the tube's end, {name}", g, "FIN-STEEL-ZINC", at, material="steel", points={"corner": corner(g)}))
    h = A["shoe"]; x = [[l["x"][0][1], l["x"][1][0]], [l["x"][2][1], l["x"][3][0]]]; d = h["y"][1] - h["y"][0]; g = box([0, x[0][1] - x[0][0]], [0, d], [0, h["z"][1] - h["z"][0]])
    parts.append(Part("TH01-PWR-BAT-1018-A", "Shoe plate under a tube's end", g, "FIN-STEEL-ZINC", [Location((a, y, h["z"][0])) for a, _ in x for y in (h["y"][0], 2146 - h["y"][1])], material="steel", points={"corner": corner(g)}))
    e = [box([x[0] - 3, x[1] + 3], [inner[0] - H["plate"] - 1, w["y"][1] + 3], [w["z"][0], w["z"][1] + 1]) for x in w["x"]] + [box([x[0] - 3, x[1] + 3], [inner[0] - H["plate"] - 1, inner[0] + 2], [w["z"][0], w["z"][1] + 1]) for x in H["x"]]      # what the loose strips are cut round
    for n, k, far in ((1019, "fire_floor_edge_sun", False), (1020, "fire_floor_edge_door", True)):
        s = whole(k); s = s + box(bx, [B[k]["y"][1] - 1, lo[0]] if not far else [lo[1], B[k]["y"][0] + 1], [bz[0], step]); turn = (lambda c: c.mirror(Plane.XZ).moved(Location((0, 2146, 0)))) if far else (lambda c: c); pc, sl, cv, st, gap = K["piece"], K["slot"], K["cover"], K["steel_through_it"], D["edge"]["gap"]; steel_ = box([st["x"][0] - gap, st["x"][1] + gap], [300, st["y"][1] + gap], [600, 700]); web = box([3000, 4000], [300, inner[0] + gap], [600, 700])
        s -= turn(box(sl["x"], sl["y"], [600, 700]) + box(pc["x"], pc["y"], [600, 700])); w = "door" if far else "sun"; d = 10 * far
        own = box(pc["x"], [pc["y"][0], by[0]], bz) + box(pc["x"], pc["y"], [bz[0], step]); cap = S["fire_floor_at_the_rear_knees"]["cap"]; fill = box(sl["x"], sl["y"], sl["z"]) - steel_ - web - box([3000, 4000], [300, cap["y"][1] + .05], [cap["z"][0], 700]); plate = box(cv["x"], cv["y"], cv["z"]) - steel_ - web; ty = J["strip_skin_tongue"]; tongue = box(bx, [ty["y"][0] - D["edge"]["tongue_lap"], ty["y"][1]], ty["z"])
        for n_, words, v, more in ((1041, "Closing piece of the fire floor at a rear knee", own, dict(mass=own.volume * D["strip_kg_m3"] * 1e-9, mass_label="ASSUMED", fidelity="L1", finish="FIN-SPACE-POWER")), (1042, "Pressed fibre beside a rear knee's foot", fill, dict(mass=fill.volume * D["edge"]["fill_kg_m3"] * 1e-9, mass_label="ASSUMED", fidelity="L1", finish="FIN-SPACE-POWER")), (1043, "Cover plate under a rear knee's foot, 1 mm", plate, dict(finish="FIN-QO-STEEL", material="stainless")), (1044, "Steel tongue of the loose strips under the main board, 1.5 mm", tongue, steel)): add(n_ + d, f"{words}, {w} side", turn(v), **more)
        ed = D["edge"]; ends = ed["tube_ends"]; pack = [box(r, [B["fire_floor_edge_sun"]["y"][0], ed["pocket_to"]], bz) - web for r in ends]      # over the tube's ends the strip's edge is straight and the pocket beside it is packed first
        for r in ends: j = r[1] if r[0] == bx[0] else r[0]; s -= turn(box(r, [300, ed["pocket_to"]], [600, 700]) + box([j - ed["joint"] / 2, j + ed["joint"] / 2], [300, 600], [600, 700]))
        for i, v in enumerate(pack):
            for c in e: v = v - c
            for m_, v in enumerate(w_ for w_ in v.solids() if w_.volume > 1e3): add(1061 + d + 4 * i + m_, f"Pressed fibre in the pocket over a tube's end, {w} side, {('front', 'rear')[i]} {m_ + 1}", turn(v), mass=v.volume * ed["fill_kg_m3"] * 1e-9, mass_label="ASSUMED", fidelity="L1", finish="FIN-SPACE-POWER")
        for c in e: s -= c.mirror(Plane.XZ).moved(Location((0, sum(inner), 0))) if far else c
        for i, q in enumerate(sorted(s.solids(), key=lambda v: v.bounding_box().min.X)):
            if q.volume > 1e4: add(n + 10 * i, f"Loose strip of the fire floor, {'door' if far else 'sun'} side, piece {i + 1}", q, k, finish="FIN-SPACE-POWER", mass=q.volume * D["strip_kg_m3"] * 1e-9, mass_label="ASSUMED", fidelity="L1")
    v = S["pipe_low_point_guard"]; q = v["sheet"]; under = q["z"][1]; flat = 352      # the bars' top follows the rail's flange up to its web, then slopes
    def bar(b): y, z = b["y"], b["z"]; f = min(flat, y[1]); return extrude(Plane.YZ * make_face(Polyline((y[0], under), (y[1], under), (y[1], 330), (f, z[1]), (y[0], z[1]), close=True)), b["x"][1] - b["x"][0])
    f, m, r, p, c = v["bar_front"], v["bar_middle"], v["bar_rear"], v["post_rear"], v["post_cap"]; put = lambda n, name, g, at=(0, 0, 0): parts.append(Part(f"TH01-PWR-BAT-{n}-A", name, g, "FIN-STEEL-ZINC", [Location(at)], material="steel", points={"corner": corner(g)}))
    h = v["foot_front"]; x0 = f["x"][0]; g = bar(f).moved(Location((x0, 0, 0))) + box(h["x"], h["y"], h["z"])
    for y in (h["y"][0] + 40, h["y"][1] - 20): g += Plane.XZ.offset(-y) * extrude(make_face(Polyline((h["x"][0], h["z"][0]), (x0 + 1, h["z"][0]), (x0 + 1, under + 20), close=True)), 8)
    put(1021, "Front bar of the guard at the pipes' low point with its foot, hook not drawn", g); h = v["lug_middle"]; put(1024, "Middle bar of that guard with its lug", bar(m).moved(Location((m["x"][0], 0, 0))) + box(h["x"], h["y"], h["z"]))
    put(1022, "Rear bar of that guard with its post and cap", bar(r).moved(Location((r["x"][0], 0, 0))) + box(p["x"], p["y"], p["z"]) + box(c["x"], c["y"], c["z"]))
    h = v["straps"]; g = box(h["x"][0], h["y"][0], h["z"]); o = (h["x"][0][0], h["y"][0][0], h["z"][0]); g = Pos(*(-a for a in o)) * g; parts.append(Part("TH01-PWR-BAT-1025-A", "Strap joining the guard's bars", g, "FIN-STEEL-ZINC", [Location((x[0], y[0], o[2])) for x in h["x"] for y in h["y"]], material="steel", points={"corner": corner(g)}))
    g = box(q["x"], q["y"], q["z"]); add(1023, "Sheet of that guard, slots and lips not drawn", g, point=corner(g), **steel)
    r = S["gas_outlets"]["pipe_outside"] / 2
    for i in (0, 1): q = pipe_points(i); add(1011 + i, f"Gas pipe of battery {i + 1}, under the floor", run(q, r) - run(q, r - D["pipe"]["wall"]), point=q[0], **steel)
    return Model("floor_battery", parts)
