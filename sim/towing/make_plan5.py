# SPDX-License-Identifier: GPL-3.0-or-later
"""Writes layout_plan5.csv: every part of the house on the road at its own place, for plan5_check.py.
Parts and places: the plan's list (interior/short/masses.csv) as it stands, changed by hand below for what DEC-093 and DEC-097 took out or put in. Each budget line is scaled to the shared numbers; frame part by part from chassis/frame-v1.yaml, scaled to its line. CALCULATED from ASSUMED weights and places.
Run:  python sim/towing/make_plan5.py"""
import csv, sys
from pathlib import Path
import yaml
ROOT = Path(__file__).resolve().parents[2]; read = lambda p: open(ROOT / p, encoding="utf-8")
B = {k: v["value"] for k, v in yaml.safe_load(read("params/th01.yaml"))["mass_budget"].items()}
sys.path.insert(0, str(ROOT / "sim/weight/chosen")); import skin_panels as K  # noqa: E402
KEYS = ("budget_line", "item", "kg", "room_x_mm", "y_mm", "above_road_mm", "length_mm")
# out of the plan's list: they ride in the truck or are gone (DEC-097, DEC-093), or stand below with their own weight
GONE = ("rear steps", "insulated steps", "entry steps", "table", "seat ", "stool,", "beam of the rear landing", "handrail posts and tube of the rear", "mat under the crates", "stop bar", "third strap", "strap ring 5", "strap ring 6", "ground panels", "Outside storage for the ground",
        "outdoor unit", "drip tray", "climate units", "belongings", "lower shell", "deck shell", "drinking water on")
# line, part, kg, room x, y from the sun wall, height above the road, length; mm. These keep their weight, the rest of their line is scaled round them
FIXED = [("interior", "front steps, lying in the house", 43.7, 1548, 1495, 1010, 610), ("interior", "rear steps, lying in the house", 43.0, 4040, 1140, 1030, 1242),                      # reports/gate-2/quick-steps.md
         ("climate", "indoor climate units", 28.6, 4576, 1073, 2989, 200), ("climate", "outdoor units with trays, lower", 23.4, 5008, 1860, 1092, 370), ("climate", "outdoor units with trays, upper", 23.3, 5008, 1860, 1738, 370),      # 75.3 split so that the middle is the weight study's 4,844; 60 mm toward the sun side
         ("shell", "mount of the outdoor units", 9.5, 4950, 1882, 1450, 370), ("shell", "garden floor plates", 26.9, 2486, 420, 855, 1700), ("shell", "hidden beams under the steps", 5.2, 3082, 1300, 800, 3000),
         ("chassis", "two arms for the front step", 11.1, 1548, 2050, 560, 610), ("chassis", "quicker hitching", 8.8, -1500, 1073, 1300, 800), ("small_items", "for leaving fast", 13.3, 2300, 1073, 1200, 4000),
         ("cargo", "belongings in stairs", 17.0, 500, 1892, 1300, 1000), ("cargo", "belongings in linen cabinet", 8.2, 998, 250, 1070, 245), ("cargo", "belongings in entrance cupboard", 49.0, 1388, 380, 1500, 345), ("cargo", "belongings in kitchen", 20.4, 4456, 1866, 1295, 420), ("cargo", "belongings in food drawers", 4.9, 2416, 1818, 1900, 400),      # shares of reports/gate-2/storage.md, filled to the booked 99.5
         ("travel_water", "garden tanks on the road", 25, 1790, 380, 1000, 360), ("travel_water", "left in the drinking tank", 2, 2642, 400, 900, 945)]
AXLE = ("axle hangers", "two 7000", "doubled", "clamps", "four 16", "small parts")
LONG = {"lower rails": 4.93, "small metal": 4.7, "aluminium cross": 3.8, "sixteen": 4.7, "neck beams": 2.0, "four 16": .9, "two 7000": .9, "joints": 3.8, "v1.1: rail brackets": 3.4}


def shell():
    """The shell panel by panel, sizes of skin_panels.py. The two lumps of the plan's list, 'lower shell' and 'deck shell', are left out: their rough middles, with the nose wall moved forward on top of them, put 34 kg too much on the hitch."""
    t = K.thick("wall"); w = K.W + t; low = K.H + (K.thick("floor") + K.thick("roof")) / 2; up = K.H - K.DROP + (K.thick("deck floor") + K.thick("roof")) / 2; q = K.per_m2; wide = lambda ln: int(1000 * (ln ** 2 + 3 * w ** 2) ** .5)      # length that gives two side walls their turning inertia
    P = [("side walls, lower", 2 * (K.L + t) * low * q("wall"), 2338, 1073, 2130, wide(K.L + t)), ("rear wall", w * low * q("wall"), 4744, 1073, 2130, 2283), ("side walls at the bed", 2 * K.DECK * up * q("wall"), -1362, 1073, 2740, wide(K.DECK)), ("nose wall", w * up * q("wall"), -2517, 1073, 2740, 2283),
         ("wall at the step", w * (K.DROP + .035) * q("wall"), -68, 1073, 1340, 2283), ("roof", (w * (K.L + t + K.DECK) - K.SKY) * q("roof"), 1043, 1073, 3487, 7600), ("floor", w * (K.L + t) * q("floor"), 2338, 1073, 770, 5250), ("bed deck", w * K.DECK * q("deck floor"), -1362, 1073, 1960, 3350), ("wheel covers", 9.7, 3193, 1073, 900, 2800)]
    at = {"garden window": (2382, 0, 2395), "bath window": (830, 0, 2285), "bed window sun": (-1575, 0, 2635), "bed window door side": (-1325, 2146, 2635), "rear glass door": (4744, 1080, 1810), "front door": (1493, 2146, 1845), "bay hatch": (2775, 2146, 2700)}
    return [["shell", n, *r] for n, *r in P] + [["shell", "cut out: " + n, -a * b * q("wall"), *at[n], int(1000 * a)] for n, (a, b) in K.OPEN.items()]


def rows():
    r = []
    for q in csv.DictReader(read("interior/short/masses.csv")):
        g, n = q["budget_line"], q["item"]
        if g in ("chassis", "water", "travel_water") or n.startswith(GONE) or g == "cargo": continue
        r.append([("rear_guard_tape" if n.startswith("rear guard") else "raised_part") if g == "trailer_extras" else g, n, float(q["kg"]), *(int(float(q[k])) for k in KEYS[3:])])
    for p in yaml.safe_load(read("chassis/frame-v1.yaml"))["parts"]:
        n = p["part"]
        if p["kg"][1] and "sleeves for the front steps" not in n: r.append(["chassis", n, p["kg"][1], "axle" if n.startswith(AXLE) else p["x"] - 2437, 1073, p["z"], int(1000 * next((v for k, v in LONG.items() if n.startswith(k)), .8))])
    r += shell()
    for g, kg in B.items():
        own = sum(f[2] for f in FIXED if f[0] == g); s = sum(q[2] for q in r if q[0] == g)
        if not s: assert abs(own - kg) < 1, (g, own, kg); continue
        k = (kg - own) / s; print(f"{g:16} plan {s:6.0f} + own {own:5.1f}, shared {kg:5.0f}: scaled by {k:.2f}")
        for q in r:
            if q[0] == g: q[2] = round(q[2] * k, 2)
    return [["water" if q[0] == "travel_water" else q[0], *q[1:]] for q in r + [list(f) for f in FIXED]]


if __name__ == "__main__":
    r = rows(); print(f"{sum(q[2] for q in r):.0f} kg")
    with open(Path(__file__).with_name("layout_plan5.csv"), "w", encoding="utf-8", newline="") as f: csv.writer(f, lineterminator="\n").writerows([KEYS, *r])
