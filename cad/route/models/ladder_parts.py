# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Wall plates, grab bars and post for the escape ladders, in the plan's axes. Sizes: cad/route/ladder_parts.yaml. Weights: python cad/route/compare.py ladder_parts

Left out, because no size is agreed: slots and inserts of the plates, screws, caps over the metal. The plates lie flush in the wall's outside skin, which needs a recess for them.
"""
import yaml
from build123d import Align, Box, Cylinder, Location, Pos, Rot
from spec import HERE, Model, Part
from models import places
D = yaml.safe_load((HERE / "ladder_parts.yaml").read_text(encoding="utf-8")); UP = (Align.CENTER, Align.CENTER, Align.MIN)


def pipe(q): h = q["z"][1] - q["z"][0]; return Cylinder(q["od"] / 2, h, align=UP) - Pos(0, 0, -1) * Cylinder(q["od"] / 2 - q["wall"], h + 2, align=UP)


def model(p):
    H, body, _ = places.openings(D); sh = lambda k: p["shell"][k]["value"]; T = sh("wall_skin_outside") + sh("wall_core") + sh("wall_skin_inside"); W = body["width"]; q, b, m = D["plate"], D["bar"], D["post"]; plates, bars, posts, holders, sockets = {k: [] for k in D["plates"]}, [], [], [], []
    for n, o in H.items():
        s = 1 if o["side"] == "sun" else -1; out, room = (-T, 0) if s == 1 else (W + T, W); (u0, u1), z = o["u"], o["v"][0]; turn = (0, 0, 0 if s == 1 else 180)      # rear edge: the larger x; the hinges are at the front
        x = u1 + q["from_rear_edge"]; k = n.split()[0]; plates[k] += [Location((c, out, z - D["plates"][k]["below"]), turn) for c in (x - q["apart"], x)]
        bars += [Location((c, room + s * b["off_wall"], z + b["z"][0])) for e, c in (("front", u0 - b["beside"]), ("rear", u1 + b["beside"])) if D["no_bar"].get(n) != e]; holders += [] if n == D["sunk"]["window"] else [Location((c, room, z + b["z"][0] + v), (0, 0, 0 if s == 1 else 180)) for c in (u0 - b["beside"], u1 + b["beside"]) for v in D["bracket"]["at"]]
        if n == D["sunk"]["window"]: bars.pop()      # sunk into the bath wall, below
        sockets += [Location((u1 + m["beside"], out, z + v), (0, 0, 180 if s == 1 else 0)) for v in D["socket"]["z"]]      # own y points away from the house
        posts.append(Location((u1 + m["beside"], out - s * m["off_wall"], z + m["z"][0])))
    parts = []
    for k, c in D["plates"].items():
        shape = Box(c["wide"], c["t"], c["high"], align=(Align.CENTER, Align.MIN, Align.CENTER))
        for z, count in ((1, c["upper"]), (-1, c["lower"])):
            for i in range(count): shape -= Pos((i / (count - 1) - .5) * q["across"], c["t"] / 2, z * c["rows"] / 2) * Rot(90, 0, 0) * Cylinder(q["hole"] / 2, c["t"] + 2)
        parts.append(Part(f"TH01-SHL-WIN-{c['number']}-A", f"Wall plate for the {k} ladder's hook, slot not drawn", shape, "FIN-STEEL-ZINC", plates[k], material="steel", points={"corner": (-c["wide"] / 2, 0, -c["high"] / 2)}))
    k, t = D["sunk"], D["sunk"]["t"]; v = [k["slot"][c] for c in "xyz"]; a = k["wall_to_x"]; cut = lambda x, e: Pos(x[0], v[1][0] - e, v[2][0] - e) * Box(x[1] - x[0], v[1][1] - v[1][0] + 2 * e, v[2][1] - v[2][0] + 2 * e, align=(Align.MIN,) * 3); g = Pos(-a, -v[1][0] + t, -v[2][0] + t) * (cut((a, v[0][1] + t), t) - cut((a - 1, v[0][1]), 0))
    parts.append(Part("TH01-SHL-WIN-2305-A", "Closed box behind the sunk grab bar", g, "FIN-ALU-MILL", [Location((a, v[1][0] - t, v[2][0] - t))], material="aluminium", points={"corner": (0, 0, 0)}))
    k = D["bracket"]; w, h, t = k["plate"]; out = b["off_wall"]; hold = Pos(0, t / 2, 0) * Box(w, t, h) + Pos(0, out / 2, 0) * Rot(90, 0, 0) * Cylinder(k["stem"] / 2, out) - Cylinder(b["od"] / 2 + .05, 90).moved(Location((0, out, 0)))
    for x in (-1, 1):
        for z in (-1, 1): hold -= Pos(x * (w / 2 - 9), 0, z * (h / 2 - 9)) * Rot(90, 0, 0) * Cylinder(k["hole"] / 2, 40)
    parts.append(Part("TH01-SHL-WIN-2308-A", "Bracket of a grab bar, on the wall", max(hold.solids(), key=lambda v: v.volume), "FIN-ALU-MILL", holders, material="aluminium", points={"corner": (-w / 2, 0, -h / 2)}))
    k = D["sunk"]; (z0, z1), (a0, a1) = k["slot"]["z"], k["bar_z"]; h = a0 - z0
    if abs(z1 - a1 - h) > .01: raise SystemExit("the sunk bar stands off the middle of its slot")
    parts.append(Part("TH01-SHL-WIN-2309-A", "End piece that holds the sunk grab bar in its slot", Cylinder(b["od"] / 2, h, align=UP), "FIN-ALU-MILL", [Location((*k["bar"], z)) for z in (z0, a1)], material="aluminium", points={"foot": (0, 0, 0)})); parts.append(Part("TH01-SHL-WIN-2310-A", "Grab bar sunk into the bath wall", pipe({**b, "z": k["bar_z"]}), "FIN-ALU-MILL", [Location((*k["bar"], a0))], material="aluminium", points={"foot": (0, 0, 0)}))
    q_ = D["socket"]; w, h, t = q_["plate"]; ro, rh = q_["ring"]; aw, ah = q_["arm"]; far = m["off_wall"]; GF = dict(finish="FIN-GFRP-GREY", material="glass_fibre_profile"); plate = Pos(0, t / 2 + .05, 0) * Box(w, t, h); arm = Pos(0, (t + .1 + far) / 2, 0) * Box(aw, far - t - .1, ah) + Pos(0, far, 0) * Cylinder(ro / 2, rh) - Pos(0, far, 0) * Cylinder(m["od"] / 2 + .1, rh + 2)
    parts.append(Part("TH01-SHL-WIN-2306-A", "Plate on the wall for a socket of the ladder's post", plate, at=sockets, points={"corner": (-w / 2, .05, -h / 2)}, **GF)); parts.append(Part("TH01-SHL-WIN-2307-A", "Socket of the ladder's post, set up on arrival", arm, at=[None] * len(sockets), points={"corner": (-aw / 2, t + .1, -ah / 2)}, states={"home": sockets}, **GF))
    return Model("ladder_parts", parts + [
        Part("TH01-SHL-WIN-2302-A", "Grab bar inside", pipe(b), "FIN-ALU-MILL", bars, material="aluminium", points={"foot": (0, 0, 0)}),
        Part("TH01-SHL-WIN-2303-A", "Post beside the window, set up on arrival", pipe(m), "FIN-GFRP-GREY", [None] * len(posts), material="glass_fibre_profile", points={"foot": (0, 0, 0)}, states={"home": posts})], ("travel", "home"))
