# SPDX-License-Identifier: GPL-3.0-or-later
"""What a year of the garden with eleven crops asks of two people: time, supplies, money, days away (garden/garden-care.md).   python garden/garden_care.py
CALCULATED from ASSUMED minutes and amounts unless a source is named in the row; nothing grown, bought or timed."""
import smallest_garden as g
MIX = g.MIXES["2.8 kWh"][0]; FOOD = g.mix("2.8 kWh"); DAYS = 365
WET, TRAY, CYCLE = .17, .135, 11.0                      # L for each mol of light (sim/moisture/house.py, range .10 to .20); m2 of a shoot tray 25 x 54 cm; days from sowing to the empty tray (crop_calendar.csv)
FEED, HAND, SHOOTS, VINES = ("lettuce", "chard", "basil", "green_onion"), ("radish", "baby_carrot", "beet"), ("pea_shoot", "radish_microgreen"), ("cucumber", "tomato")

TASKS = [  # name, minutes each time, times a year, share: plants or fixed. All ASSUMED
    ("Look round: lights, water, floor, leaves", 5, 365, "fixed"),
    ("Pick, wash, tie up, take out dead leaves", 6, 365, "plants"),
    ("Water the low shelf of roots and the shoots by hand", 4, 365, "plants"),
    ("Cut a tray of shoots, wash and scald it, sow the next", 15, 82, "plants"),
    ("Sow, move and thin young plants", 20, 52, "plants"),
    ("Wipe trays and glass, write down the harvest", 25, 52, "fixed"),
    ("Try the pH probes in the second maker's liquids", 15, 52, "fixed"),
    ("Empty, scrub and refill one of the two water loops", 70, 17, "fixed"),
    ("Machine: calibrate, safety test, clean, look at tubes", 90, 12, "fixed"),
    ("Order and fetch seed, cleaner and test liquids; check the hand meters", 45, 12, "fixed"),
    ("Empty and refill the eye rinse bag, try it", 10, 52, "fixed"),
    ("Refill plant food or change the acid bottle", 30, 8, "fixed"),
    ("Samples for the laboratory", 45, 8, "fixed"),
    ("Change probes and pump tubes, clean strainers", 240, 1, "fixed"),
]


def minutes():
    """Minutes a day on the yearly average, and how much of it any garden with this machine needs."""
    a = {k: sum(m * n for _, m, n, s in TASKS if s == k) / DAYS for k in ("plants", "fixed")}; return dict(a, all=a["plants"] + a["fixed"], hours_week=(a["plants"] + a["fixed"]) * 7 / 60, crop_study=sum(m2 * float(g.C[c]["labor_min_m2_day"]) for c, m2 in MIX.items()))


def drink(crops):
    """L a day on a lit day."""
    out = 0.0
    for c in crops: y, grams, *_ = g.crop(c); out += MIX[c] * grams / y * WET
    return out


def feed():
    """L of plant food water a day over the year, kg of dry salts, L of 1 N acid. Drain share, salts and acid for each litre from the machine's own simulator and packs."""
    a = (drink(FEED) + drink(HAND) + drink(VINES) + 17 * 43 / DAYS) * 29.0 / 25.7
    dry = (266.4 + 181 + 5 + 202) / 2000                                      # g for each mL of A, B and C together (v3_stock_packs.csv; 5 g of micronutrients ASSUMED)
    return dict(litres=a, salts_kg=a * DAYS * 5.1 * dry / 1000, acid_l=a * DAYS * 35.8 / 25.7 / 1000)       # 5.1 mL of each stock a litre, between loop 1 and 2


def supplies():
    """(what, kg a year, usd a year, label)."""
    trays = MIX["pea_shoot"] / TRAY * DAYS / CYCLE; f = feed()
    return [
        ("Pea seed for shoots", trays * .150, trays * .150 * 85.09 / 11.34, "price SOURCED, trueleafmarket.com, 25 lb"),
        ("Radish seed for shoots", trays * .042, trays * .042 * 25, "price ASSUMED"),
        ("Other seed, nine crops", .1, 45, "ASSUMED"),
        ("Mats for shoot trays, plugs for young plants", 5, 110, "ASSUMED"),
        ("Plant food salts", f["salts_kg"], 170, "small bags, 22 to 32 dollars each: SOURCED, greenwaybiotech.com, potassium nitrate ASSUMED"),
        ("Acid, 1 N, ready made, in bottles of 1 L", 4 * 1.1, 4 * 63.17, "price SOURCED, laballey.com; 0.8 of each litre is used (garden/acid/acid.py)"),
        ("Potassium bicarbonate, 100 g a bottle", .3, 10, "ASSUMED"),
        ("Test liquids of two makers, 10 bottles of half a litre", 5.5, 8 * 25 + 2 * 21.99, "price SOURCED, humboldtmfg.com, hannainst.com"),
        ("Peroxide cleaner, 3%", 17 * .5 + 12 * .5, 30, "ASSUMED; amount for the machine not known"),
        ("Three pH probes", .6, 3 * 139, "price SOURCED, machine's parts list; yearly: its guide"),
        ("Seven pump tubes, strainer and filter mats", .5, 130, "ASSUMED"),
        ("One lamp or driver every second year, a pump every third", .3, 32, "ASSUMED"),
        ("Gloves, goggles, cloths, brushes", 1, 40, "ASSUMED"),
    ]


LAB = [("A head of lettuce twice a year, with cooled shipping", 2 * (39 + 41 + 26) + 2 * 60), ("Water of the leaf loop and the sun wall's loop, four times each", 8 * 40)]        # 39, 41, 26 SOURCED (food-safety.md), the rest ASSUMED


def days_away(heat=1.0, start=23.0):
    """Days a loop feeds its plants with the lamps as usual and the dosing machine off. start: 23 L is the least on a day like any other (a refill comes only when 20 L are missing), 41 after a scrub and refill. 3 L stay below the pump, 4 or 1.5 L are on their way. roots: a low shelf with 3 L/m2 in its mat and 10 mm of water in the pan."""
    m2 = sum(MIX[c] for c in HAND); return dict(leaves=(start - 7) / drink(FEED) / heat, vines=(start - 4.5) / drink(VINES) / heat, roots_lit=13 * m2 / drink(HAND) / heat, roots_dark=13 * m2 / drink(HAND) / .4 / heat)


if __name__ == "__main__":
    print({k: round(v, 1) for k, v in minutes().items()}); print({k: round(v, 2) for k, v in feed().items()}, "drink L/day", [round(drink(x), 2) for x in (FEED, HAND, SHOOTS, VINES)])
    S = supplies()
    for n, kg, usd, l in S: print(f"{n:62s}{kg:6.1f} kg {usd:6.0f} usd  {l}")
    kg, usd, lab = sum(x[1] for x in S), sum(x[2] for x in S), sum(x[1] for x in LAB); y = FOOD["exp"] * DAYS / 1000; print("supplies", round(kg, 1), round(usd), "laboratory", lab, "all", round(usd + lab), "| food kg a year, every day lit", round(y, 1), "usd/kg", round((usd + lab) / y), "hours/kg", round(minutes()["all"] * DAYS / 60 / y, 1))
    [print("days,", w, "heat" if h == 2 else "normal", {k: round(v, 1) for k, v in days_away(h, l).items()}) for w, l in (("as it happens to stand", 23), ("full", 41)) for h in (1, 2)]
