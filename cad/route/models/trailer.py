# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Trailer frame, version 1: neck, bent corner pieces, risers, rails, cross-members, axle tubes, hangers, wheels, rear guard, in the frame's own axes.
Sizes: chassis/frame-v1.yaml. What that file says only in words, what is chosen here and what is missing: cad/route/trailer.yaml. PROVISIONAL, not a released frame."""
import math
import yaml
from build123d import Align, Box, Circle, Cylinder, Edge, Face, Location, Plane, Polygon, Pos, Rot, Vector, Wire, extrude, make_face
from spec import HERE, ROOT, Model, Part, corner
MIN = (Align.MIN,) * 3; MID = (Align.MIN, Align.CENTER, Align.CENTER)
F = yaml.safe_load((ROOT / "chassis/frame-v1.yaml").read_text(encoding="utf-8")); D = yaml.safe_load((HERE / "trailer.yaml").read_text(encoding="utf-8")); N, C = D["numbers"], D["chosen"]


def box(x, y, z): return Pos(x[0], y[0], z[0]) * Box(x[1] - x[0], y[1] - y[0], z[1] - z[0], align=MIN)
def beam(l, q): return Box(l, q["b"], q["d"], align=MID) - Pos(-1, q["tw"] / 2, 0) * Box(l + 2, q["b"], q["d"] - 2 * q["tf"], align=(Align.MIN, Align.MIN, Align.CENTER)) - Pos(-1, -q["tw"] / 2, 0) * Box(l + 2, q["b"], q["d"] - 2 * q["tf"], align=(Align.MIN, Align.MAX, Align.CENTER))
def channel(l, q): return Box(l, q["b"], q["d"], align=(Align.MIN, Align.MIN, Align.CENTER)) - Pos(-1, q["tw"], 0) * Box(l + 2, q["b"], q["d"] - 2 * q["tf"], align=(Align.MIN, Align.MIN, Align.CENTER))      # web at y 0, flanges toward +y
def hollow(x, y, z, t, axis):
    q = [x, y, z]; return box(*q) - box(*[[v[0] - 1, v[1] + 1] if i == axis else [v[0] + t, v[1] - t] for i, v in enumerate(q)])


def line(*p): return [Edge.make_line(Vector(a[0], 0, a[1]), Vector(b[0], 0, b[1])) for a, b in zip(p, p[1:])]
def side(edges, y): """Closed outline in x and z, pulled from y0 to y1"""; return Face(Wire(edges)).thicken(1) if y is None else extrude(Face(Wire(edges)), y[1] - y[0], dir=(0, 1, 0)).moved(Location((0, y[0], 0)))
def plan(points, z): """Outline from above in x and y, between two heights"""; return Pos(0, 0, z[0]) * extrude(make_face(Wire([Edge.make_line(Vector(*a, 0), Vector(*b, 0)) for a, b in zip(points, points[1:] + points[:1])])), z[1] - z[0])


def bent(start, straight, c, radii, turn, end, off):
    """Middle line of a flange moved outward by off: straight, quarter curve about c, straight. radii: at the curve's start and end. turn: (from, to) angles in degrees."""
    r = lambda a: radii[0] + (radii[1] - radii[0]) * abs(a - turn[0]) / 90 + off; at = lambda a: (c[0] + r(a) * math.cos(math.radians(a)), c[1] + r(a) * math.sin(math.radians(a))); n = 12
    pts = [at(turn[0] + (turn[1] - turn[0]) * i / n) for i in range(n + 1)]; V = [Vector(x, 0, z) for x, z in pts]; first, last = (start(off), pts[0]), (pts[-1], end(off))
    if radii[0] == radii[1]: arc = Edge.make_three_point_arc(V[0], V[n // 2], V[-1])
    else: arc = Edge.make_spline(V, tangents=[V[0] - Vector(first[0][0], 0, first[0][1]), Vector(last[1][0], 0, last[1][1]) - V[-1]])
    return first, arc, last


def piece(a, b):
    """Edges round the area between two such lines."""
    return line(*a[0]) + [a[1]] + line(*a[2]) + line(a[2][1], b[2][1]) + line(*b[2]) + [b[1]] + line(*b[0]) + line(a[0][0], b[0][0])


def corners():
    """Upper and lower corner piece of the side y > 0."""
    q = N["upper"]; x, z = q["x"], q["z"]; t = F["upper_corner"]["flange"] / 2; y, w = F["upper_corner"]["y"], F["upper_corner"]["web"] / 2; c = (x[1], z[1])
    inner = lambda o: bent(lambda v: (x[0], z[2] + v), None, c, (q["r"][0],) * 2, (90, 0), lambda v: (x[2] + v, z[0]), o); outer = lambda o: bent(lambda v: (x[0], z[3] + v), None, c, (q["r"][1], q["r"][2]), (90, 0), lambda v: (x[3] + v, z[0]), o)
    a, b = (v / 2 for v in q["width"]); s = side(piece(inner(t - 1), outer(1 - t)), (y - w, y + w))
    for f in (inner, outer): s += side(piece(f(-t), f(t)), (y - b, y + b)) & plan([(x[0], y - a), (x[2], y - b), (x[3] + 20, y - b), (x[3] + 20, y + b), (x[2], y + b), (x[0], y + a)], (z[0] - 1, z[3] + 20))
    q = N["lower"]; x, z = q["x"], q["z"]; g = F["lower_corner"]; t = g["flange"] / 2; face = F["rails"]["web"][1]; web = (face, face + g["web"]["t"]); my = sum(web) / 2; h = q["width"] / 2; c = (x[2], z[2]); l = None
    for r, zl in zip(q["r"], (z[1], z[0])):
        k = lambda o, r=r, zl=zl: bent(lambda v: (c[0] - r - v, z[3]), None, c, (r, r), (180, 270), lambda v: (x[3], zl - v), o); n = 12; A = [math.pi / 2 * i / n for i in range(n + 1)]
        lo = [(c[0] - (r + t) * math.cos(v), my - h + (face - my + h) * i / n) for i, v in enumerate(A)]; hi = [(c[0] - (r + t) * math.cos(v), my + h + (face + q["outward"] - my - h) * i / n) for i, v in enumerate(A)]
        f = side(piece(k(-t), k(t)), (my - h - 5, face + q["outward"] + 5)) & plan([(lo[0][0] - 1, lo[0][1])] + lo + [(x[3] + 1, lo[-1][1]), (x[3] + 1, hi[-1][1])] + hi[::-1] + [(hi[0][0] - 1, hi[0][1])], (z[0] - 20, z[3] + 1)); l = f if l is None else l + f
        if r == q["r"][0]: near = k(t - 1)
        else: l += side(piece(near, k(1 - t)), web)
    return s, l


def model(p=None):
    parts = []; steel, alu = dict(finish="FIN-STEEL-ZINC", material="steel"), dict(finish="FIN-ALU-MILL", material="aluminium"); T = N["tube_wall"]
    def add(n, name, shape, at=None, mass=None, finish=None, **k):
        parts.append(Part(f"TH01-CHA-{n}-A", name, shape, k.pop("finish", finish), at or [Location()], points={"point": k.pop("point", None) or corner(shape)}, **(dict(mass=mass, mass_label="ASSUMED", fidelity="L1") if mass else k)))
    def pair(n, name, s, how, flat=False):
        """One part on both sides. A shape that is not its own mirror image becomes two part numbers."""
        if flat: b = s.bounding_box(); add(n, name, s, [Location(), Location((0, -b.min.Y - b.max.Y, 0))], **how)
        else: add(n, name + ", door side", s, **how); add(n[:-1] + str(int(n[-1]) + 1), name + ", sun side", s.mirror(Plane.XZ), **how)
    n = F["neck"]; y = n["beam"]["y"]
    for k, i, name in (("beam_light", "1001", "Neck beam, front part"), ("beam", "1002", "Neck beam, rear part")): q = n[k]; add(f"GNK-{i}", name, beam(q["x"][1] - q["x"][0], q), [Location((q["x"][0], s * y, q["z"])) for s in (-1, 1)], **steel)
    necks = [beam(q["x"][1] - q["x"][0], q).moved(Location((q["x"][0], s * y, q["z"]))) for q in (n["beam_light"], n["beam"]) for s in (-1, 1)]; web = y - n["beam"]["tw"] / 2
    b = n["hitch_beam"]["box"]; e = N["sleeve"]["side"] / 2; s = hollow(b[:2], [-web, web], b[4:], T, 1) - box([-e, e], [-e, e], [b[4] - 1, b[5] + 1])
    for q in necks: s -= q
    add("GNK-1003", "Hitch beam, cut to fit between the neck beams", max(s.solids(), key=lambda v: v.volume), **steel); add("CPL-1002", "Square sleeve of the coupler", hollow([-e, e], [-e, e], b[4:], N["sleeve"]["wall"], 2), **steel)
    q = C["coupler"]; add("CPL-1001", "Coupler tube, outline of the lower end missing", Cylinder(q["od"] / 2, q["z"][1] - q["z"][0], align=(Align.CENTER, Align.CENTER, Align.MIN)) - Pos(0, 0, -1) * Cylinder(q["od"] / 2 - q["wall"], 2000, align=(Align.CENTER, Align.CENTER, Align.MIN)), [Location((0, 0, q["z"][0]))], point=(0, 0, 0), **steel)
    q = {**n["cross_members"], "tf": C["channel_flange"], "tw": C["channel_web"]}; add("GNK-1004", "Light cross-member of the neck, front", channel(2 * web, q), [Location((q["ahead"]["x"] + q["b"] / 2, -web, q["ahead"]["z"]), (0, 0, 90))], **steel)
    u, l = corners(); w = F["upper_corner"]["y"] - F["upper_corner"]["web"] / 2; add("GNK-1005", "Light cross-member of the neck, at the risers", channel(2 * w, q), [Location((q["rear"]["x"], -w, q["rear"]["z"]), (0, 0, 90))], **steel)
    add("GNK-1011", "Upper corner piece", u, [Location(), Location((0, -2 * F["upper_corner"]["y"], 0))], **steel); r = F["riser"]; top = min(r["z"][1], N["upper"]["z"][0]); add("GNK-1012", "Riser", beam(top - r["z"][0], r), [Location((r["x"], s * r["y"], top), (0, 90, 0)) for s in (-1, 1)], **steel); pair("GNK-1013", "Lower corner piece with the overlap", l, steel)
    b = F["foot_tube"]["box"]; add("GNK-1021", "Foot tube between the corner pieces", hollow(b[:2], b[2:4], b[4:], T, 1), **steel); q = N["foot_end"]; x, z, c = q["x"], q["z"], q["cut"]
    pair("GNK-1022", "End plate of the foot tube", side(line((x[0] + c, z[0]), (x[1], z[0]), (x[1], z[1]), (x[0], z[1]), (x[0], z[0] + c), (x[0] + c, z[0])), q["y"]), steel, True)
    q, c = N["ear"], C["ear"]; pair("GNK-1023", "Ear under the foot tube, for the front end", box([q["x"] - q["t"] / 2, q["x"] + q["t"] / 2], q["y"], [c["low"], b[4]]) - Pos(q["x"], *q["hole"]) * Rot(0, 90, 0) * Cylinder(c["hole"] / 2, 40), steel, True)
    r = F["rails"]; long = r["x"][1] - r["x"][0]; z = sum(r["z"]) / 2; inner, back = r["web"]; add("FRM-1001", "Frame rail", channel(long, r), [Location((r["x"][0], inner, z)), Location((r["x"][1], -inner, z), (0, 0, 180))], **alu)
    q = N["web_plate"]; pair("FRM-1003", "Plate on the rail's web, inside, front", box(q["inner_x"], [inner - q["t"], inner], q["z"]), alu, True); pair("FRM-1004", "Plate on the rail's web, outside, at the axles", box(q["outer_x"], [back, back + q["t"]], q["z"]), alu, True)
    m = F["cross_members"]
    for i, x in enumerate(m["x"]): h = inner - (q["t"] if q["inner_x"][0] < x < q["inner_x"][1] else 0); add(f"FRM-{1011 + i}", f"Cross-member {i + 1} between the rails, joints not drawn", hollow([x - m["b"] / 2, x + m["b"] / 2], [-h, h], m["z"], T, 1), **alu)
    a = F["axles"]; t = a["tubes"]; w = t["box_x"]; s = hollow([0, w], t["y"], t["z"], C["axle_wall"], 1); add("AXL-1001", "Axle tube, arms and hubs not drawn", s, [Location((x - w / 2, 0, 0)) for x in t["x_middle"]], point=(0, t["y"][0], t["z"][0]), **steel)
    h = a["hangers"]; thick = max(float(str(h["plate"]).split()[-1]), C["hanger_t"])
    for i, (x, mid) in enumerate(zip(h["x"], t["x_middle"])): pair(f"AXL-{1011 + i}", f"Axle hanger {i + 1}, bolts and clamps not drawn", box(x, [inner - thick, inner], h["z"]) - box([mid - 56, mid + 56], [inner - 20, inner + 9], [h["z"][0] - 1, 400]), steel, True)
    w = D["wheel"]; tyre = Rot(90, 0, 0) * (Cylinder(w["od"] / 2, w["wide"]) - Cylinder(w["rim"] / 2, w["wide"] + 2)); rim = Rot(90, 0, 0) * Cylinder(w["rim"] / 2, 60); at = [Location((x, s * a["wheel_middle_y"], a["hub_z"])) for x in a["hubs"] for s in (-1, 1)]
    add("AXL-1002", "Tyre ST235/80R16, outline", tyre, at, point=(0, w["wide"] / 2, 0), mass=25.4, finish="FIN-RUBBER-BLACK"); add("AXL-1003", "Steel wheel, outline", rim, at, point=(0, 30, 0), mass=w["kg"] - 25.4, finish="FIN-STEEL-ZINC")
    b = F["rear_guard"]["bar"]["box"]; add("GRD-1001", "Rear guard bar", hollow(b[:2], b[2:4], b[4:], C["guard_wall"], 1), **steel); q = N["guard_arm"]; pair("GRD-1002", "Arm of the rear guard", box([C["guard_arm_from_x"], b[0]], q["y"], q["z"]), steel, True)
    return Model("trailer", parts)
