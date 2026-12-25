# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Garden plumbing: three tanks, pumps, feed valves and meters, supply and return lines, overflows, drain of the dosing machine into its can. Sizes: cad/route/garden_pipes.yaml.

python cad/route/build.py garden_pipes             builds and compares it
python cad/route/garden_pipes_fit.py               against the dosing machine and the plan's blocks, with falls and litres
"""
import yaml
from build123d import Align, Box, Circle, Cone, Cylinder, FilletPolyline, Location, Plane, Pos, Rot, Vector, sweep
from spec import HERE, Model, Part
from models import shapes as _finishes  # noqa: F401  brings in finishes_library.yaml
MIN = (Align.MIN,) * 3; UP = (Align.CENTER, Align.CENTER, Align.MIN)
D = yaml.safe_load((HERE / "garden_pipes.yaml").read_text(encoding="utf-8"))
box = lambda a, b: Pos(*a) * Box(*[q - p for p, q in zip(a, b)], align=MIN)
hole = lambda x, y, r, lo, hi: Pos(x, y, lo) * Cylinder(r, hi - lo, align=UP)


def at(line, x):
    c = D["channel"]; return c["z"][line] - c["fall"] * (c["x"] - x)


def lines():
    """name: (part number, words, kind of tube, bend radius, corners)."""
    c, o, T, sh, tr = D["channel"], D["outlet"], D["tanks"], D["shelf"], D["trays"]; Y, R, X = c["y"], c["y_return"], c["x"]; out = {}; s = tr["front_strip"]
    end = {"root": [(1995, 195, 467), (1995, 272, 467)], "leaf": [(1950, 135, 422)], "sun": [(1974, 75, 465), (1740, 75, 465), (1740, 75, 425)]}
    for n, k in (("root", 3521), ("leaf", 3522), ("sun", 3523)):
        f = D["feeds"][n]; q = f"feed {n}"; z, y, up = at(q, X), f["valve_y"], end[n][0][2]
        run = lambda x: (x, Y, at(q, x))
        out[f"stub {n}"] = (k + 50, f"Straight stub from outlet {f['outlet']} through side wall 1", "feed", 8, [(o["x"] - .1, f["y"], o["z"]), (X + 12, f["y"], o["z"])])
        out[f"feed {n}"] = (k, f"Feed line from outlet {f['outlet']} to the {n} loop", "feed", [(D["bend"], [(X, f["y"] - 12, o["z"] - 12 * (o["z"] - z) / (f["y"] - Y)), run(X), run(2200)]), (8, [run(2200), run(2140), (2140, y, at(q, 2140)), (2140, y, up), *end[n]])], None)
    lx = 1935; oz, ox2, oy = sh["over"]
    out["supply leaf"] = (3524, "Supply of the high shelf, from the leaf tank's pump", "supply", 14, [(lx, 40, 73), (lx, 40, 408), (1992, Y, 408), (1992, Y, at("supply", 1992)), (sh["supply_x"], Y, at("supply", sh["supply_x"])), (sh["supply_x"], Y, oz), (ox2, oy, oz + 60), (ox2, oy, sh["water_z"]), (sh["middle"], oy, sh["water_z"]), (sh["middle"], 300, sh["water_z"])])
    out["supply leaf tray"] = (3525, "Supply of the leaf tray, second outlet of the leaf tank's pump", "small", 12, [(1935, 260, 73), (1935, 260, 492), (s, 260, 492), (s, 260, 625), (1893, 260, 625)])
    out["supply sun"] = (3526, "Supply of the vines' gutter", "small", 12, [(s, 170, 73), (s, 170, 810), (s, 100, 810), (s, 100, 780)])
    out["supply root"] = (3527, "Supply of the root trays, over the leaf tray", "small", 12, [(2095, 330, 81), (2095, 330, 500), (s, 330, 500), (s, 330, 645), (2400, 330, 645)])
    for n, x, k in (("near", sh["near"], 3531), ("far", sh["far"], 3532)):
        z = at(n, x); drop = sh["outlets_z"] - 28 - c["fall"] * (sh["front"] - R)
        out[f"return {n}"] = (k, f"Return of the high shelf's {n} end, open at its top", "return", 24, [(x, sh["front"], sh["outlets_z"]), (x, sh["front"], sh["outlets_z"] - 28), (x, R, drop), (x, R, z), (2150, R, at(n, 2150)), (2050, 50, at(n, 2050) - 2), (1950, 50, at(n, 1950) - 2)], [(8, [(x, sh["back"], sh["outlets_z"]), (x, sh["back"], sh["outlets_z"] - 28 - c["fall"] * (sh["front"] - sh["back"]))], "outlet")])
    fl = tr["floor"] - 1
    for i, (x, q) in enumerate(zip(tr["corner_x"], tr["into"])):
        for j, (w, y, yi) in enumerate(zip(("sun", "walkway"), tr["corner_y"], tr["into_y"])):
            h = fl - 25; side = ("front", "rear")[i]; out[f"return leaf tray {side} {w}"] = ((3533, 3536, 3537, 3538)[2 * i + j], f"Drain of the leaf tray's corner at its {side} end, {w} side, into the leaf tank", "outlet", 20, [(x, y, fl), (x, y, h), (q, yi, h - D["channel"]["fall"] * abs(x - q)), (q, yi, 425)])
    out["return root"] = (3534, "Outlet of the root trays at their front end, into their tank; the other corners have no drain yet", "outlet", 8, [(2140, 480, fl - 2), (2124, 480, 455)])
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
    q = D["can"]; a, b, cw = q["box"][:3], q["box"][3:], q["wall"]; m = q["at"]
    out.append((3552, "Can for rejected water, slides out to the walkway", box(a, b) - box([v + cw for v in a], [v - cw for v in b]) - hole(*m, q["mouth"], b[2] - cw - 1, b[2] + 1) - solid["drain"] - solid["funnel neck"], "FIN-QO-LID", pe))
    d, o = D["drain"], D["outlet"]; s = d["valve_at"]; x, y, z = (a + (b - a) * s for a, b in zip((o["leg_x"], *d["under"]), d["edge"])); zp = D["platform"]["top"]
    out.append((3553, "Shutoff valve of the drain on the platform, shut without power", box((x - 30, y - 28, zp + 3), (x + 30, y + 28, z + 35)) - solid["drain"], "FIN-QO-BLACK", dict(mass=D["valve"]["kg"], mass_label="ASSUMED")))
    (x, y, _), (y0, y1, rc), fz = d["edge"], d["coupling"], d["face_z"]
    out.append((3554, "Coupling that closes both ends by itself", Pos(x, y0, fz) * Rot(-90, 0, 0) * Cylinder(rc, y1 - y0, align=UP) - solid["drain"], "FIN-QO-BLACK", dict(mass=.15, mass_label="ASSUMED")))
    out.append((3555, "Drip cup under the coupling, hung on the can", box((x - 32, y0 - 1, 62), (x + 32, y1 + 8, 90)) - box((x - 30, y0 + 1, 64), (x + 30, y1 + 6, 91)), "FIN-QO-LID", pe))
    q = D["tray_drain"]; out.append((3557, "Funnel for the machine's own leak tray, capped when not in use", Pos(q["x"], q["funnel_y"], 140) * (Cone(12, 28, 34, align=UP) - Pos(0, 0, 2) * Cone(10.2, 26.5, 33, align=UP) - Pos(0, 0, -1) * Cylinder(8, 5, align=UP)), "FIN-QO-LID", pe))
    e = D["elbow"] / 2; X, Z = D["channel"]["x"], D["outlet"]["z"]
    out += [(3581 + k, f"Push-on elbow on the stub of outlet {q['outlet']}", Pos(X - e, q["y"], Z) * Rot(0, 90, 0) * Cylinder(e, 2 * e, align=UP) - solid[f"stub {n}"] - solid[f"feed {n}"], "FIN-QO-LINER", dict(mass=.02, mass_label="ASSUMED")) for k, (n, q) in enumerate(D["feeds"].items())]
    g = D["plugs"]; ox = D["outlet"]["x"] - .1
    out += [(3591 + k, "Plug in an outlet that is not used", Pos(ox - g["length"], y, z) * Rot(0, 90, 0) * Cylinder(6.35, g["length"], align=UP), "FIN-QO-LINER", dict(mass=.005, mass_label="ASSUMED")) for k, (y, z) in enumerate(g["at"])]
    out += [(v[0], v[1], tube(v[2], v[3], v[4], False, *v[5:]), "FIN-QO-PIPEDARK" if v[2] in ("return", "outlet") or k.startswith("overflow") else "FIN-QO-PIPE", pe) for k, v in L.items()]
    return out


def model(p):
    parts = []
    for n, name, s, fin, kw in sorted(shapes(), key=lambda q: q[0]):
        lo = s.bounding_box().min; own = s.moved(Location((-lo.X, -lo.Y, -lo.Z))); line = next((v for v in lines().values() if v[0] == n), None)
        if line: e = (line[4] or line[3][0][1])[0]; pts = {"start": (e[0] - lo.X, e[1] - lo.Y, e[2] - lo.Z)}
        else: c = min(own.vertices(), key=lambda v: (v.X + v.Y + v.Z, v.X, v.Y)); pts = {"corner": (c.X, c.Y, c.Z)}
        sysm = "WAT-FRS" if n < 3511 else "GRW-DOS"; parts.append(Part(f"TH01-{sysm}-{n}-A", name, own, fin, [Location((lo.X, lo.Y, lo.Z))], points=pts, **kw))
    return Model("garden_pipes", parts)
