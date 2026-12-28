# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Places for wiring's parts: the hob's START and END, both outdoor thermostats, the kitchen's frost sensor, two warming mats with their thermostats and one contact at each dirty tank. Outlines, plan axes. Sizes: cad/route/electric_places.yaml. PROVISIONAL.
"""
from spec import Model
from models.ceiling_water import cube, one
from models.shapes import Group, box, group, rod, soft
D = group("electric_places"); A0 = (0, 0, 0)


def small(g, a):
    q = D["hob_buttons"]; r = q["box"]; b = q["button"]; g.add("DST-4241", "Box of the hob's request, outline", soft(cube(r), 3, lambda v: abs((v @ 0).Y - r[2]) < 1e-4 and abs((v @ 1).Y - r[2]) < 1e-4), [A0], "FIN-QO-STEEL", kg=q["kg"], label="ASSUMED", level="L1")
    for i, (words, look) in enumerate((("START of the hob's request", "FIN-QO-BUTTON"), ("END of the hob's request", "FIN-QO-LENSRED"))): g.add(f"DST-424{i + 2}", f"Button {words}", rod(b["d"] / 2, b["out"], axis="y"), [(b["x"][i], r[2] - b["out"] - .1, (r[4] + r[5]) / 2)], look, kg=.02, label="ASSUMED")
    q = D["outdoor_thermostats"]; a.add("SEN-4201", "Outdoor thermostat of 10 °C, one of two makes, outline", box(*q["size"]), [q["under the house"], q["under the raised front part"]], "FIN-QO-LID", kg=.1, label="ASSUMED", level="L1")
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
    g, a, w = Group("PWR"), Group("AUT"), Group("WAT"); small(g, a); mats(w, a); return Model("electric_places", g.parts + a.parts + w.parts, ("travel", "home"))
