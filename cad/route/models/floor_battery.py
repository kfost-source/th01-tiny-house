# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Battery under the floor with its steel frame, fire floor, guard and gas pipes (DEC-055), in the plan's x and y and heights over the road. Sizes: cad/route/floor_battery.yaml

Not drawn: bolts, welds, ribs, shims, catching shelves, flanges, bellows, clamps, cables, fuses, slots of the guard, risers. The batteries are our own outline, not a maker's file.
"""
import yaml
from build123d import Align, Box, Circle, Location, Plane, Polyline, Pos, Transition, sweep
from spec import HERE, Model, Part, corner
MIN = (Align.MIN,) * 3
D = yaml.safe_load((HERE / "floor_battery.yaml").read_text(encoding="utf-8"))


def box(x, y, z): return Pos(x[0], y[0], z[0]) * Box(x[1] - x[0], y[1] - y[0], z[1] - z[0], align=MIN)
def hollow(x, y, z, t, axis):
    q = [list(x), list(y), list(z)]; return box(*q) - box(*[[v[0] - 1, v[1] + 1] if i == axis else [v[0] + t, v[1] - t] for i, v in enumerate(q)])


def run(points, r):
    """Round bar along the points, mitred at the bends."""
    path = Polyline(*points); d = [q - p for p, q in zip(*points[:2])]; return sweep(Plane(points[0], z_dir=d) * Circle(r), path=path, transition=Transition.RIGHT)


def pipe_points(i):
    q = D["pipes"]; *k, (_, low), (x1, z1) = q["x_z"]; t = q["turn"][i]; return [(x, q["y"][i], h) for x, h in k] + [(t, q["y"][i], low), (t, q["under_bar_y"][i], low), (x1, q["under_bar_y"][i], z1)]      # lowest at the turn


def model(p=None):
    parts = []; y0, y1 = D["rails_y"]; steel = dict(finish="FIN-STEEL-ZINC", material="steel")
    def add(n, name, shape, at=((0, 0, 0),), **k): parts.append(Part(f"TH01-PWR-BAT-{n}-A", name, shape, k.pop("finish"), [Location(a) for a in at], points={"corner": k.pop("point", None) or corner(shape)}, **k))
    b = D["battery"]; add(1001, "Battery MG RS230 11.8 kWh, our outline", box([0, b["x"][1] - b["x"][0]], [0, b["y"][0][1] - b["y"][0][0]], [0, b["z"][1] - b["z"][0]]), [(b["x"][0], y[0], b["z"][0]) for y in b["y"]], finish="FIN-SPACE-POWER", mass=b["kg"], mass_label="SOURCED", fidelity="L1")
    c = D["cross_tubes"]; s = c["size"]; add(1002, "Cross tube from rail to rail", hollow([0, s], [0, y1 - y0], [0, s], c["wall"], 1), [(x, y0, c["z"]) for x in c["x"]], **steel)
    c = D["side_beams"]; add(1003, "Side beam", hollow([0, c["x"][1] - c["x"][0]], [0, c["wide"]], [0, c["z"][1] - c["z"][0]], c["wall"], 0), [(c["x"][0], y, c["z"][0]) for y in c["y"]], **steel)
    c = D["crossbars"]; add(1004, "Crossbar behind the end plate", hollow([0, c["wide"]], [0, c["y"][1] - c["y"][0]], [0, c["z"][1] - c["z"][0]], c["wall"], 1), [(x, c["y"][0], c["z"][0]) for x in c["x"]], **steel)
    e = D["end_plates"]; plate = lambda x: box([x, x + e["t"]], e["y"], e["z"]); f, r = (plate(x) for x in e["x"]); q = D["pipes"]; o = e["outlet"] / 2
    for y, m in zip(b["y"], q["y"]): f -= box([0, 9999], [y[0] + 40, y[1] - 40], e["plugs_z"]); r -= box([0, 9999], [m - o, m + o], [q["x_z"][0][1] - o, q["x_z"][0][1] + o])
    add(1005, "End plate at the plugs", f, **steel); add(1006, "End plate at the gas outlets", r, **steel)
    c = D["fire_floor"]; add(1007, "Fire floor, steel and board as one block", box(c["x"], [y0, y1], c["z"]), finish="FIN-SPACE-POWER", mass=c["kg"], mass_label="ASSUMED", fidelity="L1"); c = D["guard"]; add(1008, "Guard under the batteries, slots not drawn", box(c["x"], c["y"], c["z"]), finish="FIN-SPACE-POWER", mass=c["kg"], mass_label="ASSUMED", fidelity="L1")
    a = D["rail_angles"]; c = D["cross_tubes"]; l = Box(a["t"], a["long"], a["tall"], align=MIN) + Box(a["leg"], a["t"], a["tall"], align=MIN); at = []      # corner at the rail's web, long leg along the tube's side
    web = 1073 - 750
    for x in c["x"]:
        at += [Location((x + s, web, c["z"])), Location((x, 2146 - web, c["z"]), (0, 0, 180))]
    parts.append(Part("TH01-PWR-BAT-1009-A", "Steel angle at the rail, side one", l, "FIN-STEEL-ZINC", at, material="steel", points={"corner": corner(l)})); m = l.mirror(Plane.YZ)
    parts.append(Part("TH01-PWR-BAT-1010-A", "Steel angle at the rail, side two", m, "FIN-STEEL-ZINC", [w for x in c["x"] for w in (Location((x, web, c["z"])), Location((x + s, 2146 - web, c["z"]), (0, 0, 180)))], material="steel", points={"corner": corner(m)}))
    for i in (0, 1): add(1011 + i, f"Gas pipe of battery {i + 1}, under the floor", run(pipe_points(i), q["od"] / 2) - run(pipe_points(i), q["od"] / 2 - q["wall"]), point=pipe_points(i)[0], **steel)
    return Model("floor_battery", parts)
