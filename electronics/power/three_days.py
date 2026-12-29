# SPDX-License-Identifier: GPL-3.0-or-later
"""SYS-003 by hand: 72 hours without sun on the two floor batteries of DEC-055, and the charge marks 90, 80, 50 and 40%.

CALCULATED from ASSUMED loads. The heat comes from the older simulation (tables.md, strict saver, mini-split, average January, OLD longer house):
its total less its own base load. Nothing here is a simulation of today's house. Run: python electronics/power/three_days.py
"""
KWH, HALVES, AGED, FLOOR, LAST = 11.8, 2, .8, .2, .12      # S, DEC-055; aged and floor from SYS-003; LAST: below this the inverters are off
V24, V120 = .89, .93                                        # S, A: what arrives from the battery

# kWh a day at the machine, bus, and what is left of it in the 72-hour step
LOADS = {
    # name: (normal life off the grid, 72-hour step, bus efficiency, what the household does)
    "refrigerator": (.45, .45, V24, "stays on"),
    "fresh-air exchanger, 16 W": (.384, .384, V120, "stays on, always"),
    "gas fans in the two trays, 18 W with their converters": (.432, .432, V24, "stay on, always"),
    "second fresh-air fan, 5 W": (.12, .12, V24, "stays on"),
    "inlet valve for city water, 10 W, 14 h": (.14, .14, V24, "open by day while the tank is not full, line 914; also without a hose"),
    "climate units waiting, 5 W each": (.24, .12, V120, "room unit only; the garden unit's contactor is open"),
    "leak sensors at the units, 3 W": (.072, .072, V24, "stay on, always"),
    "garden fan, 20 W, 60 L/s": (.48, .072, V24, "turned down to about 3 W, because the garden rests"),
    "alarms, sensors, escape lights, 25.5 W": (.612, .612, V24, "stay on"),
    "small controllers, 22 W": (.528, .528, V24, "stay on"),
    "exchanger's fast step for the garden, 60 W": (.48, 0, V120, "OFF; normal life about 8 h a day, A"),
    "relays and contactors, 73 W (sheets E1 to E10)": (1.75, 1.75, .95, "stay on; they are what cuts in danger"),
    "standby of batteries and converters, 15 W": (.36, .36, 1, "stays on"),
    "solar controllers at rest, 6 W": (.144, .144, 1, "stay on"),
    "inverters": (.33, .264, 1, "A on; B only while cooking"),
    "water valves, 18 W": (.432, .036, V24, "shut; open 2 h a day to draw water"),
    "drinking pump, small fans": (.25, .1, V24, "less water, no shower"),
    "lights and room devices": (.5, .3, V24, "one lamp, phones, no computer"),
    "router, 3 W": (.072, .072, V24, "stays on"),
    "dish and server": (.2, 0, V24, "OFF"),
    "cooking": (.7, .3, V120, "one simple hot meal a day"),
    "hot water": (1.0, 0, V120, "OFF, no shower"),
    "garden pumps, 55 W": (1.32, .33, V24, "a quarter of the time; plants suffer"),
    "dosing machine, 36 W": (.864, 0, V24, "OFF"),
}
OFF_ANYWAY = "garden lamps, garden climate unit, preheater, battery warmer"
JANUARY_72H = {"Phoenix": 19, "Atlanta": 23, "Seattle": 24, "Denver": 34, "Minneapolis": 47}      # tables.md, kWh in 72 h
OLD_BASE = 5.8                                                                                     # tables.md, kWh a day

# Frost: warm trays under the outdoor units (sim/moisture/meltwater.py, thermostat 3 to 6 C, so 4.5 C on average, both and their boot) and mats of both dirty tanks (water/plumbing/freeze.py, thermostat 5 to 8 C, 6.5 on average)
TRAYS_W_K, TANKS_W_K = 9.4, 4.2                                                                    # W/K, CALCULATED there
frost = lambda out: ((TRAYS_W_K * (4.5 - out) if out < 3 else 0) / V120 + TANKS_W_K * max(0, 6.5 - out)) * .024      # kWh a day from the battery
FROST_DAY = {"Denver": -1, "Minneapolis": -9}                                                      # average January day, C, A

usable = lambda age: KWH * HALVES * age * (1 - FLOOR)
base = lambda i: sum(v[i] / v[2] for v in LOADS.values())
heat = lambda city: JANUARY_72H[city] / 3 - OLD_BASE
hours = lambda age, day: usable(age) / day * 24
above = lambda mark, age=AGED, cold=1.: KWH * age * cold * (mark - LAST)          # kWh of ONE half from a mark down to the last stop
A_FULL = 1.1 / V120 + base(1) / 24 / 2                                            # kW on half A: room unit flat out, and half of the 72-hour step's loads

# Bedtime on battery, forecast low +10 to +15 C, half A. Climate's table for 11.8 kWh halves (nights-on-27-kwh.md): 6.3 kWh above EMPTY, its untouched 20% and 110 W of small loads already in it
CLIMATE_NEED, CLIMATE_SMALL, COLD_AGED, NIGHT_H = 6.3, .110, .72, 14
FANS_W = 5 + 8 + 6                                                             # bed fan, four mixing fans, transfer fan to the bed: SYS-006 counts a night only with them running
NIGHT_W = 16 + 18 + 5 + 25.5 + 22 + 62 + 15 + 6 + 11 + 3 + 5 + 3 + FANS_W     # exchanger, gas fans with their converters (16 W at the fans), second fresh-air fan, alarms, controllers, relays (75 in all, 15 of them can hang only on half B), standby, solar at rest, inverter, router, unit waiting, leak sensors, fans. Server and dish (half A) have to be off. The garden fan (20 W) hangs on half B, line 436
BED_NEED = CLIMATE_NEED + (NIGHT_W / 1000 - CLIMATE_SMALL) * NIGHT_H / .92     # worst case: half A carries all that can hang on it
VALVES_W = 35                                                                  # water valves held open, sheet E9: 10 + 9 + 8 + 8. NOT in NIGHT_W: the night switch shuts them on battery (NLwat), XV-102 opens only while water is wanted (KDW)
LAMP_W = 28                                                                    # drinking water lamp UV-101, lit only while water is wanted (KDW, line 915). NOT in NIGHT_W: 0.2 h a day
more = lambda *w: BED_NEED + sum(w) / 1000 * NIGHT_H / .92                    # kWh with these watts held on all night
mark = lambda need: 1 - COLD_AGED + need / KWH                                 # the bedtime charge that carries it
BED_NEED_VALVES, BED_NEED_LAMP, BED_NEED_DRAWN = more(VALVES_W), more(LAMP_W), more(VALVES_W, LAMP_W)
bed_has = lambda mark: KWH * (COLD_AGED - (1 - mark))                          # what a cold, aged half holds, if the meter counts against the label


# What converter and battery box take for themselves in such a night, half A. The sum above holds 27 W of it and leaves 5: together they may lose 32
BOX_W, CELLS_W, CONV_W, CONV_FULL, CONV_FIXED, REST_BEARS = 8.7, 2, 480, .926, 15, 32      # S: battery box "active", maker's sheet; A: the cells' own boards; S: converter, S: maker's test report; A, careful: its loss without load
rest_w = lambda load=158: {"battery box": BOX_W + CELLS_W, "converter": CONV_FIXED + (CONV_W * (1 / CONV_FULL - 1) - CONV_FIXED) * (load / CONV_W) ** 2}


def table():
    o = [f"Usable from full down to {FLOOR:.0%}: {usable(1):.1f} kWh new, {usable(AGED):.1f} aged, so {usable(1) / 3:.1f} and {usable(AGED) / 3:.1f} a day.", "", "| kWh a day from the battery | Normal, no post | 72-hour step | What the household does |", "| --- | --- | --- | --- |"]
    o += [f"| {n} | {a / e:.2f} | {b / e:.2f} | {t} |" for n, (a, b, e, t) in LOADS.items()] + [f"| **Together, no heating or cooling** | **{base(0):.1f}** | **{base(1):.1f}** | off as well: {OFF_ANYWAY} |", "", "| Average January day | Heating, kWh a day | Together | Hours, new | Hours, aged | Battery needed for 72 h, aged |", "| --- | --- | --- | --- | --- | --- |"]
    o += [f"| {c} | {h:.1f} | {base(1) + h:.1f} | {hours(1, base(1) + h):.0f} | {hours(AGED, base(1) + h):.0f} | {3 * (base(1) + h) / AGED / (1 - FLOOR):.0f} kWh |" for c, h in [("No heating or cooling needed", 0.)] + [(c, heat(c)) for c in JANUARY_72H]]
    o += ["", "| Average January day, living aboard with the trays warm | Trays and dirty tanks, kWh a day | Together | Hours, new | Hours, aged |", "| --- | --- | --- | --- | --- |"] + [f"| {c}, {t} C | {frost(t):.1f} | {base(1) + heat(c) + frost(t):.1f} | {hours(1, base(1) + heat(c) + frost(t)):.0f} | {hours(AGED, base(1) + heat(c) + frost(t)):.0f} |" for c, t in FROST_DAY.items()]
    o += ["", f"Half A with the room unit flat out: {A_FULL:.2f} kW.", "", "| From this mark to 12% | kWh in one aged half | Hours, flat out | Hours, and a tenth lost to cold |", "| --- | --- | --- | --- |"]
    return "\n".join(o + [f"| {m:.0%} | {above(m):.1f} | {above(m) / A_FULL:.1f} | {above(m, cold=.9) / A_FULL:.1f} |" for m in (.9, .8, .5, .4)] + ["", f"Bedtime at +10 to +15 C: needs {BED_NEED:.1f} kWh above empty with every small load on half A; a cold, aged half at 90% holds {bed_has(.9):.1f}. Bedtime charge that carries it: {mark(BED_NEED):.1%} with water valves and water lamp off for the night; {mark(BED_NEED_LAMP):.1%} with the lamp on, {VALVES_W} W of valves off; {mark(BED_NEED_VALVES):.1%} with the valves open and the lamp off; {mark(BED_NEED_DRAWN):.1%} with both on, as drawn before the night contacts: more than a full battery."]) + "\n"


if __name__ == "__main__": print(table())
