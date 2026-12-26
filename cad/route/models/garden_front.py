# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Garden front: two posts, two beams, sliding leaves of clear film, in the plan's axes. Sizes: cad/route/garden_front.yaml. Weights beside the hand list: python cad/route/compare.py garden_front

Tracks, clamps, pins, handles and bolts have no agreed shape and are not drawn; compare.py adds their weight. Drawn shut, as on the road. Not checked for strength.
"""
import yaml
from build123d import Align, Box, Location, Pos
from spec import HERE, Model, Part
from models import places
MIN = (Align.MIN,) * 3
D = yaml.safe_load((HERE / "garden_front.yaml").read_text(encoding="utf-8"))


def tube(size, t, axis):
    """Rectangular tube of outside size (x, y, z), open at both ends of its axis."""
    i = "xyz".index(axis); n = [c - 2 * t for c in size]; p = [t] * 3; n[i], p[i] = size[i] + 2, -1; return Box(*size, align=MIN) - Pos(*p) * Box(*n, align=MIN)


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
    v = u["panel"]; w = (span - (v["number"] + 1) * v["gap"]) / v["number"]; h = v["z"][1] - v["z"][0]; leaf(3162, "lift-out panel under the ceiling", w, h, [(q0 + v["gap"] + i * (w + v["gap"]), ym - deep / 2, v["z"][0]) for i in range(v["number"])], h / 2)
    v = u["strip"]; k = D["film"]["t"]; zr = r["z"] + rh; add(3165, "Clear strip in the skylight's shaft", Box(q1 - v["x"], k, v["top"] - zr, align=MIN), [(v["x"], v["y"], zr)], mass=(q1 - v["x"]) * (v["top"] - zr) * 1e-6 * D["film"]["kg_m2"], mass_label="SOURCED", finish="FIN-SPACE-GARDEN")
    v = u["onward"]; s = [v[c][1] - v[c][0] for c in "xyz"]; add(3171, "Rail on to the ceiling behind the skylight", tube(tuple(s), v["t"], "x"), [tuple(v[c][0] for c in "xyz")])
    v = u["across"]; s = [v[c][1] - v[c][0] for c in "xyz"]; add(3172, "Rail from the rear post to the sun wall", tube(tuple(s), v["t"], "y"), [tuple(v[c][0] for c in "xyz")]); under_b = v["z"][0] - 2
    v = u["rear"]; top = v["z"][1] - u["under_ceiling"]; W = v["y"][1] - v["y"][0]
    for n, a, b in ((3181, v["z"][0], v["joint"]), (3182, v["joint"], under_b)): add(n, f"Lift-out sheet at the rear end, {'lower' if n == 3181 else 'upper'}", Box(v["t"], W, b - a, align=MIN), [(v["x"], v["y"][0], a)])
    v = u["entry"]; add(3183, "Sheet over the entrance cupboard", Box(v["t"], v["y"][1] - v["y"][0], v["z"][1] - u["under_ceiling"] - v["z"][0], align=MIN) - Pos(-1, v["fan"]["y"][0] - v["y"][0], v["fan"]["z"][0] - v["z"][0]) * Box(v["t"] + 2, v["fan"]["y"][1] - v["fan"]["y"][0], v["fan"]["z"][1] - v["fan"]["z"][0], align=MIN), [(v["x"], v["y"][0], v["z"][0])])
    c = D["covers"]; w = span / c["number"]; add(3152, "Lift-off cover before the tanks", Box(w - 1, c["t"], c["z"][1] - c["z"][0], align=MIN), [(q0 + i * w, y1 + .2, c["z"][0]) for i in range(c["number"])])
    c = D["floor_cover"]; add(3153, "Cover of the floor gap", Box(c["x"][1] - c["x"][0], c["t"], c["z"][1] - c["z"][0], align=MIN), [(a0 + c["x"][0], y1 + c["before"], c["z"][0])])
    return Model("garden_front", parts)
