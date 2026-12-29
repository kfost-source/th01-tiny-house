# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Garden plumbing: three tanks, pumps, feed valves and meters, supply and return lines, overflows, drain of the dosing machine into its can. Sizes: cad/route/garden_pipes.yaml.

python cad/route/build.py garden_pipes             builds and compares it
python cad/route/garden_pipes_fit.py               against the dosing machine and the plan's blocks, with falls and litres
"""
import math
import yaml
from build123d import Align, Box, Circle, Cone, Cylinder, FilletPolyline, Location, Plane, Pos, Rot, Vector, sweep
from spec import HERE, Model, Part
from models import shapes as _finishes  # noqa: F401  brings in finishes_library.yaml
MIN = (Align.MIN,) * 3; UP = (Align.CENTER, Align.CENTER, Align.MIN)
D = yaml.safe_load((HERE / "garden_pipes.yaml").read_text(encoding="utf-8"))
box = lambda a, b: Pos(*a) * Box(*[q - p for p, q in zip(a, b)], align=MIN)
hole = lambda x, y, r, lo, hi: Pos(x, y, lo) * Cylinder(r, hi - lo, align=UP)


def at(line, x):
    """Height of a line's middle. Returns and the high shelf's supply are steeper behind side wall 1."""
    c = D["channel"]; z, X, e = c["z"][line], c["x"], c["steep_to"]
    if x <= X or line.startswith("feed"): return z - c["fall"] * (X - x)
    return z + c["steep"] * (min(x, e) - X) + c["fall"] * max(0, x - e)


def under(x, y):
    """Underside of the tilted root tray."""
    q = D["root_tray"]; return q["low"] + q["tilt"] * ((x - q["x"][0]) + (q["y"][1] - y))


def lines():
    """name: (part number, words, kind of tube, bend radius, corners)."""
    c, o, T, sh, tr = D["channel"], D["outlet"], D["tanks"], D["shelf"], D["trays"]; Y, R, X = c["y"], c["y_return"], c["x"]; out = {}; s = tr["front_strip"]
    end = {"root": [(1995, 195, 467), (1995, 272, 467)], "leaf": [(1950, 135, 422)], "sun": [(1974, 75, 465), (1740, 75, 465), (1740, 75, 425)]}
    for n, k in (("root", 3521), ("leaf", 3522), ("sun", 3523)):
        f = D["feeds"][n]; q = f"feed {n}"; z, y, up = at(q, X), f["valve_y"], end[n][0][2]
        run = lambda x: (x, Y, at(q, x)); to = f.get("via") or (Y, z)
        out[f"stub {n}"] = (k + 50, f"Straight stub from outlet {f['outlet']} through side wall 1", "feed", 8, [(o["x"] - .1, f["y"], o["z"]), (X + 12, f["y"], o["z"])])
        out[f"feed {n}"] = (k, f"Feed line from outlet {f['outlet']} to the {n} loop", "feed", [(D["bend"], [(X, f["y"] - 12, o["z"] - 12 * (o["z"] - to[1]) / (f["y"] - to[0])), *([(X, *to)] if "via" in f else []), run(X), run(2200)]), (8, [run(2200), run(2140), (2140, y, at(q, 2140)), (2140, y, up), *end[n]])], None)
    lx = 1935; oz, ox2, oy = sh["over"]
    out["supply leaf"] = (3524, "Supply of the high shelf, from the leaf tank's pump", "supply", 14, [(lx, D["riser"]["y"], 73), (lx, D["riser"]["y"], D["riser"]["z"]), (1992, Y, D["riser"]["z"]), (1992, Y, at("supply", 1992)), (X, Y, at("supply", X)), (sh["supply_x"], Y, at("supply", sh["supply_x"])), (sh["supply_x"], Y, oz), (ox2, oy, oz + 60), (ox2, oy, sh["water_z"]), (sh["middle"], oy, sh["water_z"]), (sh["middle"], 300, sh["water_z"])])
    out["supply leaf tray"] = (3525, "Supply of the leaf tray, second outlet of the leaf tank's pump", "small", 12, [(1935, 260, 73), (1935, 260, 492), (s, 260, 492), (s, 260, 625), (1893, 260, 625)])
    out["supply sun"] = (3526, "Supply of the vines' gutter", "small", 12, [(s, 170, 73), (s, 170, 810), (s, 100, 810), (s, 100, 780)])
    out["supply root"] = (3527, "Supply of the root tray, over the leaf tray and along the sun wall", "small", 12, [(2095, 330, 81), (2095, 330, 500), (s, 330, 500), (s, 330, 684), (2160, 330, 684), (2160, 110, 684), (3060, 110, 684), (3060, 600, 684)])
    for n, x, k in (("near", sh["near"], 3531), ("far", sh["far"], 3532)):
        far = x > c["steep_to"] + 60; z = at(n, x) if far else c["z"][n] + c["steep"] * (x - X); drop = sh["outlets_z"] - 28 - c["fall"] * (sh["front"] - R)
        out[f"return {n}"] = (k, f"Return of the high shelf's {n} end, open at its top", "return", 24, [(x, sh["front"], sh["outlets_z"]), (x, sh["front"], sh["outlets_z"] - 28), (x, R, drop), (x, R, z), *([(c["steep_to"], R, at(n, c["steep_to"]))] if far else []), (X, R, c["z"][n]), (2150, R, at(n, 2150)), (2050, 50, at(n, 2050) - 2), (1950, 50, at(n, 1950) - 2)], [(8, [(x, sh["back"], sh["outlets_z"]), (x, sh["back"], sh["outlets_z"] - 28 - c["fall"] * (sh["front"] - sh["back"]))], "outlet")])
    fl = tr["floor"] - 1
    for i, (x, q) in enumerate(zip(tr["corner_x"], tr["into"])):
        for j, (w, y, yi) in enumerate(zip(("sun", "walkway"), tr["corner_y"], tr["into_y"])):
            h = fl - 25; side = ("front", "rear")[i]; out[f"return leaf tray {side} {w}"] = ((3533, 3536, 3537, 3538)[2 * i + j], f"Drain of the leaf tray's corner at its {side} end, {w} side, into the leaf tank", "outlet", 20, [(x, y, fl), (x, y, h), (q, yi, h - D["channel"]["fall"] * abs(x - q)), (q, yi, 425)])
    q = D["root_tray"]
    for (x, y, lip), n, k, w in zip(q["outlets"], ("return root", "return root 2"), (3534, 3539), ("Outlet of the root tray at its low corner, into its tank", "Second outlet of the root tray, 12 mm higher, for when the first is blocked")): out[n] = (k, w, "outlet", 8, [(x, y, under(x, y) + 3 + lip), (2124, y, 455)])
    out["catch hose"] = (3560, "Hose of the catch tray under the eye rinse, down to the floor tray", "overflow", 14, [tuple(v) for v in D["catch"]["hose"]])
    out["return sun"] = (3535, "Outlet of the vines' gutter, down before the leaf tray into the sun wall's tank", "return", 24, [(s + 1, 75, 698), (s + 1, 75, 425)])
    lev = {n: level(n) + D["tubes"]["overflow"][1] / 2 for n in T}      # the pipe's lower inner edge is the overflow's edge
    out["overflow sun"] = (3541, "Overflow of the sun wall tank, open above the floor tray", "overflow", 11, [(1640, 735, lev["sun"]), (1640, 768, lev["sun"]), (1640, 768, 60)])
    out["overflow leaf"] = (3542, "Overflow of the leaf tank, open above the floor tray", "overflow", 11, [(1955, 225, lev["leaf"]), (1986, 225, lev["leaf"]), (1986, 225, 60)])
    out["overflow root"] = (3543, "Overflow of the narrow tank, open above the floor tray", "overflow", 11, [(1994, 742, lev["root"]), (1994, 775, lev["root"]), (1994, 775, 60)])
    d, gx = D["drain"], o["leg_x"]; uy, uz = d["under"]; ex, ey, ez = d["edge"]; part = lambda s: (gx, o["drain_y"] + (uy - o["drain_y"]) * s, o["upper_z"] - (o["upper_z"] - uz) * s)
    out["drain"] = (3551, "Drain of the dosing machine, outlet 9, over the platform into the can's walkway face", "feed", [(8, [(o["x"] - .1, o["drain_y"], o["upper_z"]), part(0), part(.2)]), (D["bend"], [part(.2), part(1), (ex - (ex - gx) * .25, ey - (ey - uy) * .25, ez + (uz - ez) * .25)]),
        (38, [(ex - (ex - gx) * .25, ey - (ey - uy) * .25, ez + (uz - ez) * .25), (ex, ey, ez), (ex, ey, d["face_z"] + 35)]), (8, [(ex, ey, d["face_z"] + 35), (ex, ey, d["face_z"]), (ex, 630, d["face_z"])])], None)
    q = D["tray_drain"]; x, fy = q["x"], q["funnel_y"]
    out["tray drain"] = (3556, "Short hose of the machine's own leak tray, put on only for use", "feed", 14, [(x, q["y"], q["z"]), (x, q["y"], 340), (x, fy, 245), (x, fy, 172)])
    out["funnel neck"] = (3558, "Neck of the funnel into the can's walkway face", "overflow", 11, [(x, fy, 140), (x, fy, 112), (x, 630, 112)])
    return out


def level(n):
    """Height of the water with the most litres, mm from the floor."""
    q = D["tanks"][n]; b, w = q["box"], D["wall"]; return b[2] + w + q["litres"] * 1e6 / ((b[3] - b[0] - 2 * w) * (b[4] - b[1] - 2 * w))


def tube(kind, r, pts, solid=False, side=()):
    """Hollow or, for cutting holes, full. r may be a list of (radius, corners) that follow each other."""
    if side: bore = lambda f: [f(q[2] if len(q) > 2 else kind, *q[:2]) for q in ((r, pts), *side)]; a, i = bore(lambda *q: tube(*q, True)), bore(lambda *q: tube(*q, "bore")); s = a[0]; [s := s + v for v in a[1:]]; return s if solid else s - i[0] - i[1]      # a branch as wide as its pipe would meet it in a line that no program reads well: keep it narrower
    if isinstance(r, list): s = [tube(kind, *q, solid) for q in r]; w = s[0]; [w := w + q for q in s[1:]]; return w
    straight = lambda a, b, c: (Vector(*b) - Vector(*a)).get_angle(Vector(*c) - Vector(*b)) < .2; pts = [q for k, q in enumerate(pts) if k in (0, len(pts) - 1) or not straight(pts[k - 1], q, pts[k + 1])]
    a, i = D["tubes"][kind]; a = i if solid == "bore" else a
    if len(pts) == 2: v = Vector(*pts[1]) - Vector(*pts[0]); p = Plane(origin=pts[0], z_dir=v); s = p * Cylinder(a / 2, v.length, align=UP); return s if solid else s - p * Pos(0, 0, -1) * Cylinder(i / 2, v.length + 2, align=UP)
    path = FilletPolyline(*pts, radius=r); p = Plane(origin=path @ 0, z_dir=path % 0); return sweep(p * (Circle(a / 2) if solid else Circle(a / 2) - Circle(i / 2)), path)


def shapes():
    """[(number, name, solid in the plan's axes, finish, dict of material or mass)]"""
    L = lines(); out = []; w, t = D["wall"], D["lid"]; solid = {k: tube(v[2], v[3], v[4], True, *v[5:]) for k, v in L.items()}; pe = dict(material="polyethylene")
    for k, (n, q) in enumerate(D["tanks"].items()):
        a, b = q["box"][:3], q["box"][3:]; s = box(a, b) - box([v + w for v in a], [b[0] - w, b[1] - w, b[2] + 1]); lid = box([a[0], a[1], b[2]], [b[0], b[1], b[2] + t])
        for v in solid.values(): s, lid = s - v, lid - v
        out += [(q["n"], q["name"], s, "FIN-QO-TANK", pe), (q["n"] + 3, f"Lid of the {n} tank", lid, "FIN-QO-LID", pe)]
        px, py = {"sun": (D["trays"]["front_strip"], 170), "leaf": (1922, 150), "root": (2095, 330)}[n]; dx, dy, dz = D["pump"]["size"]
        if n == "sun": px = a[0] + w + dx / 2 + 1
        if n == "leaf": dy = 250                      # with its fork to two lines
        out.append((3511 + k, f"Pump of the {n} loop, {D['pump']['watts'][n]} W, in the water", box((px - dx / 2, py - dy / 2, a[2] + w), (px + dx / 2, py + dy / 2, a[2] + w + dz)), "FIN-QO-BLACK", dict(mass=D["pump"]["kg"], mass_label="ASSUMED")))
    for k, n in enumerate(D["feeds"]):
        y = D["feeds"][n]["valve_y"]; z = {"root": 467, "leaf": 422, "sun": 465}[n]
        for j, (what, x) in enumerate((("valve", 2106), ("meter", 2050))):
            dx, dy, dz = D[what]["size"]; low = z - 18; s = box((x - dx / 2, y - dy / 2, low), (x + dx / 2, y + dy / 2, low + dz)) - solid[f"feed {n}"]
            if what == "valve" and low + dz > 515: s = box((x - dx / 2, y - dy / 2, z + 18 - dz), (x + dx / 2, y + dy / 2, z + 18)) - solid[f"feed {n}"]
            out.append((3561 + k + 3 * j, f"{'Feed valve, shut without power' if what == 'valve' else 'Arrival meter'}, {n} loop", s, "FIN-QO-BLACK", dict(mass=D[what]["kg"], mass_label="ASSUMED")))
    out.append((3567, "Hand valve that holds the leaf tray's branch back, so that the high shelf gets its water", box((1770, 245, 476), (1800, 275, 508)) - solid["supply leaf tray"], "FIN-QO-BLACK", dict(mass=.08, mass_label="ASSUMED")))
    v = D["well"]; k = v["t"]; (x0, x1), (y0, y1), (z0, z1) = v["x"], v["y"], v["z"]; out.append((3507, "Inner box round the ends of the shelf's returns", box((x0, y0, z0), (x1, y1, z1)) - box((x0 + k, y0 - 1, z0 + k), (x1 + 1, y1 - k, z1 + 1)), "FIN-QO-TANK", pe))
    v = D["catch"]; k = v["t"]; b = v["box"]; out.append((3559, "Catch tray for drips under the eye rinse, its support still open", box(b[::2], b[1::2]) - box((b[0] + k, b[2] + k, b[4] + k), (b[1] - k, b[3] - k, b[5] + 1)) - solid["catch hose"], "FIN-QO-LID", pe))
    v = D["notch"]; through = [solid[n] for n in ("return far", "return near", "supply leaf")]; s = box([v[c][0] for c in "xyz"], [v[c][1] for c in "xyz"]); [s := s - w_ for w_ in through]; out.append((3578, "Seal block in side wall 1's notch, slanting holes for three lines", s, "FIN-QO-SEAL", dict(material="rubber")))
    v = D["combs"]
    for i, x in enumerate(v["x"]):                       # in front of the wall it holds six lines, behind it three
        use = ("return far", "return near", "supply leaf") + (() if i else ("feed root", "feed leaf", "feed sun")); r = {"return far": D["tubes"]["return"][0] / 2, "supply leaf": D["tubes"]["supply"][0] / 2, "feed sun": D["tubes"]["feed"][0] / 2}; top = use[-1]; h = lambda n: at({"return far": "far", "supply leaf": "supply"}.get(n, n), x)
        s = box((x - v["t"] / 2, 0, h("return far") - r["return far"] - v["over"]), (x + v["t"] / 2, v["y"], h(top) + r[top] + v["over"] + (2 if i else -4)))
        if i: q = v["shoe"]; s -= box((x - 50, -1, 0), (x + 50, q[0], q[1]))      # the machine's wall shoe has its plate here
        for n in use:                                    # slots open toward the room, so that the lines can be laid in from the side
            k = {"return far": "far", "return near": "near", "supply leaf": "supply"}.get(n, n); w_ = D["tubes"][L[n][2] if isinstance(L[n][2], str) and L[n][2] in D["tubes"] else "feed"][0] / 2 + v["slack"]; c = D["channel"]; slope = c["steep"] if i else c["fall"]; y = c["y_return"] if n.startswith("return") else c["y"]
            p = Pos(x, y, at(k, x)) * Rot(0, -math.degrees(math.atan(slope)), 0); s = s - p * Rot(0, 90, 0) * Cylinder(w_, 60) - p * Pos(0, 25, 0) * Box(60, 50, 2 * w_) - solid[n]
        out.append((3576 + i, f"Comb that keeps the garden's lines apart, {('before', 'behind')[i]} side wall 1, its screws and cover strip still to be drawn", max(s.solids(), key=lambda q: q.volume), "FIN-QO-LINER", dict(mass=.05, mass_label="ASSUMED")))
    q = D["can"]; a, b, cw = q["box"][:3], q["box"][3:], q["wall"]; m = q["at"]
    out.append((3552, "Can for rejected water, slides out to the walkway", box(a, b) - (box([v + cw for v in a], [v - cw for v in b]) - hole(*m, q["sink"][0] + cw, b[2] - q["sink"][1] - cw, b[2])) - hole(*m, q["sink"][0], b[2] - q["sink"][1], b[2] + 1) - hole(*m, q["mouth"], b[2] - q["sink"][1] - cw - 1, b[2] + 1) - solid["drain"] - solid["funnel neck"], "FIN-QO-LID", pe))
    d, o = D["drain"], D["outlet"]; s = d["valve_at"]; x, y, z = (a + (b - a) * s for a, b in zip((o["leg_x"], *d["under"]), d["edge"])); zp = D["platform"]["top"]
    out.append((3553, "Shutoff valve of the drain on the platform, shut without power", box((x - 30, y - 28, zp + 3), (x + 30, y + 28, z + 35)) - solid["drain"], "FIN-QO-BLACK", dict(mass=D["valve"]["kg"], mass_label="ASSUMED")))
    (x, y, _), (y0, y1, rc), fz = d["edge"], d["coupling"], d["face_z"]
    out.append((3554, "Coupling that closes both ends by itself", Pos(x, y0, fz) * Rot(-90, 0, 0) * Cylinder(rc, y1 - y0, align=UP) - solid["drain"], "FIN-QO-BLACK", dict(mass=.15, mass_label="ASSUMED")))
    q = D["trough"]; a, b, w, l, sy = q["box"][:3], q["box"][3:], q["wall"], q["ledge"], q["screw_y"]; low = box(a, b) - box([v + w for v in a], [b[0] - w, b[1] - w, b[2] + 1]); ledge = box((l[0], D["can"]["box"][4] + .02, l[3]), (l[1], l[2], l[4])); g = q["guard"]; low += box((g[0], b[1] - w, a[2]), (g[1], b[1], g[2]))
    for sx in q["screw_x"]: low += box((sx - 8, a[1] + w - .5, b[2] - 14), (sx + 8, l[2], b[2])); low -= hole(sx, sy, 2.52, b[2] - 12, b[2] + 1); ledge -= hole(sx, sy, 2.8, l[3] - 1, l[4] + 1)
    out += [(3555, "Trough under the coupling, slides out to the walkway", low.clean(), "FIN-QO-LID", pe), (3568, "Ledge welded to the can over the trough's edge", ledge, "FIN-QO-LID", pe)]
    out += [(3569 + k, "Thumb screw M5 that holds the trough to the can's ledge", Pos(sx, sy, b[2] - 10) * Cylinder(2.5, l[4] - b[2] + 11, align=UP) + Pos(sx, sy, l[4] + .02) * Cylinder(6, 8, align=UP), "FIN-QO-LID", pe) for k, sx in enumerate(q["screw_x"])]
    q = D["tray_drain"]; out.append((3557, "Funnel for the machine's own leak tray, capped when not in use", Pos(q["x"], q["funnel_y"], 140) * (Cone(12, 28, 34, align=UP) - Pos(0, 0, 2) * Cone(10.2, 26.5, 33, align=UP) - Pos(0, 0, -1) * Cylinder(8, 5, align=UP)), "FIN-QO-LID", pe))
    e = D["elbow"] / 2; X, Z = D["channel"]["x"], D["outlet"]["z"]
    out += [(3581 + k, f"Push-on elbow on the stub of outlet {q['outlet']}", Pos(X - e, q["y"], Z) * Rot(0, 90, 0) * Cylinder(e, 2 * e, align=UP) - solid[f"stub {n}"] - solid[f"feed {n}"], "FIN-QO-LINER", dict(mass=.02, mass_label="ASSUMED")) for k, (n, q) in enumerate(D["feeds"].items())]
    g = D["plugs"]; ox = D["outlet"]["x"] - .1
    out += [(3591 + k, "Plug in an outlet that is not used", Pos(ox - g["length"], y, z) * Rot(0, 90, 0) * Cylinder(6.35, g["length"], align=UP), "FIN-QO-LINER", dict(mass=.005, mass_label="ASSUMED")) for k, (y, z) in enumerate(g["at"])]
    air = D["riser"]["air"]; bore = Pos(1935, D["riser"]["y"] + 12, air[0]) * Rot(90, 0, 0) * Cylinder(air[1] / 2, 24)      # stops a siphon; inside the tank, toward the room
    out += [(v[0], v[1], tube(v[2], v[3], v[4], False, *v[5:]) - (bore if k == "supply leaf" else []), "FIN-QO-PIPEDARK" if v[2] in ("return", "outlet") or k.startswith("overflow") else "FIN-QO-PIPE", pe) for k, v in L.items()]
    return out


def model(p):
    parts = []
    for n, name, s, fin, kw in sorted(shapes(), key=lambda q: q[0]):
        lo = s.bounding_box().min; own = s.moved(Location((-lo.X, -lo.Y, -lo.Z))); line = next((v for v in lines().values() if v[0] == n), None)
        if line: e = (line[4] or line[3][0][1])[0]; pts = {"start": (e[0] - lo.X, e[1] - lo.Y, e[2] - lo.Z)}
        else: c = min(own.vertices(), key=lambda v: (v.X + v.Y + v.Z, v.X, v.Y)); pts = {"corner": (c.X, c.Y, c.Z)}
        sysm = "WAT-FRS" if n < 3511 else "GRW-DOS"; parts.append(Part(f"TH01-{sysm}-{n}-A", name, own, fin, [None if n == 3556 else Location((lo.X, lo.Y, lo.Z))], points=pts, **({"states": {"home": [Location((lo.X, lo.Y, lo.Z))]}} if n == 3556 else {}), **kw))      # the short hose is put on only for use
    return Model("garden_pipes", parts, ("travel", "home"))
