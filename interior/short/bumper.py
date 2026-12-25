# SPDX-License-Identifier: GPL-3.0-or-later
"""Parts list of the bumper-pull with an 8.0 m body (bumper-pull.png): the short gooseneck's parts, put where this plan has them.
Not chosen, and no longer kept up: it borrows the gooseneck's parts, and that plan has moved on. It runs at commit 83a4a1b, the state compared in reports/gate-2/finalists.md.
Same columns as masses.csv, x from the inside of the front wall, y from the sun side, height above the road. Ball at x -1,937, or -2,437 with the 0.5 m longer tongue.
Rear way out on the door side, both outdoor units at the front. Everything ASSUMED like the gooseneck's list; the chassis is the likely 1,087 kg of the four-trailer comparison (sim/weight, DEC-028). Six roof panels."""
import csv
from pathlib import Path
import plan as P, sketch as S

HERE = Path(__file__).resolve().parent; K, k, L, FL = P.K, S.k, 7726, 837; V = S.V["bumper-pull"]
AXLE = 5303      # 7.74 m behind the ball, from the sway work
BATTERY = (5920, 6540)      # behind the rear axle tube, 2.0 m from the front door, 1.19 m from the rear wall
GONE = ("bed door, open", "shelf over the rear window", "outdoor unit, rear", "stair wall", "stairs", "deck guard", "lining, wiring, heating of deck", "stiffer shell at the step", "second way out, beyond its ladder", "deck shell", "neck")
mid = L / 2 - 300
AT = {  # item: (x, y, height above the lower floor, length)
    "low power box": (3900, 38, -295, 1000), "chemical box": (2170, 2108, -295, 540),      # beside the rails, clear of both bed windows and their ladders
    "outdoor units": None,                       # stay at the front
    "treated greywater": (1550, 1073, -215, 900), "waste tank": (2480, 1073, -243, 620), "backup heater": (7325, 523, -270, 650),
    "shower": (2525, 380, 1025, 770), "linen cabinet": (3095, 200, 450, 350), "basin": (3095, 560, 825, 350), "toilet": (2440, 1141, 400, 600), "bath wall": (3290, 450, 1050, 30), "shelf over the bath": (2715, 760, 2270, 1140),
    "catch tank": (1700, 800, 210, 270), "bed": (1055, 765, 300, 2030), "clothes shelf": (1055, 765, 200, 2030), "sun bench": (7255, 275, 225, 941), "far bench": (7263, 1871, 225, 926), "table": (7270, 1073, 730, 820),
    "wiring": (mid, 1073, 1900, L), "ducts": (mid, 1073, 1900, L), "floor, wall and ceiling finishes, trim, lamps": (mid, 1073, 1900, L), "controls": (mid, 1073, 1900, L), "alarms": (mid, 1073, 1900, L),
    "rear guard and tape": (L + 100, 1073, -330, 200), "ladder at the bench window": (7103, 2146, -330, 200), "handrail, blinds, curtain": (mid, 1073, 1200, L), "air duct and grilles at the bed": (1055, 1500, 2200, 2000), "escape ladder at the bath window": (2550, 0, -330, 200), "Ladder at the bed window": (875, 1946, 400, 500), "second ladder at the deck": (875, 0, 400, 500), "belongings in stairs": (1055, 765, 200, 2030)}
KG = {"outdoor units": 50, "bed": 40,      # 28 for the bed and 12 for a base with storage
       "sun bench": 15, "far bench": 15, "table": 14}
PV = {"front, crosswise": (420, 1073, 1093), "far 1": (2004, 1709, 2054), "far 2": (4068, 1709, 2054), "far 3": (6132, 1709, 2054), "sun 1": (2004, 437, 2054), "sun 2": (6737, 437, 2054)}


def rows(longer=0):
    o = []
    for line, item, kg, x, y, z, n in K.masses(P.c):
        if item in GONE or item.startswith(("window ", "roof panel")) or line == "chassis": continue
        kg = KG.get(item, kg) if line in ("interior", "climate") else kg
        if item == "lower shell": f = 8.0 / 6.7; w, h = 2.42, 2.7; kg = 930 * (f + (1 - f) * 2 * w * h / (2 * w * h + 2 * (w + h) * 6.7)); q = (L / 2, 1073, 1240, L)
        elif item == "battery box" or 1904 <= x <= 1906 and line == "small_items": q = (sum(BATTERY) / 2, y, z - FL, n)
        elif item in AT: q = AT[item] or (x, y, z - FL, n)
        elif item.startswith("Heated covers"): q = AT["treated greywater"]
        elif item.startswith("Backup diesel"): q = AT["backup heater"]
        elif item.startswith("Wheel covers"): q = ("axle", y, z - FL, n)
        elif item.startswith("Tank and pump for caught"): q = AT["catch tank"]
        elif item.startswith("Ladder at the bed"): q = AT["Ladder at the bed window"]
        else: assert x > 1100, (item, x); q = (x + k, y, z - FL, n)      # everything from the bath's rear wall on moved back by k
        o.append([line, item, kg, q[0], q[1], q[2] + FL, q[3]])
    g = P.c["glass"]; per = K.C["openings_kg"]["windows"] / sum((a[2] - a[1]) * (a[4] - a[3]) for a in g); sill = {("sun", 400): 900, ("far", 400): 900, ("sun", 2230): 940, ("sun", 1665 + k): 800, ("sun", 6790): 700, ("far", 6760): 700, ("rear", 480): 900, ("far", 5875): 1000}
    for s, u, w, h, _ in V["glass"]: o.append(["windows_doors", f"window {s} {u}", per * (w - u) * h, L if s == "rear" else (u + w) / 2, (u + w) / 2 if s == "rear" else 0 if s == "sun" else K.W, sill[s, u] + h / 2 + FL, w - u])
    o += [["solar", "roof panel " + n, 14, x, y, 3427, ln] for n, (x, y, ln) in PV.items()]
    o += [["interior", "bed wall", 18, 2115, 761, 1220 + FL, 30], ["interior", "rear upper shelves", 8, 7255, 1200, 1900 + FL, 930], ["climate", "ceiling heater", 3, 1145, 1696, 2370 + FL, 290], ["interior", "bath side wall", 12, 2717, 1537, 1050 + FL, 1175]]
    t = 100 + 14 * (longer > 0); o += [["chassis", "tongue", t, -1000 - longer / 2, 1073, 640, 1800 + longer], ["chassis", "lower frame", 1087 - 415 - 100, L / 2, 1073, 547, L], ["chassis", "axles and wheels", 415, "axle", 1073, 397, 900]]
    return o


def balance(o, share, longer=0):
    ball = -1937 - longer; M = sum(r[2] for r in o); run = sum(r[2] for r in o if r[3] == "axle"); s = sum(r[2] * (r[3] - ball) for r in o if r[3] != "axle"); return dict(kg=round(M), lb=round(M * 2.20462), under_limit=round(1 - M / 5670, 3), over_10pct_kg=round(M - 5103), hitch_kg=round(M * share), axle=round(s / (M * (1 - share) - run) + ball), height=round(sum(r[2] * r[5] for r in o) / M), to_curb=round(sum(r[2] * r[4] for r in o) / M - 1073))


if __name__ == "__main__":
    for longer, f in ((0, "masses bumper-pull.csv"), (500, "masses bumper-pull, longer tongue.csv")):
        o = rows(longer); print(f, *[(s, balance(o, s, longer)) for s in (.12, .13, .15)], sep="\n  ")
        with (HERE / f).open("w", encoding="utf-8", newline="") as h: w = csv.writer(h, lineterminator="\n"); w.writerow("budget_line,item,kg,room_x_mm,y_mm,above_road_mm,length_mm".split(",")); w.writerows([a, b, round(c, 1), *[z if isinstance(z, str) else round(z) for z in d]] for a, b, c, *d in o)
    d = {}
    for r in rows(): d[r[0]] = d.get(r[0], 0) + r[2]
    print({a: round(b, 1) for a, b in d.items()})
