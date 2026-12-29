# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Places for wiring's parts: the hob's START and END, both outdoor thermostats, the kitchen's frost sensor, two warming mats with their thermostats and one contact at each dirty tank. Outlines, plan axes. Sizes: cad/route/electric_places.yaml. PROVISIONAL.
"""
import math
import yaml
from build123d import Plane, Polyline, Pos, extrude, make_face
from spec import ROOT, Model
from models.ceiling_water import cube, one
from models.shapes import Group, box, group, rod, soft
D = group("electric_places"); A0 = (0, 0, 0); LOW = yaml.safe_load((ROOT / "electronics/power/low_box.yaml").read_text(encoding="utf-8"))


def small(g, a):
    q = D["hob_buttons"]; r = q["box"]; b = q["button"]; g.add("DST-4241", "Box of the hob's request, outline", soft(cube(r), 3, lambda v: abs((v @ 0).Y - r[2]) < 1e-4 and abs((v @ 1).Y - r[2]) < 1e-4), [A0], "FIN-QO-STEEL", kg=q["kg"], label="ASSUMED", level="L1")
    for i, (words, look) in enumerate((("START of the hob's request", "FIN-QO-BUTTON"), ("END of the hob's request", "FIN-QO-LENSRED"))): g.add(f"DST-424{i + 2}", f"Button {words}", rod(b["d"] / 2, b["out"], axis="y"), [(b["x"][i], r[2] - b["out"] - .1, (r[4] + r[5]) / 2)], look, kg=.02, label="ASSUMED")
    q = D["outdoor_thermostats"]; a.add("SEN-4201", "Outdoor thermostat of 10 °C, one of two makes, outline", box(*q["size"]), [q["under the house"], q["under the raised front part"]], "FIN-QO-LID", kg=.1, label="ASSUMED", level="L1")
    q = D["kitchen_frost_sensor"]; a.add("SEN-4202", "Frost sensor of the kitchen, in the sink cupboard, outline", rod(q["d"] / 2, q["long"]), [q["at"]], "FIN-QO-BLACK", kg=.02, label="ASSUMED", level="L1")


def low_box(g):
    """The low power box with a pocket behind its hatch; the lid hangs from its upper edge, rim outward."""
    q, b = D["low_box"], LOW["box"]; (x0, x1), (z0, z1) = LOW["hatch"]["x"], LOW["hatch"]["z"]; IN = LOW["plugged_in"]; back = b[2] + IN["pocket"]; l = q["lid"]; o, t, rim = l["gap"], l["t"], LOW["lid"]["rim"]; y = b[2] + rim + t; slot = LOW["lid"]["slot"]; cs = slot["x"]; i_, p_ = IN["inlet"], IN["plug"]; p = [*p_["x"], p_["y"], *p_["z"]]; dv = [*i_["x"], i_["y"], *i_["z"]]; ca = q["carrier"]; devices = {"shore inlet": dv, **q["devices"]}; py = back - dv[2] / 2; cy = py; cx = sum(cs) / 2
    face, seat = b[2] + LOW["lid"]["recess"], LOW["lid"]["seat"]; rise = (back - face) * math.tan(math.radians(LOW["lid"]["ledge"])); behind = Pos(x0 + seat, 0, 0) * extrude(Plane.YZ * make_face(Polyline((face - .01, z0 + seat), (back, z0 + seat + rise), (back, z1), (face - .01, z1), close=True)), x1 - x0 - 2 * seat)      # the pocket's floor falls outward to the seat
    sl = q["seal"]; u0, u1, w0 = x0 + sl["from_edge"], x1 - sl["from_edge"], z0 + sl["from_edge"]; ys = [face, face + sl["t"]]; seals = [cube([u0, u0 + sl["wide"], *ys, w0, z1 - 6]) + cube([u0, cs[0] - 1, *ys, w0, w0 + sl["wide"]]), cube([u1 - sl["wide"], u1, *ys, w0, z1 - 6]) + cube([cs[1] + 1, u1, *ys, w0, w0 + sl["wide"]])]
    for i, v in enumerate(seals): g.add(f"DST-441{(8, 9)[i]}", f"Rubber seal in the seat round the low box's pocket, {('front', 'rear')[i]} half", one(v), [A0], "FIN-QO-SEAL", "rubber")
    r_ = slot["cable"] / 2; hole = rod(r_ + .05, 40, (cx, cy, z0 - 20))
    for i, xs in enumerate(((cs[0], cx), (cx, cs[1]))): g.add(f"DST-442{i}", f"Rubber lip in the cord's slot, {('front', 'rear')[i]}", one(cube([xs[0] + .05 * (i == 0), xs[1] - .05, b[2] + .05, b[2] + slot["y"][1] - .05, z0 - 3, z0]) - hole), [A0], "FIN-QO-SEAL", "rubber")
    g.add("DST-4401", "Low power box with a pocket behind its hatch, outline", one(cube(b) - cube([x0, x1, b[2] - 1, face, z0, z1]) - behind - cube([*cs, b[2] - 1, b[2] + slot["y"][1], b[4] - 1, z0 + seat + 12]) - [v for v in seals]), [A0], "FIN-QO-LINER", kg=q["kg"], label="ASSUMED", level="L1")
    for i, (n, (u0, u1, out, w0, w1)) in enumerate(devices.items()): g.add(f"DST-440{i + 2}", f"{n[0].upper()}{n[1:]} behind the low box's hatch, outline", cube([u0, u1, back - out, back - .05, w0, w1]), [A0], "FIN-QO-BLACK", kg=.05, label="ASSUMED", level="L1")
    g.add("DST-4410", "Carrier plate with seal, holds the shore inlet face down", cube([dv[0] - ca["past"], dv[1] + ca["past"], back - ca["out"], back - .05, dv[3], dv[3] + ca["t"]]) - cube([dv[0] - .05, dv[1] + .05, back - dv[2] - .05, back + 1, dv[3] - 1, dv[3] + 9]), [A0], "FIN-GFRP-GREY", "glass_fibre_profile")
    h = l["hinge"]; a, c, d, e = x0 + o, x1 - o, z0 + o, z1 - h - .1; g.add("DST-4405", "Lid of the low box's hatch, hinged at the top, opens into a sloping roof with a rim, drawn shut", one(lid(a, c, d, e, y)), [A0], "FIN-GFRP-GREY", kg=LOW["extra_kg"], label="ASSUMED")
    g.add("DST-4406", "Hinge along the lid's upper edge, outline", rod(h / 2, c - a - 20, (a + 10, y - h / 2, e + h / 2 + .05), "x"), [A0], "FIN-QO-STEEL", "stainless"); k = l["catch"]
    g.add("DST-4408", "Plug of the shore cord in its inlet, parked house only, outline", cube([p[0], p[1], py - p[2] / 2, py + p[2] / 2, p[3], p[4] - .05]), [None], "FIN-QO-YELLOW", kg=.4, label="ASSUMED", level="L1", states={"home": [A0]}); g.add("DST-4409", "Shore cord, first piece, hangs through the slot, parked house only, outline", rod(slot["cable"] / 2, p[3] - b[4] + 60, (cx, cy, b[4] - 60)), [None], "FIN-QO-BLACK", kg=.2, label="ASSUMED", level="L1", states={"home": [A0]})
    g.add("DST-4407", "Quarter-turn catch of the lid", box(*k), [(x, y - t - .05 - k[1], d + 14) for x in (a + l["inset"], c - l["inset"] - k[0])], "FIN-QO-BLACK", kg=.02, label="ASSUMED")


def lid(a, c, d, e, y):
    """Sheet with a rim outward along the lower edge and both sides; y: its inner face."""
    l, t, rim, dr = D["low_box"]["lid"], D["low_box"]["lid"]["t"], LOW["lid"]["rim"], LOW["lid"]["drains"]; sheet = cube([a, c, y - t, y, d, e]); up = e - l["rim_from"]
    for r in ([a, a + t, y - t - rim, y - t + .1, d + dr, up], [c - t, c, y - t - rim, y - t + .1, d + dr, up], [a + dr, c - dr, y - t - rim, y - t + .1, d, d + t]): sheet = sheet + cube(r)
    return one(sheet)


def buttons(g, a):
    """ON and OFF of the doorway fan; reset and lamp of the can and tray stop."""
    q = D["fan_buttons"]; r = q["box"]; b = q["button"]; g.add("DST-4411", "Box of the doorway fan's buttons, ON only while the panel shows the gas sensor working and quiet, outline", cube(r), [A0], "FIN-QO-STEELTYPED", kg=q["kg"], label="ASSUMED", level="L1")
    for i, (w, look) in enumerate((("ON", "FIN-QO-BUTTON"), ("OFF", "FIN-QO-LENSRED"))): g.add(f"DST-441{i + 2}", f"Button {w} of the doorway fan", rod(b["d"] / 2, b["out"], axis="x"), [(r[1] + .05, b["y"][i], (r[4] + r[5]) / 2)], look, kg=.02, label="ASSUMED")
    q = D["can_reset"]; r = q["box"]; x = (r[0] + r[1]) / 2; g.add("DST-4414", "Box of the dosing machine's reset, look at can and tray first, outline", cube(r), [A0], "FIN-QO-STEELTYPED", kg=q["kg"], label="ASSUMED", level="L1")
    for n, w, k, look in ((4415, "Reset button of the dosing machine", "button", "FIN-QO-BLACK"), (4416, "Lamp: stopped, may be acid, look at can and tray", "lamp", "FIN-QO-LENSAMBER")): b = q[k]; g.add(f"DST-{n}", w, rod(b["d"] / 2, b["out"], axis="y"), [(x, r[3] + .05, b["z"])], look, kg=.02, label="ASSUMED")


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
    g, a, w = Group("PWR"), Group("AUT"), Group("WAT"); small(g, a); low_box(g); buttons(g, a); mats(w, a); return Model("electric_places", g.parts + a.parts + w.parts, ("travel", "home"))
