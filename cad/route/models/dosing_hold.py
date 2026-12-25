# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Road holder of the dosing machine: two end bars with tongues in the machine's open base tubes, legs in front, shoes on the wall. Sizes: cad/route/dosing_hold.yaml.
Weights: python cad/route/compare.py dosing_hold

Not drawn: platform under the wheels, leak tray, screws, pins, inserts. The bars are on the machine only for the road.
"""
import yaml
from build123d import Align, Box, Cylinder, Location, Plane, Polygon, Pos, Rot, extrude
from spec import HERE, Model, Part, corner
from models import places
MIN = (Align.MIN,) * 3
D = yaml.safe_load((HERE / "dosing_hold.yaml").read_text(encoding="utf-8"))


def box(u, y, z): return Pos(u[0], y[0], z[0]) * Box(u[1] - u[0], y[1] - y[0], z[1] - z[0], align=MIN)


def tube(kind, length, axis):
    a, t = D["tube"][kind]; i = "xyz".index(axis); o = [a] * 3; o[i] = length; n = [a - 2 * t] * 3; n[i] = length + 2; p = [t] * 3; p[i] = -1; return Box(*o, align=MIN) - Pos(*p) * Box(*n, align=MIN)


def start(shape, axis, at):
    """The outline's turning sense decides to which side it is pulled, so put its low side where it belongs."""
    b = shape.bounding_box().min; return shape.moved(Location(tuple(at - (b.X, b.Y, b.Z)[i] if i == axis else 0 for i in range(3))))


def side(points, y): """Outline in x and z, pulled along y"""; return start(extrude(Plane.XZ * Polygon(*points, align=None), y[1] - y[0]), 1, y[0])


def ends(p):
    """Where the machine's tubes end in the plan: [(x, outward direction)], and the function from its y to the plan's, and the height of the tubes' underside on the road."""
    B, _ = places.blocks(D); b = B["dosing machine"]; m = D["machine"]
    return [(b[0] + m["reach"]["x"] - x, 1 if x < 400 else -1) for x in sorted(m["tube_ends"], reverse=True)], lambda y: b[2] + m["reach"]["y"] - y, b[4] + D["raised"] + m["tubes"]["z"]


def model(p):
    E, Y, z0 = ends(p); m, b, t, l, s = D["machine"], D["bar"], D["tongue"], D["leg"], D["shoe"]; big, small = D["tube"]["big"][0], D["tube"]["small"][0]; g = D["gap"]; out = g + b["t"]; mid = z0 + m["tubes"]["high"] / 2; parts = []
    add = lambda n, name, shape, at, finish="FIN-STEEL-ZINC", material="steel", **k: parts.append(Part(f"TH01-GRW-DOS-{n}-A", name, shape, finish, at, material=material, points={"corner": corner(shape)}, **k))
    road = lambda at: dict(at=at, states={"home": [None] * len(at)})      # the bars come off when the house stands
    turned = lambda x, d, y: Location((x, y, mid), (0, 0 if d > 0 else 180, 0))      # one part for both ends, turned over; drawn with the tube's middle at z 0, u outward

    bar = box((g, out), (0, b["y"][1] - b["y"][0]), (-b["high"] / 2, b["high"] / 2)) - Pos(g + b["t"] / 2, l["y"] + big / 2 - b["y"][0], 0) * Rot(0, 90, 0) * Cylinder(b["pin"] / 2, b["t"] + 2)
    add(2101, "End bar for the road", bar, **road([turned(x, d, b["y"][0]) for x, d in E]))
    where = [Y(y + m["tubes"]["wide"] / 2) for y in m["tubes"]["y"]]; w, h = t["pad"]; tops = m["tubes"]["high"] / 2
    pad = box((.5, g), (-w / 2, w / 2), (-h / 2, h / 2)); add(2102, "Pad of a tongue, meets the tube's end", pad, **road([turned(x, d, y) for x, d in E for y in where]))
    plate = box((-t["in"], .5), (0, t["plate"]), (-t["high"] / 2, t["high"] / 2)); add(2103, "Plate of a tongue", plate, **road([turned(x, d, y + v) for x, d in E for y in where for v in (-t["across"] / 2, t["across"] / 2 - t["plate"])]))

    alu = dict(finish="FIN-ALU-MILL", material="aluminium"); low = lambda x, d: x + out if d > 0 else x - out - big      # low corner of leg and foot along the house
    leg = tube("big", l["top"] - big, "z") - Pos(big / 2, big / 2, mid - big) * Rot(0, 90, 0) * Cylinder(b["pin"] / 2, big + 2)
    add(2111, "Leg in front of the machine", leg, [Location((low(x, d), l["y"], big)) for x, d in E], **alu)
    top, wall, c = D["brace"]["top"] - big, D["tube"]["small"][1], 2 ** .5     # at 45 degrees, cut flat on rail and leg; u inward from the leg, z from the rail
    outer = [(0, top), (0, top - small * c), (top - small * c, 0), (top, 0)]; k = wall * c; inner = [(-9, top - k + 9), (-9, top - small * c + k + 9), (top - small * c + k + 9, -9), (top - k + 9, -9)]
    brace = side(outer, (0, small)) - side(inner, (wall, small - wall)); v = l["y"] + (big - small) / 2
    add(2112, "Brace from leg to rail", brace, [Location((x + out, v + small, big), (0, 0, 180)) if d > 0 else Location((x - out, v, big)) for x, d in E], **alu)
    a = min(low(x, d) for x, d in E); e = max(low(x, d) for x, d in E) + big; add(2113, "Rail on the floor", tube("big", e - a, "x"), [Location((a, l["y"], 0))], **alu)
    f = D["foot"]["y"]; add(2114, "Foot toward the wall", tube("big", f[1] - f[0], "y"), [Location((low(x, d), f[0], 0)) for x, d in E], **alu)

    T, q = s["t"], s["play"]; hi = b["high"] / 2; u = (g - q - T, out + q + T); floor = -hi - q; deep = s["back"] + s["grip"]; fw, fh = s["plate"]
    for n, (x, d) in zip((2121, 2122), E):
        ramp = side([(u[0], floor - T), (u[1], floor - T), (u[1], floor), (u[0], floor)], (0, deep)); slope = start(extrude(Plane.YZ * Polygon((deep, floor), (deep + s["ramp"], floor - D["raised"]), (deep + s["ramp"], floor - D["raised"] - T), (deep, floor - T), align=None), u[1] - u[0]), 0, u[0])
        c = (u[0] + u[1]) / 2; shoe = box((c - fw / 2, c + fw / 2), (0, s["back"]), (-fh / 2, fh / 2)) + ramp + slope + box(u, (0, deep), (hi + q, hi + q + T)) + box((u[0], u[0] + T), (0, deep), (floor - T, hi + q + T)) + box((u[1] - T, u[1]), (0, deep), (floor - T, hi + q + T))
        for v in (-1, 1):
            for z in (-1, 1): shoe -= Pos(c + v * (fw / 2 - s["edge"]), s["back"] / 2, z * (fh / 2 - s["edge"])) * Rot(90, 0, 0) * Cylinder(s["hole"] / 2, s["back"] + 2)
        if d < 0: shoe = shoe.mirror(Plane.YZ)
        add(n, "Shoe on the wall, " + ("rear" if d > 0 else "front") + " end", shoe, [Location((x, 0, mid))])
    return Model("dosing_hold", parts, ("travel", "home"))
