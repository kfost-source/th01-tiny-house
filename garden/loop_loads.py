# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand sums for the garden's side of the interfaces: mushroom box air, loop pumps, plants without pumps, most acid in a day, parts of the level unit.   python garden/loop_loads.py
Nothing is measured. Every input is ASSUMED unless a source is named; the results are CALCULATED from them."""
import json, math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def mushrooms(batches=3, dry_kg_week=1.0, lost=0.35, rise_ppm=600.0, exchanger=0.6):
    """One batch: 1 kg of dry straw a week. The fungus burns about 35% of the straw to carbon dioxide over its life, 1.47 kg for each kg of dry matter (sugar burnt whole)."""
    g_h = dry_kg_week * lost * 1.47 * 1000 / 168; l_h = g_h / 1.83; flow = l_h / (rise_ppm * 1e-6) / 3600                       # outdoor air 420 + 600 = about 1,000 ppm in the box
    sat = lambda t: 216.7 * 6.112 * math.exp(17.62 * t / (243.12 + t)) / (273.15 + t)                                         # g/m3 of water at 100%
    mist = (0.90 * sat(17) - 0.6 * sat(10)) * flow * 86.4 / 1000; ua = flow * 1.2 * batches                                   # L a day; W per degree of all batches
    free = 110.0; lowest = flow * 3 / 7 * 1.5                                                                               # the air passes the 3 fruiting bags first, then the 4 growing ones, which stand far more carbon dioxide (ASSUMED); half as much again because the caps breathe too
    return dict(air_l_s_each_lowest=lowest, air_l_s_two_lowest=2 * lowest, air_l_s_three_lowest=3 * lowest, winter_heat_kwh_day_two_lowest=2 * lowest * .7, winter_heat_kwh_day_three_lowest=3 * lowest * .7, minutes_to_1000_ppm_without_air=rise_ppm / (l_h / free * 1e6) * 60, co2_g_h=g_h, co2_l_h=l_h, air_l_s_each=flow, air_l_s_all=flow * batches, mist_l_day_each=mist, heat_w_at_minus_20c=ua * 35 * (1 - exchanger), heat_w_at_minus_20c_without_exchanger=ua * 35, co2_ppm_rise_an_hour_without_air=l_h / free * 1e6,
                              room_co2_rise_ppm_if_all_leaks_into_15_l_s=batches * l_h / (15 * 3.6e3) * 1e6, box_l_each=free, box_mm=[400, 550, 800], in_box_kg_each=21)


def pumps():
    """Film shelves: 12 channels of 1 L/min, 2.2 m up. Vines and root trays: 3 L/min, 2 m up. Small 24 V pumps turn about a quarter of the electricity into lift."""
    w = lambda lpm, m: lpm / 60 * 9.81 * m / .25; film, tray = max(w(12, 2.2), 18), max(w(3, 2.0), 10)
    return dict(film_w=film, tray_w=tray, start_w=2.5 * film, film_h=12, tray_h=6, kwh_day=(film * 12 + 2 * tray * 6) / 1000, air_pump_w=6, air_kwh_day=6 * 8 / 1000)


def dry_time(litres_per_mol=0.20):
    """Hours a film crop lives on what its wet mat holds: 3 L/m2, half of it for the plants."""
    use = litres_per_mol * 17; mat = 1.5; return dict(use_l_m2_day=use, hours_lamps_on=mat / (use * .85 / 16), hours_dark=mat / (use * .15 / 8), hours_lamps_on_bare_channel=.3 / (use * .85 / 16))


def dose(bottle_ml=1000, normal_acid_ml_day=32, batch_l=22.5, measure_l=27, relay_l=110, p501_l_min=5.0):
    """Acid: nothing outside the machine's program limits a day except what is in the bottle. Its pump timer (160 to 217 s, SOURCED) ends one run only; the program may start another. Water: a timer relay on the feed pump. Normal use: unit_cases.csv."""
    return dict(normal_acid_ml_day=normal_acid_ml_day, most_acid_ml=bottle_ml, bottle_days=(bottle_ml - 400) / normal_acid_ml_day, meq_l_if_all_in_one_43_l_loop=bottle_ml / 43, largest_normal_day_l=3 * batch_l + measure_l, relay_l=relay_l, relay_minutes=relay_l / p501_l_min)


def without_delivery(low_l=10.75, bottom_l=3, alarm_h=4):
    """Hours a loop lasts when a delivery is refused by mistake: from the level at which it would have been fed (21.3 L), and from the low alarm level. 7 L a day per loop is normal, 10 is hot July."""
    return {k: dict(from_the_missed_delivery_h=(21.3 - bottom_l) / d * 24, alarm_after_h=(21.3 - low_l) / d * 24 + alarm_h, left_after_the_alarm_h=(low_l - bottom_l) / d * 24 - alarm_h) for k, d in (("normal, 7 L a day", 7), ("July, 10 L a day", 10))}


# item, number, kg each, W each while on, hours a day, USD each. All ASSUMED sizes and prices except where noted; no order, no quote
UNIT = [("small industrial controller, RS-485, 24 V, own watchdog relay", 1, .25, 2.5, 24, 110), ("second RS-485 port, isolated", 1, .05, .5, 24, 30), ("level sensor, dry pressure cell on a dip tube, 4 to 20 mA", 3, .15, .6, 24, 45), ("float switches: at 42 L, closed while there is room; at 9 L and at 4 L, closed while there is water", 9, .06, 0, 24, 12), ("floor strip under the loops, cuts pump and valves", 1, .10, .2, 24, 30), ("overflow pipe of each loop to the waste tank", 3, .15, 0, 24, 8),
        ("arrival meter, food-grade turbine", 3, .10, .1, 24, 15), ("valve on each feed hose, shut without power, 13 mm", 3, .45, 8, .5, 45), ("pH probe, RS-485", 3, .25, .3, 24, 160), ("salt and temperature probe, RS-485", 3, .25, .3, 24, 175),
        ("flow switch by heat, no moving part, on supply A", 3, .15, 1, 24, 60), ("relays for pump, busy, alarm, pH twice and three marks for the move, forced contacts", 8, .05, .5, 24, 15), ("limiter for the feed pump: timer relay, 22 minutes a day, with a spare contact", 1, .10, .5, 24, 60), ("box, fuses, plugs, cable 15 m", 1, 1.6, 0, 0, 120)]


def unit():
    s = lambda f: sum(f(*x[1:]) for x in UNIT); return dict(kg=s(lambda n, kg, w, h, c: n * kg), watts_standing=s(lambda n, kg, w, h, c: n * w if h == 24 else 0), watts_feeding=s(lambda n, kg, w, h, c: n * w if h == 24 else w), kwh_day=s(lambda n, kg, w, h, c: n * w * min(h, 24) / 1000 if h == 24 else w * h / 1000), usd=s(lambda n, kg, w, h, c: n * c))


if __name__ == "__main__":
    R = {f.__name__: {k: round(v, 3) if isinstance(v, float) else v for k, v in f().items()} for f in (mushrooms, pumps, dry_time, dose, without_delivery, unit)}; json.dump(R, open(HERE / "loop_loads.json", "w", newline="\n"), indent=1); print(json.dumps(R, indent=1))
