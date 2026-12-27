# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Garden front: two posts, two beams, sliding leaves of clear film, in the plan's axes. Sizes: cad/route/garden_front.yaml. Weights beside the hand list: python cad/route/compare.py garden_front

Tracks, clamps, pins, handles and bolts have no agreed shape and are not drawn; compare.py adds their weight. Drawn shut, as on the road. Not checked for strength.
"""
import yaml
from build123d import Align, Box, Location, Pos
from spec import HERE, Model, Part
from models import places, shapes
MIN = (Align.MIN,) * 3
D = yaml.safe_load((HERE / "garden_front.yaml").read_text(encoding="utf-8"))


def tube(size, t, axis):
    """Rectangular tube of outside size (x, y, z), open at both ends of its axis."""
    i = "xyz".index(axis); n = [c - 2 * t for c in size]; p = [t] * 3; n[i], p[i] = size[i] + 2, -1; return Box(*size, align=MIN) - Pos(*p) * Box(*n, align=MIN)


def seals(add, u, x0, q0, q1, y0, ym, deep, w, v):
    """Channels that hold the two upper panels, and the strips that close the upper gaps: reports/gate-3/garden-flap.md. Bolts and screws are not drawn."""
    put = add; add = lambda n, name, s, at, **k: put(n, name, s, at, corner=shapes.corner(s), **k)
    c, q, f, H = u["channel"], u["seal"], u["fan_panel"], D["ceiling"]; t, half = c["t"], c["inside"] / 2 + c["t"]; cube = lambda *b: Pos(b[0], b[2], b[4]) * Box(b[1] - b[0], b[3] - b[2], b[5] - b[4], align=MIN); W = q1 - q0; rail = u["rail"]["z"]
    soft = lambda n, name, s, at: add(n, name, s, at, mass=s.volume * 250e-9, mass_label="ASSUMED", finish="FIN-QO-SEAL")      # silicone foam of about 250 kg/m3
    h = c["high"]; up = lambda l: cube(0, l, -half, half, 0, h) - cube(-1, l + 1, -half + t, half - t, -1, h - t); xs = [q0 + v["gap"] + i * (w + v["gap"]) for i in (0, 1)]; add(3196, "Upper channel of a lift-out panel", up(w), [(xs[0], ym, f["z"][0] - h), (xs[1], ym, rail - h)])
    A_ = D["post"][0]; k = c["foot"]; add(3197, "Lower channel of both lift-out panels, on the beam", cube(0, W, -half, half, 0, k["high"]) - cube(-1, W + 1, -half + t, half - t, t, k["high"] + 1), [(q0, ym, k["z"])])
    a, b = c["soft"]; film = D["film"]["t"]; soft(3198, "Soft strip at the mouth of an upper channel", cube(0, w, 0, a, 0, b), [(x, y, z - h + 1) for x, z in ((xs[0], f["z"][0]), (xs[1], rail)) for y in (ym - half + t, ym + half - t - a)])
    g = v["gap"]; z0 = v["z"][0]; soft(3199, "Soft strip beside a lift-out panel", cube(.05, g - .05, 0, deep, 0, rail - z0 - .1), [(x, ym - deep / 2, z0) for x in (q0, q0 + g + w, q1 - g)])
    # ---- both end sheets: foam under the ceiling, angle at the sun wall, strip at the post
    e, s, l, th, ga = u["entry"], q["wall_angle"], q["lap"], q["foam"], q["glued_angle"]; r = u["rear"]; under = H - u["under_ceiling"]; yl = r["y"][0] + s["over_sheet"]; bar = u["across"]["z"][0] - 2
    x = e["x"] + e["t"]; soft(3173, "Foam strip between the sheet over the entrance cupboard and the ceiling", cube(0, th, yl + .2, y0 - .1, under - l, H - .1) + cube(0, th, 2.4, yl + .3, under + .1, H - .1) - cube(-1, th + 1, 0, ga, H - 2.4, H + 1) - cube(-1, th + 1, ym - D["end_plate"][1] / 2 - .1, y0 + 1, H - D["end_plate"][2] - .1, H + 1), [(x, 0, 0)])
    lf = u["foot"]["t"] + .1; ang = lambda z: cube(0, s["on_wall"], 0, s["t"], 0, z) + cube(0, s["t"], 0, yl, 0, z); add(3174, "Angle at the sun wall, sealed, behind the sheet over the entrance cupboard", ang(under - e["z"][0]), [(x, .1, e["z"][0])]); add(3175, "Angle at the sun wall, sealed, behind the lift-out sheets at the rear end", ang(bar - r["z"][0] - lf), [(r["x"] + r["t"], .1, r["z"][0] + lf)])
    y = e["y"][1]; soft(3176, "Strip between the sheet over the entrance cupboard and the post", cube(-3, 5, y + .05, y0 - .05, e["z"][0], under - l - .1), [(e["x"], 0, 0)]); soft(3177, "Strip between the lift-out sheets at the rear end and the post", cube(-3, 5, y + .05, y0 - .05, r["z"][0], bar), [(r["x"], 0, 0)]); soft(3180, "Strip between the lift-out sheet at the rear end and the rail over it", cube(-3, 5, 2.4, y - .1, bar + .05, bar + 1.95), [(r["x"], 0, 0)])
    # ---- both gaps beside the posts, from the floor up to the end sheets
    for i, (n, w) in enumerate((("entry", "between the entrance cupboard and the post"), ("rear", "between side wall 1 and the rear post"))):
        k = u["sides"][n]; a, b = k["plate"], k["leg"]; z = k["z"]; s = cube(*a, *z) + cube(*b, *z); f = cube(b[0] + 2, b[1], b[3] + .05, y0 - .05, *z)
        if "foot" in k: y, zf = k["foot"]; s -= cube(0, 9999, y, 9999, -1, zf); f -= cube(0, 9999, y, 9999, -1, zf); soft(3188, "Soft strip at the cut-back foot of the closing sheet, against the post's foot angle", cube(a[0], q0 - A_ - .1, y + .05, y + .95, z[0], zf - .1), [(0, 0, 0)])
        add(3184 + i, f"Closing sheet {w}", s, [(0, 0, 0)]); soft(3186 + i, f"Soft strip of the closing sheet {w}", f, [(0, 0, 0)])
    # ---- over the rails, where the ceiling is solid
    c = u["across"]["z"][1]; o = u["strip"]["rear"]; m = o["x"] + .1; soft(3178, "Foam strip over the rail to the sun wall", cube(m, m + th, 2.4, o["y"] - .1, c + .1, H - .1) - cube(m - 1, m + th + 1, 0, ga, H - 2.4, H + 1), [(0, 0, 0)]); a, b = q["over_rail_y"]; top = rail + u["rail"]["size"][1]; soft(3179, "Foam strip over the rail, where the ceiling is solid", cube(q0 + .1, u["strip"]["x"] - .1, a, b, top + .1, H - .1), [(0, 0, 0)])


def model(p):
    B, _ = places.blocks(D); parts = []; a0, a1 = B["root trays, vines above"][:2]; x0, x1 = (a0 + v for v in D["from_trays"]); y0, y1 = D["y"]; A, T = D["post"]; z0, z1 = D["beams_z"]; H = D["ceiling"]; ym = (y0 + y1) / 2; q0, q1 = x0 + A, x1 - A

    def add(n, name, shape, at, corner=(0, 0, 0), **k):
        if "mass" not in k: k["material"] = "aluminium"
        parts.append(Part(f"TH01-GRW-SUN-{n}-A", name, shape, k.pop("finish", "FIN-ALU-MILL"), [Location(a) for a in at], points={"corner": corner}, **k))

    def leaf(n, name, w, h, at, bar, along="x", slot=None):
        """Frame of four tubes with a bar, and the film on the garden's side. at: low corners; bar: height above the leaf's foot; slot: height up to which there is no film, with a bar there."""
        f, d, t = D["frame"]; s = (lambda a, b, c: (a, b, c)) if along == "x" else (lambda a, b, c: (b, a, c)); on = lambda dx, dy, dz: [tuple(u + v for u, v in zip(c, s(dx, dy, dz))) for c in at]
        add(n, f"Stile, {name}", tube(s(f, d, h), t, "z"), on(0, 0, 0) + on(w - f, 0, 0)); add(n + 1, f"Rail or bar, {name}", tube(s(w - 2 * f, d, f), t, along), on(f, 0, 0) + on(f, 0, h - f) + on(f, 0, bar) + (on(f, 0, slot) if slot else []))
        k = slot or 0; add(n + 2, f"Clear film, {name}", Box(*s(w, D["film"]["t"], h - k), align=MIN), on(0, -D["film"]["t"], k), mass=w * (h - k) * 1e-6 * D["film"]["kg_m2"], mass_label="SOURCED", finish="FIN-SPACE-GARDEN")

    X, Y, t5 = D["end_plate"]; add(3101, "Post, floor to ceiling", tube((A, A, H - t5), T, "z"), [(x0, y0, 0), (q1, y0, 0)]); add(3102, "Beam between the posts", tube((q1 - q0, A, A), T, "x"), [(q0, y0, z) for z in (z0, z1)])
    add(3103, "End plate at the ceiling", Box(X, Y, t5, align=MIN), [(q0 - X, ym - Y / 2, H - t5)])
    g = D["foot_angle"]; k, th, w = g["leg"], g["t"], g["wide"]; angle = Box(k, w, th, align=MIN) + Box(th, w, k, align=MIN); turn = Location((0, 0, 0), (0, 0, 180)); at = [Location((x + A, ym - w / 2, 0)) for x in (x0, q1)] + [Location((x, ym + w / 2, 0)) * turn for x in (x0, q1)]
    parts.append(Part("TH01-GRW-SUN-3105-A", "Foot angle at the floor", angle, "FIN-ALU-MILL", at, material="aluminium", points={"corner": (0, 0, 0)}))
    m = D["middle_foot"]; add(3106, "Middle foot that unbolts, outline", Box(A, A, z0, align=MIN), [(x0 + m["from_post"], y0, 0)], mass=m["kg"], mass_label="ASSUMED", finish="FIN-SPACE-GARDEN", fidelity="L1")

    l = D["leaf"]; n = l["number"]; span = q1 - q0; deep = D["frame"][1]; w = (span + (n - 1) * l["overlap"]) / n; h = z1 - z0 - A - l["play"]; back, front = ym - l["pass"] / 2 - deep, ym + l["pass"] / 2
    leaf(3111, "sliding leaf before the trays", w, h, [(q0 + i * (w - l["overlap"]), front if i % 2 else back, z0 + A) for i in range(n)], l["bar_z"] - z0 - A, slot=l["slot"][1] - z0 - A)
    u = D["upper"]; r = u["rail"]; rw, rh = r["size"]; add(3161, "Rail under the ceiling", tube((span, rw, rh), r["t"], "x"), [(q0, ym - rw / 2, r["z"])])
    v = u["panel"]; w = (span - (v["number"] + 1) * v["gap"]) / v["number"]; h = v["z"][1] - v["z"][0]; at = [(q0 + v["gap"] + i * (w + v["gap"]), ym - deep / 2, v["z"][0]) for i in range(v["number"])]; leaf(3162, "lift-out panel under the ceiling", w, h, at[1:], h / 2); f = u["fan_panel"]; leaf(3191, "lift-out panel under the garden fan", w, f["film_to"] - v["z"][0], at[:1], (f["film_to"] - v["z"][0]) / 2)
    x, y, _ = at[0]; k = f["t"]; h = f["z"][1] - f["z"][0]; o = f["opening"]; ox, ow, oz, oh = o["x"][0] - x, o["x"][1] - o["x"][0], o["z"][0] - f["z"][0], o["z"][1] - o["z"][0]; cube = lambda a, b, c, *at: Pos(*at) * Box(a, b, c, align=MIN); add(3194, "Fixed sheet that carries the garden fan", cube(w, deep, h, 0, 0, 0) - cube(w - 2 * k, deep, h - 2 * k, k, -k, k) - cube(ow, 9, oh, ox, deep - 4, oz), [(x, y, f["z"][0])])
    q = f["guard"]; s = cube(ow + 8, q["wire"], oh + 8, 0, 0, 0) - [cube(ow, 9, q["pitch"] - q["wire"], 4, -4, 4 + i * q["pitch"]) for i in range(int(oh // q["pitch"]))]; add(3195, "Leaf guard before the garden fan", s, [(o["x"][0] - 1.5, y + deep - k - q["wire"] - .1, o["z"][0] - 4)], mass=.1, mass_label="ASSUMED")
    seals(add, u, x0, q0, q1, y0, ym, deep, w, v)
    v = u["strip"]; k = D["film"]["t"]; zr = r["z"] + rh; o = v["past_post"]; s = Box(q1 - v["x"], k, v["top"] - zr, align=MIN) + Pos(q1 - v["x"] - 1, 0, o["z"] - zr) * Box(o["x"] - q1 + 1, k, v["top"] - o["z"], align=MIN); add(3165, "Clear strip in the skylight's shaft", s, [(v["x"], v["y"], zr)], mass=s.volume / k * 1e-6 * D["film"]["kg_m2"], mass_label="SOURCED", finish="FIN-SPACE-GARDEN")
    o, zb, c = v["rear"], u["across"]["z"][1], v["past_post"]; s = Box(k, u["rear"]["y"][1] - o["y"], v["top"] - zb, align=MIN) + Pos(0, u["rear"]["y"][1] - o["y"] - 1, c["z"] - zb) * Box(k, v["y"] - u["rear"]["y"][1] + 1, v["top"] - c["z"], align=MIN); add(3166, "Clear strip in the skylight's shaft, rear end", s, [(o["x"], o["y"], zb)], mass=s.volume / k * 1e-6 * D["film"]["kg_m2"], mass_label="SOURCED", finish="FIN-SPACE-GARDEN")
    v = u["onward"]; s = [v[c][1] - v[c][0] for c in "xyz"]; add(3171, "Rail on to the ceiling behind the skylight", tube(tuple(s), v["t"], "x"), [tuple(v[c][0] for c in "xyz")])
    v = u["across"]; s = [v[c][1] - v[c][0] for c in "xyz"]; add(3172, "Rail from the rear post to the sun wall", tube(tuple(s), v["t"], "y"), [tuple(v[c][0] for c in "xyz")]); under_b = v["z"][0] - 2
    v = u["rear"]; top = v["z"][1] - u["under_ceiling"]; W = v["y"][1] - v["y"][0]
    ft = u["foot"]
    for n, a, b in ((3181, v["z"][0], v["joint"]), (3182, v["joint"], under_b)): q = Box(v["t"], W, b - a, align=MIN) if n == 3182 else Box(v["t"], W, b - a, align=MIN) + Box(ft["deep"], W, ft["t"], align=MIN) + Pos(0, 2.4 - v["y"][0], 0) * Box(ft["deep"], v["y"][0] - 2.4, ft["t"], align=MIN); add(n, f"Lift-out sheet at the rear end, {'lower' if n == 3181 else 'upper'}", q, [(v["x"], v["y"][0], a)], corner=shapes.corner(q))
    v = u["entry"]; q = Box(v["t"], v["y"][1] - v["y"][0], v["z"][1] - u["under_ceiling"] - v["z"][0], align=MIN) + Pos(-ft["beside_cabinet"][0], 2.4 - v["y"][0], 0) * Box(ft["beside_cabinet"][0] + v["t"] - .05, v["y"][1] - 2.4, ft["t"], align=MIN) + Pos(-ft["deep"], ft["beside_cabinet"][1] - v["y"][0], 0) * Box(ft["deep"], v["y"][1] - ft["beside_cabinet"][1], ft["t"], align=MIN); add(3183, "Sheet over the entrance cupboard", q, [(v["x"], v["y"][0], v["z"][0])], corner=shapes.corner(q))
    c = D["covers"]; w = span / c["number"]; add(3152, "Lift-off cover before the tanks", Box(w - 1, c["t"], c["z"][1] - c["z"][0], align=MIN), [(q0 + i * w, y1 + .2, c["z"][0]) for i in range(c["number"])])
    c = D["floor_cover"]; add(3153, "Cover of the floor gap", Box(c["x"][1] - c["x"][0], c["t"], c["z"][1] - c["z"][0], align=MIN), [(a0 + c["x"][0], y1 + c["before"], c["z"][0])])
    return Model("garden_front", parts)
