# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Clay, wet mats, loose trays, hold-down bars, plant lamps, strings and growing slabs of the garden, in the plan's axes. Sizes: cad/route/garden_fittings.yaml.

Takes the place of the lamp outline GRW-LED-3301 of the rack. The plants themselves are only a picture: dress.py grows them in Blender, at the places that spots() names.
"""
from spec import Model
from build123d import Location
from models.shapes import Group, at_z, box, group, pipe, places, rod, rounded, soft, tilted, tray
D = group("garden_fittings")


def pans(B):
    """{"trays" | "high" | "low": [(x, y, z, along, deep)]}: low corners of the rack's level pans. The leaf tray starts later than the rack; the tilted root tray is root()."""
    R = D["rack"]; t = R["trays"]; a = B["root trays, vines above"][0]; out = {"trays": []}
    out["trays"].append((a + t["first"] + t["short"], t["y"], t["z"], t["along"] - t["short"], t["deep"]))
    for k, name in (("high", "stacked shelves"), ("low", "low shelves")):
        q, b = R[k], B[name]; out[k] = [(b[0] + (q["length"] - q["along"]) / 2, 0 if k == "high" else b[3] - q["deep"], z, q["along"], q["deep"]) for z in q["z"]]
    return out


def bed(): return D["sheet"]["pan"] + D["sheet"]["liner"]      # height of a pan's inside above its underside


def root():
    """The tilted root tray: (its place, length, depth, low corners of its four baskets in its own axes)."""
    q = D["rack"]["root_tray"]; l, w = (q[k][1] - q[k][0] for k in "xy"); a, b = D["clay"]["basket"][:2]; e = bed(); g, h = (l - 2 * e - 2 * a) / 3, (w - 2 * e - 2 * b) / 3
    return tilted(q), l, w, [(e + g + i * (a + g), e + h + j * (b + h), e + .3) for i in (0, 1) for j in (0, 1)]


def loose(x, y, z, along, deep):
    """Low corners of the four loose trays in a high pan: two rows, their closed ends meet in the middle."""
    l, w, _h = D["loose"]["size"]; m = x + along / 2; g = (deep - 2 * w) / 3; return [(m - l - 1 if i == 0 else m + 1, y + g + j * (w + g), z + bed()) for i in (0, 1) for j in (0, 1)]


def spots(B=None):
    """Where plants stand: {"trays" | "high" | "low": [((x, y, z), [(x, y, z of what they root in)])]}, one entry for each pan. dress.py asks for the same list."""
    G, m = D["grid"], D["mat"]["t"]; P = pans(B or places(D)[0]); out = {}
    grid = lambda x, y, z, l, w, g: [(x + l * (i + .5) / g[0], y + w * (j + .5) / g[1], z) for i in range(g[0]) for j in range(g[1])]
    out["trays"] = [((x, y, z), grid(x, y, z + bed() + m, l, w, G["leaf"])) for x, y, z, l, w in P["trays"]]; on, _, _, four = root(); a, b, _, t = D["clay"]["basket"]; to = lambda v: tuple((on * Location(v)).position)
    out["trays"] += [(to((x + t, y + t, h := z + t + D["clay"]["deep"])), [to(v) for v in grid(x, y, h, a, b, G["root"])]) for x, y, z in four]      # one entry for each basket of the tilted tray
    out["high"] = [((x, y, z), [q for a, b, c in loose(x, y, z, l, w) for q in grid(a, b, c + D["loose"]["t"] + m, *D["loose"]["size"][:2], G["loose"])]) for x, y, z, l, w in P["high"]]
    out["low"] = [((x, y, z), grid(x, y, z + bed() + m, l, w, G["low"])) for x, y, z, l, w in P["low"]]; return out


def model(p):
    B, _ = places(D); R = D["rack"]; g = Group("GRW"); P = pans(B); s = R["tube"]; wall = bed(); M = D["mat"]
    # ---- what the plants root in
    c = D["clay"]; on, rl, rw, four = root(); a, b, h, t = c["basket"]; q = R["root_tray"]; free = lambda i, z0: [rod(r, 200, (x - q["x"][0] - four[i][0], y - q["y"][0] - four[i][1], -60)) for x, y, r in c["outlets"]]
    whole, clay = tray(a, b, h, t, 10), rounded(a - 2 * t - .4, b - 2 * t - .4, c["deep"], 8); at = [on * Location(v) for v in four]; inside = Location((t + .2, t + .2, t))
    for num, name, k in ((1, "", (0, 2, 3)), (3, ", open over the two outlets", (1,))):
        net, fill = whole, clay.moved(inside)
        if num == 3: net, fill = (v - free(1, 0) for v in (net, fill))
        g.add(f"SUN-340{num}", f"Wet clay pebbles with roots{name}", fill, [at[i] for i in k], "FIN-QO-CLAY", kg=c["kg"], label="ASSUMED"); g.add(f"SUN-340{num + 1}", f"Basket for the clay, mesh drawn as a closed box{name}", net, [at[i] for i in k], "FIN-QO-PIPEDARK", kg=c["basket_kg"], label="ASSUMED")
    e = wall + M["gap"]; mat = lambda n, name, l, w, at: g.add(n, name, rounded(l, w, M["t"], 5), at, "FIN-QO-FELT", kg=round(l * w * 1e-6 * M["kg_m2"], 2), label="ASSUMED")
    x, y, z, l, w = P["trays"][0]; mat("SHV-3401", "Wet growing mat, leaf tray", l - 2 * e, w - 2 * e, [(x + e, y + e, z + wall)])
    x, y, z, l, w = P["low"][0]; mat("SHV-3402", "Wet growing mat, low shelves", l - 2 * e, w - 2 * e, [(q[0] + e, q[1] + e, q[2] + wall) for q in P["low"]])
    L = D["loose"]; l, w, h = L["size"]; t = L["t"]; four = [q for v in P["high"] for q in loose(*v)]
    for n, left, name in ((3403, True, "toward the entrance"), (3404, False, "toward the rear")):
        cut = box(l - t + 1, w - 2 * t, h, (-1 if left else t, t, t))
        g.add(f"SHV-{n}", f"Loose tray, open end {name}", box(l, w, h) - cut, [q for i, q in enumerate(four) if (i % 4 < 2) == left], "FIN-QO-LINER", kg=L["kg"], label="ASSUMED")
    ml, mw = l - t - 2 * M["gap"], w - 2 * t - 2 * M["gap"]; mat("SHV-3405", "Wet growing mat, loose tray", ml, mw, [(q[0] + (M["gap"] if i % 4 < 2 else t + M["gap"]), q[1] + t + M["gap"], q[2] + t) for i, q in enumerate(four)])
    # ---- two bars over each pan, a hand screw at each end
    bw, bt = D["bar"]["size"]; n = D["bar"]["n"]; k = D["bar"]["knob"]
    for num, name, some, rim in ((3411, "leaf tray", P["trays"][:1], R["trays"]["rim"]), (3413, "high shelf", P["high"], R["high"]["rim"]), (3414, "low shelves", P["low"], R["low"]["rim"])):
        l, w = some[0][3:]; g.add(f"SHV-{num}", f"Bar that holds the plants down, {name}", soft(box(l, bw, bt), 4, lambda e: abs((e @ 1 - e @ 0).Z) > bt * .9), [(q[0], q[1] + w * (.25 + .5 * i) - bw / 2, q[2] + rim) for q in some for i in range(n)], "FIN-QO-ALU", "aluminium")
    g.add("SHV-3412", "Bar that holds the plants down, root tray", soft(box(rl, bw, bt), 4, lambda e: abs((e @ 1 - e @ 0).Z) > bt * .9), root_bars := [on * Location((0, rw * (.25 + .5 * i) - bw / 2, q["rim"])) for i in range(n)], "FIN-QO-ALU", "aluminium"); more = [v * Location((d, bw / 2, bt)) for v in root_bars for d in (k + 1, rl - k - 1)]
    every = [(q[0] + d, q[1] + q[4] * (.25 + .5 * i), q[2] + rim + bt) for key, rim in (("trays", R["trays"]["rim"]), ("high", R["high"]["rim"]), ("low", R["low"]["rim"])) for q in P[key] for i in range(n) for d in (k + 1, q[3] - k - 1)]
    g.add("SHV-3415", "Hand screw of a hold-down bar", soft(rod(k, 9), 2, at_z(9)), every + more, "FIN-QO-PIPEDARK", "polyethylene", points={"foot": (0, 0, 0)})

    # ---- shelf lamps: open aluminium rail from end frame to end frame, a coated strip below it, its small driver in the rail
    S = D["strip"]; W, T = S["w"], S["t"]; strips, drivers = [], []; dl, dw, dh = S["driver"]
    for num, key, name in ((3411, "high", "high shelf"), (3412, "low", "low shelves")):
        q = R[key]; b = B["stacked shelves" if key == "high" else "low shelves"]; x0, x1 = b[0] + s, b[0] + q["length"] - s; H = D["hanger"]; t = 0 if key == "high" else H["t"]
        under = [q["tie"]] if key == "high" else [v - s for v in q["z"][1:]] + [q["tie"]]; tops = [v + W + 2 for v in under] if key == "high" else [v - H["down"] for v in under]      # high: the rail lies between the ties
        ys = [P[key][0][1] + q["deep"] * f for f in (.25, .75)]; at = [(x0 + t, v - W / 2, z - W) for z in tops for v in ys]; rail = box(x1 - x0 - 2 * t, W, W) - box(x1 - x0 + 2, W - 2 * T, W, (-1, T, T))
        g.add(f"LED-{num}", f"Open lamp rail, {name}", rail, at, "FIN-QO-ALU", kg=round(rail.volume * 2.7e-6, 2), label="CALCULATED")
        for i, (a, v, z) in enumerate(at): far = i % 2; strips.append((x1 - S["length"] - 25 if far else a + 25, v + 2, z - 3)); drivers.append((a + 40 if far else x1 - 40 - dl, v + W / 2 - dw / 2, z + T + .2))
        if key == "low":
            hang = box(H["t"], H["w"], H["down"] + W, (0, 0, -H["down"] - W)) + box(s, H["w"], H["t"], (-s, 0, -H["t"])); both = [(x0, v - H["w"] / 2, z) for z in under for v in ys]
            g.add("LED-3415", "Hanger of a lamp rail under a rung, front end", hang, both, "FIN-QO-ALU", "aluminium"); other = box(H["t"], H["w"], H["down"] + W, (-H["t"], 0, -H["down"] - W)) + box(s, H["w"], H["t"], (0, 0, -H["t"])); g.add("LED-3416", "Hanger of a lamp rail under a rung, rear end", other, [(x1, *q[1:]) for q in both], "FIN-QO-ALU", "aluminium")
    # ---- lamps over trays and vines: five rails on each level, two strips each; two arms and two rods carry a level
    Q = D["lamps"]; rail = box(Q["long"], W, W) - box(Q["long"] + 2, W - 2 * T, W, (-1, T, T)); at = [(Q["x"][k], y, Q["z"][k]) for k in ("upper", "lower") for y in Q["y"]]; g.add("LED-3421", "Open lamp rail over trays and vines, 28 V", rail, at, "FIN-QO-ALU", kg=round(rail.volume * 2.7e-6, 2), label="CALCULATED"); half = (Q["long"] - 2 * S["length"]) / 4
    for x, y, z in at:
        for i in (0, 1): strips.append((x + half + i * Q["long"] / 2, y + 2, z - 3)); drivers.append((x + 40 + i * Q["long"] / 2, y + W / 2 - dw / 2, z + T + .2))
    dw = min(dw, W - 2 * T - 1); g.add("LED-3413", "Coated light strip 23 W, 0.48 m", soft(box(S["length"], W - 4, 3), 1, lambda e: at_z(0)(e) and e.length > 50), strips, "FIN-QO-LAMPGROW", kg=.04, label="SOURCED")
    g.add("LED-3414", "Small driver in the lamp rail", box(dl, dw, dh), [(x, v + (D["strip"]["driver"][1] - dw) / 2, z) for x, v, z in drivers], "FIN-QO-BLACK", kg=round(S["kg"] - .04 - .15, 2), label="ASSUMED")
    u, v = Q["arm"]; L = R["front"] - s - Q["arm_y"] - .1; arm = box(u, L, u) - box(u - 2 * v, L + 2, u - 2 * v, (v, -1, v)); levels = ("upper", "lower"); g.add("LED-3424", "Arm that carries five lamp rails", arm, [(x - u / 2, Q["arm_y"], Q["z"][k] + W + .1) for k in levels for x in Q["arms"][k]], "FIN-QO-ALU", "aluminium"); ty, tz = Q["rod_top"]
    for i, k in enumerate(levels): z = Q["z"][k] + W + u; g.add(f"LED-342{5 + i}", f"Rod from a lamp arm up to the vines' top rail, {k} level", pipe([(0, 0, 0), (0, ty - Q["rod_foot"], tz - z + 1.1)], Q["rod"]), [(x, Q["rod_foot"], z) for x in Q["arms"][k]], "FIN-QO-ALU", "aluminium", points={"foot": (0, 0, 0)})

    # ---- vines: growing slabs in the gutter and a string for each plant up to the top rail
    a = B["root trays, vines above"][0]; u = R["gutter"]; l, w, h = D["slab"]["size"]; n = D["slab"]["n"]; gap = (u["length"] - n * l) / (n + 1); g.add("SUN-3413", "Growing slab for the vines", soft(rounded(l, w, h, 12), 6, at_z(h)), [(a + u["from"] + gap + i * (l + gap), u["y"] + 12, u["z"] + u["floor"]) for i in range(n)], "FIN-QO-LINER", kg=D["slab"]["kg"], label="ASSUMED")
    z0 = u["z"] + u["floor"] + h; c = D["string"]; y0, y1, Z = u["y"] + 70, R["top_rail"]["y"] + 1.5, R["top_rail"]["z"]; st = pipe([(0, 0, 0), (0, y1 - y0, Z - z0)], c["d"])
    g.add("SUN-3414", "String for a vine", st, [(a + u["from"] + (i + .5) * u["length"] / c["n"], y0, z0 + .2) for i in range(c["n"])], "FIN-QO-STRING", "polyethylene", points={"foot": (0, 0, 0)})
    return Model("garden_fittings", g.parts, ("travel", "home"))
