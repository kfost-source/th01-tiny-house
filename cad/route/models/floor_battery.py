# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Battery under the floor with its steel frame, cradles, fire floor, guard and gas pipes (DEC-055), in the plan's x and y and heights over the road.

Boxes from sim/floor-pack/dec-055.yaml, the rest from cad/route/floor_battery.yaml. Not drawn: bolts, sleeves in the tubes, welds, shims, catching shelves, flanges, bellows, clamps, jackets, cables with
their plugs, fuses, slots of the guard, risers. The batteries are our own outline, not a maker's file. The cradle is a first idea.
"""
import math
import yaml
from build123d import Align, Box, Circle, Cylinder, FilletPolyline, Location, Plane, Polyline, Pos, Wire, extrude, make_face, sweep
from spec import HERE, ROOT, Model, Part, corner
MIN = (Align.MIN,) * 3
D = yaml.safe_load((HERE / "floor_battery.yaml").read_text(encoding="utf-8")); S = yaml.safe_load((ROOT / "sim/floor-pack/dec-055.yaml").read_text(encoding="utf-8")); B = S["boxes"]; RAILS = [352, 1794]
B = {k: {**b, "y": RAILS if b.get("y") == "rails" else b["y"]} for k, b in B.items()}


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
    n = (2 * i - 1, 2 * i); b = B[f"box_{i}"]; m = S["module"]["feet_apart"]["y"] / 2; mid = sum(b["y"]) / 2; e = D["bearer"]; f, r = B[f"cradle_plate_front_{n[0]}"], B[f"cradle_plate_rear_{n[0]}"]; s = whole(f"cradle_cross_front_{i}") + whole(f"cradle_cross_rear_{i}")
    for k in n:
        for w in ("front", "rear"): s += whole(f"cradle_plate_{w}_{k}")
    x, w, t = [f["x"][1], r["x"][0]], e["wide"] / 2, e["wall"]
    for y in (mid - m, mid + m): s += box([x[0] - 5, x[1] + 5], [y - w, y + w], [e["z"][0], f["z"][1]]) - box([x[0], x[1]], [y - w + t, y + w - t], [e["z"][0] + t, e["z"][1] - t])
    wide = S["cradle"]["web_under_block_wide"]
    for k in n:
        for w in ("front", "rear"): q = B[f"{w}_block_{k}"]; y = q["y"]; s += whole(f"{w}_block_{k}") + box(q["x"], [y[0], y[0] + wide] if k == n[0] else [y[1] - wide, y[1]], [f["z"][1] - 1, q["z"][0] + 1])
    return s


def model(p=None):
    parts = []; y0, y1 = RAILS; steel = dict(finish="FIN-STEEL-ZINC", material="steel"); kg = D["weight_kg"]; ghost = lambda k, w, label="ASSUMED": dict(finish="FIN-SPACE-POWER", mass=w, mass_label=label, fidelity="L1")
    def add(n, name, shape, first=None, copies=(), point=None, **k):
        """The shape is cut where it stands; its own origin goes to the first box's low corner. copies: names of the boxes where it stands."""
        o = [B[first][a][0] for a in "xyz"] if first else (0, 0, 0); at = [Location(tuple(B[c][a][0] for a in "xyz")) for c in (copies or [first])] if first else [Location()]
        shape = Pos(*(-v for v in o)) * shape; parts.append(Part(f"TH01-PWR-BAT-{n}-A", name, shape, k.pop("finish"), at, points={"corner": point or corner(shape)}, **k))
    add(1001, "Battery MG RS230 11.8 kWh, our outline", battery(1), "box_1", ["box_1", "box_2"], **ghost(0, kg["battery"], "SOURCED"))
    add(1002, "Cross tube from rail to rail", hollow("cross_tube_front", 1), "cross_tube_front", ["cross_tube_front", "cross_tube_rear"], **steel)
    add(1003, "Side beam", hollow("side_beam_sun", 0), "side_beam_sun", ["side_beam_sun", "side_beam_door"], **steel); add(1004, "Crossbar behind the batteries", hollow("crossbar_rear", 1), "crossbar_rear", **steel)
    g, c, t = B["front_leg_1"], B["cross_tube_front"], D["strap"]["t"]; s = hollow("front_leg_1", 2) + box([c["x"][0], g["x"][1]], g["y"], [c["z"][1], c["z"][1] + t]) + box([c["x"][0], g["x"][0] + 1], g["y"], [c["z"][0] - t, c["z"][0]])
    for y in (g["y"][0], g["y"][1] - t): s += box([c["x"][1], g["x"][0] + 1], [y, y + t], [c["z"][0] - 1, c["z"][1] + 1])
    add(1005, "Leg on the front cross tube, with gussets and straps", s, "front_leg_1", [f"front_leg_{i}" for i in (1, 2, 3, 4)], **steel)
    for n, i, twin in ((1006, 1, "rear_strip_3"), (1014, 2, "rear_strip_4")):      # the foot stands beside the strip, once on this side, once on the other
        g = B[f"rear_strip_{i}"]; f = B[f"rear_foot_{i}"]; s = whole(f"rear_strip_{i}") + box(g["doubler"]["x"], g["y"], g["doubler"]["z"]) + box(f["x"], f["y"], f["z"])
        for y in (g["y"][0], g["y"][1] - D["strap"]["rib"]): s += box(g["ribs_x"], [y, y + D["strap"]["rib"]], g["ribs_z"])
        add(n, f"Strip on the rear crossbar with ribs and foot, side {'one' if i == 1 else 'two'}", s, f"rear_strip_{i}", [f"rear_strip_{i}", twin], **steel)
    add(1013, "Cradle of a battery, first idea", cradle(1), "box_1", ["box_1", "box_2"], **steel)
    h = B["hanger_front_1"]; s = whole("hanger_front_1") - Pos((h["x"][0] + h["x"][1]) / 2, (h["y"][0] + h["y"][1]) / 2, (h["z"][0] + h["z"][1]) / 2) * Cylinder(D["hanger_hole"] / 2, 99); add(1015, "Threaded sleeve M10, 28 high", s, "hanger_front_1", [f"hanger_{w}_{i}" for w in ("front", "rear") for i in (1, 2, 3, 4)], **steel)
    add(1016, "Corner plate at the front tube", whole("corner_plate_sun_top"), "corner_plate_sun_top", [f"corner_plate_{a}_{b}" for a in ("sun", "door") for b in ("top", "bottom")], **steel)
    add(1007, "Fire floor, steel and board as one block", whole("fire_floor"), "fire_floor", **ghost(0, kg["fire_floor"])); add(1008, "Guard under the batteries, slots not drawn", whole("guard"), "guard", **ghost(0, kg["guard"]))
    A, H = S["rail_angles"], S["axle_hangers"]; inner = H["inner_faces_y"]; w, l = A["web_leg"], A["tube_leg"]      # each angle: a leg on the hanger and a leg along the tube's side. The door side is the sun side turned half round
    s = [box(w["x"][i], w["y"], w["z"]) + box(l["x"][i], l["y"], l["z"]) for i in range(4)]; turn = Location((0, 2146, 0), (0, 0, 180))
    for n, k, name in ((1009, 0, "ahead of the tube"), (1010, 1, "behind the tube")):
        o = (w["x"][k][0], w["y"][0], l["z"][0]); g = Pos(*(-v for v in o)) * s[k]; m = 1 - k
        at = [Location((w["x"][i][0], *o[1:])) for i in (k, k + 2)] + [Location((w["x"][i][1], 2146 - o[1], o[2]), (0, 0, 180)) for i in (m, m + 2)]      # turned round, the front one becomes the other tube side's
        parts.append(Part(f"TH01-PWR-BAT-{n}-A", f"Steel angle at the tube's end, {name}", g, "FIN-STEEL-ZINC", at, material="steel", points={"corner": corner(g)}))
    h = A["shoe"]; x = [[l["x"][0][1], l["x"][1][0]], [l["x"][2][1], l["x"][3][0]]]; d = h["y"][1] - h["y"][0]; g = box([0, x[0][1] - x[0][0]], [0, d], [0, h["z"][1] - h["z"][0]])
    parts.append(Part("TH01-PWR-BAT-1018-A", "Shoe plate under a tube's end", g, "FIN-STEEL-ZINC", [Location((a, y, h["z"][0])) for a, _ in x for y in (h["y"][0], 2146 - h["y"][1])], material="steel", points={"corner": corner(g)}))
    e = [box([x[0] - 3, x[1] + 3], [inner[0] - 9, w["y"][1] + 3], [w["z"][0], w["z"][1] + 1]) for x in w["x"]] + [box([x[0] - 3, x[1] + 3], [inner[0] - 9, inner[0] + 2], [w["z"][0], w["z"][1] + 1]) for x in H["x"]]      # what the loose strips are cut round
    for n, k, far in ((1019, "fire_floor_edge_sun", False), (1020, "fire_floor_edge_door", True)):
        s = whole(k)
        for c in e: s -= c.mirror(Plane.XZ).moved(Location((0, sum(inner), 0))) if far else c
        for i, q in enumerate(sorted(s.solids(), key=lambda v: v.bounding_box().min.X)):
            if q.volume > 1e4: add(n + 10 * i, f"Loose strip of the fire floor, {'door' if far else 'sun'} side, piece {i + 1}", q, k, finish="FIN-SPACE-POWER", mass=q.volume * D["strip_kg_m3"] * 1e-9, mass_label="ASSUMED", fidelity="L1")
    v = S["pipe_low_point_guard"]; q = v["sheet"]; under = q["z"][1]; flat = 352      # the bars' top follows the rail's flange up to its web, then slopes
    def bar(b): y, z = b["y"], b["z"]; f = min(flat, y[1]); return extrude(Plane.YZ * make_face(Polyline((y[0], under), (y[1], under), (y[1], 330), (f, z[1]), (y[0], z[1]), close=True)), b["x"][1] - b["x"][0])
    f, m, r, p = v["bar_front"], v["bar_middle"], v["bar_rear"], v["post_rear"]; at = lambda b: Location((b["x"][0], 0, 0)); g = bar(f); parts.append(Part("TH01-PWR-BAT-1021-A", "Bar of the guard at the pipes' low point, hook not drawn", g, "FIN-STEEL-ZINC", [at(f), at(m)], material="steel", points={"corner": corner(g)}))
    g = bar(r) + box([0, p["x"][1] - p["x"][0]], p["y"], p["z"]); parts.append(Part("TH01-PWR-BAT-1022-A", "Rear bar of that guard with its post", g, "FIN-STEEL-ZINC", [at(r)], material="steel", points={"corner": corner(g)}))
    g = box(q["x"], q["y"], q["z"]); add(1023, "Sheet of that guard, slots and lips not drawn", g, point=corner(g), **steel)
    r = S["gas_outlets"]["pipe_outside"] / 2
    for i in (0, 1): q = pipe_points(i); add(1011 + i, f"Gas pipe of battery {i + 1}, under the floor", run(q, r) - run(q, r - D["pipe"]["wall"]), point=q[0], **steel)
    return Model("floor_battery", parts)
