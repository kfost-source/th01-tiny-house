# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Overflow and vents of the dirty tanks, frost outlet under the floor, the heater's sump with its two ways out, the parts of water bay and heater bay. Plan axes. The sleeves in floor and roof are the strips with which the house closes the edge of every hole, 3 mm of glass fibre; built round.

Places: water/plumbing/plumbing.yaml. Sizes chosen here: cad/route/waterways.yaml. DESIGN STAGE.
"""
import math
import yaml
from build123d import Location, Polyline, extrude, make_face
from spec import ROOT, Model
from models.ceiling_water import cube, joined, less, one, straight
from models.shapes import Group, at_z, box, group, pipe, rod, soft
D = group("waterways"); P = yaml.safe_load((ROOT / "water/plumbing/plumbing.yaml").read_text(encoding="utf-8")); A0 = [(0, 0, 0)]; T = D["sheet"]
PE, GF, AL, ST = ("FIN-QO-PIPE", "polyethylene"), ("FIN-GFRP-GREY", "glass_fibre_profile"), ("FIN-QO-ALU", "aluminium"), ("FIN-QO-STEEL", "stainless"); LID = ("FIN-QO-LID", "polyethylene"); X, V, F = P["rear_tank_overflow"], P["rear_tank_vent"], P["front_tank_vent"]; H, HB = P["heater_outlet"], P["heater_bay"]; HB_CORNER = H["corner_free"]; B = P["places"]["water_bay"]


def tube(way, od, bore, bend=None):
    way = [tuple(p) for p in way]; r = D["bend"] if bend is None else bend; return pipe(way, od, 0, r) - pipe(way, bore, 0, r)


def dirty_tanks(g):
    """Overflow with cap, flap and warm end; the vents of rear and front tank up to the roof."""
    o, b = X["outside_mm"], X["bore_mm"]; w = X["way"]; crest = w[1]; cap = X["cap"]; x, y = cap["at"]; z0, z1 = cap["z"]; top = w[3][2]
    main = pipe([tuple(p) for p in w], o, 0, D["bend"]); up = [tuple(p) for p in V["way"]]; run = main + rod(o / 2, z0 + 6 - top, (x, y, top)); s = run - pipe([tuple(p) for p in w], b, 0, D["bend"]) - rod(b / 2, 60, (x, y, top)) - straight(up[0], up[1], b / 2)
    g.add("WST-4301", "Overflow of the rear dirty tank, through the water bay to the open", one(s), A0, *PE); g.add("WST-4302", "Screwed cap over the overflow's flap", rod(cap["across"] / 2, z1 - z0, (x, y, z0)) - rod(o / 2 + .05, 6.1, (x, y, z0 - .01)), A0, *LID); f = X["flap"]["z"]; g.add("WST-4303", "Dry flap in the overflow, outline", rod(b / 2 - .05, f[1] - f[0], (x, y, f[0])), A0, "FIN-QO-DARK", kg=D["kg"]["flap"], label="ASSUMED", level="L1")
    end = [(x, y, X["warm_tail"]["z_below"]), tuple(w[4]), tuple(w[5])]; s = joined(end, o / 2 + D["foam"]) - joined(end, o / 2 + .05) - main; g.add("WST-4304", "Foam round the overflow's end, with its heating cable", one(s), A0, "FIN-QO-LINER", kg=.05, label="ASSUMED")
    # vents: rear one from the overflow's crest up through the roof, plastic below the ceiling, metal above
    r0, r1 = D["roof"]; o, b = V["outside_mm"], X["bore_mm"]; low = up[:-1] + [(*up[-1][:2], r0 - .05)]; rear = pipe(low, o, 0, D["bend"]); grey = [tuple(p) for p in F["grey"]]; gr = pipe(grey, F["outside_mm"], 0, D["bend"]); toi = [tuple(p) for p in F["toilet"]]; tr = pipe(toi, F["outside_mm"], 0, D["bend"]); hole = lambda q: pipe(q, b, 0, D["bend"])
    g.add("WST-4305", "Vent of the rear dirty tank, from the overflow's crest to the ceiling", one(rear - hole(low) - main - hole(grey)), A0, *PE); g.add("WST-4306", "Vent of the front tank's grey chamber, up the bath's corner and along the ceiling to the rear vent", one(gr - hole(grey) - rear - hole(toi)), A0, *PE); g.add("WST-4307", "Vent of the toilet chamber, joins the grey one over the highest rim", one(tr - hole(toi) - gr), A0, *PE)
    e = D["roof_end"]; x, y = V["roof_hole"]; m = rod(o / 2, V["top_z"] - r0, (x, y, r0)) + rod(e["flange"][0] / 2, e["flange"][1], (x, y, r1 + .05)) - rod(o / 2 - e["t"], 999, (x, y, r0 - 1)); g.add("WST-4308", "End of the vent over the roof, metal, with its flange", m, A0, *AL)
    q = [(x, y, 2010), (x, y, r0 - .1)]; s = straight(*q, o / 2 + D["foam"]) - straight(q[0], (x, y, r0 + 9), o / 2 + .1) - pipe(grey, F["outside_mm"] + .4, 0, D["bend"]); g.add("WST-4309", "Foam round the vent under the ceiling", one(s), A0, "FIN-QO-LINER", kg=.02, label="ASSUMED")
    c = F["cover"]; g.add("WST-4310", "Cover round both vents in the bath's corner", cube(c) - cube([c[0] + 1, c[1] - 1, c[2] + 1, c[3] - 1, c[4] - 1, c[5] + 1]), A0, "FIN-QO-ALUPALE", "aluminium")


def frost_outlet(g):
    q = D["frost"]; w = P["rear_corner_outlet"]["pipe"]; z = q["z"]; mo, mi, mz = q["mouth"]; way = [(*w[0], mz)] + [(*p, h) for p, h in zip(w, z)]; r = q["od"]; x, y = w[0]; s = pipe(way, r, 0, 35) + rod(mo / 2, q["start"] - mz, (x, y, mz)) + rod(q["flange"][0] / 2, q["flange"][1], (x, y, .05)) - rod(mi / 2, 99, (x, y, mz + 2)) - pipe([(x, y, mz + 9)] + way[1:], q["bore"], 0, 35); g.add("FRS-4301", "Frost outlet of the rear corner, under the floor and out behind the rear wheel", one(s), A0, *PE)
    a, t = q["strap"]
    for i, (u, v, top) in enumerate(q["hang"]):
        along = i == 0; h = z[0] - (w[0][1] - v) * .05 if along else z[1] - (w[1][0] - u) * .05; R = r / 2 + .9; ring = rod(R + t, a, (0, -a / 2, 0), "y") - rod(R, a + 2, (0, -a / 2 - 1, 0), "y"); ear = box(t, a, top - h - R - .1, (-t / 2, -a / 2, R + .1)) + box(40, a, t, (-20, -a / 2, top - h - t)); s = one(ring + ear); g.add(f"FRS-{4302 + i}", f"Strap {i + 1} that hangs the frost outlet from the floor", s, [Location((u, v, h), (0, 0, 0 if along else 90))], *ST)


def sump(g):
    """Closed box round both frost drains of the heater, its weir, the pipe outdoors, the second way into the front tank, relief funnel and pipe."""
    q = H["sump"]; b = list(q["box"]); x0, x1, y0, y1, z0, z1 = b; w = q["weir"]; px, py = H["pipe"][0][:2]; sec = [tuple(p) for p in H["second_way"]["pipe"]]; od, bore = H["outside_mm"], H["bore_mm"]; so, sb = H["second_way"]["outside_mm"], H["second_way"]["bore_mm"]; rx, ry = H["relief_pipe"]["way"][0][:2]; lid = 2
    s = cube([*b[:5], z1 - lid]) - cube([x0 + T, x1 - T, y0 + T, y1 - T, z0 + T, z1]) + cube([x0 + T - .1, x1 - T + .1, w["y"] - T / 2, w["y"] + T / 2, z0 + .1, w["z"]]) - rod(od / 2 + .05, 30, (px, py, z0 - 5)) - cube([x1 - T - 1, x1 + 1, y0 + T, w["y"] - T / 2, z0 + T + .2, sec[0][2] + sb / 2 - 1]); g.add("HOT-4301", "Sump under the heater's two frost drains, with its weir", one(s), A0, *LID)
    names = list(H["valves"]); rods = {n: H["valves"][n] for n in names}; r = H["rods"]["thick"] / 2; half = py
    for i, (a, c) in enumerate(((y0, half), (half, y1))): s = cube([x0, x1, a + (.05 if i else 0), c, z1 - lid + .05, z1]); s = s - rod(9.1, 20, (rx, ry, z1 - 9)); s = [s := s - rod(r + .1, 20, (x, y, z1 - 9)) for x, y, _ in rods.values()][-1]; g.add(f"HOT-{4302 + i}", f"Lid of the sump, half {i + 1}", one(s), A0, *LID)
    v = D["valve"]
    for i, (n, (x, y, z)) in enumerate(rods.items()): g.add(f"HOT-{4304 + i}", f"Frost drain {n} of the heater, outline", rod(v["across"] / 2, v["high"], (x, y, z)), A0, "FIN-QO-ZINC", kg=D["kg"]["heater valve"], label="ASSUMED", level="L1"); g.add(f"HOT-{4306 + i}", f"Rod up from the knob of {n}", rod(r, H["rods"]["to_z"] - z - v["high"], (x, y, z + v["high"])), A0, *AL)
    (xa, ya, _), (xb, _, _) = rods.values(); g.add("HOT-4308", "Lever that turns both rods", cube([xa - 9, xb + 9, ya - 6, ya + 6, H["rods"]["to_z"], H["rods"]["to_z"] + 6]) + cube([xb - 2, xb + 7, ya - 6, ya + 60, H["rods"]["to_z"], H["rods"]["to_z"] + 6]), A0, "FIN-QO-SAFETY", kg=.05, label="ASSUMED")
    s = straight(H["pipe"][1], H["pipe"][0], od / 2) - straight((px, py, -999), (px, py, 99), bore / 2); g.add("HOT-4309", "Heater's drain pipe, out under the floor", s, A0, *PE); g.add("HOT-4310", "Dry flap in the heater's drain pipe, outline", rod(bore / 2 - .05, 50, (px, py, -60)), A0, "FIN-QO-DARK", kg=D["kg"]["flap"], label="ASSUMED", level="L1")
    g.add("HOT-4311", "Second way of the heater's sump, into the front dirty tank", joined([(x1 + .5, *sec[0][1:]), sec[1], (*sec[2][:2], D["tank_top"] + .05)], so / 2) - joined(sec, sb / 2), A0, *PE); t = H["tape"]["box"]; g.add("HOT-4312", "Leak tape in the sump", cube([*t[:4], z0 + T, z0 + T + 1.5]), A0, "FIN-QO-YELLOW", kg=D["kg"]["tape"], label="ASSUMED", level="L1")
    rw = [tuple(p) for p in H["relief_pipe"]["way"]]; f = HB["relief_funnel"]["box"]; g.add("HOT-4313", "Pipe from the relief valves' funnel into the sump", straight(rw[1], (rx, ry, f[4] + T), 9) - rod(7.5, 999, (rx, ry, 0)), A0, *PE); g.add("HOT-4314", "Funnel for the heater's relief valves", cube(f) - cube(less(f, T, (5,))) - rod(9.05, 30, (rx, ry, f[4] - 9)), A0, *LID)


def heater_bay(g):
    c = HB["coil"]; x, y = c["middle"]; r = c["across"] / 2; z0, z1 = c["z"]; top = 380; v = HB["vessel_AC_104"]; k = D["kg"]
    g.add("HOT-4321", "Coil of the hot water's delay, outline", rod(r, z1 - z0, (x, y, z0)) - rod(r - 16, 999, (x, y, 0)) + cube([x - r + 4, x + r - 4, y - 9, y + 9, top + .1, z0 + 6]), A0, "FIN-QO-PIPE", kg=k["coil"], label="CALCULATED", level="L1")
    g.add("HOT-4322", "Second hot valve XV-106 and the vessel's tee, outline", rod(14, v["z"][0] - z0 - 6, (x, y, z0 + 6)), A0, "FIN-QO-ZINC", kg=k["house valve"], label="ASSUMED", level="L1"); g.add("HOT-4323", "Vessel AC-104 that gives the first hot water", rod(v["across"] / 2, v["z"][1] - v["z"][0], (x, y, v["z"][0])), A0, *ST[:1], kg=k["vessel"], label="SOURCED")
    p = HB["parts_space"]; q = HB["heater_side"]; plate = cube([p[0] + 5, p[1], 1890, p[3], top + .1, top + 4])
    for n in ("XV-105", "TMV-4", "HV-102", "FL-101"): plate += rod(17, 60, (*q[n], top + 3))
    g.add("HOT-4324", "First hot valve, mixer, by-pass and flow switch on their plate, outline", one(plate), A0, "FIN-QO-ZINC", kg=k["mixer group"], label="ASSUMED", level="L1")
    b = HB["buttons"]["box"]; g.add("HOT-4325", "Hand-held box with the buttons FILL and RINSE, parked under the third tread", cube(b), A0, "FIN-QO-DARK", kg=k["buttons"], label="ASSUMED", level="L1"); g.add("HOT-4326", "Holder of the hand-held box", cube([b[1] - 30, b[1], 1638.05, b[2] - .05, b[4] - 20, b[5]]) + cube([b[1] - 30, b[1], b[2] - 8, b[3], b[4] - 3, b[4] - .05]), A0, *AL)
    e = HB["entry"]
    for i, (n, d, w) in enumerate((("cold", 15.9, 12.07), ("hot", 12.7, 8.89))): z = e[n][2]; way = [(e[n][0], 1638.05, z), (e[n][0], 1760, z), (p[0], 1760, z)]; g.add(f"HOT-{4327 + i}", f"{n.capitalize()} pipe from the bath into the heater bay", tube(way, d, w, 24), A0, *PE)


def holders(g):
    """What holds the water treatment in the rear corner: cradle of the pressure tank with bands and straps, sheet of pump, lamp and house valve, angle of the filter. Boxes: water_bay_holder in plumbing.yaml."""
    W, H = P["water_bay_holder"], D["holder"]; Q = {k: cube(v) for k, v in W["pieces"].items()}; pc = W["pieces"]; e = .05; G = W["groups"]; tank, low, filt = G.values(); tank, low = ({**v, "a": H["sun_bolts"]} for v in (tank, low)); m6 = H["bolt"]; deep = m6["into_wall"]
    def holes(q, y0, y1): return [rod(m6["d"] / 2 + .25, y1 - y0 + 2, (a, y0 - 1, z), "y") for a in q["a"] for z in q["z"]]
    s = sum((Q[k] for k in pc if "pressure tank" in k or "upright" in k), start=Q["sheet of the pressure tank"]); b = P["places"]["water_bay"]["AC-101"]["body"]; cx, cy, r = (b[0] + b[1]) / 2, (b[2] + b[3]) / 2, (b[1] - b[0]) / 2; face = pc["sheet of the pressure tank"][3]; ends = H["lugs"]
    for x, side in zip(ends, (1, -1)):
        for z in W["band"]["at_z"]: s = s + cube([*sorted((x + side * .3, x + side * 5.3)), face - .1, face + 9, z - 8, z + 8])
    for h in holes(tank, .1, face): s = s - h
    g.add("FRS-4332", "Sheet of the pressure tank on the sun wall with two ribs whose feet carry it", one(s), A0, *AL)
    top = pc["sheet of the pressure tank"][5]; ribs = [pc[f"upright of rib {i}"][:2] for i in (1, 2)]; foot = pc["rib and foot of the pressure tank 1"]; z0, z1 = b[4], b[5]; R = H["shoulder"]
    def fat(d): return Location((cx, cy, z0 - d)) * soft(rod(r + d, z1 - z0 + 2 * d), R + d, lambda q: at_z(0)(q) or at_z(z1 - z0 + 2 * d)(q))      # the tank as drawn, grown by d on every side
    near = fat(e); y1 = pc["upright of rib 1"][3]
    for i, q in enumerate(ribs): g.add(f"FRS-{4344 + i}", f"Rubber saddle on foot {i + 1}, up to the tank's round bottom", biggest(cube([*q, 26, foot[3], foot[5] + e, z0 + 20]) - near), A0, "FIN-QO-SEAL", "rubber"); g.add(f"FRS-{4346 + i}", f"Rubber strip between upright {i + 1} and the tank", biggest(cube([*q, y1 + e, y1 + 2, z0 + R, top - 1]) - near), A0, "FIN-QO-SEAL", "rubber")
    # band round the tank, from lug to lug, over both straps, with rubber between them at the front
    t = W["band"]["thick"]; w = W["band"]["wide"]; rub = H["rubber"]; ang = range(-35, 36, 5); soft_ = range(-20, 21, 5); wrap = lambda d: hull([(cx + (r + d) * math.cos(u), cy + (r + d) * math.sin(u)) for u in (math.radians(k) for k in range(0, 360, 3))] + [(cx + (r + rub + d) * math.sin(math.radians(k)), cy + (r + rub + d) * math.cos(math.radians(k))) for k in ang] + [(ends[0] - (d - e), face + e), (ends[1] + (d - e), face + e)])
    outer, inner = wrap(e + t), wrap(e); ring = extrude(make_face(Polyline(*[(*p, 0) for p in outer], close=True)), w) - Location((0, 0, -1)) * extrude(make_face(Polyline(*[(*p, 0) for p in inner], close=True)), w + 2) - cube([cx - 200, cx + 200, face - 5, face + .5, -5, w + 5])
    ring = ring - cube([ends[0] + 1, ends[1] - 1, face - 5, face + 6, -5, w + 5]); zs = [z - w / 2 for z in W["band"]["at_z"]]; g.add("FRS-3658", "Band that holds the pressure tank back into its two ribs, clasp still to be drawn", one(ring), [(0, 0, z) for z in zs], "FIN-QO-STEEL", "stainless")
    arc = [(cx + (r + rub) * math.sin(math.radians(k)), cy + (r + rub) * math.cos(math.radians(k)), 0) for k in soft_] + [(cx + (r + e) * math.sin(math.radians(k)), cy + (r + e) * math.cos(math.radians(k)), 0) for k in reversed(soft_)]; g.add("FRS-4335", "Rubber under that band at the tank's front", one(extrude(make_face(Polyline(*arc, close=True)), w) - Location((cx, cy, -5)) * rod(r + e, w + 10)), [(0, 0, z) for z in zs], "FIN-QO-SEAL", "rubber")
    q = W["over_the_top"]; t = q["thick"]; shell = fat(e + t) - near
    for i, x in enumerate(q["x"]):
        a = [x - q["wide"] / 2, x + q["wide"] / 2]; s = shell & (cube([*a, foot[3] + e, cy + 2 * r, z0 - 9, z1 + 9]) + cube([*a, -9, foot[3] + 1, top + e, z1 + 9])); s = s - cube([*a, foot[3] - 90, foot[3] + e, z0 - 9, z0 + 9])
        s = s + cube([*a, foot[3] + e, foot[3] + e + t, foot[4] + 4, z0 - e]) + (cube([*a, .3, 30, top + e, top + e + t]) - fat(e)); g.add(f"FRS-{4336 if i == 0 else 4348}", f"Strap {i + 1} over the pressure tank from a rib's foot to the sheet's upper edge, against the upward jump", biggest(s), A0, "FIN-QO-STEEL", "stainless")
    # pump, lamp, house valve, small vessel, cold switches
    s = Q["sheet of lamp, valve and pump"] + Q["pump's arm"] + Q["pump's back plate"] + Q["tongue's root"] + Q["tongue over the two cold switches"]; back = pc["sheet of lamp, valve and pump"][3]
    for h in holes(low, .1, back): s = s - h
    g.add("FRS-4313", "Sheet on the sun wall with the pump's arm and the tongue of the cold switches", one(s), A0, *AL); B_ = P["places"]["water_bay"]
    for i, n in enumerate(("UV-101", "XV-102", "AC-103")):
        q = B_[n]["body"]; m = (q[0] + q[1]) / 2; z = (q[4] + q[5]) / 2; g.add(f"FRS-{(4317, 4319, 4337)[i]}", f"Clip that holds {n} to that sheet, outline", cube([m - 12, m + 12, back + e, q[2] - e, z - 18, z + 18]), A0, *AL)
    p = B_["P-101"]["body"]; pb = pc["pump's back plate"]; g.add("FRS-4338", "Rubber foot of the pump", rod(6, p[2] - pb[3] - 2 * e, (0, 0, 0), "y"), [(x, pb[3] + e, z) for x in (pb[0] + 12, pb[1] - 12) for z in (pb[4] + 15, pb[5] - 25)], "FIN-QO-SEAL", "rubber")
    sw = P["places"]["cold_switches"]; a, b2 = sw["PS-102"]["body"], sw["PS-104"]["body"]; tg = pc["tongue over the two cold switches"]; x = (a[0] + a[1]) / 2; y = H["switch_band"]; ring = cube([a[0] - 1, a[1] + 1, y, y + 12, b2[4] - 1, tg[4] - e]); c = [((q[0] + q[1]) / 2, (q[4] + q[5]) / 2, (q[1] - q[0]) / 2 + e) for q in (a, b2)]
    ring = ring - cube([a[0] - .5, a[1] + .5, y - 1, y + 13, b2[4] - .5, tg[4] - .55]) + cube([x - 1, x + 1, y, y + 12, a[5] - 1, tg[4] - e]) + cube([x - 1, x + 1, y, y + 12, b2[5] - 1, a[4] + 1])
    for u, z, rr in c: ring = ring - rod(rr, 14, (u, y - 1, z), "y")
    g.add("FRS-4339", "Thin band that hangs both cold switches from the tongue, outline", biggest(ring), A0, "FIN-QO-STEEL", "stainless")
    # filter
    s = Q["filter's angle, wall side"] + Q["filter's angle, finger 1"] + Q["filter's angle, finger 2"]; k = pc["filter's angle, wall side"]
    for a in filt["a"]:
        for z in filt["z"]: s = s - rod(m6["d"] / 2 + .25, 9, (k[0] - 2, a, z), "x")
    g.add("FRS-4315", "Angle on the rear wall with two fingers over the filter's head", one(s), A0, *AL); f = B_["F-101"]["body"]; fx = (f[0] + f[1]) / 2; fing = pc["filter's angle, finger 1"]
    g.add("FRS-4340", "Spacer between the filter's head and a finger, its screw by the chosen filter", rod(7, fing[4] - f[5] - 2 * e, (0, 0, f[5] + e)), [(fx, y, 0) for y in H["spacers"]], *AL)
    # bolts, heads and the part in the sheet; and in the bushes of the wall plates (shell_points.yaml)
    def bolt(t): return rod(m6["d"] / 2, t + deep, (0, -deep, 0), "y") + rod(m6["washer"] / 2, 1.6, (0, t, 0), "y") + rod(m6["head"] / 2, 6, (0, t + 1.6, 0), "y")
    for n, q, t in (("FRS-4341", tank, face), ("FRS-4342", low, back)): g.add(n, f"Bolt M6 of the {'pressure tank' if q is tank else 'pump and lamp'}'s sheet, in its bush", one(bolt(t - .15)), [(a, .1 + e + .05, z) for a in q["a"] for z in q["z"]], *ST)
    t = k[1] - k[0]; g.add("FRS-4343", "Bolt M6 of the filter's angle, in its bush", one(rod(m6["d"] / 2, t + deep, (0, 0, 0), "x") + rod(m6["washer"] / 2, 1.6, (-1.6, 0, 0), "x") + rod(m6["head"] / 2, 6, (-7.6, 0, 0), "x")), [(k[0] - e, a, z) for a in filt["a"] for z in filt["z"]], *ST)


def hull(p):
    """Outline round points, turning left."""
    p = sorted(set(p)); out = []
    for q in (p, p[::-1]):
        h = []
        for c in q:
            while len(h) > 1 and (h[-1][0] - h[-2][0]) * (c[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (c[0] - h[-2][0]) <= 1e-9: h.pop()
            h.append(c)
        out += h[:-1]
    return out


def biggest(s): return max(s.solids(), key=lambda q: q.volume)


def water_bay(g):
    k = D["kg"]; t = B["tray_in_the_water_bay"] if "tray_in_the_water_bay" in B else P["places"]["tray_in_the_water_bay"]; hx, hy = P["rear_corner_outlet"]["pipe"][0]; ox, oy = P["caught_water"]["own_hole"]["at"]
    s = cube(t) - cube(less(t, 1, (5,)))
    for x, y, r in ((hx, hy, 28), (ox, oy, 14)): s = s + rod(r + 1, t[5] - t[4], (x, y, t[4])) - rod(r, 60, (x, y, -5))
    q = P["rear_tank_overflow"]; s = s - rod(q["outside_mm"] / 2 + .2, 60, (*q["cap"]["at"], -5)); g.add("FRS-4311", "Tray under the whole water bay, collars round both holes", one(s), A0, *LID)
    body = lambda n: B[n]["body"]
    p = body("P-101"); g.add("FRS-4312", "Pump P-101, outline", cube(p), A0, "FIN-QO-DARK", kg=k["pump"], label="ASSUMED", level="L1")
    f = body("F-101"); r = (f[1] - f[0]) / 2; x, y = (f[0] + f[1]) / 2, (f[2] + f[3]) / 2; g.add("FRS-4314", "Filter F-101, outline", rod(r, f[5] - f[4], (x, y, f[4])), A0, "FIN-QO-TANKTYPED", kg=k["filter"], label="ASSUMED", level="L1")
    for i, (n, words, kg) in enumerate((("UV-101", "Lamp UV-101", "lamp"), ("XV-102", "House valve XV-102", "house valve"))):
        b = body(n); g.add(f"FRS-{4316 + 2 * i}", f"{words}, outline", cube(b), A0, "FIN-QO-STEEL", kg=k[kg], label="ASSUMED", level="L1")
    x, y, z = B["FT-101"]; u = body("UV-101"); top = B["VB-102"][2]; g.add("FRS-4320", "Flow meter FT-101 and flow switch FS-102 over the lamp, outline", rod(14, top - u[5], (x, y, u[5])), A0, "FIN-QO-DARK", kg=k["meters"], label="ASSUMED", level="L1")
    a = B["AC-103"]; b = a["body"]; x, y = (b[0] + b[1]) / 2, (b[2] + b[3]) / 2; r = (b[1] - b[0]) / 2; g.add("FRS-4321", "Vessel AC-103 that gives the first cold water", rod(r, b[5] - b[4], (x, y, b[4])), A0, "FIN-QO-STEEL", kg=k["vessel"], label="SOURCED")
    sw = P["places"]["cold_switches"]; d = P["ceiling_way"]["outside_mm"]["h"]; ln = [tuple(v) for v in a["line"]]; s = pipe(ln, d, 0, 18) + rod(7, b[4] - ln[2][2], ln[2]); s6, s4 = sw["PS-102"]["body"], sw["PS-104"]["body"]; s += straight((x, y, 174), (4484, 45, 177), 5) + straight((4484, 45, 177), (4484, s6[2], 177), 5) + straight((4484, 45, 124), (4484, 45, 133), 5) + straight((4484, 45, 133), (4484, s4[2], 133), 5)
    s = s - cube(u) - straight((*ln[-1][:2], 50), (*ln[-1][:2], 200), 14.3); g.add("FRS-4322", "Line from the lamp past the vessel and both pressure switches to the riser's foot, outline", one(s), A0, "FIN-QO-PIPE", "polyethylene", level="L1")
    for i, (n, b) in enumerate((("PS-102", s6), ("PS-104", s4))): g.add(f"FRS-{4323 + i}", f"Pressure switch {n}, outline", rod((b[1] - b[0]) / 2, b[3] - b[2] - .05, ((b[0] + b[1]) / 2, b[2] + .05, (b[4] + b[5]) / 2), "y"), A0, "FIN-QO-ZINC", kg=k["switch"], label="ASSUMED", level="L1")
    b = next(v["box"] for v in P["guards"] if v["id"] == "PS-101"); g.add("FRS-4325", "Pressure switch PS-101 on the filter's outlet, outline", cube([*b[:4], f[5] + .05, b[5]]), A0, "FIN-QO-ZINC", kg=k["switch"], label="ASSUMED", level="L1")
    v = D["frost_valves"]; r = v["across"] / 2; z0, z1 = v["z"]
    for i, n in enumerate(("DV-102", "DV-104", "DV-106")): x, y, _ = B[n]; g.add(f"FRS-{4326 + i}", f"Frost valve {n}, outline", rod(r, z1 - z0, (x, y, z0)), A0, "FIN-QO-ZINC", kg=k["frost valve"], label="ASSUMED", level="L1")
    m = D["metal"]; t, (z0, z1) = m["t"], m["z"]; e = 2.05; wall = 4676 - e;      # over the inside angle in the corner, 2 thick
    (x2, y2, _), (x4, y4, _), (x6, y6, _) = (B[n] for n in ("DV-102", "DV-104", "DV-106")); s = cube([x2 - t / 2, wall, e, e + t, z0, z1]) + cube([x2 - t / 2, x2 + t / 2, e, y2 - r - .05, z0, z1]) + cube([wall - t, wall, e, y6 + 5, z0, z1]) + cube([x4 + r + .05, wall, y4 - 5 - t / 2, y4 - 5 + t / 2, z0, z1]) + cube([x6 + r + .05, wall, y6 - 1 - t / 2, y6 - 1 + t / 2, z0, z1]); g.add("FRS-4329", "Metal from the walls to the three frost valves", one(s), A0, *AL)
    q = P["gauge_valves"]["AC-101"]["plate"]; g.add("FRS-4330", "Plate with the filling valves of both vessels", one(cube(q) + cube([4535, 4559, D["holder"]["band_front"] + .05, q[2] + 1, 652, q[5]])), A0, "FIN-QO-ALU", kg=k["gauge"], label="ASSUMED")
    w = [tuple(p) for p in P["places"]["suction_way"]]; sx, sy, sz = w[-1]; px, py, pz = P["places"]["water_bay"]["P-101"]["port"]; s = tube([*w, (x6 - r - 1.6, y6 + 2, D["frost_valves"]["z"][1] - 14)], 19, 15, 16) + tube([(sx, sy, sz + 1), (px, py, sz + 32), (px, py, pz - .05)], 19, 15, 16)      # to the frost valve and up to the pump's port
    g.add("FRS-4331", "Suction pipe, last piece in the water bay, to the pump and its frost valve", one(s), A0, *PE)


def shelf_way(): c = F["cover"]; return [c[0], c[1], c[2], c[3], 2050, F["grey"][1][2] + 20]


def heater_corner(): return [*HB_CORNER[:4], 0, 381]


def model(p):
    w = Group("WAT"); dirty_tanks(w); frost_outlet(w); sump(w); heater_bay(w); water_bay(w); holders(w); return Model("waterways", w.parts)
