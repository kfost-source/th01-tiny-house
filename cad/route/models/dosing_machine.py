# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Light model of the Nutrient Dosing Machine at its place in the house. Sizes: cad/route/dosing_machine.yaml. Weights: dosing_machine_weights.csv, written by dosing_machine_source.py from the machine's own parts data.

The place comes from the plan file (TH01_PLAN, or cad/route/plans/<plan>.yaml), never from here. The full machine is the machine project's own matched FreeCAD and Blender pair; origin() gives its place too.
"""
import csv, os
from pathlib import Path
import yaml
from build123d import Align, Box, Circle, Cylinder, FilletPolyline, Location, Plane, Pos, Rectangle, Rot, loft, sweep
from spec import HERE, Model, Part
from models import shapes as _finishes  # noqa: F401  brings in finishes_library.yaml
MIN = (Align.MIN,) * 3; UP = (Align.CENTER, Align.CENTER, Align.MIN)
D = yaml.safe_load((HERE / "dosing_machine.yaml").read_text(encoding="utf-8"))


def block():
    """The space the plan keeps for the machine, and where that was read."""
    f = Path(os.environ.get("TH01_PLAN") or HERE / "plans" / f"{D['place']['plan']}.yaml")
    if not f.exists():
        if os.environ.get("TH01_PLAN"): raise SystemExit(f"no plan file {f.name}")
        return D["place"]["noted"], "noted in dosing_machine.yaml, no plan file here"
    b = next((b for b in yaml.safe_load(f.read_text(encoding="utf-8"))["blocks"] if b["name"] == D["place"]["block"]), None)
    if not b: raise SystemExit(f"the plan has no block {D['place']['block']!r} any more")
    return [(min if i % 2 == 0 else max)(q[i] for q in b["boxes"]) for i in range(6)], f"plan file {f.name}"


def origin(b):
    """Where the machine's own zero point is in the house: a turn about the vertical and a shift, never a mirror image."""
    turn = Location((0, 0, 0), (0, 0, D["place"]["turn"])); x0, y0, x1, y1 = D["place"]["corner"]; q = [(turn * Location((x, y, 0))).position for x in (x0, x1) for y in (y0, y1)]
    return Location((b[0] - min(v.X for v in q), b[2] - min(v.Y for v in q), b[4] - D["place"]["floor"]), (0, 0, D["place"]["turn"]))


def cylinder(axis, a, b, r, lo, hi):
    s = Cylinder(r, hi - lo, align=UP); return {"z": lambda: Pos(a, b, lo) * s, "x": lambda: Pos(lo, a, b) * Rot(0, 90, 0) * s, "y": lambda: Pos(a, lo, b) * Rot(-90, 0, 0) * s}[axis]()


def body(q):
    k, *v = q
    if k == "box": return Pos(*v[:3]) * Box(*[v[i + 3] - v[i] for i in range(3)], align=MIN)
    if k == "cyl": return cylinder(*v)
    if k == "pipe":
        path = FilletPolyline(*[tuple(c) for c in v[2:]], radius=v[1]); return sweep(Plane(origin=path @ 0, z_dir=path % 0) * Circle(v[0]), path)
    if k == "taper":
        at = lambda w: Pos((w[0] + w[2]) / 2, (w[1] + w[3]) / 2, w[4]) * Rectangle(w[2] - w[0], w[3] - w[1]); return loft([at(v[:5]), at(v[5:])])
    raise SystemExit(f"unknown body {k!r}")


def shape(q):
    s = body(q["add"][0])
    for x in q["add"][1:]: s = s + body(x)
    for x in q.get("cut", ()): s = s - body(x)
    return s


def model(p):
    b, _ = block(); home = origin(b); parts = []
    with open(HERE / "dosing_machine_weights.csv", encoding="utf-8", newline="") as h: kg = {int(r["part"]): r for r in csv.DictReader(h)}
    for q in D["parts"]:
        s = shape(q); lo = s.bounding_box().min; own = s.moved(Location((-lo.X, -lo.Y, -lo.Z))); w = kg[q["n"]]; rel = lambda v: tuple(v[i] - (lo.X, lo.Y, lo.Z)[i] for i in range(3))
        corner = min(own.vertices(), key=lambda v: (v.X + v.Y + v.Z, v.X, v.Y)); pts = {n: rel(v) for n, v in q["points"].items()} if "points" in q else {"corner": (corner.X, corner.Y, corner.Z)}
        cg = rel([float(c) for c in w["center"].split()]) if w["center"] else None
        parts.append(Part(f"TH01-GRW-DOS-{q['n']}-A", q["name"], own, q["finish"], [home * Location((lo.X + c[0], lo.Y + c[1], lo.Z + c[2])) for c in q.get("copies", [[0, 0, 0]])], mass=float(w["kg each"]), mass_label="CALCULATED", cg=cg, supplier="Nutrient Dosing Machine 3.11.0", points=pts))
    return Model("dosing_machine", parts)
