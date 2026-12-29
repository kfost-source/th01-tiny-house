# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Legs, hubs with their axle arms, the cradle of the treated greywater tank and the eye rinse on its bar, in the plan's axes. Sizes: cad/route/undercarriage.yaml.

On the road the legs are folded up along the rails and the rinse bag is empty; at home the legs stand on their pads and the bag hangs full.
"""
import math
from build123d import Location, Pos, Rot
from models import places, shapes, trailer
from models.hardware import cube, one
from models.shapes import Group, box, pipe, rod, soft
from spec import Model
D = shapes.group("undercarriage"); PIN, MIDDLE = 2437, 1073      # hitch pin ahead of the plan's zero, middle line in the plan's y


def leg(g, floor):
    q = D["legs"]; f, zp = q["flange_z"], q["pin"]["z"]; o, i = q["outer"], q["inner"]; px, py, pt = q["plate"]; c = q["cheek"]; r = q["pin"]["d"] / 2; h = lambda s: cube(-s / 2, s / 2, -s / 2, s / 2, 0, 1)
    bracket = cube(-px / 2, px / 2, -py / 2, py / 2, f - pt - zp, f - zp)
    for s in (-1, 1): y = s * (o["side"] / 2 + .5); y0, y1 = sorted((y, y + s * c["t"])); bracket += cube(-c["wide"] / 2, c["wide"] / 2, y0, y1, c["low"] - zp, f - pt - zp + .01)
    hole = rod(r + .1, 400, (0, -200, 0), "y"); bracket -= hole; a = o["side"] / 2; b = a - o["wall"]; outer = cube(-a, a, -a, a, -o["down"], o["up"]) - cube(-b, b, -b, b, -o["down"] - 1, o["up"] - o["wall"]) - hole; n = i["side"] / 2; m = n - i["wall"]; bottom = floor - zp + q["pad"]["front"][1]; k, ft = q["foot"]
    inner = cube(-n, n, -n, n, bottom + ft, i["top"]) - cube(-m, m, -m, m, bottom + ft, i["top"] + 1) + cube(-k / 2, k / 2, -k / 2, k / 2, bottom, bottom + ft); w = py / 2 + 6; pin = rod(r, 2 * w, (0, -w, 0), "y") + rod(r + 4, 4, (0, w - 4, 0), "y")
    at = lambda x, y, z: [Pos(x - PIN, MIDDLE + s * y, z - D["floor"]) for s in (-1, 1)]; x = q["x"]["front"]; up = at(x, q["y"], zp); fold = Rot(0, q["fold"], 0); kg = q["kg"]["front"]; look = "FIN-QO-STEELTYPED"
    g.add("JCK-4201", "Bracket under the rail for a front leg", bracket, up, look, kg=kg["bracket"], label="ASSUMED"); g.add("JCK-4202", "Pin of a front leg", pin, up, look, kg=kg["pin"], label="ASSUMED")
    g.add("JCK-4203", "Front leg, outer tube, outline", outer, [u * fold for u in up], look, kg=kg["outer"], label="ASSUMED", states={"home": up}); g.add("JCK-4204", "Front leg, inner tube with its foot, outline", inner, [u * fold * Pos(0, 0, i["stroke"]) for u in up], look, kg=kg["inner"], label="ASSUMED", states={"home": up})
    r = q["rear"]; x = q["x"]["rear"]; kg = q["kg"]["rear"]; S = r["side"]; top = r["top"] - r["plate"]; drop = r["low"] - q["pad"]["rear"][1]; here = at(x, r["y"], 0); down = lambda v: at(x, r["y"], -v)      # drawn in at the height over the road; each inner tube goes down half the way more
    sq = lambda k, z0: cube(-r["tubes"][k][0] / 2, r["tubes"][k][0] / 2, -r["tubes"][k][0] / 2, r["tubes"][k][0] / 2, z0, top - 6 * k) - cube(*(v * (r["tubes"][k][0] / 2 - r["tubes"][k][1]) for v in (-1, 1, -1, 1)), z0 - 1, top + 1); plate = lambda z: cube(-S / 2, S / 2, -S / 2, S / 2, z, z + r["foot"])
    g.add("JCK-4211", "Rear leg, outer tube under the rail, outline", sq(0, r["ends"][0]) + plate(top), here, look, kg=kg["outer"], label="ASSUMED"); g.add("JCK-4212", "Rear leg, middle tube, outline", sq(1, r["ends"][1]), here, look, kg=kg["middle"], label="ASSUMED", states={"home": down(drop / 2)}); g.add("JCK-4213", "Rear leg, inner tube with its foot, outline", sq(2, r["low"] + r["foot"] - .01) + plate(r["low"]), here, look, kg=kg["inner"], label="ASSUMED", states={"home": down(drop)})
    for n, (end, y) in enumerate((("front", q["y"]), ("rear", r["y"]))): s, t = q["pad"][end]; g.add(f"JCK-{4221 + n}", f"Pad under a {end} leg, rides in the truck", shapes.rounded(s, s, t, 20), [None] * 2, "FIN-QO-BLACK", kg=q["kg"]["pad"], label="ASSUMED", states={"home": [(q["x"][end] - PIN - s / 2, MIDDLE + k * y - s / 2, floor - D["floor"]) for k in (-1, 1)]})


def hubs(g):
    q = D["hub"]; F = trailer.F["axles"]; t = F["tubes"]; zt = sum(t["z"]) / 2; dx, dz = F["hubs"][0] - t["x_middle"][0], F["hub_z"] - zt; long, turn = math.hypot(dx, dz), math.degrees(math.atan2(dz, dx)); Y = F["wheel_middle_y"]; a = q["arm"]; y0, y1 = a["y0"], a["y0"] + a["t"]; r0, r1 = a["r"]; d = q["drum"]
    # drawn on the door side about the tube's middle: x to the rear, y outward, z up
    rs = q["spindle"] / 2; b = q["bar"]; end = Y - 20; bar = Rot(0, -turn, 0) * cube(-b / 2, b / 2, a["pivot"] - q["rubber_long"], a["pivot"] + 1, -b / 2, b / 2)
    arm = rod(r0, y1 - a["pivot"], (0, a["pivot"], 0), "y") + rod(r1, a["t"], (dx, y0, dz), "y") + Rot(0, -turn, 0) * cube(0, long, y0, y1, -r1, r1) + rod(rs, end - y1 + 1, (dx, y1 - 1, dz), "y") + bar
    wall = trailer.C["axle_wall"]; hx, hz = t["box_x"] / 2 - wall - .2, (t["z"][1] - t["z"][0]) / 2 - wall - .2; rubber = soft(cube(-hx, hx, t["y"][1] - q["rubber_long"] + 5, t["y"][1] - 2, -hz, hz), trailer.D["hanger"]["tube"]["corner"] - wall, lambda e: abs((e @ 1 - e @ 0).normalized().Y) > .999) - Rot(0, -turn, 0) * cube(-b / 2 - .1, b / 2 + .1, 0, 2000, -b / 2 - .1, b / 2 + .1)
    # drum and back plate about the hub: own z points away from the house, zero in the wheel's middle
    top = 12; R = d["od"] / 2; low = top - d["deep"]; drum = rod(R, d["deep"], (0, 0, low)) - rod(R - d["wall"], d["deep"] - d["disc"], (0, 0, low - .01)) + rod(d["hub"] / 2, d["deep"], (0, 0, low)) - rod(d["recess"] / 2, 60, (0, 0, -d["floor"])) - rod(rs + .1, 200, (0, 0, -d["floor"] - 190 - 11.7))
    W = shapes.group("outside")["wheel"]
    for i in range(W["lugs"]): drum += Rot(0, 0, 360 / W["lugs"] * i) * rod(q["stud"] / 2, 9, (W["circle"] / 2, 0, top - 1))
    back = rod(q["back"]["od"] / 2, q["back"]["t"], (0, 0, q["back"]["at"])) - rod(rs + .1, 40, (0, 0, q["back"]["at"] - 9)); from build123d import Plane, mirror
    for i, (s, words) in enumerate(((1, "door side"), (-1, "sun side"))):
        side = lambda v: one(v) if s == 1 else one(mirror(v, Plane.XZ)); at = [Pos(x - PIN, MIDDLE, zt - D["floor"]) for x in t["x_middle"]]; k = q["kg"]
        g.add(f"AXL-{4211 + 2 * i}", f"Axle arm with its spindle, {words}, outline", side(arm), at, "FIN-QO-STEELTYPED", kg=k["arm"], label="ASSUMED"); g.add(f"AXL-{4212 + 2 * i}", f"Rubber round an arm's bar in the axle tube, {words}, outline", side(rubber), at, "FIN-QO-BLACK", kg=k["rubber"], label="ASSUMED")
    hub = [Location((x - PIN, MIDDLE + s * Y, F["hub_z"] - D["floor"]), (-90 * s, 0, 0)) for x in F["hubs"] for s in (-1, 1)]; g.add("AXL-4215", "Hub with brake drum and studs, outline", drum, hub, "FIN-QO-STEELTYPED", kg=q["kg"]["drum"], label="ASSUMED"); g.add("AXL-4216", "Back plate of a brake, outline", back, hub, "FIN-QO-STEELTYPED", kg=q["kg"]["back"], label="ASSUMED")


def cradle(g, tank):
    q = D["cradle"]; x0, x1, y0, y1, z0, z1 = tank; s, t = q["tube"]; w = q["web"]; a = q["angle"]; ya, yb = MIDDLE - w, MIDDLE + w; L = yb - ya - 2 * a["t"] - 2
    g.add("GRY-4201", "Tube under the treated greywater tank", box(s, L, s) - box(s - 2 * t, L + 2, s - 2 * t, (t, -1, t)), [(x - s / 2, ya + a["t"] + 1, z0 - s) for x in q["x"]], "FIN-QO-ALU", "aluminium")
    l = a["long"]; s_ = box(l, a["t"], a["up"], (-l / 2, 0, -a["t"])) + box(l, a["along"], a["t"], (-l / 2, 0, -a["t"])); g.add("GRY-4202", "Angle on a rail's web that carries a cradle tube, bolts still to be drawn", s_, [Location((x, ya, z0 - s)) for x in q["x"]] + [Location((x, yb, z0 - s), (0, 0, 180)) for x in q["x"]], "FIN-QO-ALU", "aluminium")
    k = q["strap"]; e, w, t = k["gap"], k["wide"], k["t"]; W, H = y1 - y0, z1 - z0; strap = box(w, W + 2 * (e + t), H + e + t, (-w / 2, -e - t, 0)) - box(w + 2, W + 2 * e, H + e + 1, (-w / 2 - 1, -e, -1)); g.add("GRY-4203", "Strap over the treated greywater tank, on its tube", strap, [(x, y0, z0) for x in q["x"]], "FIN-QO-STEEL", "stainless")


def rinse(g):
    q = D["rinse"]; b, p, h, y, B, T = q["bar"], q["plate"], q["shoe"], q["yoke"], q["bag"], q["tray"]; x, z, r = b["x"], b["z"], b["d"] / 2; a0, a1 = b["y"]; k = q["kg"]; w = h["wall"]
    g.add("STR-4201", "Bar over the garden window for the eye rinse", rod(r, a1 - a0, (x, a0, z), "y") - rod(r - b["t"], a1 - a0 + 2, (x, a0 - 1, z), "y"), [(0, 0, 0)], "FIN-QO-ALU", "aluminium")
    cup = lambda y0, y1: cube(x - r - w, x + r + w, y0, y1, z - r - w, z + r + w) - rod(r + .1, 60, (x, y0 - 9, z), "y")
    g.add("STR-4202", "Plate with a shoe for that bar, on the wall over the window", cube(*p["x"], .05, p["t"], *p["z"]) + cup(p["t"] - .01, p["t"] + h["deep"]), [(0, 0, 0)], "FIN-QO-ALU", "aluminium"); g.add("STR-4203", "Shoe for that bar on the front's upper rail", cube(x - r - w, x + r + w, q["rail_y"] - w, q["rail_y"], z - r - w, z + r + w) + cup(q["rail_y"] - h["deep"], q["rail_y"] - w + .01), [(0, 0, 0)], "FIN-QO-ALU", "aluminium")
    s, t = y["side"], y["t"]; X0, X1 = y["x"]; yz = (y["y"][0] + y["y"][1]) / 2; tube = cube(X0, X1, *y["y"], y["z"], y["z"] + s) - cube(X0 - 1, X1 + 1, y["y"][0] + t, y["y"][1] - t, y["z"] + t, y["z"] + s - t); g.add("STR-4204", "Yoke under the bar, carries bag and tray", tube - rod(r + .1, 60, (x, yz - 30, z), "y"), [(0, 0, 0)], "FIN-QO-ALU", "aluminium")
    bag = shapes.pebble(B["x"][1] - B["x"][0], B["y"][1] - B["y"][0], B["z"][1] - B["z"][0], 40, 22); one_ = [(B["x"][0], B["y"][0], B["z"][0])]; g.add("STR-4205", "Bag with 22.5 L of rinse water, full only at home", bag, [None], "FIN-QO-TANKTYPED", kg=.01, label="ASSUMED", states={"home": one_})      # one bag in two shapes: its weight stands at the rolled one
    l = q["sling"]; t = 1.5; top = y["z"] + s; e = .1; ring = box(l, s + 2 * (t + e), top + t + e - B["z"][1] + 3, (0, y["y"][0] - t - e, B["z"][1] - 3)) - box(l + 2, s + 2 * e, s + 2 * e, (-1, y["y"][0] - e, y["z"] - e)) - box(l + 2, s - 6, y["z"] - B["z"][1] - t - 4, (-1, y["y"][0] + 3, B["z"][1] + 2)); ring -= Pos(0, 0, 0) * box(l + 2, 200, 3.05, (-1, 300, B["z"][1] - 3.05)); sx = [B["x"][0] + 40, B["x"][1] - 40 - l]; g.add("STR-4206", "Sling that carries the rinse bag", ring, [None, None], "FIN-QO-BLACK", kg=k["sling"], label="ASSUMED", states={"home": [(v, 0, 0) for v in sx]})
    tx, ty, tz = T["x"], T["y"], T["z"]; W, L = tx[1] - tx[0], ty[1] - ty[0]; tray = shapes.tray(W, L, tz[1] - tz[0], T["t"]); g.add("STR-4207", "Catch tray under the rinse bag", tray, [None], "FIN-QO-ALU", "aluminium", states={"home": [(tx[0], ty[0], tz[0])]})
    d = q["cord"]; cords = [one(pipe([(u, v, tz[1] - 6), (X, yz + s * (s_y := (1 if v > yz else -1)) / 2 + s_y * d / 2, y["z"] + 12)], d)) for X, u in ((X0 + 4, tx[0] - d / 2), (X1 - 4, tx[1] + d / 2)) for v in (ty[0] + 30, ty[1] - 30)]
    for i, c in enumerate(cords): g.add(f"STR-{4211 + i}", f"Cord {i + 1} from the yoke to the catch tray", c, [None], "FIN-QO-STRINGTYPED", kg=k["cord"], label="ASSUMED", level="L1", states={"home": [(0, 0, 0)]})
    u, v, h = q["rolled"]; g.add("STR-4208", "Rinse bag, empty and rolled, with its tray strapped up under the yoke for the road", shapes.pebble(u, v, h, 24, 14), [(x - u / 2, yz - v / 2, y["z"] - h)], "FIN-QO-TANKTYPED", kg=k["bag"], label="ASSUMED", states={"home": [None]})


def model(p):
    B, _ = places.blocks({**D, "blocks": D["needs"]}); parts = []; D["floor"] = 845
    c = Group("CHA"); leg(c, 0); hubs(c); w = Group("WAT"); cradle(w, B["treated greywater"]); i = Group("INT"); rinse(i)
    return Model("undercarriage", c.parts + w.parts + i.parts, ("travel", "home"))
