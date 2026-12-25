# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Lids, net pots, plant lamps, water pipes, strings and growing slabs of the garden, in the plan's axes. Sizes: cad/route/garden_fittings.yaml.

Takes the place of the lamp outline GRW-LED-3301 of the rack. The plants themselves are only a picture: dress.py grows them in Blender, in the pots drawn here.
"""
from build123d import Cone, Location, Pos, Rot
from spec import Model
from models.shapes import MID, Group, at_z, box, group, pipe, places, rod, rounded, soft
D = group("garden_fittings")


def spots(B=None):
    """Where pots stand: {"trays" | "high" | "low": [(x, y, z of the lid's top)]}. dress.py asks for the same list."""
    B = B or places(D)[0]; R = D["rack"]; out = {}
    for k, name in (("trays", "root trays, vines above"), ("high", "stacked shelves"), ("low", "low shelves")):
        q, b = R[k], B[name]; g = D["pots"]["trays" if k == "trays" else "shelf"]["grid"]; W = q["deep"]
        if k == "trays": pans = [(b[0] + q["first"] + i * q["step"], q["y"], q["z"]) for i in range(q["n"])]
        else: pans = [(b[0] + (q["length"] - q["along"]) / 2, 0 if k == "high" else b[3] - W, z) for z in q["z"]]
        c = [q["short"] if k == "trays" and i == 0 else 0 for i in range(len(pans))]      # the first tray starts later
        out[k] = [[(x + s, y, z + q["rim"]), [(x + s + (q["along"] - s) * (i + .5) / g[0], y + W * (j + .5) / g[1], z + q["rim"] + D["lid"]["t"]) for i in range(g[0]) for j in range(g[1])]] for (x, y, z), s in zip(pans, c)]
    return out


def pot(d, deep, wall, lip, slots):
    s = Pos(0, 0, -deep) * Cone(d / 2 * .72, d / 2 - 1, deep, align=MID); s -= Pos(0, 0, -deep + wall) * Cone(d / 2 * .72 - wall, d / 2 - 1 - wall, deep, align=MID); s += rod(d / 2 + lip, 1.5) - rod(d / 2 - 1 - wall, 1.5)
    for i in range(slots // 2): s -= Rot(0, 0, 180 * i / (slots // 2)) * box(d + 4, 4, deep * .55, (-d / 2 - 2, -2, -deep * .85))
    return s


def model(p):
    B, _ = places(D); R = D["rack"]; g = Group("GRW"); S = spots(B); li = D["lid"]; P = D["pot"]; a = B["root trays, vines above"][0]
    drop = lambda i: (R["trays"]["first"] + i * R["trays"]["step"] + 60, D["supply"]["y"])
    for n, k, name, which in ((3401, "trays", "root trays", slice(1, None)), (3404, "trays", "leaf tray", slice(0, 1)), (3402, "high", "high shelves", slice(None)), (3403, "low", "low shelves", slice(None))):
        q = R[k]; cut = R["trays"]["short"] if n == 3404 else 0; own = S[k][which]; c = D["pots"]["trays" if k == "trays" else "shelf"]; e = li["inset"]; o, pots = own[0]; lid = rounded(q["along"] - cut - 2 * e, q["deep"] - 2 * e, li["t"], 8)
        for x, y, _z in pots: lid -= rod(c["d"] / 2, li["t"] + 2, (x - o[0] - e, y - o[1] - e, -1))
        if k == "trays": lid -= rod(D["supply"]["drop"] / 2 + 2, li["t"] + 2, (60 - cut - e, D["supply"]["y"] - o[1] - e, -1))
        g.add(f"SHV-{n}", f"Lid with holes for the pots, {name}", lid, [(x + e, y + e, z) for (x, y, z), _q in own], "FIN-QO-LID", "polyethylene")
    for n, ks, c in ((3411, ("trays",), D["pots"]["trays"]), (3412, ("high", "low"), D["pots"]["shelf"])):
        g.add(f"SHV-{n}", f"Net pot {c['d']} mm", pot(c["d"], c["deep"], P["wall"], P["lip"], P["slots"]), [t for k in ks for _o, q in S[k] for t in q], "FIN-QO-PIPEDARK", "polyethylene", points={"middle of the rim": (0, 0, 0)})

    # lamps: a finned aluminium bar with a clear strip below and two closed ends
    L, W, H = D["lamp"]["size"]; body = box(L - 6, W, H - 6, (3, 0, 6)) - box(L, W - 8, 8, (0, 4, 4))
    for i in range(3): body -= box(L, 4, 12, (0, 4 + i * 9, H - 11))
    s = R["tube"]; F = R["front"]; l0 = a + s + 60; lamps = [(l0 + (R["trays"]["length"] - 2 * s - 120 - L) * (i % 2), F - s - (i // 2 + 1) * (W + 20), z - H) for z in R["lamp_rails"] for i in range(R["lamps_on_rail"])]      # as in garden_rack.py
    for k, name in (("high", "stacked shelves"), ("low", "low shelves")):
        q = R[k]; x0 = B[name][0]; y0 = 0 if k == "high" else B[name][3] - q["deep"]; lamps += [(x0 + (q["length"] - L) / 2, y0 + q["deep"] * f - W / 2, z + q["lamp_up"]) for z in q["z"] for f in (1 / 3, 2 / 3)]
    g.add("LED-3401", "Plant lamp 27 W, aluminium body with cooling fins", body, lamps, "FIN-QO-DARK", kg=D["lamp"]["kg"] - .06, label="ASSUMED")
    g.add("LED-3402", "Clear strip of the plant lamp", soft(box(L - 6, W - 9, 5.8), 2, lambda e: at_z(0)(e) and e.length > 50), [(x + 3, y + 4.5, z + 6) for x, y, z in lamps], "FIN-QO-LAMPGROW", "polycarbonate"); g.add("LED-3403", "End cap of the plant lamp", box(3, W, H), [(x + d, y, z) for x, y, z in lamps for d in (0, L - 3)], "FIN-QO-PIPEDARK", "polyethylene")

    # water: one supply along the wall with a drop into each tray, one drain below the trays
    v = D["supply"]; x0, x1 = a + 32, a + R["trays"]["first"] + R["trays"]["n"] * R["trays"]["step"] - 45; sup = rod(v["d"] / 2, x1 - x0, axis="x")
    for i in range(R["trays"]["n"]): X = a + drop(i)[0] - x0; sup += rod(v["drop"] / 2, v["z"] - S["trays"][0][0][2] + 12, (X, 0, S["trays"][0][0][2] - 12 - v["z"])) + rod(v["d"] / 2 + 3, 26, (X - 13, 0, 0), "x")
    g.add("SUN-3411", "Water supply pipe with a drop into each tray", sup, [(x0, v["y"], v["z"])], "FIN-QO-PIPE", kg=.35, label="ASSUMED", points={"start": (0, 0, 0)})
    v = D["drain"]; t = R["trays"]; X0 = a + 40; X1 = a + t["first"] + t["n"] * t["step"] - 40; dr = rod(v["d"] / 2, X1 - X0, axis="x")
    for i in range(t["n"]): X = a + t["first"] + i * t["step"] + t["along"] / 2 - X0; dr += rod(v["stub"] / 2, t["z"] - v["z"] - .1, (X, 0, 0)) + rod(v["d"] / 2 + 1.5, 40, (X - 20, 0, 0), "x")
    g.add("SUN-3412", "Drain pipe under the trays", dr, [(X0, v["y"], v["z"])], "FIN-QO-PIPE", kg=.4, label="ASSUMED", points={"start": (0, 0, 0)})

    # vines: growing slabs in the gutter and a string for each plant up to the top rail
    u = R["gutter"]; l, w, h = D["slab"]["size"]; n = D["slab"]["n"]; gap = (u["length"] - n * l) / (n + 1); g.add("SUN-3413", "Growing slab for the vines", soft(rounded(l, w, h, 12), 6, at_z(h)), [(a + u["from"] + gap + i * (l + gap), u["y"] + 12, u["z"] + u["floor"]) for i in range(n)], "FIN-QO-LINER", kg=D["slab"]["kg"], label="ASSUMED")
    z0 = u["z"] + u["floor"] + h; c = D["string"]; y0, y1, Z = u["y"] + 70, R["top_rail"]["y"] + 1.5, R["top_rail"]["z"]; st = pipe([(0, 0, 0), (0, y1 - y0, Z - z0)], c["d"])
    g.add("SUN-3414", "String for a vine", st, [(a + u["from"] + (i + .5) * u["length"] / c["n"], y0, z0 + .2) for i in range(c["n"])], "FIN-QO-STRING", "polyethylene", points={"foot": (0, 0, 0)})
    return Model("garden_fittings", g.parts, ("travel", "home"))
