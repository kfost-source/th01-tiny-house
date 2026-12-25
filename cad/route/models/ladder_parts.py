# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Wall plates, grab bars and post for the escape ladders, in the plan's axes. Sizes: cad/route/ladder_parts.yaml. Weights: python cad/route/compare.py ladder_parts

Left out, because no size is agreed: slots and inserts of the plates, brackets of the bars, sockets of the post. The plates lie flush in the wall's outside skin, which needs a recess for them.
"""
import yaml
from build123d import Align, Box, Cylinder, Location, Pos, Rot
from spec import HERE, Model, Part
from models import places
D = yaml.safe_load((HERE / "ladder_parts.yaml").read_text(encoding="utf-8")); UP = (Align.CENTER, Align.CENTER, Align.MIN)


def pipe(q): h = q["z"][1] - q["z"][0]; return Cylinder(q["od"] / 2, h, align=UP) - Pos(0, 0, -1) * Cylinder(q["od"] / 2 - q["wall"], h + 2, align=UP)


def model(p):
    H, body, _ = places.openings(D); sh = lambda k: p["shell"][k]["value"]; T = sh("wall_skin_outside") + sh("wall_core") + sh("wall_skin_inside"); W = body["width"]; q, b, m = D["plate"], D["bar"], D["post"]; plates, bars, posts = {k: [] for k in D["plates"]}, [], []
    for n, o in H.items():
        s = 1 if o["side"] == "sun" else -1; out, room = (-T, 0) if s == 1 else (W + T, W); (u0, u1), z = o["u"], o["v"][0]; turn = (0, 0, 0 if s == 1 else 180)      # rear edge: the larger x; the hinges are at the front
        x = u1 + q["from_rear_edge"]; k = n.split()[0]; plates[k] += [Location((c, out, z - D["plates"][k]["below"]), turn) for c in (x - q["apart"], x)]
        bars += [Location((c, room + s * b["off_wall"], z + b["z"][0])) for c in (u0 - b["beside"], u1 + b["beside"])]
        if n == D["sunk"]["window"]: bars[-1] = Location((*D["sunk"]["bar"], z + b["z"][0]))
        posts.append(Location((u1 + m["beside"], out - s * m["off_wall"], z + m["z"][0])))
    parts = []
    for k, c in D["plates"].items():
        shape = Box(c["wide"], c["t"], c["high"], align=(Align.CENTER, Align.MIN, Align.CENTER))
        for z, count in ((1, c["upper"]), (-1, c["lower"])):
            for i in range(count): shape -= Pos((i / (count - 1) - .5) * q["across"], c["t"] / 2, z * c["rows"] / 2) * Rot(90, 0, 0) * Cylinder(q["hole"] / 2, c["t"] + 2)
        parts.append(Part(f"TH01-SHL-WIN-{c['number']}-A", f"Wall plate for the {k} ladder's hook, slot not drawn", shape, "FIN-STEEL-ZINC", plates[k], material="steel", points={"corner": (-c["wide"] / 2, 0, -c["high"] / 2)}))
    k, t = D["sunk"], D["sunk"]["t"]; v = [k["slot"][c] for c in "xyz"]; a = k["wall_to_x"]; cut = lambda x, e: Pos(x[0], v[1][0] - e, v[2][0] - e) * Box(x[1] - x[0], v[1][1] - v[1][0] + 2 * e, v[2][1] - v[2][0] + 2 * e, align=(Align.MIN,) * 3); g = Pos(-a, -v[1][0] + t, -v[2][0] + t) * (cut((a, v[0][1] + t), t) - cut((a - 1, v[0][1]), 0))
    parts.append(Part("TH01-SHL-WIN-2305-A", "Closed box behind the sunk grab bar", g, "FIN-ALU-MILL", [Location((a, v[1][0] - t, v[2][0] - t))], material="aluminium", points={"corner": (0, 0, 0)}))
    return Model("ladder_parts", parts + [
        Part("TH01-SHL-WIN-2302-A", "Grab bar inside, brackets not drawn", pipe(b), "FIN-ALU-MILL", bars, material="aluminium", points={"foot": (0, 0, 0)}),
        Part("TH01-SHL-WIN-2303-A", "Post beside the window, set up on arrival", pipe(m), "FIN-ALU-MILL", [None] * len(posts), material="aluminium", points={"foot": (0, 0, 0)}, states={"home": posts})], ("travel", "home"))
