# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Small shapes that the realistic part groups share (kitchen, garden_fittings and later ones), and where a group stands.

Every function returns one build123d solid, millimeters, low corner at the origin unless it says otherwise.
"""
import math, os
from pathlib import Path
import yaml
from build123d import Align, Axis, Box, Circle, Cylinder, Face, GeomType, Line, Location, Plane, Polyline, Pos, RectangleRounded, Rot, Spline, Wire, chamfer, extrude, fillet, make_face, revolve, sweep
from spec import HERE, Part
MIN = (Align.MIN,) * 3; MID = (Align.CENTER, Align.CENTER, Align.MIN)


def group(name): return yaml.safe_load((HERE / f"{name}.yaml").read_text(encoding="utf-8"))


def places(g):
    """{block name: [x0, x1, y0, y1, z0, z1]} of the plan file, outer limits of all its boxes. Without the file the places noted in the group count. TH01_PLAN may name another plan."""
    f = Path(os.environ.get("TH01_PLAN") or HERE / "plans" / f"{g['plan']}.yaml")
    if not f.exists():
        if os.environ.get("TH01_PLAN"): raise SystemExit(f"no plan file {f.name}")
        return {k: list(v) for k, v in g["blocks"].items()}, "the group's own file, no plan file here"
    there = {b["name"]: b["boxes"] for b in yaml.safe_load(f.read_text(encoding="utf-8"))["blocks"]}
    if gone := [n for n in g["blocks"] if n not in there]: raise SystemExit(f"the plan has no block {gone} any more")
    return {n: [(min if i % 2 == 0 else max)(q[i] for q in there[n]) for i in range(6)] for n in g["blocks"]}, f"plan file {f.name}"


def box(x, y, z, at=(0, 0, 0)): return Pos(*at) * Box(x, y, z, align=MIN)


def rod(r, h, at=(0, 0, 0), axis="z"):
    """Round bar from `at` along x, y or z."""
    return Pos(*at) * {"z": Rot(0, 0, 0), "x": Rot(0, 90, 0), "y": Rot(-90, 0, 0)}[axis] * Cylinder(r, h, align=MID)


def soft(s, r, pick=None):
    """Rounded edges. pick(edge) chooses them; all edges without it."""
    e = [q for q in s.edges() if pick is None or pick(q)]
    if not e: raise ValueError("no edge to round")
    return fillet(e, r)


def upright(e): return e.geom_type == GeomType.LINE and abs((e @ 1 - e @ 0).normalized().Z) > .999


def at_y(y): return lambda e: abs((e @ 0).Y - y) < 1e-4 and abs((e @ 1).Y - y) < 1e-4 and abs((e @ .5).Y - y) < 1e-4


def at_z(z): return lambda e: abs((e @ 0).Z - z) < 1e-4 and abs((e @ 1).Z - z) < 1e-4 and abs((e @ .5).Z - z) < 1e-4


def rounded(x, y, z, r, edge=0):
    """Block with round upright corners of radius r; edge rounds the upper rim too."""
    s = Pos(x / 2, y / 2, 0) * extrude(RectangleRounded(x, y, r), z); return soft(s, edge, at_z(z)) if edge else s


def pebble(x, y, z, r, edge):
    """Block rounded on every side in two steps. r must be larger than edge: with equal radii each corner gets an edge of zero length, which stops FreeCAD's measuring."""
    if r <= edge: raise ValueError("the upright corners need the larger radius")
    return soft(rounded(x, y, z, r), edge, lambda e: at_z(0)(e) or at_z(z)(e))


def front(w, h, t, r=1.5, groove=None):
    """Cupboard front: x along, visible face at y = 0, inside at y = t, z up. groove = (height, depth): a slanted grip cut along the upper visible edge, so no knob is needed."""
    s = box(w, t, h)
    if groove:
        a, d = groove; s -= extrude(Plane.YZ * make_face(Polyline((-1, h + 1), (d, h + 1), (d, h - a * .35), (-1, h - a), close=True)), w + 2).moved(Location((-1, 0, 0)))
    return soft(s, r, lambda e: abs((e @ 0).Y) < 1e-4 and abs((e @ 1).Y) < 1e-4)


def tray(x, y, z, t, r=0):
    """Open box with walls and floor of thickness t; r rounds its upright corners."""
    if not r: return box(x, y, z) - box(x - 2 * t, y - 2 * t, z, (t, t, t))
    return rounded(x, y, z, r) - Pos(t, t, t) * rounded(x - 2 * t, y - 2 * t, z, max(r - t, .5))


def pipe(points, d, t=0, bend=None):
    """Tube of outer diameter d and wall t (0: solid) along straight runs with round bends of radius `bend`."""
    from build123d import FilletPolyline, Vector
    path = FilletPolyline(*points, radius=bend or 1.5 * d) if len(points) > 2 else Line(*points); path = path if isinstance(path, Wire) else Wire(path.edges())
    pl = Plane(origin=path @ 0, z_dir=path % 0); s = sweep(pl * Circle(d / 2), path=path)
    return s - sweep(pl * Circle(d / 2 - t), path=path) if t else s


def tilted(q):
    """Place of a tray with own axes along x and y at its low corner toward the front and the sun wall, when it leans to its corner at x[0], y[1] with the slope q["tilt"] both ways."""
    t = q["tilt"]; return Plane(origin=(q["x"][0], q["y"][1], q["low"]), x_dir=(1, 0, t), z_dir=(-t, t, 1)).location * Location((0, q["y"][0] - q["y"][1], 0))


def corner(s):
    """The real corner of the solid that lies nearest to its low corner: rounded parts have none at the origin itself."""
    b = s.bounding_box().min; v = min(s.vertices(), key=lambda q: (round((q.X - b.X) ** 2 + (q.Y - b.Y) ** 2 + (q.Z - b.Z) ** 2, 3), round(q.X, 3), round(q.Y, 3), round(q.Z, 3))); return (v.X, v.Y, v.Z)


class Group:
    """Collects the parts of one model. kg: typed weight with its label; without it the material's density counts."""
    def __init__(self, system): self.system, self.parts = system, []

    def add(self, n, name, shape, at, finish, material="", kg=None, label="CALCULATED", points=None, level="L2", **k):
        s = shape.solids()
        if len(s) != 1: raise ValueError(f"{n} {name}: {len(s)} solids")
        placed = lambda v: [a if a is None or isinstance(a, Location) else Location(tuple(a)) for a in v]; at = placed(at)
        if "states" in k: k["states"] = {st: placed(v) for st, v in k["states"].items()}
        self.parts.append(Part(f"TH01-{self.system}-{n}-A", name, s[0], finish, at, material=material, mass=kg, mass_label=label if kg is not None else "", fidelity=level, points=points or {"corner": corner(s[0])}, **k))
