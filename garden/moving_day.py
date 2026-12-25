# SPDX-License-Identifier: GPL-3.0-or-later
"""The garden on the road: storage tanks pumped low, roots wet, pumps on (Kurt's choice of 25 December 2026). Hand sums behind garden/moving-day.md.   python garden/moving_day.py
CALCULATED from ASSUMED inputs; nothing measured, no tank drawn yet."""
from math import atan, degrees, sqrt
LOOPS = dict(leaves=dict(moves=12.0, in_flight=4.0, share=.40, flow=12.0, ec=1.6, ph=6.0, wet=9.0), sun_wall=dict(moves=8.0, in_flight=1.5, share=.45, flow=3.0, ec=2.0, ph=5.8, wet=5.0), roots=dict(moves=5.0, in_flight=1.5, share=.15, flow=3.0, ec=1.8, ph=5.8, wet=14.0))
# moves: litres in the tank on the road. in_flight: litres that leave the tank when the pump runs: at least one pulse: 4 L in 20 s, 1.5 L in 30 s; a steady run would take about 8 L from the leaf tank (reviewer's estimate). share: part of the day's drinking. flow: L/min (garden/loop_loads.py). wet: litres held by mats, clay and roots, 28 in all
DEAD = 2.0                                                                    # L that no pump reaches: about 10 mm on the floor
DRINK = {"driving, lamps off, normal day": 4.0, "driving, lamps off, hot bright day": 9.0, "parked, lamps on, normal day": 22.5, "parked, lamps on, July": 30.0}      # L a day for the whole garden (reports/gate-1/spare-weight-food.md; garden-interfaces.md)
TANK = dict(along=.28, across=.76)                                            # m, floor of one tank: a third of the 0.84 x 0.76 m place in layout/layouts.yaml. The newest plan has only 0.36 and 0.19 m along the road there: to be done again


def lasts(litres, name, drink): l = LOOPS[name]; return (litres - DEAD - l["in_flight"]) / (drink * l["share"]) * 24                 # hours


def need(name, drink, hours=24.0): l = LOOPS[name]; return DEAD + l["in_flight"] + drink * l["share"] * hours / 24


def tipped(litres, g, length, width):
    """Water in a box while braking at g: how far it still reaches from the front wall, its depth in the middle, and its height at the front wall, m. Steady tilt; the first wave can go about twice as high."""
    a = litres / 1000 / width; reach = sqrt(2 * a / g)
    if reach >= length: mid = a / length; return length, mid, mid + g * length / 2
    return reach, max(0.0, g * (reach - length / 2)), g * reach


def wave(litres, length, width): h = litres / 1000 / length / width; return sqrt(9.81 * h) / (2 * length)                              # Hz, first sway of shallow water


def stronger(name, drunk, salts=.6):
    """Strength after the plants drank `drunk` litres and took 60% as much salt with them as the water held (hot day, ASSUMED). The water around the roots mixes with the tank, because the pump goes round."""
    l = LOOPS[name]; v = l["moves"] + l["wet"]; return l["ec"] * (v - salts * drunk) / (v - drunk)


def ph_after(name, drunk, net=.10, nitrogen=12.0, salts=.6):
    """pH after that: plants on nitrate give back alkali, about 10% of the nitrogen they take (ASSUMED); 12 mmol/L of nitrogen at full strength of 2 mS/cm."""
    l = LOOPS[name]; p, v = 1.14 * l["ec"] / 1.74, l["moves"] + l["wet"] - drunk; add = net * nitrogen * l["ec"] / 2 * salts * drunk / v
    alk = lambda x: .014 * (1 + 4.8e-7 / 10 ** -x) * 4.8e-7 / (10 ** -x + 4.8e-7) + p / (1 + 10 ** (6.75 - x)) - 1000 * 10 ** -x
    goal, lo, hi = alk(l["ph"]) + add, 3.0, 9.5
    for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if alk(m) < goal else (lo, m)
    return lo


def after_drive(name, drink, before=9.0, hours=24.0, by_day=.85, lamp_hours=16.0):
    """Hours a tank lasts with the lamps on after a hot day's drive; 85% of the drinking falls in the 16 lamp hours (loop_loads.py)."""
    left = LOOPS[name]["moves"] - before * LOOPS[name]["share"] * hours / 24; return (left - DEAD - LOOPS[name]["in_flight"]) / (drink * LOOPS[name]["share"] * by_day / lamp_hours)


def strength_with_last_day(name, level, salts=.6, water=0.0):
    """Strength on arrival: one lamp day without feeding from `level` litres, let down to the travel level, a hot drive; `water` L of plain water poured in on arrival."""
    l = LOOPS[name]; v, d = level + l["wet"], DRINK["parked, lamps on, normal day"] * l["share"]; c = l["ec"] * (v - salts * d) / (v - d)
    v, d = l["moves"] + l["wet"], 9.0 * l["share"]; c *= (v - salts * d) / (v - d); return c * (v - d) / (v - d + water)


def let_out(level, name, days=1.0): l = LOOPS[name]; return level - days * DRINK["parked, lamps on, normal day"] * l["share"] - l["moves"]      # L, below 0: top up by hand


TRAY = dict(long=1.0, wide=.54, rim=.03, tiers=3)                              # m: the three shelves over the dosing machine, 1.0 x 0.54 m, floor plan gooseneck-7400; rim 35 mm in garden/rack.py, 30 used here


def trapped(slope):
    """Litres that stand in all shelves when they tip by `slope` against a drain at one end only, until water runs over the rim."""
    t = TRAY; return 1000 * t["wide"] * t["tiers"] * min(slope * t["long"] ** 2 / 2, t["rim"] ** 2 / (2 * slope))


def behind_lip(height): return 1000 * height * TRAY["long"] * TRAY["wide"] * TRAY["tiers"]                        # L kept in all level shelves by a lip at the drains


def steepest(enters, shelf=1.30, far=4.613 - 2.162): return (shelf - enters) / far                                 # slope at which the return pipe from the far gutter of the lowest wet shelf stops draining; enters: height of its end in the tank, m (floor plan gooseneck-7400, first version)


def without_pump(name, drink=9.0, usable=.5): l = LOOPS[name]; return l["wet"] * usable / (drink * l["share"] * .85 / 16)      # hours by day until half of the water at the roots is gone


def harvest(plants=409.0, mushrooms=220.0, weeks_bagless=6.4, days_light=1.0, days_handling=.7, flushes=(.60, .25, .15)):
    """Loss of one move, kg. Plants: the light of a day, and broken or dropped leaves and fruit worth 0.7 days (ASSUMED). Mushrooms: all bags thrown away, or, BEST CASE, every closed bag that still grows in the dark taken along unharmed, bags filled every week until the move: then only the later flushes of the bags that already bore are missing."""
    taken = sum(1 - sum(flushes[:k + 1]) for k in range(len(flushes))) + 1 / 7
    return dict(plants=plants * (days_light + days_handling) / 1000, mushrooms_none_taken=mushrooms * weeks_bagless * 7 / 1000, mushrooms_dark_bags_taken=mushrooms * taken * 7 / 1000, weeks_dark_bags_taken=taken)


if __name__ == "__main__":
    print("water on the road, L:", sum(l["moves"] for l in LOOPS.values()))
    for d, q in DRINK.items(): print(f"{d}: lasts h", {n: round(lasts(l["moves"], n, q)) for n, l in LOOPS.items()}, "| three tanks of 8.3 L:", {n: round(lasts(25 / 3, n, q)) for n in LOOPS}, "| L for 24 h", {n: round(need(n, q), 1) for n in LOOPS}, round(sum(need(n, q) for n in LOOPS), 1))
    for n, l in LOOPS.items():
        for g, q in ((.4, "stop at 0.4 g"), (.1, "10% slope")):
            for a, b, w in ((TANK["along"], TANK["across"], "short side along the road"), (TANK["across"], TANK["along"], "long side along the road")):
                for v, t in ((l["moves"] - l["in_flight"], "start"), (DEAD + 1, "nearly used up")): r = tipped(v, g, a, b); print(f"{n}, {q}, {w}, {t} {v:.0f} L: reaches {r[0] * 1000:.0f} of {a * 1000:.0f} mm, middle {r[1] * 1000:.0f} mm, front wall {r[2] * 1000:.0f} mm")
        print(n, "wave sideways, Hz:", round(wave(l["moves"], TANK["across"], TANK["along"]), 2), "across the long side,", round(wave(l["moves"], TANK["along"], TANK["across"]), 2), "across the short; a 1.5 L well lasts", round(1.5 / l["flow"] * 60, 1), "s")
        for q in ("driving, lamps off, hot bright day",): d = DRINK[q] * l["share"]; print("   after a hot day's drive", round(d, 1), "L drunk: strength", round(stronger(n, d), 2), "from", l["ec"], "pH", round(ph_after(n, d), 2), "from", l["ph"])
    print("stop from 55 mph at 0.4 g:", round(24.6 / (.4 * 9.81), 1), "s; surface tips", round(degrees(atan(.4))), "degrees")
    print("hours with lamps on after a hot drive:", {n: [round(after_drive(n, q), 1) for q in (22.5, 30.0)] for n in LOOPS})
    print("one drain: L trapped in the shelves at 1, 3, 6, 11% against it:", [round(trapped(x)) for x in (.01, .03, .06, .11)], "| lips of 2 and 5 mm, level:", [round(behind_lip(h), 1) for h in (.002, .005)], "| hours without a pump, hot day:", {n: round(without_pump(n)) for n in LOOPS})
    print("return pipe stops draining at a slope of: through the lid", round(steepest(.45), 3), "near the floor", round(steepest(.10), 2), "root trays, near the floor", round(steepest(.10, .44, 3.58 - 2.162), 2))
    print("strength on arrival after a last day without feeding, from 21, 31, 41 L:", {n: [round(strength_with_last_day(n, v), 1) for v in (21, 31, 41)] for n in LOOPS}, "with 5 L plain water:", {n: round(strength_with_last_day(n, 21, water=5), 1) for n in LOOPS})
    print("to let out, L, from 21, 31, 41 L:", {n: [round(let_out(v, n), 1) for v in (21, 31, 41)] for n in LOOPS}, "tanks at 41, 31, 21 L:", 93 - 22.5 - 25, "all full:", 123 - 22.5 - 25)
    h = harvest(); print("lost in one move, kg:", {k: round(v, 2) for k, v in h.items()})
    for k in ("mushrooms_none_taken", "mushrooms_dark_bags_taken"): print("  year with four moves, g/day:", k, round(629 - 4 * (h["plants"] + h[k]) * 1000 / 365))
