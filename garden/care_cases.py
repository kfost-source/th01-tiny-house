# SPDX-License-Identifier: GPL-3.0-or-later
"""What a kilogram of food costs in minutes, dollars and power: off the grid, small garden, full garden, shoots alone (garden/garden-care.md).   python garden/care_cases.py
Built on garden_care.py. CALCULATED from ASSUMED minutes and yields. Food and power of the other cases come from other studies and are named in the rows."""
import garden_care as K
# The full garden's minutes and supplies were counted for 5.28 m2; floor plan 5 has 4.11, so they are on the careful side.
# minutes each time, times a year. Columns: smallest garden (lettuce, chard, pea shoots; one loop), eleven crops (two loops), full garden (14 crops, three loops), shoots alone
TIMES = {
    "Look round": [(5, 365), (5, 365), (5, 365), (2, 365)], "Pick, tie, clear": [(3, 365), (6, 365), (14, 365), (0, 0)], "Water by hand": [(2, 365), (4, 365), (5, 365), (3, 365)], "Shoots: cut, scald, sow": [(15, 82), (15, 82), (15, 123), (15, 82)], "Sow and move young plants": [(10, 52), (20, 52), (40, 52), (0, 0)],
    "Wipe, write down": [(15, 52), (25, 52), (40, 52), (5, 52)], "Probes in second liquids": [(15, 52)] * 3 + [(0, 0)], "Eye rinse": [(10, 52)] * 3 + [(0, 0)], "Scrub a loop": [(70, 9), (70, 17), (70, 26), (0, 0)], "Machine once a month": [(90, 12)] * 3 + [(0, 0)], "Order and fetch": [(30, 12), (30, 12), (30, 13), (45, 4)], "Check the hand meters": [(15, 12)] * 3 + [(0, 0)],
    "Refill plant food and acid": [(30, 6), (30, 8), (25, 39), (0, 0)], "Laboratory samples": [(45, 8)] * 3 + [(45, 2)], "Probes and tubes once a year": [(240, 1)] * 3 + [(0, 0)]}
PLANTS = ("Pick, tie, clear", "Water by hand", "Shoots: cut, scald, sow", "Sow and move young plants")
CUT = {  # what may go without touching food or acid safety: smallest, eleven crops, full garden. The first two only once the alarms and the machine's and lamps' own logs are built and tested
    "Look round": [(3, 365)] * 3, "Wipe, write down": [(12, 52), (20, 52), (32, 52)],
    "Order and fetch": [(30, 4), (30, 4), (30, 13)], "Laboratory samples": [(60, 4)] * 3}     # the full garden's acid does not wait: a bottle every 28 days in hard water (garden/acid/acid.py)
LATER = ("Look round", "Wipe, write down")
LIT = K.g.step(*K.g.STEPS[2][1:])["exp"]                                                                      # g on a lit day in the smallest garden; plant work and seed follow the share of it that is really grown
NAMES = ["off the grid, living normally", "eleven crops at a post", "full garden at a post", "shoots alone at a post"]
OFF_USD = 82 * .15 * 85.09 / 11.34 + 20 + 82                                    # its seed and mats at full light
ACID_BOTTLE, SEED, RADISH = 63.17, 85.09 / 11.34, 25.0                     # usd for one bottle of 1 L, laballey.com: a case of four may not come aboard; usd a kg
USD = [  # a year, without power and laboratory. Full garden: 23 L of plant food water a day (level unit's simulation), 10.3 L of acid, 0.8 L of each bottle used: 13 bottles; 14 kg of salts
    82 * .15 * SEED + 20 + 82 + 20 + 140 + 2 * 63.17 + 10 + 244 + 20 + 417 + 130 + 20 + 40, sum(x[2] for x in K.supplies()),
    1.5 * (82 * .5 * .15 * SEED + 82 * .5 * .042 * RADISH) + 75 + 180 + 200 + 13 * ACID_BOTTLE + 10 + 244 + 40 + 417 + 130 + 90 + 40, 82 * .15 * SEED + 82 + 20 + 10]
LAB = [sum(x[1] for x in K.LAB)] * 3 + [2 * 72 + 2 * 60]
TWIN = dict(Denver=23, Minneapolis=2, Seattle=13, Phoenix=13, Atlanta=1)       # g a day, smallest garden, lit while living normally, six panels; SIMULATED, sim/twin/offgrid.csv, branch gate5/digital-twin 9c7b5ce
TWIN_DARK = dict(Denver=53, Minneapolis=26, Seattle=30, Phoenix=36, Atlanta=21)     # the same garden, lit until the battery is nearly empty
FULL = 343                                                                    # g a day on a hookup, floor plan 5, 4.11 m2 of growing area, shared drying on top of the limit, 15% of leaves, herbs and shoots lost; reports/gate-2/plan-5-food.md, five cities 309 to 369, CALCULATED. At most 4 kWh a day extra: 205; no extra power for the garden: 32
SHOOT = 180 * K.g.LOW * K.g.LOSS                                                # g on a lit day from one low shelf
KEPT = K.g.step(*K.g.STEPS[2][1:])["exp"] / 93                                  # the twin counted 93 g a lit day, before the loss of shoots
G_DAY = [sum(TWIN.values()) / 5 * KEPT, K.FOOD["exp"], FULL, SHOOT]
SHOOTS = dict(Denver=25, Minneapolis=5, Seattle=14, Phoenix=14, Atlanta=2); SHOOTS_DARK = dict(Denver=38, Minneapolis=25, Seattle=25, Phoenix=32, Atlanta=21)      # shoots only off the grid, the twin's two rules, g a day with 60 g on a lit day, SIMULATED (gate5/digital-twin 164417c)
POWER = [0, (590 + 850 + 930 + 820 + 1050) / 5, 5040 - 980, .5 * 365]                 # kWh a year from outside for the garden alone: the twin's small garden of 2.8 kWh less the house without; full: house and garden 5,040 less the 980 of the case without extra power, reports/gate-2/plan-5-food.md; .18 usd each, ASSUMED


def minutes(i, cut=False, food=None, now=False):
    """cut: after the cut; now: only what may go today; food: g a day off the grid, which sets the plants' share."""
    t = {k: (CUT[k][i] if (cut or now and k not in LATER) and k in CUT and i < 3 else v[i]) for k, v in TIMES.items()}; a = {k: m * n / 365 for k, (m, n) in t.items()}; p = sum(a[k] for k in PLANTS); rest = sum(a.values()) - p; p *= min(1, (food or G_DAY[i]) / LIT) if i == 0 else 1; return dict(plants=p, rest=rest, all=p + rest)


def switch(days=14, vines=35):
    """kg of food lost when the eleven crops leave a post for some days off the grid: while away, and until each kind bears again. Days ASSUMED (crop_calendar.csv, smallest-garden.md); vines=70: they died, new cucumber after 55 days, tomato after 88."""
    a = {}
    for c, m2 in K.MIX.items():
        kind = "shoots" if c in K.SHOOTS else "vines" if c in K.VINES else "roots" if c in K.HAND else "lettuce" if c == "lettuce" else "leaves cut again"; a[kind] = a.get(kind, 0) + m2 * K.g.crop(c)[1]
    again = {"shoots": 10, "leaves cut again": 18, "lettuce": 49, "roots": 49, "vines": vines}; return dict(away=days * sum(a.values()) / 1000, after=sum(a[k] * n for k, n in again.items()) / 1000)


def shoots_off_grid(food):
    """food: the twin's g a day. Shoots only, off the grid: plant work, seed and mats follow the share of lit days. No laboratory, because they are always cooked there (food-safety.md)."""
    share = food / 60; food *= K.g.LOSS; m = minutes(3); mins = m["plants"] * share + m["rest"] - 45 * 2 / 365; seed = 82 * .15 * SEED + 82; usd = USD[3] - seed * (1 - share); kg = food * .365
    return dict(g_day=food, kg=kg, minutes=mins, usd=usd, hours_kg=mins * 365 / 60 / kg, usd_kg=usd / kg)


def case(i, cut=False, food=None):
    grams = food or G_DAY[i]; m = minutes(i, cut, grams)["all"]; kg = grams * .365; usd = USD[i] + LAB[i] - (OFF_USD * (1 - min(1, grams / LIT)) if i == 0 else 0); power = POWER[i] * .18
    return dict(g_day=grams, kg=kg, minutes=m, usd=usd, power_usd=power, kwh=POWER[i], hours_kg=m * 365 / 60 / kg, usd_kg=(usd + power) / kg)


if __name__ == "__main__":
    show = lambda d: {k: round(v, 1) for k, v in d.items()}; dark = sum(TWIN_DARK.values()) / 5 * KEPT
    for i, n in enumerate(NAMES):
        for c in (False, True)[: 2 if i < 3 else 1]: print(f"{n:30s}{' cut' if c else '':4s}", show(case(i, c)), show(minutes(i, c)))
    for c in (False, True): print("off the grid, until nearly empty", " cut" * c, show(case(0, c, dark)))
    for n, d in (("living normally", SHOOTS), ("until nearly empty", SHOOTS_DARK)): print("shoots only off the grid,", n, show(shoots_off_grid(sum(d.values()) / 5)))
    print("eleven crops, what may go today", show(minutes(1, now=True)), "full garden", show(minutes(2, now=True)))
    print("two weeks off the grid, kg lost", show(switch()))
