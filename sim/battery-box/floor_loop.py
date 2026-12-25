# SPDX-License-Identifier: GPL-3.0-or-later
"""Liquid loop for a finished battery that hangs in an open frame under the floor. One half, hour by hour, weather of 2023 to 2025.
  python sim/battery-box/floor_loop.py        writes floor_loop.csv
SIMULATED from ASSUMED inputs below, nothing is measured. Report: reports/gate-2/battery-floor-loop.md
Heat path: cells - case and pad - metal plate with tubes under the battery - liquid - radiator - air of the rooms. The plate itself also gains or loses heat to the outside air."""
import sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE.parent / "battery-cooling")); import cool as C

HALVES = {"EPT 48 V, one": ((.810, .425, .250), 102), "RoyPow MBmax, one": ((.800, .465, .247), 112), "MG RS230, one": ((.653, .389, .288), 95), "Epoch 150 Ah, two": ((1.028, .390, .250), 122)}      # length across the house, along it, height (m), kg; 20 mm between the two Epoch
AIR = 5.0                       # W/m2K from a bare case to the air in 20 mm gaps, parked; 3 to 8 is tried: ASSUMED
BRIDGES = .5                    # W/K, hangers and cables: ASSUMED
CELLS_CASE = 15.0               # W/K, all cells to the whole case: ASSUMED, no maker says it
CELLS_FLOOR = 5.0               # W/K, all cells to the case's underside: ASSUMED, 3 to 10 is tried
PAD = 18.0 * .85                # W/m2K, soft pad between case and plate, 85% touching: ASSUMED as in the box study
TUBES, RADIATOR, FLOW = 20.0, 12.5, 52.5      # W/K, one half: plate to liquid, half of the radiator, 0.9 L/min of 50% glycol mix: ASSUMED
BOARD_R = .010 / .025           # m2K/W, 10 mm of microporous board on the plate's underside and on the two tire ends
KJ_KGK, PUMP_W = 1.0, 5.0       # ASSUMED
ROOM_HOT, ROOM_COLD, SUPPLY = 28.0, 18.0, 20.0      # rooms in summer and winter; air just in front of the climate unit's outlet while it cools: ASSUMED
ON, WARM_ON = 34.0, 4.0        # the loop cools from here until 2 K lower, warms from here until 3 K higher
OWN_W, HARD_W = 12.0, 25.0      # own use and losses, day's mean, and on a day of heavy use: ASSUMED

STACKS = {                      # mm from the air under the fire floor down to the shield's lowest point. 11 = plate 1.5, tube 7.5, pad 2, the carrying angles beside it; 5 = sag and tolerance; 30 = Epoch's terminals and boots; 20 = moving air; 27 = tire shield and guard as one part: ASSUMED
    "EPT, one bare plate": (6, 250, 11, 5, 20, 27), "EPT, board under it": (6, 250, 11, 10, 5, 20, 27), "Epoch, one bare plate": (30, 250, 11, 5, 20, 27)}
ENDS, LID = 1.0, 2.0            # W/K, all cells to both short ends, and to the lid: ASSUMED, lower than to the underside, on which cells usually stand


def lowest(stack, top=639):      # 700 less fire floor 41 and air 20
    return top - sum(STACKS[stack])


def paths(size, board=False, air=AIR, floor=CELLS_FLOOR, plate=True, ends=False, lid=False, top=None):
    """W/K: cells to outside air, cells to all plates together, plates to outside air. ends, lid: more plates; the lid's is always bare on top. top: another film over the lid."""
    a, b, c = size; skin = 1 / (1 / air + BOARD_R) if board else air; e = 2 * b * c; f = a * b
    case = 2 * a * c * air + e * (0 if ends else skin) + f * (air * (not plate) + (air if top is None else top) * (not lid)) + BRIDGES; g = out = 0.0
    for there, area, inside, film in ((plate, f, floor, skin), (ends, e, ENDS, skin), (lid, f, LID, air)):
        if there: g += 1 / (1 / inside + 1 / (PAD * area)); out += area * film
    return 1 / (1 / case + 1 / CELLS_CASE), g, out


def run(air, size, kg, board=False, loop=True, own=OWN_W, add_k=0.0, supply=None, heater=0.0, film=AIR, floor=CELLS_FLOOR, t0=15.0, ends=False, lid=False, cool_on=ON, warm_on=WARM_ON, room_hot=ROOM_HOT, room_cold=ROOM_COLD, top=None):
    """heater: W put into the liquid indoors whenever the loop warms. The plates have no heat of their own."""
    ua, g, out = paths(size, board, film, floor, loop, ends, lid, top); link = 1 / (1 / TUBES + 1 / RADIATOR + 1 / FLOW) if loop else 0.0
    n, dt, t = 12, 300.0, t0; hot = warm = False; rows = []
    for a in air + add_k:
        low = high = t; into = heat = 0.0
        for _ in range(n):
            src, on, extra = 0.0, False, 0.0
            if loop:
                hot = t > cool_on - 2 if hot else t >= cool_on; warm = t < warm_on + 3 if warm else t <= warm_on
                src = (supply if supply is not None else room_hot) if hot else room_cold; on = hot and t > src or warm; extra = heater if warm else 0.0
            k = link if on else 0.0; back = extra * link / RADIATOR if on else 0.0                       # heat put in at the radiator: a part of it stays indoors
            p = (g * t + k * src + out * a + back) / (g + k + out) if loop else t
            t += (own + ua * (a - t) + g * (p - t)) * dt / (kg * KJ_KGK * 1e3); low, high = min(low, t), max(high, t)
            into += k * (p - src) / n; heat += (extra + PUMP_W * on) / n
        rows.append((low, high, into, heat))
    return pd.DataFrame(rows, columns=["low", "high", "into_rooms_w", "electric_w"])


def say(r, sun):
    y = len(r) / 8766; cold = r[r.into_rooms_w < 0].into_rooms_w
    return dict(highest_c=r.high.max(), h_over_45=(r.high > 45).sum() / y, lowest_c=r.low.min(), h_under_minus10=(r.low < -10).sum() / y, sun_h_under_3c=((r.low < 3) & (sun > 100)).sum() / y,
                most_into_rooms_w=r.into_rooms_w.max(), most_from_rooms_w=-r.into_rooms_w.min(), from_rooms_kwh=-cold.sum() / 1000 / y, electric_kwh=r.electric_w.sum() / 1000 / y)


def hours_to(size, kg, start, end, outside, own=0.0, film=AIR, board=False, ends=False, plate=True):
    """Pump and heater dead: hours until the cells reach `end`."""
    ua, g, out = paths(size, board, film, plate=plate, ends=ends); u = ua + (1 / (1 / g + 1 / out) if plate else 0); rest = outside + own / u
    return float("inf") if (end - rest) * (start - rest) <= 0 else float(kg * KJ_KGK / 3.6 / u * np.log((start - rest) / (end - rest)))


def warm_up_h(size, kg, start, outside, watts, end=3.0, film=AIR):
    """Hours until a pad of `watts` on the case brings the cells of one half from `start` to `end`; one lump of heat, own heat counted."""
    a, b, c = size; u = 2 * (a * b + a * c + b * c) * film + BRIDGES; rest = outside + (watts + OWN_W) / u
    return float("inf") if rest <= end else float(kg * KJ_KGK / 3.6 / u * np.log((rest - start) / (rest - end)))


def pad_w(air, size, hold, film=AIR, own=OWN_W):
    """W to hold the case of one half at `hold` C with a heating pad on it, no loop, open frame."""
    a, b, c = size; return np.maximum(0.0, (2 * (a * b + a * c + b * c) * film + BRIDGES) * (hold - air) - own)


FULL = dict(supply=SUPPLY, heater=150.0, cool_on=26.0, warm_on=10.0)
WAYS = {"1 no loop": dict(loop=False), "2 plate under it, radiator in the rooms' air": {}, "3 as 2, radiator in the climate unit's cold air": dict(supply=SUPPLY), "4 as 3, 150 W heater, starts early": FULL,
        "5 as 4, plates on both short ends too": dict(FULL, ends=True), "6 as 5, 10 mm of board outside the plates": dict(FULL, ends=True, board=True), "7 as 4, second plate on the lid": dict(FULL, lid=True), "8 as 5, liquid chilled to 5 C": dict(FULL, ends=True, supply=5.0), "5 without outside power": dict(FULL, ends=True, heater=0.0)}

if __name__ == "__main__":
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parents[1] / "data/weather"); rows = []; cities = sorted(p.name.split(".")[0] for p in folder.glob("*.csv.gz")); W = {c: C.weather(c, folder) for c in cities}
    def add(city, case, half, way, **k):
        air, sun, _ = W[city]; rows.append(dict(city=city, case=case, half=half, way=way, **say(run(air, *HALVES[half], **k), sun)))
    hard = dict(add_k=8.0, own=HARD_W); ept = "EPT 48 V, one"
    for half in HALVES:
        for way, k in list(WAYS.items())[:1 if half.startswith("MG") else None]:
            add("Phoenix", "air 3 K warmer", half, way, add_k=3.0, **k); add("Phoenix", "air 8 K warmer, heavy use", half, way, **hard, **k); add("Minneapolis", "winter", half, way, **k); add("Denver", "winter", half, way, **k)
    best = WAYS["5 as 4, plates on both short ends too"]
    for name, k in {"film 3": dict(film=3.0), "film 8": dict(film=8.0), "cells to floor 3": dict(floor=3.0), "cells to floor 10": dict(floor=10.0), "cold air 24 C": dict(supply=24.0), "no cold air, rooms 30 C": dict(supply=30.0), "own heat 50 W": dict(own=50.0), "film 8, floor 3, 24 C": dict(film=8.0, floor=3.0, supply=24.0)}.items():
        add("Phoenix", "air 8 K warmer, heavy use, " + name, ept, "way 5", **{**hard, **best, **k})
        if name.split()[0] in ("film", "cells"): add("Minneapolis", "winter, " + name, ept, "way 5", **{**best, **k})
    r = pd.DataFrame(rows).round(1); r.to_csv(HERE / "floor_loop.csv", index=False, lineterminator="\n"); print(r.to_string())
    m = []                                                                          # month by month without a loop: EPT, air as in the file for frost; 3 K warmer, and 8 K warmer with heavy use, for heat
    for city in cities:
        air, sun, when = W[city]; size, kg = HALVES[ept]; y = len(air) / 8766
        d = pd.DataFrame(dict(month=when.month, high=run(air, size, kg, loop=False, add_k=3.0).high.values, low=run(air, size, kg, loop=False).low.values, hard=run(air, size, kg, loop=False, **hard).high.values, sun=sun, w8=pad_w(air, size, -8.0), w5=pad_w(air, size, 5.0), wind5=pad_w(air, size, 5.0, film=8.0), air=air)); night = d.sun <= 5
        block = np.cumsum(~night & night.shift(1, fill_value=False)); per = lambda col: (d[col] * night * 2 / 1000).groupby([d.month, block]).sum()          # both halves, one night
        g = d.groupby("month"); o = pd.DataFrame(dict(highest_hard=g.hard.max(), h_hard_over_45=g.hard.apply(lambda x: (x > 45).sum()) / y, highest=g.high.max(), h_over_40=g.high.apply(lambda x: (x > 40).sum()) / y, h_over_45=g.high.apply(lambda x: (x > 45).sum()) / y, lowest=g.low.min(), h_under_minus10=g.low.apply(lambda x: (x < -10).sum()) / y,
            sun_h_under_3c=((d.low < 3) & (d.sun > 100)).groupby(d.month).sum() / y, night_kwh_hold_minus8_mean=per("w8").groupby("month").mean(), night_kwh_hold_minus8_most=per("w8").groupby("month").max(), night_kwh_hold_5_mean=per("w5").groupby("month").mean(), night_kwh_hold_5_most=per("w5").groupby("month").max(), day_kwh_hold_5_mean=g.w5.mean() * 48 / 1000, day_kwh_hold_5_wind_mean=g.wind5.mean() * 48 / 1000, most_w_hold_5=2 * g.w5.max(), most_w_hold_5_wind=2 * g.wind5.max())); o.insert(0, "city", city); m.append(o)
        warm_night = d.air >= 2; print(city, "coldest cells in hours with air at 2 C or more:", round(d.low[warm_night].min(), 1), "; first 12 hours after frost left out:", round(d.low[(d.air.rolling(12).min() >= 2)].min(), 1))
    m = pd.concat(m).round(1).reset_index(); m.to_csv(HERE / "floor_months.csv", index=False, lineterminator="\n"); print(m.to_string())
    for half, (size, kg) in HALVES.items():
        for film in (3.0, 5.0, 8.0):
            k = dict(film=film, ends=True); x = dict(film=film, plate=False)
            print(half, "film", film, "| pump dead, way 5: 10 to -10 C at -15 / -34:", *[round(hours_to(size, kg, 10, -10, o, **k), 1) for o in (-15, -34)], "| 0 to -10 at -34:", round(hours_to(size, kg, 0, -10, -34, **k), 1), "| 35 to 45 / 40 to 45 at 51, 25 W:", *[round(hours_to(size, kg, q, 45, 51, own=25, **k), 1) for q in (35, 40)])
