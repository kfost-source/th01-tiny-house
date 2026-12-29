# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Overflow and vents of the dirty tanks, frost outlet under the floor, the heater's sump with its two ways out, the parts of water bay and heater bay. Plan axes. The sleeves in floor and roof are the strips with which the house closes the edge of every hole, 3 mm of glass fibre; built round.

Places: water/plumbing/plumbing.yaml. Sizes chosen here: cad/route/waterways.yaml. DESIGN STAGE.
"""
import yaml
from build123d import Location
from spec import ROOT, Model
from models.ceiling_water import cube, joined, less, one, straight
from models.shapes import Group, box, group, pipe, rod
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


def water_bay(g):
    k = D["kg"]; t = B["tray_in_the_water_bay"] if "tray_in_the_water_bay" in B else P["places"]["tray_in_the_water_bay"]; hx, hy = P["rear_corner_outlet"]["pipe"][0]; ox, oy = P["caught_water"]["own_hole"]["at"]
    s = cube(t) - cube(less(t, 1, (5,)))
    for x, y, r in ((hx, hy, 28), (ox, oy, 14)): s = s + rod(r + 1, t[5] - t[4], (x, y, t[4])) - rod(r, 60, (x, y, -5))
    q = P["rear_tank_overflow"]; s = s - rod(q["outside_mm"] / 2 + .2, 60, (*q["cap"]["at"], -5)); g.add("FRS-4311", "Tray under the whole water bay, collars round both holes", one(s), A0, *LID)
    body = lambda n: B[n]["body"]; at = D["bracket"]
    p = body("P-101"); s = cube([4428, 4460, .1, p[2] - .05, 398, 401]) + cube([4428, 4460, p[2] - 3.05, p[2] - .05, 370, 430]) + cube([4428, 4460, .1, 3.1, 370, 430]); g.add("FRS-4312", "Pump P-101, outline", cube(p), A0, "FIN-QO-DARK", kg=k["pump"], label="ASSUMED", level="L1"); g.add("FRS-4313", "Bracket of the pump on the sun wall", one(s), A0, *AL)
    f = body("F-101"); r = (f[1] - f[0]) / 2; x, y = (f[0] + f[1]) / 2, (f[2] + f[3]) / 2; g.add("FRS-4314", "Filter F-101, outline", rod(r, f[5] - f[4], (x, y, f[4])), A0, "FIN-QO-TANKTYPED", kg=k["filter"], label="ASSUMED", level="L1"); s = box(4675.9 - x, 60, 40, (x, y - 30, f[5] - 45)) - rod(r + .05, 99, (x, y, f[5] - 70)); g.add("FRS-4315", "Bracket of the filter on the rear wall", one(s), A0, *AL)
    for i, (n, words, kg) in enumerate((("UV-101", "Lamp UV-101", "lamp"), ("XV-102", "House valve XV-102", "house valve"))):
        b = body(n); g.add(f"FRS-{4316 + 2 * i}", f"{words}, outline", cube(b), A0, "FIN-QO-STEEL", kg=k[kg], label="ASSUMED", level="L1"); m = (b[0] + b[1]) / 2; z = (b[4] + b[5]) / 2; g.add(f"FRS-{4317 + 2 * i}", f"Bracket of {n} on the sun wall", cube([m - 12, m + 12, .1, b[2] - .05, z - 20, z + 20]), A0, *AL)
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
    q = P["gauge_valves"]["AC-101"]["plate"]; g.add("FRS-4330", "Plate with the filling valves of both vessels", one(cube(q) + cube([4535, 4559, 217.85, q[2] + 1, 652, q[5]])), A0, "FIN-QO-ALU", kg=k["gauge"], label="ASSUMED")
    w = [tuple(p) for p in P["places"]["suction_way"]]; sx, sy, sz = w[-1]; px, py, pz = P["places"]["water_bay"]["P-101"]["port"]; s = tube([*w, (x6 - r - 1.6, y6 + 2, D["frost_valves"]["z"][1] - 14)], 19, 15, 16) + tube([(sx, sy, sz + 1), (px, py, sz + 32), (px, py, pz - .05)], 19, 15, 16)      # to the frost valve and up to the pump's port
    g.add("FRS-4331", "Suction pipe, last piece in the water bay, to the pump and its frost valve", one(s), A0, *PE)


def shelf_way(): c = F["cover"]; return [c[0], c[1], c[2], c[3], 2050, F["grey"][1][2] + 20]


def heater_corner(): return [*HB_CORNER[:4], 0, 381]


def model(p):
    w = Group("WAT"); dirty_tanks(w); frost_outlet(w); sump(w); heater_bay(w); water_bay(w); return Model("waterways", w.parts)
