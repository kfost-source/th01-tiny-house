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
        k = slot or 0; add(n + 2, f"Film 0.1 mm, {name}", Box(*s(w, D["film"]["t"], h - k), align=MIN), on(0, -D["film"]["t"], k), mass=w * (h - k) * 1e-6 * D["film"]["kg_m2"], mass_label="SOURCED", finish="FIN-SPACE-GARDEN")

    X, Y, t5 = D["end_plate"]; add(3101, "Post, floor to ceiling", tube((A, A, H - t5), T, "z"), [(x0, y0, 0), (q1, y0, 0)]); add(3102, "Beam between the posts", tube((q1 - q0, A, A), T, "x"), [(q0, y0, z) for z in (z0, z1)])
    add(3103, "End plate at the ceiling, front", Box(X, Y, t5, align=MIN), [(q0 - X, ym - Y / 2, H - t5)]); add(3104, "End plate at the ceiling, rear", Box(X, Y, t5, align=MIN), [(q1, ym - Y / 2, H - t5)])
    g = D["foot_angle"]; k, th, w = g["leg"], g["t"], g["wide"]; angle = Box(k, w, th, align=MIN) + Box(th, w, k, align=MIN); turn = Location((0, 0, 0), (0, 0, 180)); at = [Location((x + A, ym - w / 2, 0)) for x in (x0, q1)] + [Location((x, ym + w / 2, 0)) * turn for x in (x0, q1)]
    parts.append(Part("TH01-GRW-SUN-3105-A", "Foot angle at the floor", angle, "FIN-ALU-MILL", at, material="aluminium", points={"corner": (0, 0, 0)}))
    m = D["middle_foot"]; add(3106, "Middle foot that unbolts, outline", Box(A, A, z0, align=MIN), [(x0 + m["from_post"], y0, 0)], mass=m["kg"], mass_label="ASSUMED", finish="FIN-SPACE-GARDEN", fidelity="L1")

    l = D["leaf"]; n = l["number"]; span = q1 - q0; deep = D["frame"][1]; w = (span + (n - 1) * l["overlap"]) / n; h = z1 - z0 - A - l["play"]; back, front = ym - l["pass"] / 2 - deep, ym + l["pass"] / 2
    leaf(3111, "sliding leaf before the trays", w, h, [(q0 + i * (w - l["overlap"]), front if i % 2 else back, z0 + A) for i in range(n)], l["bar_z"] - z0 - A, slot=l["slot"][1] - z0 - A)
    g = D["high"]; s0, s1 = B["stacked shelves"][:2]; lo, hi = g["z"]; b, lt = D["light_tube"]; fy = g["frame_y"]; w = (s1 - s0 - 2 * b + g["overlap"]) / 2; h = hi - lo - 2 * b - g["play"]; fm = fy + b / 2; planes = (fm - l["pass"] / 2 - deep, fm + l["pass"] / 2)
    add(3141, "Upright of the frame at the high shelves", tube((b, b, hi - lo - 2 * b), lt, "z"), [(x, fy, lo + b) for x in (s0, s1 - b)]); add(3142, "Rail of the frame at the high shelves", tube((s1 - s0, b, b), lt, "x"), [(s0, fy, z) for z in (lo, hi - b)])
    leaf(3121, "sliding leaf before the high shelves", w, h, [(s0 + b + i * (w - g["overlap"]), planes[i], lo + b) for i in (0, 1)], h / 2)
    r = D["rear_pane"]; leaf(3131, "fixed pane at the rear end", r["y"][1] - r["y"][0], H - t5 - z0, [(a1 - r["x"], r["y"][0], z0)], l["bar_z"] - z0, "y")
    e = D["entry_sheet"]; add(3151, "Sheet at the entry end", Box(e["t"], e["y"][1] - e["y"][0], H - t5 - z0, align=MIN), [(a0 + e["x"], e["y"][0], z0)])
    c = D["covers"]; w = span / c["number"]; add(3152, "Lift-off cover before the tanks", Box(w - 1, c["t"], c["z"][1] - c["z"][0], align=MIN), [(q0 + i * w, y1 + .2, c["z"][0]) for i in range(c["number"])])
    c = D["floor_cover"]; add(3153, "Cover of the floor gap", Box(c["x"][1] - c["x"][0], c["t"], c["z"][1] - c["z"][0], align=MIN), [(a0 + c["x"][0], y1 + c["before"], c["z"][0])])
    return Model("garden_front", parts)
