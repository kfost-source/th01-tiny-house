# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Small test model that proves the CAD route. NOT part of the house.

A 900 x 700 mm piece of the sun-side wall with a window opening, two aluminium angles, four bolts, a screw in the foam, a hinged flap and
the envelope of a bought box that is heavier at one end.
hole_shift moves one bracket hole, dent sinks both brackets into the wall, crate moves the envelope into the way of the flap: planted faults for prove.py.
"""
from build123d import Align, Axis, Box, Cylinder, Location, Pos, RegularPolygon, Rot, extrude, fillet
from spec import Model, Part, swing
MIN = (Align.MIN,) * 3
X, Z = 3000, 900                        # front bottom corner of the wall piece in house axes
L, H, WIN = 900, 700, (250, 200, 400, 300)      # wall piece; window x, z, width, height
ANGLE = dict(leg=60, t=6, long=80, r=6, hole=13, pitch=40)
AT = [(130, 350), (770, 350)]            # bracket middles on the wall


def model(p, hole_shift=0.0, dent=0.0, crate=0.0):
    s = p["shell"]; v = lambda k: s[k]["value"]; w = v("body_width") / 2; to, tc, ti = v("wall_skin_outside"), v("wall_core"), v("wall_skin_inside"); a = ANGLE; bolts = [(x, z + d) for x, z in AT for d in (-a["pitch"] / 2, a["pitch"] / 2)]

    def layer(t):
        q = Box(L, t, H, align=MIN) - Pos(WIN[0], -1, WIN[1]) * Box(WIN[2], t + 2, WIN[3], align=MIN)
        for x, z in bolts: q -= Pos(x, t / 2, z) * Rot(90, 0, 0) * Cylinder(a["hole"] / 2, t + 2)
        return q

    wall = lambda y: [Location((X, -w + y, Z))]; corner = lambda t: {"front bottom": (0, 0, 0), "window corner": (WIN[0], t, WIN[1]), "bolt hole 1": (bolts[0][0], t, bolts[0][1])}
    # angle: one leg on the wall (y = 0 plane), one standing out along +y; origin at the middle of the wall leg's back face
    ang = Box(a["leg"], a["t"], a["long"], align=(Align.MIN, Align.MIN, Align.CENTER)) + Box(a["t"], a["leg"], a["long"], align=(Align.MIN, Align.MIN, Align.CENTER))
    ang = fillet(ang.edges().filter_by(Axis.Z).sort_by_distance((a["t"], a["t"], 0))[0], a["r"]); hx = 35
    for z in (-a["pitch"] / 2, a["pitch"] / 2): ang -= Pos(hx, a["t"] / 2, z) * Rot(90, 0, 0) * Cylinder(a["hole"] / 2, 20)
    ang -= Pos(a["t"] / 2, 38 + hole_shift, 0) * Rot(0, 90, 0) * Cylinder(a["hole"] / 2, 20)
    inner = -w + to + tc + ti; grip = to + tc + ti + a["t"]
    head = extrude(RegularPolygon(10.4, 6), -7.5); bolt = head + Pos(0, 0, (grip + 15) / 2) * Cylinder(6, grip + 15); under = Rot(-90, 0, 0)     # axis along +y, head outside the wall
    flap = Box(WIN[2] + 40, 3, WIN[3] + 40, align=MIN); fx, fz = X + WIN[0] - 20, Z + WIN[1] - 20; fy = inner
    S = lambda n, d, sh, f, at, **k: Part(n, d, sh, f, at, fidelity="L2", **k)
    return Model("test-rig", [
        S("TH01-SHL-WLL-9001-A", "Test wall piece, outside skin", layer(to), "FIN-SKIN-WHITE", wall(0), material="skin", points=corner(to)),
        S("TH01-SHL-WLL-9002-A", "Test wall piece, foam core", layer(tc), "FIN-CORE-RAW", wall(to), material="core", points=corner(tc)),
        S("TH01-SHL-WLL-9003-A", "Test wall piece, inside skin", layer(ti), "FIN-SKIN-WHITE", wall(to + tc), material="skin", points=corner(ti)),
        S("TH01-CHA-FRM-9001-A", "Test angle bracket", ang, "FIN-ALU-MILL", [Location((X + x - hx, inner - dent, Z + z)) for x, z in AT], material="aluminium",
          points={"wall hole low": (hx, 0, -a["pitch"] / 2), "wall hole high": (hx, 0, a["pitch"] / 2), "leg hole": (0, 38, 0)}),
        S("TH01-CHA-FRM-9002-A", "Test bolt M12, nut and thread left out", bolt, "FIN-STEEL-ZINC", [Location((X + x, -w, Z + z)) * under for x, z in bolts], material="steel", points={"under head": (0, 0, 0)}),
        S("TH01-SHL-WIN-9001-A", "Test flap over the opening, hinged at the bottom", flap, "FIN-ALU-MILL", [Location((fx, fy, fz))], material="aluminium", points={"hinge left": (0, 0, 0), "hinge right": (WIN[2] + 40, 0, 0)},
          states={"home": [Location((fx, fy, fz)) * Rot(-90, 0, 0)]}, moves={"flap opening": ("travel", [[x] for x in swing(Location((fx, fy, fz)), (fx, fy, fz), (1, 0, 0), -90, 9)])}),
        S("TH01-SHL-WLL-9004-A", "Test screw, sits 40 mm deep in the foam", Pos(0, 0, 20) * Cylinder(3, 40), "FIN-STEEL-ZINC", [Location((X + x, -w + to, Z + 620)) * under for x in (200, 700)], material="steel", points={"head": (0, 0, 0)}),
        Part("TH01-PWR-INV-9001-A", "Test envelope of a bought box, heavy end down", Pos(0, 0, 60) * Box(200, 100, 120), "FIN-ALU-MILL", [Location((X + 450, inner + 420 - crate, Z + 10 + crate))], mass=5.0, mass_label="ASSUMED", cg=(0, 0, 20), fidelity="L1"),
    ], states=("travel", "home"), allow=[("TH01-SHL-WLL-9002-A", "TH01-SHL-WLL-9004-A", 2, 1130, 1132, "screw cuts its own way into the foam")], materials={k: dict(density=dict(value=d, label="ASSUMED")) for k, d in (("aluminium", 2700), ("steel", 7850))})
