# SPDX-License-Identifier: GPL-3.0-or-later
"""A light rack for trays, shelves, lamps and gutters: parts, weight, price and strength (reports/gate-3/garden-rack.md).   python garden/rack.py
Places: floor plan gooseneck-7400 (branch gate2/interior-short, first version). CALCULATED by hand formulas from SOURCED products and ASSUMED loads; no CAD, no FEM, nothing built."""
import csv
from math import pi, sqrt
from pathlib import Path
HERE = Path(__file__).resolve().parent; G = 9.81; IN, LB, FT = 25.4, .45359, .3048
TUBE = {"1.5": dict(a=1.5 * IN, t=IN / 8, kg=.8004 * LB / FT, usd=40.02 / 6 / FT), "1": dict(a=IN, t=IN / 8, kg=.5088 * LB / FT, usd=27.68 / 6 / FT), "1 thin": dict(a=IN, t=IN / 16, kg=.30 * LB / FT, usd=20 / 6 / FT)}      # kg and usd per m. speedymetals.com 4678 and 4681; thin: weight metalsdepot.com T31116, price ASSUMED
for v in TUBE.values(): i = v["a"] - 2 * v["t"]; v["I"] = (v["a"] ** 4 - i ** 4) / 12; v["Z"] = 2 * v["I"] / v["a"]; v["A"] = v["a"] ** 2 - i ** 2
YIELD = dict(tube=110.0, sheet=193.0, bolt=450.0)                              # N/mm2: 6063-T52, 5052-H32, stainless A4-70 M6: usual handbook minimum values, to be read off the delivery's certificate
SHEET, LINER = .6912 * LB / FT ** 2, 10.1 * LB / (32 * FT ** 2); T = 1.27; E = 69000.0                          # kg/m2: 5052-H32 of 0.050 in (speedymetals.com 1938); HDPE of 1/16 in for food contact (usplastic.com 46010)
USD = dict(sheet=12.10 / (2 * FT ** 2), liner=92.19 / (32 * FT ** 2))          # per m2; small cuts of sheet, a full sheet costs less
LOAD = dict(up_down=3.0, forward=.8, sideways=.5); SF = 1.5                    # SAF-08, in g
WET = dict(tray=26.0, high=9.0, low=8.0, vine_gutter=10.0, vines=15.0)         # kg on the road without the pan: root tray (17.5 kg wet clay and roots of the 35 kg list, plants, water), a shelf of wet mats and leaves with its lamps, the vines' gutter, vines with fruit. ASSUMED


def pan(long, wide, rim, ribs):
    """Folded sheet with a lift-out liner; ribs of thin 1 in tube under it, across the short way. kg and usd."""
    a = (long * wide + 2 * (long + wide) * rim) / 1e6; r = ribs * wide / 1000; return a * SHEET + r * TUBE["1 thin"]["kg"], a * LINER, a * (USD["sheet"] + USD["liner"]) * 1.25 + r * TUBE["1 thin"]["usd"] + 25      # 25% offcut; 25 usd for folding, ASSUMED


def parts():
    """(group, part, number, kg each, usd each, label, product)."""
    t = lambda k, mm: (TUBE[k]["kg"] * mm / 1000, TUBE[k]["usd"] * mm / 1000); P = []
    def add(g, n, q, kg, usd, label, what): P.append((g, n, q, round(kg, 2), round(usd, 2), label, what))
    S15, S1 = "6063-T52 square tube 1-1/2 x 1/8 in, speedymetals.com 4678", "6063-T52 square tube 1 x 1/8 in, speedymetals.com 4681"; PAN, LIN = "5052-H32 sheet 0.050 in, speedymetals.com 1938, folded; ribs thin 1 in tube", "HDPE sheet 1/16 in, food contact, usplastic.com 46010"
    for g, (l, w, rim, ribs, n) in dict(trays=(800, 660, 60, 3, 3), high=(1000, 540, 35, 3, 3), low=(715, 560, 35, 2, 3)).items():
        m, li, u = pan(l, w, rim, ribs); add(g, "Pan that carries itself", n, m, u, "CALCULATED", PAN); add(g, "Lift-out liner", n, li, 0, "CALCULATED", LIN + " (price in the pan)")
    add("trays", "Front rail", 1, *t("1.5", 1980), "CALCULATED", S15); add("trays", "Foot of the two front posts, floor to rail", 2, *t("1.5", 470), "CALCULATED", S15); add("trays", "Back rail on the wall", 1, *t("1", 1980), "CALCULATED", S1)
    add("trays", "Cross tie", 4, *t("1", 720), "CALCULATED", S1); add("trays", "Front post above the rail", 2, *t("1", 1900), "CALCULATED", S1); add("trays", "Lamp arm", 4, *t("1", 600), "CALCULATED", S1)
    add("trays", "Vine gutter, folded sheet with liner, 330 mm developed", 1, 1.98 * .33 * (SHEET + LINER), 45, "CALCULATED", PAN); add("trays", "Top rail for the vines' strings", 1, *t("1", 1980), "CALCULATED", S1); add("trays", "Gutter with two 25 mm outlets and strainers", 6, .30, 18, "ASSUMED", LIN); add("trays", "Tie net and strings", 1, .3, 15, "ASSUMED", "any plastic trellis net")
    add("high", "End frame: 2 uprights, 4 rungs", 2, *t("1", 2 * 1140 + 4 * 490), "CALCULATED", S1); add("high", "Gutter with two 25 mm outlets and strainers", 6, .25, 18, "ASSUMED", LIN); add("high", "Clear front, 3 mm polycarbonate, with slides", 1, 1.0 * 1.14 * 3.6 + 1.0, 110, "ASSUMED", "3.6 kg/m2 is the material's density; no product chosen"); add("high", "Return pipe on the rack, 32 mm inside", 2, .6, 12, "ASSUMED", "reinforced hose, food grade")
    add("low", "End frame: 2 uprights, 4 rungs", 2, *t("1", 1160 + 1335 + 4 * 510), "CALCULATED", S1)
    add("lamps", "Lamp bar, 100 W, or two of 50 W", 8, 1.1, 205, "SOURCED", "Photontek 100 W, trimleaf.com (bom/parts.csv G-01). 1,148 mm long: does not fit a 1,000 mm shelf, a shorter bar of the same weight per watt is ASSUMED"); add("lamps", "Clips, cables, drivers", 1, 3.0, 80, "ASSUMED", "")
    add("fixing", "Corner plates, 3 mm, with bolts and nylon washers", 34, .10, 5, "ASSUMED", "5052 plate, M6 A4-70"); add("fixing", "Wall and floor insert with 100 x 100 x 2 mm plate behind the skin", 26, .09, 9, "ASSUMED", "potted M6 insert; to be chosen with the shell study")
    add("mushrooms", "First mushroom box, as listed", 1, 15.5, 0, "ASSUMED", "not designed here"); s = sum(p[2] * p[3] for p in P if p[0] != "mushrooms"); add("spare", "Not listed: 12%", 1, .12 * s, 0, "ASSUMED", "")
    return P


def bend(w, span): return w * span ** 2 / 8                                    # N/m, m: Nm, as if free at both ends


def pan_check(long, wide, rim, kg):
    """A pan as a channel that spans its long way, with 3 g on it, and the sag of its floor between ribs."""
    a = 2 * rim * T; y = a * rim / 2 / (a + wide * T); I = 2 * (T * rim ** 3 / 12 + T * rim * (rim / 2 - y) ** 2) + wide * T * y ** 2; m = LOAD["up_down"] * kg * G * long / 1000 / 8
    return m * 1000 / (I / (rim - y)), 5 * kg * G / long * long ** 4 / (384 * E * I)      # N/mm2 at the rim's edge at 3 g, mm of sag at rest


def floor_sag(kg, long, wide, gap): q = kg * G / (long * wide); return .0284 * q * gap ** 4 / (E * T ** 3)      # mm at rest between ribs, held at both sides


def checks():
    P = parts(); own = lambda g: sum(p[2] * p[3] for p in P if p[0] == g); R = []
    def add(name, stress, limit): R.append((name, stress, limit, limit / stress))
    q, th = TUBE["1.5"], TUBE["1"]; three = LOAD["up_down"] * G
    trays = 3 * WET["tray"] + own("trays") - 5; line = trays / 2 / 1.98 * three                                                      # N/m on the front rail; the wall takes the other half
    add("Front rail between the posts, 1,080 mm", bend(line, 1.08) * 1000 / q["Z"], YIELD["tube"]); add("Front rail, end that sticks out 565 mm", line * .565 ** 2 / 2 * 1000 / q["Z"], YIELD["tube"]); add("Front rail with a whole post gone, end held at the cupboard", bend(line, 1.645) * 1000 / q["Z"], YIELD["tube"])
    post = line * 1.98 * .56; add("Post under the rail, pressed", post / q["A"], YIELD["tube"]); add("Post under the rail, buckling", post, pi ** 2 * E * q["I"] / 470 ** 2)
    add("Top rail of the vines between bolts 400 mm apart, one bolt open", bend(WET["vines"] / 1.98 * three, .8) * 1000 / th["Z"], YIELD["tube"])
    for g, l, w, rim, kg in (("trays", 800, 660, 60, WET["tray"] + 4), ("high", 1000, 540, 35, WET["high"] + 4), ("low", 715, 560, 35, WET["low"] + 3)): add(f"Pan, {g}, over its long way", pan_check(l, w, rim, kg)[0], YIELD["sheet"])
    high = 3 * WET["high"] + own("high"); v = high / 2 * three / 2; add("Rung of a high end frame, front half hangs on 3 of 4 rungs", v / 3 * 245 / th["Z"], YIELD["tube"])
    low = 3 * WET["low"] + own("low"); side = low * G * LOAD["forward"] / 2; add("Uprights of a low end frame, 0.8 g along the road", side / 2 * 390 / 2 / th["Z"], YIELD["tube"])
    side2 = high * G * LOAD["forward"] / 2; add("Upright of the high shelves, 0.8 g along the road, front pair alone", side2 / 2 * 380 / 2 / th["Z"], YIELD["tube"])
    lamp = 1.6 * three; add("Lamp arm, lamp at its free end", lamp * 600 / th["Z"], YIELD["tube"])
    bolt = post; add("One M6 bolt left at a post, shear", bolt / 20.1, YIELD["bolt"] * .577)
    forces = {"floor insert under a post, lifted by 3 g, one of two open": post, "wall insert of the back rail, 5 of 6 left, up or down": line * 1.98 / 5, "wall insert of a high end frame, pulled out, one of three open": v * 540 / 760 , "the same, up or down": high / 2 * three / 2, "wall insert of the vine gutter, 4 of 5 left": (WET["vine_gutter"] + 4) * three / 4}
    return R, {k: SF * f for k, f in forces.items()}, dict(trays=trays, high=high, low=low)


def total(): return sum(p[2] * p[3] for p in parts())


if __name__ == "__main__":
    P = parts(); g = {}
    for p in P: g[p[0]] = g.get(p[0], 0) + p[2] * p[3]
    with open(HERE / "rack_parts.csv", "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow("group part number kg_each kg usd_each label product".split()); w.writerows([a, b, c, d, round(c * d, 2), e, l, x] for a, b, c, d, e, l, x in P)
    print("kg by group", {k: round(v, 1) for k, v in g.items()}, "total", round(total(), 1), "usd", round(sum(p[2] * p[4] for p in P)))
    R, F, M = checks(); print("kg on the road by group", {k: round(v) for k, v in M.items()})
    for n, s, l, k in R: print(f"{k:6.1f}  {n}: {s:.0f} of {l:.0f}")
    print({k: round(v) for k, v in F.items()})
    for n, a in (("trays", (800, 660, 60, 30)), ("high", (1000, 540, 35, 13)), ("low", (715, 560, 35, 11))): print(n, "pan sag at rest, mm", round(pan_check(*a)[1], 1), "floor between ribs", round(floor_sag(a[3], a[0], a[1], a[0] / (3 if n == "low" else 4)), 1), "without ribs", round(floor_sag(a[3], a[0], a[1], a[1]), 0))
    print("bounce of the front rail, Hz", round(1 / (2 * pi) * sqrt(G / (5 * (M["trays"] / 2 / 1.98 * G / 1000) * 1080 ** 4 / (384 * E * TUBE["1.5"]["I"]) / 1000)), 1))
