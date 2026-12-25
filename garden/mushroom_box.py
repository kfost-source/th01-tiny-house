# SPDX-License-Identifier: GPL-3.0-or-later
"""One mushroom box in the house: food, air, suction, water, a stopped fan, a move (garden/mushroom-box.md).   python garden/mushroom_box.py
CALCULATED by hand formulas from ASSUMED inputs unless a source is named; nothing built or grown."""
import math
STRAW = 1.0                                                                    # kg of dry straw a week, about 3 kg wet in one bag (food study)
SPORELESS = (.150, .250)                                                       # kg of mushrooms for each kg of wet substrate, strain 'Spoppo', SOURCED: patent USPP18037
BAGS, KG_BAG = 7, 3.0                                                          # in the box at once: 3 that bear, 4 that grow through (loop_loads.py)
LEAK_CM2, SUCTION = 10.0, 8.0                                                  # open gaps of the whole box, ASSUMED; Pa below the room: 5 are asked (SAF-20) and must be proved before the hood runs, 3 to spare
RECOVERY, COP = .75, 2.5                                                       # of the house's fresh-air machine, params/th01.yaml; of the climate unit in frost, ASSUMED
CO2_L_H = 1.67                                                                 # of all bags (loop_loads.py): a third of the straw burnt away over its life
FREE_L = 110.0; ROOM_PPM, BOX_PPM = 1000.0, 1600.0                             # air in the box; room air going in and what the box may reach, ASSUMED
MOVES, LOST_WEEKS = 4, 6.4                                                     # a year; weeks without harvest for each (garden/calendar.md)


FIRST_FLUSH = .60                                                               # share of the harvest that the first flush gives (moving_day.py, ASSUMED); the calendar leaves a bag 9 days after it


def food():
    """g a day: only the first flush, as the calendar has it, up to all flushes, middle of the patent's range (which is for fermented straw in 17 kg blocks)."""
    full = STRAW * 3 * sum(SPORELESS) / 2 / 7 * 1000; low = full * FIRST_FLUSH; share = 1 - MOVES * LOST_WEEKS / 52; m = (low + full) / 2; return dict(low=low, mid=m, high=full, low_moves=low * share, high_moves=full * share, protein_g=m * .0331, kcal=m * .33)


def air():
    """L/s: what the fungus needs, what the suction draws through the gaps, and what an open door would take at 0.3 m/s."""
    need = CO2_L_H / ((BOX_PPM - ROOM_PPM) * 1e-6) / 3600; leak = .6 * LEAK_CM2 * 1e-4 * math.sqrt(2 * SUCTION / 1.2) * 1000
    return dict(fungus=need, gaps=leak, fan=max(need, leak) * 1.15, whole_door=.35 * .80 * .3 * 1000, hatch=.35 * .15 * .3 * 1000)


def fan_w(flow, pascal=212.0, efficiency=.10): return flow / 1000 * pascal / efficiency                   # filter 100, duct 50, wind 50, hood 12 Pa


def water(flow): sat = lambda t: 216.7 * 6.112 * math.exp(17.62 * t / (243.12 + t)) / (273.15 + t); return (.90 * sat(18) - .50 * sat(21)) * flow * 86.4 / 1000        # L a day that leave with the air and have to be misted in


def fan_off(hours):
    """Carbon dioxide in a tight box after some hours, percent, if the fungus went on as before; share of the oxygen used."""
    c = CO2_L_H * hours / FREE_L; return 100 * c, c / .21


def heat(flow, outside=0.0): return flow / 1000 * 1206 * (21 - outside) * 24 / 1000       # kWh a day in the room air that leaves


def straw_kwh(litres=3.0, dry=1.0): return (litres * 4186 + dry * 1500) * 45 / 3.6e6 / .5                 # a week: from 20 to 65 C and held, half of it lost, ASSUMED


if __name__ == "__main__":
    print("food g/day", {k: round(v, 1) for k, v in food().items()}); a = air(); print("air L/s", {k: round(v, 2) for k, v in a.items()})
    print("fan W", round(fan_w(a["fan"]), 1), "kWh/day", round(fan_w(a["fan"]) * .024, 2), "| at a hatch W", round(fan_w(a["hatch"]), 0), "if its filter is sized for that flow", "| water L/day", round(water(a["fan"]), 2), "| heat in the air, kWh/day at 0 C outside", round(heat(a["fan"]), 2), "of it lost to the house", round(heat(a["fan"]) * RECOVERY, 2), "electricity", round(heat(a["fan"]) * RECOVERY / COP, 2), "| straw kWh/week", round(straw_kwh(), 2))
    print("fan off: hours, % CO2, share of oxygen used", [(h, *[round(x, 2) for x in fan_off(h)]) for h in (.05, 1, 4, 12)])
