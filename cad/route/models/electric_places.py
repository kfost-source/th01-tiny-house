# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Places for wiring's parts: two closed boxes, lockable switch and label at the rear wall, the hob's START and END, both outdoor thermostats, the kitchen's frost sensor, two warming mats with their thermostats and one contact at each dirty tank. Outlines, plan axes. Sizes: cad/route/electric_places.yaml. PROVISIONAL.
"""
from spec import Model
from models.ceiling_water import cube, one
from models.shapes import Group, box, group, rod, soft
D = group("electric_places"); A0 = (0, 0, 0)


def rear(g):
    q = D["rear_boxes"]; (x0, x1), (y0, y1), d, t, l, k = q["x"], q["y"], q["high"], q["sheet"], q["lid"], q["kg"]; e = q["glands"]; b = q["bridge"]; n = 4210; w = y1 - y0; X = x1 - x0 - l - .1; o = x0 + l + .1; Z = q["halves"]
    for h in ("garden", "rooms"):      # the bridge leaves the garden half below and enters the rooms half above
        s = box(X, w, d) - box(X, w - 2 * t, d - 2 * t, (-t, t, t))
        for v in e["y"]: s -= rod(e["d"] / 2 + .1, 9, (e["x"] - o, v, -4))
        s -= rod(b["d"] / 2 + .1, 9, (b["x"] - o, b["y"], -4 if h == "garden" else d - 4)); n += 1; g.add(f"DST-{n}", f"Closed box at the rear wall, half of the {h} unit's feed, provisional", one(s), [(o, y0, Z[h])], "FIN-QO-FIREPALE", kg=k["body"], label="ASSUMED")
    g.add("DST-4213", "Lid of a closed box at the rear wall, screwed", soft(box(l, w, d), 1, lambda v: abs((v @ 0).X) < 1e-4 and abs((v @ 1).X) < 1e-4), [(x0, y0, z) for z in Z.values()], "FIN-QO-FIREPALE", kg=k["lid"], label="ASSUMED"); g.add("DST-4214", "Cable gland under a closed box at the rear wall, outline", rod(e["d"] / 2, e["long"], (0, 0, -e["long"] + 4)), [(e["x"], y0 + y, z) for z in Z.values() for y in e["y"]], "FIN-QO-DARK", kg=.01, label="ASSUMED", level="L1", points={"middle": (0, 0, 4)})
    a = Z["rooms"] + d; g.add("DST-4215", "Short cable between both boxes, each end in a gland of its own", rod(b["d"] / 2, Z["garden"] - a + 12), [(b["x"], y0 + b["y"], a - 6)], "FIN-QO-DARK", kg=.03, label="ASSUMED", level="L1", points={"end": A0}); n = 4220
    for h, P in q["parts"].items():
        for words, (y, z, sx, sy, sz) in P.items(): n += 1; g.add(f"DST-{n}", f"{words[0].upper() + words[1:]}, outline", box(sx, sy, sz), [(x1 - t - .2 - sx, y0 + y, Z[h] + z)], "FIN-QO-DARK", kg=k["part"], label="ASSUMED", level="L1")
    q = D["rear_switch"]; r = q["box"]; k = q["knob"]; m = (0, (r[2] + r[3]) / 2 - r[2], (r[5] - r[4]) / 2); g.add("DST-4231", "Switch that opens both feeds of units and trays with all poles, outline", soft(box(r[1] - r[0], r[3] - r[2], r[5] - r[4]), 3, lambda v: abs((v @ 0).X) < 1e-4 and abs((v @ 1).X) < 1e-4), [(r[0], r[2], r[4])], "FIN-QO-YELLOW", kg=q["kg"], label="ASSUMED", level="L1")
    a, b_, c = k["bar"]; s = rod(k["d"] / 2, k["deep"], axis="x") + box(c, a, b_, (-c + .1, -a / 2, -b_ / 2)) - rod(k["hole"] / 2, 40, (-c / 2, -20, 22), "y"); g.add("DST-4232", "Knob of that switch with a hole for a padlock", s, [(r[0] - k["deep"] - .1, r[2] + m[1], r[4] + m[2])], "FIN-QO-LENSRED", kg=.04, label="ASSUMED")
    r = D["label"]["box"]; g.add("DST-4233", f"Label: {D['label']['text']}", cube(r), [A0], "FIN-QO-CERAMIC", kg=.03, label="ASSUMED")


def small(g, a):
    q = D["hob_buttons"]; r = q["box"]; b = q["button"]; g.add("DST-4241", "Box of the hob's request, outline", soft(cube(r), 3, lambda v: abs((v @ 0).Y - r[2]) < 1e-4 and abs((v @ 1).Y - r[2]) < 1e-4), [A0], "FIN-QO-STEEL", kg=q["kg"], label="ASSUMED", level="L1")
    for i, (words, look) in enumerate((("START of the hob's request", "FIN-QO-BUTTON"), ("END of the hob's request", "FIN-QO-LENSRED"))): g.add(f"DST-424{i + 2}", f"Button {words}", rod(b["d"] / 2, b["out"], axis="y"), [(b["x"][i], r[2] - b["out"] - .1, (r[4] + r[5]) / 2)], look, kg=.02, label="ASSUMED")
    q = D["outdoor_thermostats"]; a.add("SEN-4201", "Outdoor thermostat of 10 °C, one of two makes, outline", box(*q["size"]), [q["under the house"], q["on the door side's wall"]], "FIN-QO-LID", kg=.1, label="ASSUMED", level="L1")
    q = D["kitchen_frost_sensor"]; a.add("SEN-4202", "Frost sensor of the kitchen, in the sink cupboard, outline", rod(q["d"] / 2, q["long"]), [q["at"]], "FIN-QO-BLACK", kg=.02, label="ASSUMED", level="L1")


def mats(g, a):
    q = D["tank_mats"]; e, t, gap = q["mat"]["edge"], q["mat"]["t"], q["mat"]["gap"]; at, spots = [], []
    for i, n in enumerate(("rear", "front")):
        k = q[n]; x0, x1, y0, y1, z0, _ = k["box"]; z = z0 + q["foam"]; w = x1 - x0 - 2 * e; l = (y1 - y0 - 2 * e - gap) / 2; ym = (y0 + y1) / 2
        g.add(f"WST-421{i + 1}", f"Warming mat of {k['watts']} W under the {n} dirty tank, one for each battery half, provisional", box(w, l, t), [(x0 + e, y0 + e, z), (x0 + e, ym + gap / 2, z)], "FIN-QO-YELLOW", kg=k["kg"], label="ASSUMED")
        s = q["thermostat"]; at += [(x0 + x, ym - s["size"][1] / 2, z) for x in s["x"]]; s = q["contact"]; spots.append((x0 + s["x"], ym - s["size"][1] / 2, z))
    a.add("SEN-4203", "Thermostat of a dirty tank's mat with cut-out at 60 °C and heat fuse, outline", box(*q["thermostat"]["size"]), at, "FIN-QO-BLACK", kg=.04, label="ASSUMED", level="L1"); a.add("SEN-4204", "Contact at 2 °C at a dirty tank, outline", box(*q["contact"]["size"]), spots, "FIN-QO-BLACK", kg=.02, label="ASSUMED", level="L1")


def work(keep, own):
    """The blocks of both dirty tanks give room to mats and contacts."""
    names = {D["tank_mats"][n]["block"] for n in ("rear", "front")}; S = [q.shape.moved(a) for q in own if q.number[5:14] in ("WAT-WST-4", "AUT-SEN-4") and q.number[9:17] not in ("SEN-4201", "SEN-4202") for a in q.at]; done = set()
    for q in keep:
        if q.description in names:
            done.add(q.description); b = q.shape.bounding_box()
            for s in S:
                if b.min.X < s.center().X < b.max.X and b.min.Y < s.center().Y < b.max.Y: q.shape = one(q.shape - s)
    if done != names: raise SystemExit(f"the plan has no block {names - done}")


def model(p):
    g, a, w = Group("PWR"), Group("AUT"), Group("WAT"); rear(g); small(g, a); mats(w, a); return Model("electric_places", g.parts + a.parts + w.parts, ("travel", "home"))
