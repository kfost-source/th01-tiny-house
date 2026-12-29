# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Fastenings for parts that hung in the air: battery gas pipes with clamps, packers of the boxes under the floor, the drinking tank's ties and beams, battens under the treads, frames, buffers and rails. Plan axes. PROVISIONAL, sizes chosen: cad/route/fastenings.yaml."""
from build123d import Location
from spec import Model
from models import openings, outside, places as holes
from models.ceiling_water import cube, one
from models.shapes import Group, box, group, rod
D = group("fastenings"); A0 = [(0, 0, 0)]; e = D["air"]; AL, PE = ("FIN-ALU-MILL", "aluminium"), ("FIN-QO-LID", "polyethylene")


def tube(b, t, axis):
    """Square tube in box b along x, y or z."""
    k = "xyz".index(axis) * 2; c = [v + (t if i % 2 == 0 else -t) for i, v in enumerate(b)]; c[k], c[k + 1] = b[k] - 1, b[k + 1] + 1; return cube(b) - cube(c)


def gas(g):
    q = D["gas"]; r, x, c, w = q["r"], q["x"], q["clamp"], q["kg"]; hollow = lambda a, long, ax: rod(r, long, a, ax) - rod(r - q["wall"], long + 2, tuple(v - (i == "xyz".index(ax)) for i, v in enumerate(a)), ax); top = 2640; long = top - q["low"]
    g.add("BAT-4301", "Gas pipe of a battery up the rear wall, outside", hollow((0, 0, 0), long, "z"), [(x, y, q["low"]) for y in q["y"]], "FIN-QO-ZINC", kg=w["riser"], label="ASSUMED"); y0, y1 = q["road"]["y"]; up = [(x, y, top + e) for y in q["y"]]
    g.add("BAT-4302", "Upper gas pipe of a battery: on the risers at home, along the rear wall on the road", hollow((0, 0, 0), y1 - y0, "z"), [Location((x, y0, z), (-90, 0, 0)) for z in q["road"]["z"]], "FIN-QO-ZINC", kg=w["upper"], label="ASSUMED", states={"home": up})
    t, W, f = c["t"], c["wide"], c["foot"]; wall = c["wall_x"] - x + e; ring = lambda ax: rod(r + t, W, (0, -W / 2, 0) if ax == "y" else (0, 0, -W / 2), ax) - rod(r + e, W + 2, (0, -W / 2 - 1, 0) if ax == "y" else (0, 0, -W / 2 - 1), ax)
    foot = cube([wall, -r + 9, -f, f, -W / 2, W / 2]) - rod(r + e, 99, (0, 0, -50)); g.add("BAT-4303", "Clamp that holds a gas riser to the rear wall", one(ring("z") + foot), [(x, y, z) for z in c["z"] for y in q["y"]], "FIN-QO-ZINC", kg=w["clamp"], label="ASSUMED")
    foot = cube([wall, -r + 9, -W / 2, W / 2, -f, f]) - rod(r + e, 99, (0, -50, 0), "y"); g.add("BAT-4304", "Clamp for an upper gas pipe on the road", one(ring("y") + foot), [(x, y, z) for z in q["road"]["z"] for y in c["y"]], "FIN-QO-ZINC", kg=w["clamp"], label="ASSUMED")


def house(g, p):
    q = D["boxes"]; lo, a, s, w = q["top"] + e, q["angle"] - e, q["skin"] - e, q["wide"]
    for i, k in enumerate(("sun", "far")):
        v = q[k]; y0, y1 = v["y"]; m = v["angle_to"]; rise = [m + .1, y1 - 5] if k == "sun" else [y0 + 5, m - .1]; g.add(f"STR-440{i + 1}", f"Packer between the floor and the {'low power box' if i == 0 else 'chemical box'} under it", one(cube([0, w, y0, y1, lo, a]) + cube([0, w, *rise, lo, s])), [(x, 0, 0) for x in v["x"]], *PE)
    q = D["tank"]; (tw, th), (s, t), (y0, y1), top = q["tie"], q["tube"], q["y"], q["under"] - e; h = s / 2; ys = (y0, y1)
    g.add("WAT-4401", "Tie across the floor under the drinking tank", box(tw, y1 - y0 + 90, th), [(x - tw / 2, y0 - 45, e) for x in q["ties"]], *AL); g.add("WAT-4402", "Post under the drinking tank", tube([-h, h, -h, h, 0, top - s - th - 2 * e], t, "z"), [(x, y, th + 1.5 * e) for x in q["ties"] for y in ys], *AL); b0, b1 = q["beam_x"]; g.add("WAT-4403", "Long beam under the drinking tank", tube([0, b1 - b0, -h, h, 0, s], t, "x"), [(b0, y, top - s) for y in ys], *AL)
    q = D["treads"]; w, h = q["batten"]; y0, y1 = q["walls"]
    for i, (x, z, back) in enumerate(q["rows"]): g.add(f"STP-441{i + 1}", "Batten under a tread", box(back - e - x - q["from"], w, h - e), [(x + q["from"], y0 + e, z - h), (x + q["from"], y1 - e - w, z - h)], "FIN-QO-OAK", "wood")
    q = D["heater"]; b = q["box"]; g.add("HOT-4401", "Rail between the water heater and the wall", box(q["x"][1] - q["x"][0], q["wall"] - b[3] - 2 * e, 30), [(q["x"][0], b[3] + e, z[0]) for z in q["z"]], *AL)
    q = D["bay"]; y0, y1 = q["y"]; x = q["x"]; g.add("LIN-4401", "Bracket between the power bay's housing and the wall", tube([0, x[0][1] - x[0][0], 0, y1 - y0 - 2 * e, 0, q["z"][0][1] - q["z"][0][0]], 2, "y"), [(u[0], y0 + e, z[0]) for u in x for z in q["z"]], *AL)
    q = D["buffers"]
    for i, k in enumerate("xy"): g.add(f"LIN-441{i + 1}", "Rubber buffer behind a front or door", rod(q["r"], q["long"] - 2 * e, axis=k), [tuple(v + (e if "xyz"[j] == k else 0) for j, v in enumerate(a[:3])) for a in q["at"] if a[3] == k], "FIN-QO-SEAL", "rubber")
    q = D["drawers"]; x0, x1 = q["x"]
    for i, (y0, y1, z) in enumerate(q["rows"]): g.add(f"KIT-440{i + 1}", "Inner rail of a drawer slide", box(q["t"] - 2 * e, y1 - y0, q["high"]), [(x0 - q["t"] + e, y0, z), (x1 + e, y0, z)], "FIN-QO-ZINC", kg=.02, label="ASSUMED")
    q = D["fans"]; x0, x1 = q["x"]; y0, y1 = q["y"]; g.add("HPM-4401", "Rail that holds the three garden fans in their box", box(x1 - x0, y1 - y0, q["z"][0][1] - q["z"][0][0] - 2 * e), [(x0, y0, z[0] + e) for z in q["z"]], *PE)
    q = D["sheet"]; g.add("SHW-4401", "Strip behind the shower's wall sheet, step side", box(q["x"][1] - q["x"][0] - 2 * e, q["y"][0][1] - q["y"][0][0], q["z"][1] - q["z"][0]), [(q["x"][0] + e, y[0], q["z"][0]) for y in q["y"]], "FIN-QO-LINER", kg=.08, label="ASSUMED")
    q = D["pressure_tank"]; g.add("FRS-4401", "Rubber pad between the pressure tank and the sun wall", box(q["x"][1] - q["x"][0], q["y"][1] - q["y"][0] - 2 * e, q["z"][0][1] - q["z"][0][0]), [(q["x"][0], q["y"][0] + e, z[0]) for z in q["z"]], "FIN-QO-SEAL", "rubber")
    H, _, _ = holes.openings(openings.D); v = H["garden window"]; (u0, u1), (z0, z1) = v["u"], v["v"]; x = openings.D["bought"]; T = 137; b = T - x["room_side"]; f = x["fit"]
    g.add("WIN-4401", "Foam and packers round the garden window's frame", openings.ring(u1 - u0, z1 - z0, e, f - e, b - x["deep"] + 8, b - 2), [(u0, -T, z0)], "FIN-QO-SEAL", kg=.12, label="ASSUMED")
    H, body, _ = holes.openings(outside.D); v = H["bay hatch"]; (u0, u1), (z0, z1) = v["u"], v["v"]; q, o = D["hatch"], outside.D["hatch"]; front = o["t"] + o["seal"] + .1 + e; W = u1 - u0; Z = z1 - z0; n, t = q["inner"], q["t"]
    g.add("DOR-4401", "Frame in the bay hatch's opening for its rubber", one(openings.ring(W, Z, e, n, front, front + t) + openings.ring(W, Z, e, t, front, front + q["deep"])), [Location_((u1, body["width"] + T, z0))], "FIN-GFRP-GREY", "glass_fibre_profile")


def Location_(at): return Location(at, (0, 0, 180))


def model(p):
    K = {s: Group(s) for s in ("PWR", "INT", "WAT", "CLI", "BTH", "SHL")}; gas(K["PWR"]); allg = Group("INT"); house(allg, p); own = {"WAT": "WAT-WST", "HOT": "WAT-HOT", "FRS": "WAT-FRS", "HPM": "CLI-HPM", "SHW": "BTH-SHW", "WIN": "SHL-WIN", "DOR": "SHL-DOR"}
    for q in allg.parts:
        k = q.number[9:12]
        if k in own: q.number = q.number.replace(f"INT-{k}", own[k])
    return Model("fastenings", K["PWR"].parts + allg.parts, ("travel", "home"))
