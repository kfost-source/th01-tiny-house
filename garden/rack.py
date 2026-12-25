# SPDX-License-Identifier: GPL-3.0-or-later
"""A light rack for trays, shelves, lamps and gutters: parts, weight, price and strength (reports/gate-3/garden-rack.md).   python garden/rack.py
Places: floor plan gooseneck-7400 (branch gate2/interior-short, second version, af72790). CALCULATED by hand formulas from SOURCED products and ASSUMED loads; no CAD, no FEM, nothing built."""
import csv
from math import pi, sqrt
from pathlib import Path
HERE = Path(__file__).resolve().parent; G = 9.81; IN, LB, FT = 25.4, .45359, .3048
TUBE = {"1.5": dict(a=1.5 * IN, t=IN / 8, kg=.8004 * LB / FT, usd=40.02 / 6 / FT), "1": dict(a=IN, t=IN / 8, kg=.5088 * LB / FT, usd=27.68 / 6 / FT), "1 thin": dict(a=IN, t=IN / 16, kg=.30 * LB / FT, usd=20 / 6 / FT)}      # kg and usd per m. speedymetals.com 4678 and 4681; thin: weight metalsdepot.com T31116, price ASSUMED
for v in TUBE.values(): i = v["a"] - 2 * v["t"]; v["I"] = (v["a"] ** 4 - i ** 4) / 12; v["Z"] = 2 * v["I"] / v["a"]; v["A"] = v["a"] ** 2 - i ** 2
YIELD = dict(tube=110.0, sheet=159.0, bolt=450.0)                              # N/mm2: 6063-T52, 5052-H32, stainless A4-70 M6: usual handbook minimum values, to be read off the delivery's certificate
SHEET, LINER = .6912 * LB / FT ** 2, 10.1 * LB / (32 * FT ** 2); T, LIP = 1.27, 15; E = 69000.0                          # kg/m2: 5052-H32 of 0.050 in (speedymetals.com 1938); HDPE of 1/16 in for food contact (usplastic.com 46010)
USD = dict(sheet=12.10 / (2 * FT ** 2), liner=92.19 / (32 * FT ** 2))          # per m2; small cuts of sheet, a full sheet costs less
LOAD = dict(up_down=3.0, forward=.8, sideways=.5); SF = 1.5                    # SAF-08, in g
WET = dict(tray=26.0, high=10.0, low=8.0, vine_gutter=10.0, vines=15.0)         # kg on the road without the pan: root tray (17.5 kg wet clay and roots of the 35 kg list, plants, water), a shelf of wet mats and leaves with its lamps, the vines' gutter, vines with fruit. ASSUMED


PANS = dict(trays=(780, 640, 60, 3, 3), high=(945, 600, 35, 3, 2), low=(660, 560, 35, 2, 3))      # mm: length, width, rim; ribs, number. Two high shelves: nobody reaches a third (garden/fit_plan.py)
LOOSE = (400, 275, 30, 4)                                                      # mm and number to a high shelf: loose trays in two rows, bent from the liner's sheet, open at the gutter's end


def pan(long, wide, rim, ribs):
    """Folded sheet with a lift-out liner; a 15 mm lip along the top edge, ribs of thin 1 in tube under it, across the short way. kg and usd."""
    a = (long * wide + 2 * (long + wide) * (rim + LIP)) / 1e6; b = (long * wide + 2 * (long + wide) * rim) / 1e6; r = ribs * wide / 1000; return a * SHEET + r * TUBE["1 thin"]["kg"], b * LINER, a * (USD["sheet"] + USD["liner"]) * 1.25 + r * TUBE["1 thin"]["usd"] + 50      # 25% offcut; 25 usd for folding, 25 for welding the liner's corners, ASSUMED


def loose_tray(): l, w, rim, _ = LOOSE; return (l * w + 2 * (l + w) * rim) / 1e6 * LINER


def parts(high=PANS["high"][4], loose=True):
    """high: number of high shelves; loose: with loose trays. (group, part, number, kg each, usd each, label, product)."""
    t = lambda k, mm: (TUBE[k]["kg"] * mm / 1000, TUBE[k]["usd"] * mm / 1000); P = []
    def add(g, n, q, kg, usd, label, what): P.append((g, n, q, round(kg, 2), round(usd, 2), label, what))
    S15, S1 = "6063-T52 square tube 1-1/2 x 1/8 in, speedymetals.com 4678", "6063-T52 square tube 1 x 1/8 in, speedymetals.com 4681"; PAN, LIN = "5052-H32 sheet 0.050 in, speedymetals.com 1938, folded; ribs thin 1 in tube", "HDPE sheet 1/16 in, food contact, usplastic.com 46010"
    for g, (l, w, rim, ribs, n) in PANS.items():
        n = high if g == "high" else n; m, li, u = pan(l, w, rim, ribs); add(g, "Pan that carries itself", n, m, u, "CALCULATED", PAN); add(g, "Lift-out liner", n, li, 0, "CALCULATED", LIN + " (price in the pan)")
    add("trays", "Front rail", 1, *t("1.5", 1980), "CALCULATED", S15); add("trays", "Foot of the two front posts, floor to rail", 2, *t("1.5", 505), "CALCULATED", S15); add("trays", "Back rail on the wall", 1, *t("1", 1980), "CALCULATED", S1)
    add("trays", "End frame beside the window: front post, wall upright, 3 ties", 2, *t("1", 2 * 1900 + 3 * 720), "CALCULATED", S1); add("trays", "Lamp rail from end frame to end frame", 2, *t("1", 1930), "CALCULATED", S1)
    add("trays", "Vine gutter, folded sheet with liner, 330 mm developed", 1, 1.98 * .33 * (SHEET + LINER), 45, "CALCULATED", PAN); add("trays", "Top rail for the vines' strings", 1, *t("1", 1980), "CALCULATED", S1); add("trays", "Gutter with two 25 mm outlets and strainers", 6, .30, 18, "ASSUMED", LIN); add("trays", "Tie net and strings", 1, .3, 15, "ASSUMED", "any plastic trellis net")
    add("high", f"End frame: 2 uprights, {high + 1} rungs", 2, *t("1", 2 * 1125 + (high + 1) * 550), "CALCULATED", S1); add("high", "Gutter with two 25 mm outlets and strainers", 2 * high, .25, 18, "ASSUMED", LIN)
    if loose: add("high", "Loose tray, 400 x 275 mm, rim 30, one end open", LOOSE[3] * high, loose_tray(), 8, "ASSUMED", LIN)
    add("low", "End frame: 2 uprights, 4 rungs", 2, *t("1", 1160 + 1335 + 4 * 510), "CALCULATED", S1)
    add("lamps", "Shelf lamp, 0.48 m, 23 W: coated LED strip on an open aluminium rail, with its small driver", 2 * high + 6, .35, 47, "ASSUMED", "strip Crescience FLUXstrip cSpec Enhanced, 0.04 kg, EUR 27.90, driver RECOM RCDE-48-1.05, SOURCED (reports/gate-3/garden-lamps.md); rail, clips, exchange rates ASSUMED"); add("lamps", "Bar over root trays and vines, 1.2 m, 70 W, 120 V, IP66", 6, 1.25, 205, "ASSUMED", "Philips production module 3.1, weight SOURCED; no price found, that of a Photontek bar taken"); add("lamps", "Clips, cables, two separated 28 V supplies, dry box", 1, 4.5, 350, "ASSUMED", "two Mean Well DDR-240C-24 of 0.76 kg, SOURCED")
    add("fixing", "Joint: corner plates, 3 mm, two bolts, sleeves", 44 + 4 * high, .08, 5, "ASSUMED", "5052 plate, M6 A4-70"); add("fixing", "Cross bar over a pan, holds liner and plants down, two fixings each", 12 + 2 * high, .13, 6, "ASSUMED", "5052 strip or thin tube"); add("fixing", "Ledge angle on a rung, carries a shelf pan", 6 + 2 * high, .21, 6, "ASSUMED", "aluminium angle 25 x 25 x 3 mm"); add("fixing", "Second plate, two more bolts and metal spacers, end frames beside the window", 12, .25, 8, "ASSUMED", "lock nuts, stated torque"); add("fixing", "Floor fixing at a front foot of the low shelves", 2, .15, 9, "ASSUMED", ""); add("fixing", "Clip that holds a pan down, two bolts", 24 + 4 * high, .04, 3, "ASSUMED", "5052 plate 4 mm, 60 mm wide, bent"); add("fixing", "Wall and floor insert with 100 x 100 x 2 mm plate behind the skin", 40, .09, 9, "ASSUMED", "potted M6 insert; to be chosen with the shell study"); add("fixing", "Bonding strap", 5, .08, 6, "ASSUMED", "SAF-09, 0.1 ohm")
    add("mushrooms", "First mushroom box, as listed", 1, 15.5, 0, "ASSUMED", "not designed here"); s = sum(p[2] * p[3] for p in P if p[0] != "mushrooms"); add("spare", "Not listed: 12%", 1, .12 * s, 0, "ASSUMED", "")
    return P


def bend(w, span): return w * span ** 2 / 8                                    # N/m, m: Nm, as if free at both ends


def pan_check(long, wide, rim, kg):
    """A pan as a channel that spans its long way, with 3 g on it: pressure in the rim's top edge, N/mm2, and what buckles the rim, held at the bottom by the floor and at the top by the lip (k = 4)."""
    a = 2 * rim * T; y = a * rim / 2 / (a + wide * T); I = 2 * (T * rim ** 3 / 12 + T * rim * (rim / 2 - y) ** 2) + wide * T * y ** 2      # the lip is left out here, on the safe side
    return LOAD["up_down"] * kg * G * long / 8 / (I / (rim - y)), 4 * .904 * E * (T / rim) ** 2


def floor_sag(kg, long, wide, gap): q = kg * G / (long * wide); return .0284 * q * gap ** 4 / (E * T ** 3)      # mm at rest between ribs, held at both sides


def checks(shelves=PANS["high"][4], loose=True):
    P = parts(shelves, loose); own = lambda g: sum(p[2] * p[3] for p in P if p[0] == g); R = []
    def add(name, stress, limit): R.append((name, stress, limit, limit / stress))
    q, th = TUBE["1.5"], TUBE["1"]; three = LOAD["up_down"] * G
    trays = 3 * WET["tray"] + own("trays") - 10; line = trays / 2 / 1.98 * three                                                      # N/m on the front rail; the wall takes the other half. The glass front is NOT carried by the rack
    add("Front rail between its feet, 1,080 mm", bend(line, 1.08) * 1000 / q["Z"], YIELD["tube"]); add("Front rail with a whole foot gone, 1,664 mm between the other foot and the end frame", bend(line, 1.664) * 1000 / q["Z"], YIELD["tube"])
    foot = line * (.584 + 1.08) / 2 * 1.15; add("Foot, buckling", foot, pi ** 2 * E * q["I"] / 505 ** 2)                               # 1.15: the rail runs through over the feet
    end = line * 1.664 / 2 + 7.5 * three; mid = end * .72 / 2 * .43; add("End frame, middle tie with a whole foot gone", mid * 1000 / th["Z"], YIELD["tube"])      # 7.5 kg of lamps, rails and posts on each; the middle tie takes 43% (reviewer's frame sum)
    add("End frame, its joint: bolt pairs 60 mm apart on metal spacers, tube wall", mid / .06 / (6.35 * 3.175), 2 * YIELD["tube"])
    add("Top rail of the vines, hung between the end frames, 1,980 mm", bend((WET["vines"] / 1.98 + th["kg"]) * three, 1.98) * 1000 / th["Z"], YIELD["tube"])
    for g, kg in (("trays", WET["tray"] + 5), ("high", WET["high"] + 5), ("low", WET["low"] + 4)): x, b = pan_check(*PANS[g][:3], kg); add(f"Pan, {g}, over its long way", x, min(b, YIELD["sheet"]))
    high = shelves * WET["high"] + own("high"); v = high / 2 * three / 2; add("Rung of a high end frame, front half hangs on all rungs but one", v / shelves * 275 / th["Z"], YIELD["tube"])
    low = 3 * WET["low"] + own("low"); add("Uprights of a low end frame, 0.8 g along the road", low * G * LOAD["forward"] / 4 * 390 / 2 / th["Z"], YIELD["tube"])
    add("Upright of the high shelves, 0.8 g along the road, front pair alone", high * G * LOAD["forward"] / 4 * 330 / 2 / th["Z"], YIELD["tube"])
    add("Lamp rail, 1,930 mm, three bars", bend(3.75 / 1.93 * three, 1.93) * 1000 / th["Z"], YIELD["tube"]); add("Front posts, lamps and posts at 0.8 g along the road", (3.2 * 2 + 6) * G * LOAD["forward"] * 1000 / 4 / th["Z"], YIELD["tube"])
    add("One M6 bolt left at a foot, shear", foot / 20.1, YIELD["bolt"] * .577); fwd = trays / 2 * LOAD["forward"] * G                        # front half of the trays, carried to the wall by the pans as one stiff deck
    m = v / shelves * .275 / .04; add("Rung joint: each of two bolts, 40 mm apart, pressing on the tube's wall", m / (6.35 * 3.175), 2 * YIELD["tube"]); add("Rung joint: bolt shear", m / 20.1, YIELD["bolt"] * .577); add("Rung joint: corner plate 3 x 50 mm", v / shelves * 275 / (3 * 50 ** 2 / 6), YIELD["sheet"])
    add("Rail end on its end frame, one bolt of two open, on the tube's wall", end / (6.35 * 3.175), 2 * YIELD["tube"]); add("Clip of a tray lifted by 3 g, two clips of four carry", (WET["tray"] + 5) * three / 2 * 20 / (60 * 4 ** 2 / 6), YIELD["sheet"]); add("Lamp rail's end, one bolt of two open, on the tube's wall", (6.4 + 1.5) / 2 * three / (6.35 * 3.175), 2 * YIELD["tube"])
    forces = {"Floor, under a front foot, pulled up": foot, "Wall, back rail, up or down": line * 1.98 / 6 * 1.75, "Wall, back rail, pulled out when braking": fwd * .76 / 1.65, "Wall, high shelves, pulled out": v * 600 / 380, "Wall, high shelves, up or down": high / 2 * three / 2, "Low shelves, each of four nuts": low * three / 2, "Wall, end frame beside the window, pulled out": end * 760 / 950, "Wall, vine gutter": (WET["vine_gutter"] + 4) * three / 4, "Vines' top rail, each end": (WET["vines"] / 2 + th["kg"]) * three}
    return R, {k: SF * f for k, f in forces.items()}, dict(trays=trays, high=high, low=low)


def area():
    """Net m2 for leaves and shoots, gutters of 50 mm at both ends and the lips over which the liner lifts out taken off; on the high shelves the loose trays."""
    h, l, t = PANS["high"], PANS["low"], PANS["trays"]; return dict(high=h[4] * LOOSE[3] * LOOSE[0] * LOOSE[1] / 1e6, low=3 * (l[0] - 30) * (l[1] - 30) / 1e6, leaf_tray=(t[0] - 130) * (t[1] - 30) / 1e6)


def mat(): h = PANS["high"]; return (h[0] - 130) * (h[1] - 30) / 1e6              # m2 of one high shelf with one large mat, as first drawn


def total(): return sum(p[2] * p[3] for p in parts())


if __name__ == "__main__":
    P = parts(); g = {}
    for p in P: g[p[0]] = g.get(p[0], 0) + p[2] * p[3]
    with open(HERE / "rack_parts.csv", "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow("group part number kg_each kg usd_each label product".split()); w.writerows([a, b, c, d, round(c * d, 2), e, l, x] for a, b, c, d, e, l, x in P)
    print("kg by group", {k: round(v, 1) for k, v in g.items()}, "total", round(total(), 1), "usd", round(sum(p[2] * p[4] for p in P)))
    R, F, M = checks(); print("kg on the road by group", {k: round(v) for k, v in M.items()})
    for n, s, l, k in R: print(f"{k:6.1f}  {n}: {s:.0f} of {l:.0f}")
    print({k: round(v) for k, v in F.items()})
    for n, kg in (("trays", 31), ("high", 14), ("low", 12)): l, w, rim, ribs, _ = PANS[n]; print(n, "floor sags at rest, mm, with ribs", round(floor_sag(kg, l, w, l / (ribs + 1)), 1), "without", round(floor_sag(kg, l, w, w), 0))
    print("growing area, m2", {k: round(v, 2) for k, v in area().items()}, round(sum(area().values()), 2))
    print("bounce of the front rail, Hz", round(1 / (2 * pi) * sqrt(G / (5 * (M["trays"] / 2 / 1.98 * G / 1000) * 1080 ** 4 / (384 * E * TUBE["1.5"]["I"]) / 1000)), 1))
