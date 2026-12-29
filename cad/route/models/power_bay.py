# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""What stands in the power bay on its one plate, the two relay leaves behind the room's panels and both boxes over the rear door with their red bar. Outlines, plan axes.

Places: electronics/power/bay.yaml and rear_boxes.yaml. Sizes chosen here: cad/route/power_bay.yaml. The devices share the bay's weight in the plan by their volume.
"""
import yaml
from spec import ROOT, Model
from models.ceiling_water import cube, one
from models.shapes import Group, box, group, rod, soft
D = group("power_bay"); A0 = [(0, 0, 0)]; read = lambda n: yaml.safe_load((ROOT / f"electronics/power/{n}.yaml").read_text(encoding="utf-8")); B, R = read("bay"), read("rear_boxes")


def rounded(b, r=None): r = r or D["round"]; return soft(cube(b), r, lambda e: True)


def bay(g, total):
    """total: kg of the bay's equipment in the plan."""
    v = B["plate"]; own = D["kg"]["plate"] + D["kg"]["leaves"]; g.add("INV-4300", "Plate across the power bay, carries both faces, outline of its depth", cube(v), A0, "FIN-ALU-MILL", kg=D["kg"]["plate"], label="ASSUMED", level="L1")
    rows = [(n, [*q["box"][:2], v[3] + .1, *q["box"][3:]] if side == "hatch side" else [*q["box"][:3], v[2] - .1, *q["box"][4:]], side) for side, P in B["boxes"].items() for n, q in P.items()]; F = B["relay_leaves"]; L = D["leaf"]; leaves = [*F["boxes"], F["fixed"]["box"]]; relays = []
    for i, b in enumerate(leaves):
        n = (F["fixed"] if i == 2 else F["rails"])["rows"]; h, d = L["relay"]; y = b[3] - L["t"] - .1; z = [b[4] + (k + .5) * (b[5] - b[4]) / n - h / 2 for k in range(n)]; m = 12; relays.append([[b[0] + m, b[1] - m, y - d, y, a, a + h] for a in z])
    vol = lambda b: (b[1] - b[0]) * (b[3] - b[2]) * (b[5] - b[4]); every = sum(vol(b) for _, b, _ in rows) + sum(vol(b) for r in relays for b in r); share = lambda b: round((total - own) * vol(b) / every, 2)
    for i, (n, b, side) in enumerate(rows):      # the plate stands behind them: contact there, 0.1 of air
        looks = "FIN-QO-LID" if n.startswith("inverter") else "FIN-QO-FIREPALE" if "controller" in n or "charger" in n else "FIN-QO-DARK"
        g.add(f"INV-43{i + 1:02}", f"{n[0].upper() + n[1:]}, {side}, outline", rounded(b), A0, looks, kg=share(b), label="ASSUMED", level="L1")
    for i, (b, r) in enumerate(zip(leaves, relays)):
        name = ("Leaf 1 with small relays, tips forward on its lower edge", "Leaf 2 with small relays, tips forward on its lower edge", "Fixed sheet with the relays looked after least")[i]; t = L["t"]; g.add(f"INV-433{i + 1}", name, cube([b[0], b[1], b[3] - t, b[3], b[4], b[5]]) + cube([b[0], b[1], b[2], b[3], b[4], b[4] + t]), A0, "FIN-ALU-MILL", "aluminium")
        g.add(f"INV-434{i + 1}", "Row of small relays and timers on their rail, outline", box(r[0][1] - r[0][0], r[0][3] - r[0][2], r[0][5] - r[0][4]), [(a[0], a[2], a[4]) for a in r], "FIN-QO-DARK", kg=share(r[0]), label="ASSUMED", level="L1")
        h = D["hinge"]; hy, hz = F["hinge"]; (carriers(g, v, hz, hy) if i == 0 else None); g.add(f"INV-435{i + 1}", "Hinge at the lower edge of a relay sheet, outline" if i < 2 else "Foot of the fixed relay sheet, outline", rod(h["d"] / 2, h["long"], axis="x"), [(x, hy + h["d"] / 2, hz - h["d"] / 2 - .05) for x in (b[0] + 30, b[1] - 30 - h["long"])], "FIN-QO-ZINC", kg=.03, label="ASSUMED", level="L1")


def carriers(g, v, hz, hy):
    """Bar under the hinges of the relay sheets and brackets of the plate, both from end to end of the bay's housing."""
    q = D["carriers"]; a, b = q["housing"]; w, h, t = q["bar"]; e = .05; top = hz - D["hinge"]["d"] - .1; bar = cube([a + e, b - e, hy, hy + w, top - h, top]) - cube([a - 1, b + 1, hy + t, hy + w - t, top - h + t, top - t]); g.add("INV-4354", "Bar that carries the relay sheets on their hinges", one(bar), A0, "FIN-ALU-MILL", "aluminium")
    for i, (x0, x1) in enumerate(((a + e, v[0] - e), (v[1] + e, b - e))): g.add(f"INV-435{5 + i}", f"Bracket between the plate and the {('entrance', 'rear')[i]} end of the bay's housing", cube([0, x1 - x0, 0, v[3] - v[2], 0, q["high"]]), [(x0, v[2], z) for z in q["z"]], "FIN-ALU-MILL", "aluminium")


def rear(g):
    q = R["boxes"]; (x0, x1), (z0, z1), t = q["x"], q["z"], q["sheet"]; k = D["rear"]; l, w = k["lid"], k["kg"]; o = x0 + l + .1; X, H = x1 - .1 - o, z1 - z0; S = q["slots"]; dx, dy, dz = S["device"]; gl = q["glands"]; gd, long = k["gland"]; ports, n = [], 4220; mid = {}
    for i, (half, (y0, y1)) in enumerate(q["y"].items()):
        W = y1 - y0; s = box(X, W, H) - box(X, W - 2 * t, H - 2 * t, (-t, t, t))
        for x in gl["x"]: s = s - rod(gd / 2 + .1, W + 20, (x - o, -10, gl["z"] - z0), "y")
        g.add(f"DST-421{i + 1}", f"Closed box over the rear door, the {half} unit's feed, provisional", one(s), [(o, y0, z0)], "FIN-QO-FIREPALE", kg=w["body"], label="ASSUMED")
        g.add(f"DST-421{i + 3}", f"Lid of that box, screwed, with the label: {q['label']}", soft(box(l, W, H), 1, lambda e: abs((e @ 0).X) < 1e-4 and abs((e @ 1).X) < 1e-4), [(x0, y0, z0)], "FIN-QO-FIREPALE", kg=w["lid"], label="ASSUMED")
        for side in (0, 1): ports += [((x, y0 - long + 4) if side == 0 else (x, y1 - 4)) for x in (gl["x"] if side == i else gl["x"][:2 - i])]      # outer side three; the side toward the other box two and one: feed and KYR's cable
        for row in ("low", "high"):
            for words, y in zip(S[half][row], S["y"][half]):
                n += 1; z = z0 + S["z"][row]; g.add(f"DST-{n}", f"{words[0].upper() + words[1:]}, outline", box(dx, dy, dz), [(x1 - .1 - t - .1 - dx, y0 + y, z)], "FIN-QO-DARK", kg=w["part"], label="ASSUMED", level="L1")
    g.add("DST-4215", "Cable gland at a box over the rear door, outline", rod(gd / 2, long, axis="y"), [(x, y, gl["z"]) for x, y in ports], "FIN-QO-DARK", kg=w["gland"], label="ASSUMED", level="L1", points={"middle": (0, 0, 0)})
    b = q["bar"]; bt, bh = b["size"]; a0, a1 = b["reach_y"]; ym = [b["handles"][n] for n in ("rooms", "garden")]; hz = b["handles"]["z"]; bar = cube([x0 - k["bar_out"] - bt, x0 - k["bar_out"], a0, a1, hz + 40, hz + 40 + bh]); ear, he = k["hinge"]
    feet = [cube([x0 - k["bar_out"] - .05, x0 - .05, a, a + ear, hz + 40, hz + 40 + bh]) for a in (a0 + 4, a1 - 4 - ear)]
    for f in feet: bar = bar + f + cube([f.bounding_box().min.X - 1, f.bounding_box().max.X, f.bounding_box().min.Y, f.bounding_box().max.Y, hz + 40, hz + 40 + bh])
    g.add("DST-4216", "Red bar that locks both switches at off at once, drawn parked; hinges and padlock's eye to be tried on a mock-up", one(bar), A0, "FIN-QO-LENSRED", kg=b["kg"], label="ASSUMED")
    kn = 22; g.add("DST-4217", "Handle of a lockable switch, outline", box(12, kn, 34, (-12, -kn / 2, -17)), [(x0 - .1, y, hz) for y in ym], "FIN-QO-YELLOW", kg=.03, label="ASSUMED", level="L1")


def cables(g):
    """Each cable alone in the foam of its unit's hole, with a rubber bush in the plate outside."""
    c = D["through"]; X0, X1 = 4676 - c["in"], 4813 + c["out"]; n = 4250
    for unit in ("rooms", "garden"):
        for what, (y, z) in R["holes"][unit]["cables"].items(): d = R["cables"][what]["d"]; n += 1; g.add(f"DST-{n}", f"Cable of the {unit} unit through the rear wall, {what.replace('_', ' ')}, end pieces", rod(d / 2, X1 - X0, (X0, y, z), "x"), A0, "FIN-QO-BLACK", kg=round(R["cables"][what]["kg_m"] * (X1 - X0) / 1000, 3), label="CALCULATED")


def model(p, total=85):
    g = Group("PWR"); bay(g, total); rear(g); cables(g); return Model("power_bay", g.parts, ("travel", "home"))
