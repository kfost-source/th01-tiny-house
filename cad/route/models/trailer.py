# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Trailer frame, version 1.1: neck, bent corner pieces, risers, rails, cross-members, brackets for the floor bolts, sleeves for the front steps, axle tubes, hangers, wheels, rear guard, in the frame's own axes.
Sizes: chassis/frame-v1.yaml. What that file says only in words, what is chosen here and what is missing: cad/route/trailer.yaml. PROVISIONAL, not a released frame."""
import math
import yaml
from build123d import Align, Box, Circle, Cylinder, Edge, Face, Location, Plane, Polygon, Pos, RectangleRounded, Rot, Vector, Wire, extrude, make_face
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
    q = {**n["cross_members"], **n["cross_members"]["ahead"], "tf": C["channel_flange"], "tw": C["channel_web"]}; add("GNK-1004", "Light cross-member of the neck, front", channel(2 * web, q), [Location((q["x"] + q["b"] / 2, -web, q["z"]), (0, 0, 90))], **steel)
    u, l = corners(); w = F["upper_corner"]["y"] - F["upper_corner"]["web"] / 2; r = n["cross_members"]["rear"]; k = N["neck_tube"]; e = r["d"] / 2; c = k["curve"]; turn = Pos(r["x"], 0, r["z"]) * Rot(0, -k["turn"], 0)      # front end down: own x points away from the curve's centre
    add("GNK-1005", "Tube 4 x 4 behind the neck, turned toward the curve", turn * hollow([-e, e], [-w, w], [-e, e], T, 1), **steel)
    lo, hi, rt = k["rib"]["size"]; far = math.hypot(r["x"] - c[0], r["z"] - c[1]); g = F["upper_corner"]["flange"] / 2 + k["rib"]["end_clear"]; a0 = N["upper"]["r"][0] + g - far; web2 = F["upper_corner"]["y"] + F["upper_corner"]["web"] / 2
    for i, v in enumerate((-1, 1)): pair(f"GNK-{1006 + 2 * i}", f"Rib behind the neck's tube, {('lower', 'upper')[i]}", turn * box([a0, a0 + lo], [web2, web2 + hi], [v * (e - T / 2) - rt / 2, v * (e - T / 2) + rt / 2]), steel)
    add("GNK-1011", "Upper corner piece", u, [Location(), Location((0, -2 * F["upper_corner"]["y"], 0))], **steel); r = F["riser"]; top = min(r["z"][1], N["upper"]["z"][0]); add("GNK-1012", "Riser", beam(top - r["z"][0], r), [Location((r["x"], s * r["y"], top), (0, 90, 0)) for s in (-1, 1)], **steel); pair("GNK-1013", "Lower corner piece with the overlap", l, steel)
    b = F["foot_tube"]["box"]; add("GNK-1021", "Foot tube between the corner pieces", hollow(b[:2], b[2:4], b[4:], T, 1), **steel); q = N["foot_end"]; x, z, c = q["x"], q["z"], q["cut"]
    pair("GNK-1022", "End plate of the foot tube", side(line((x[0] + c, z[0]), (x[1], z[0]), (x[1], z[1]), (x[0], z[1]), (x[0], z[0] + c), (x[0] + c, z[0])), q["y"]), steel, True)
    q, c = N["ear"], C["ear"]; pair("GNK-1023", "Ear under the foot tube, for the front end", box([q["x"] - q["t"] / 2, q["x"] + q["t"] / 2], q["y"], [c["low"], b[4]]) - Pos(q["x"], *q["hole"]) * Rot(0, 90, 0) * Cylinder(c["hole"] / 2, 40), steel, True)
    r = F["rails"]; long = r["x"][1] - r["x"][0]; z = sum(r["z"]) / 2; inner, back = r["web"]; add("FRM-1001", "Frame rail", channel(long, r), [Location((r["x"][0], inner, z)), Location((r["x"][1], -inner, z), (0, 0, 180))], **alu)
    q = N["web_plate"]; pair("FRM-1003", "Plate on the rail's web, inside, front", box(q["inner_x"], [inner - q["t"], inner], q["z"]), alu, True); pair("FRM-1004", "Plate on the rail's web, outside, at the axles", box(q["outer_x"], [back, back + q["outer_t"]], q["z"]), alu, True)
    m = F["cross_members"]
    ga = N["guard_arm"]; lap = lambda x: q["t"] if q["inner_x"][0] < x < q["inner_x"][1] else ga["y"][1] - ga["y"][0] if ga["lap_x"][0] < x < ga["lap_x"][1] else 0
    for i, x in enumerate(m["x"]): h = inner - lap(x); add(f"FRM-{1011 + i}", f"Cross-member {i + 1} between the rails, joints not drawn", hollow([x - m["b"] / 2, x + m["b"] / 2], [-h, h], m["z"], T, 1), **alu)
    k = N["bracket"]; t = k["t"]; W = F["brackets_on_webs"]
    for i, v in enumerate("abcd"):                       # angles that take the shell's back-up bolts
        o = W["rails"][v]; face = inner - lap(o["x"][0] + 1); s = box(o["x"], [face - t, face], k["z"]) + box(o["x"], [o["leg_to_y"], face], [k["z"][1] - t, k["z"][1]])
        for zz, xs in zip(sorted(W["rails"]["web_bolts"]["z"]), (o["web_x"]["lower"], o["web_x"]["upper"])):
            for x in xs: s -= Pos(x, face, zz) * Rot(90, 0, 0) * Cylinder(k["hole"] / 2, 60)
        pair(f"FRM-{1021 + i}", f"Floor bracket {v} on the rail's web, its floor holes not drawn", s, alu, True)
    k = N["neck_bracket"]; t = k["t"]; top = C["deck_under"]; mid = n["beam"]["z"]
    for i, (v, under) in enumerate((("a", "beam_light"), ("b", "beam_light"), ("c", "upper"))):
        o = W["neck"][v]; half, f0, f1 = C["neck_bracket_flange"][under]; web = (F["upper_corner"]["web"] if under == "upper" else n[under]["tw"]) / 2; z1 = mid + k["high"] / 2; e = half + k["pad"]
        lx = o["x"][1] - o["x"][0]; X = [0, lx]; s = box(X, [web, web + t], [z1 - k["high"], z1]) + box(X, [web, e + t], [z1 - t, z1]) + box(X, [e, e + t], [z1 - t, top]) + box(X, [e, e + k["out"]], [top - t, top])
        for x in o["web_x"]:
            for zz in W["neck"]["web_bolts"]["z"]: s -= Pos(x - o["x"][0], 0, zz) * Rot(90, 0, 0) * Cylinder(k["hole"] / 2, 60)
        at = [Location((o["x"][0], v * y, 0)) for v in (1, -1)] + [Location((o["x"][1], v * y, 0), (0, 0, 180)) for v in (1, -1)]      # one half on each face of the web, the same part turned round
        add(f"GNK-{1031 + i}", f"Deck bracket {v} on the neck's web, one half", s, at, **alu); add(f"GNK-{1035 + i}", f"Pad between deck bracket {v} and the flange's edge", box(X, [half, e], [f0, f1]), at, finish="FIN-GFRP-GREY", material="glass_fibre_profile")
    k = N["sleeve_front"]; pw, ph, pt = k["plate"]; e = k["side"] / 2; dx, z0, z1, d = k["bolt"]; xs = F["steps_at_the_doors"]["front"]["holder_x"]; c = k["chamfer"]; zz = k["plate_z"]
    for i, x0 in enumerate(xs):                          # sizes of the steps' second version; at the rear one a plate stands between base plate and rail, so its tube is that much shorter
        u = back + (k["doubler"]["t"] if x0 == k["doubler"]["x"] else 0); holes = []
        for x in (-dx, dx): holes += [Pos(x, u, v) * Rot(90, 0, 0) * Cylinder(d / 2, 90) for v in (z0, z1)]
        holes += [Pos(x, u, k["bracket_bolt"][1]) * Rot(90, 0, 0) * Cylinder(d / 2, 90) for x in (-k["bracket_bolt"][0], k["bracket_bolt"][0])]      # the floor brackets' own bolts pass here
        s = hollow([-e, e], [u + pt, k["y_end"]], k["z"], k["wall"], 1) + side(line((-pw / 2, zz[0]), (pw / 2, zz[0]), (pw / 2, zz[1]), (-pw / 2, zz[1]), (-pw / 2, zz[0])), [u + c, u + pt]) + side(line((-pw / 2, zz[0] + c), (pw / 2, zz[0] + c), (pw / 2, zz[1] - c), (-pw / 2, zz[1] - c), (-pw / 2, zz[0] + c)), [u, u + c])      # edges stepped, not slanted
        for v in holes: s -= v
        s -= Pos(0, k["pin_y"], sum(k["z"]) / 2) * Rot(0, 90, 0) * Cylinder(k["pin"] / 2, 200); add(("FRM-1031", "FRM-1033")[i], f"Sleeve for the front steps' arm, on the rail's web, {('front', 'rear')[i]}", s, [Location((x0, 0, 0))], **steel)
        if u > back:
            w, h, t = k["doubler"]["size"]; m = sum(zz) / 2; s = box([-w / 2, w / 2], [back, u], [m - h / 2, m + h / 2])
            for v in holes: s -= v
            add("FRM-1034", "Plate between rail and rear sleeve", s, [Location((x0, 0, 0))], **alu)
    bw, bh, bt = k["bar"]; s = box([-bw / 2, bw / 2], [0, bt], [z0 - bh / 2, z0 + bh / 2])
    for x in (-dx, dx): s -= Pos(x, 0, z0) * Rot(90, 0, 0) * Cylinder(d / 2, 60)
    add("FRM-1032", "Steel bar behind a front sleeve's lower bolts", s, [Location((x, inner - lap(x) - bt, 0)) for x in xs], **steel)
    a = F["axles"]; t = a["tubes"]; w = t["box_x"]; q, v = D["hanger"]["tube"], C["axle_wall"]; long = t["y"][1] - t["y"][0]; high = t["z"][1] - t["z"][0]; s = Pos(w / 2, 0, sum(t["z"]) / 2) * Rot(90, 0, 0) * (extrude(RectangleRounded(w, high, q["corner"]), long / 2, both=True) - extrude(RectangleRounded(w - 2 * v, high - 2 * v, q["corner"] - v), long / 2 + 1, both=True)); add("AXL-1001", "Axle tube, wall 9.53", s, [Location((x - w / 2, 0, 0)) for x in t["x_middle"]], point=(0, t["y"][0], t["z"][0]), **steel)
    h, k = a["hangers"], D["hanger"]; u = k["tube"]; r, c = u["half"] + u["room"], u["corner"]; mz = sum(u["z"]) / 2; hz = (u["z"][1] - u["z"][0]) / 2 + u["room"]; o = k["outline"]; ring = o + [[-p, q] for p, q in reversed(o)]
    for i, (x, mid) in enumerate(zip(h["x"], t["x_middle"])):      # the plate closes round the tube, whose corners are round
        way = [inner - k["t"][("front", "rear")[i]], inner]; gap = Pos(mid, sum(way) / 2, mz) * Rot(90, 0, 0) * extrude(RectangleRounded(2 * r, 2 * hz, c), 60, both=True)
        pair(f"AXL-{1011 + i}", f"Axle hanger {i + 1}, welded round the tube by the axle's maker; its bolts not drawn", side(line(*[(mid + p, q) for p, q in ring], (mid + ring[0][0], ring[0][1])), way) - gap, steel, True)
    A = yaml.safe_load((ROOT / "sim/gooseneck/axle_hanger.yaml").read_text(encoding="utf-8")); K = A["knee"]; J = a["knees"]["bar"]; kb = k["knee"]
    if A["plate"]["t"] != k["t"] or A["plate"]["outline"] != k["outline"] or A["tube"]["wall"]["front"] != C["axle_wall"]: raise SystemExit("axle hangers: trailer.yaml and axle_hanger.yaml differ")
    Z = yaml.safe_load((ROOT / "sim/floor-pack/dec-055.yaml").read_text(encoding="utf-8"))["fire_floor_at_the_rear_knees"]; jk, cp, fi = Z["jacket"], Z["cap"], k["fire"]; mirror_y = lambda q: [1073 - q[1], 1073 - q[0]]      # house y of the sun side to the frame's door side
    for i, v in enumerate(("front", "rear")):      # one knee a side: slotted block on the tube, bar on edge, bracket under the hanger's bolts
        lx, hx = J["low_bolt"]["x"][i], J["high_bolt"]["x"][i]; (ly, lz), (hy, hz) = K["low"], K["high"]; L = math.hypot(hx - lx, hy - ly); frame = Location((lx, ly, 0), (0, 0, math.degrees(math.atan2(hy - ly, hx - lx)))); wide, thick = K["bar"]; f = K["fork"]; gap = f["gap"] + .2
        def across(r, y0, y1, u, z): return Pos(u, (y0 + y1) / 2, z) * Rot(90, 0, 0) * Cylinder(r, y1 - y0)
        rise = math.degrees(math.atan2(hz - lz, L)); long = math.hypot(L, hz - lz); hole = [across(kb["bolt"] / 2 + .5, -40, 40, u, z) for u, z in ((0, lz), (L, hz))]
        bar = Pos(0, 0, lz) * Rot(0, -rise, 0) * Pos(long / 2, 0, 0) * Box(long, thick, wide) + across(wide / 2, -thick / 2, thick / 2, 0, lz) + across(wide / 2, -thick / 2, thick / 2, L, hz) - hole[0] - hole[1]
        half = f["plate"] + gap / 2; block = box([-f["long"] / 2, f["long"] / 2], [-half, half], [t["z"][1] + .05, f["up"]]) - box([-99, 99], [-gap / 2, gap / 2], [f["slot"], 999]) - hole[0]
        q = K["foot"]; face = inner - k["t"][v]; shim = A["hold"]["shim"]; x0, x1 = (lx + e for e in q["x"][v]); front = face - shim - q["t"]; e0, e1 = gap / 2, gap / 2 + q["ear"]
        ears = box([L - kb["ear_back"], L + 200], [-e1, -e0], q["ears_z"]) + box([L - kb["ear_back"], L + 200], [e0, e1], q["ears_z"]) - hole[1]
        ears = (frame * ears) & box([x0 - 200, x1 + 200], [0, front + .5], [0, 999]); foot = box([x0, x1], [front, face - shim - .05], q["z"]) + ears
        bolt = lambda y, u, z: across(kb["bolt"] / 2, -y - kb["grip_nut"], y + kb["head"], u, z) + across(kb["across"] / 2, y + .05, y + kb["head"], u, z) + across(kb["across"] / 2, -y - kb["grip_nut"], -y - .05, u, z); shimp = box([x0, x1], [face - shim, face - .05], [q["z"][0] + 6, q["z"][1]])
        w = jk["wool"]; side_x = [w, fi["ends"][0]][1] if v == "front" else w; ew = e1 + fi["over_ears"][i]; full = frame * bar + foot + shimp + frame * bolt(e1, L, hz); room = box([0, 9999], mirror_y(jk["y"]), jk["z"])
        wrap = box([x0 - w, x1 + side_x], [front - w, 900], [q["ears_z"][0] - w, 900]) + ((frame * box([L - kb["ear_back"] - w, L + 200], [-ew, ew], [q["ears_z"][0] - w, 900])) & box([0, x1 + side_x], [0, 900], [0, 999])) + frame * (Pos(0, 0, lz) * Rot(0, -rise, 0) * Pos(long - fi["sleeve"] / 2, 0, 0) * Box(fi["sleeve"] + 40, thick + 2 * w, wide + 2 * w)); coat = (wrap & room) - box([0, 9999], [face - .05, 900], [0, 999]) - full
        coat = max(coat.solids(), key=lambda c: c.volume); hx0, hx1 = h["x"][i]; a0, a1 = mirror_y(cp["y"]); f0, f1 = mirror_y(cp["y_at_the_feet"]); lid = box([hx0, hx1], [a0, a1], cp["z"]) + box([x0, x1], [f0, f1], cp["z"])
        for n, words, s, m in ((1061, "Jacket of wool in steel foil round a knee's upper end", coat, fi["kg"]["jacket"]), (1063, "Cap of insulating board on a hanger's top", lid, fi["kg"]["cap"])): add(f"AXL-{n + 10 * i}", f"{words}, {v}, door side", s, mass=m, finish="FIN-STEEL-ZINC"); add(f"AXL-{n + 1 + 10 * i}", f"{words}, {v}, sun side", s.mirror(Plane.XZ), mass=m, finish="FIN-STEEL-ZINC")
        for n, words, s in ((1021, "Knee of the axle hanger, flat bar with round ends", frame * bar), (1023, "Slotted block of a knee, welded on the axle tube", frame * block), (1025, "Bracket of a knee under the hanger's bolts, two ears", foot), (1027, "Shim behind a knee's bracket", shimp), (1029, "Bolt M16 at a knee's low end", frame * bolt(half, 0, lz)), (1031, "Bolt M16 at a knee's high end", frame * bolt(e1, L, hz))):
            add(f"AXL-{n + 20 * i}", f"{words}, {v}, door side", s, **steel); add(f"AXL-{n + 1 + 20 * i}", f"{words}, {v}, sun side", s.mirror(Plane.XZ), **steel)
    w = D["wheel"]; tyre = Rot(90, 0, 0) * (Cylinder(w["od"] / 2, w["wide"]) - Cylinder(w["rim"] / 2, w["wide"] + 2)); rim = Rot(90, 0, 0) * Cylinder(w["rim"] / 2, 60); at = [Location((x, s * a["wheel_middle_y"], a["hub_z"])) for x in a["hubs"] for s in (-1, 1)]
    add("AXL-1002", "Tyre ST235/80R16, outline", tyre, at, point=(0, w["wide"] / 2, 0), mass=25.4, finish="FIN-RUBBER-BLACK"); add("AXL-1003", "Steel wheel, outline", rim, at, point=(0, 30, 0), mass=w["kg"] - 25.4, finish="FIN-STEEL-ZINC")
    b = F["rear_guard"]["bar"]["box"]; add("GRD-1001", "Rear guard bar", hollow(b[:2], b[2:4], b[4:], C["guard_wall"], 1), **steel); q = ga; lx = q["lap_x"]; s = box(lx, q["y"], q["lap_z"]) + box([lx[1] - 1, b[0]], q["y"], q["z"])
    for x in q["bolts"]["x"]:
        for v in q["bolts"]["z"]: s -= Pos(x, q["y"][0], v) * Rot(90, 0, 0) * Cylinder(q["bolts"]["hole"] / 2, 60)
    pair("GRD-1002", "Arm of the rear guard, one plate with its lap on the rail's web", s, steel, True)
    return Model("trailer", parts)
