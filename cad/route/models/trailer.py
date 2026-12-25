# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""DRAFT of the trailer frame: neck, risers, rails, cross-members, axles, wheels, in the frame's own axes. Sizes and what is missing: cad/route/trailer.yaml"""
import yaml
from build123d import Align, Box, Cylinder, Location, Pos, Rot
from spec import HERE, Model, Part, corner
MIN = (Align.MIN,) * 3; MID = (Align.MIN, Align.CENTER, Align.CENTER)
D = yaml.safe_load((HERE / "trailer.yaml").read_text(encoding="utf-8"))


def beam(l, q): return Box(l, q["b"], q["d"], align=MID) - Pos(-1, q["tw"] / 2, 0) * Box(l + 2, q["b"], q["d"] - 2 * q["tf"], align=(Align.MIN, Align.MIN, Align.CENTER)) - Pos(-1, -q["tw"] / 2, 0) * Box(l + 2, q["b"], q["d"] - 2 * q["tf"], align=(Align.MIN, Align.MAX, Align.CENTER))
def channel(l, q): return Box(l, q["b"], q["d"], align=(Align.MIN, Align.MIN, Align.CENTER)) - Pos(-1, q["tw"], 0) * Box(l + 2, q["b"], q["d"] - 2 * q["tf"], align=(Align.MIN, Align.MIN, Align.CENTER))      # web at y 0, flanges toward +y
def tube(l, b, d, t): return Box(l, b, d, align=MID) - Pos(-1, 0, 0) * Box(l + 2, b - 2 * t, d - 2 * t, align=MID)


def model(p=None):
    parts = []; steel, alu = dict(finish="FIN-STEEL-ZINC", material="steel"), dict(finish="FIN-ALU-MILL", material="aluminium")
    def add(n, name, shape, at, mass=None, finish=None, **k):
        parts.append(Part(f"TH01-CHA-{n}-A", name, shape, k.pop("finish", finish), at, points={"point": k.pop("point", None) or corner(shape)}, **(dict(mass=mass, mass_label="ASSUMED", fidelity="L1") if mass else k)))
    n, r, a, w = D["neck"], D["rail"], D["axle"], D["wheel"]; under = n["z"] - n["d"] / 2; inner = n["y"] - n["tw"] / 2; gap = n["y"] - n["b"] / 2
    add("GNK-1001", "Neck beam", beam(n["x"][1] - n["x"][0], n), [Location((n["x"][0], s * n["y"], n["z"])) for s in (-1, 1)], **steel)
    q = D["riser"]; add("GNK-1002", "Riser in front of the lower wall", beam(under - q["z"], n), [Location((q["x"], s * n["y"], under), (0, 90, 0)) for s in (-1, 1)], **steel)
    q = D["pin_beam"]; add("GNK-1003", "Pin beam", tube(2 * inner, q["b"], q["d"] - 20, q["t"]), [Location((q["x"], -inner, n["z"]), (0, 0, 90))], **steel)
    q = D["light"]; add("GNK-1004", "Light cross-member of the neck", channel(2 * inner, q), [Location((x + q["b"] / 2, -inner, n["z"]), (0, 0, 90)) for x in q["x"]], **steel)
    q = D["lap"]; web = r["y"] + r["tw"]; long = q["x"][1] - q["x"][0]; add("GNK-1005", "Lap channel on the rail's web", channel(long, q), [Location((q["x"][0], web, q["z"])), Location((q["x"][1], -web, q["z"]), (0, 0, 180))], **steel)
    q = D["coupler"]; add("CPL-1001", "Coupler tube, outline of the lower end missing", Cylinder(q["od"] / 2, under + 13 - q["z"][0], align=(Align.CENTER, Align.CENTER, Align.MIN)) - Pos(0, 0, -1) * Cylinder(q["od"] / 2 - q["wall"], 900, align=(Align.CENTER, Align.CENTER, Align.MIN)), [Location((0, 0, q["z"][0]))], point=(0, 0, 0), **steel)
    long = r["x"][1] - r["x"][0]; add("FRM-1001", "Frame rail", channel(long, r), [Location((r["x"][0], r["y"], r["z"])), Location((r["x"][1], -r["y"], r["z"]), (0, 0, 180))], **alu)
    q = D["cross"]; add("FRM-1002", "Cross-member between the rails", tube(2 * r["y"], q["b"], q["d"], q["t"]), [Location((x, -r["y"], q["top"] - q["d"] / 2), (0, 0, 90)) for x in q["x"]], **alu)
    X = [a["x"] + s * a["apart"] / 2 for s in (-1, 1)]; add("AXL-1001", "Axle tube, hangers and arms not drawn", tube(2 * a["half"], a["tube"], a["tube"], a["wall"]), [Location((x - a["tube_ahead"], -a["half"], a["z"]), (0, 0, 90)) for x in X], **steel)
    tyre = Rot(90, 0, 0) * (Cylinder(w["od"] / 2, w["wide"]) - Cylinder(w["rim"] / 2, w["wide"] + 2)); rim = Rot(90, 0, 0) * Cylinder(w["rim"] / 2, 60); at = [Location((x, s * w["y"], w["z"])) for x in X for s in (-1, 1)]
    add("AXL-1002", "Tyre ST235/80R16, outline", tyre, at, point=(0, w["wide"] / 2, 0), mass=25.4, finish="FIN-RUBBER-BLACK"); add("AXL-1003", "Steel wheel, outline", rim, at, point=(0, 30, 0), mass=w["kg"] - 25.4, finish="FIN-STEEL-ZINC")
    return Model("trailer", parts)
