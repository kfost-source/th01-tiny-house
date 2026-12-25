# SPDX-License-Identifier: GPL-3.0-or-later
"""How warm and how cold do the cells of a flat battery under the floor get? One half, one temperature, 5 minute steps, weather of 2023 to 2025.
  python sim/battery-box/floor_heat.py        writes floor_heat.csv
SIMULATED from ASSUMED inputs below, nothing is measured. Report: reports/gate-2/battery-floor-heat.md"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE.parent / "battery-cooling")); import cool as C
MODULE_M, KJ_K = (.800, .465, .247), 112.0       # RoyPow MBmax14.3H, size SOURCED; 112 kg at 1 kJ/kgK ASSUMED
FOAM, SKIN, BRIDGES = .034, .13, .5              # W/mK; m2K/W inside and outside together; W/K for feet, cables, gas duct of one half: ASSUMED
OWN_W, HARD_W = 12.0, 25.0                       # own use and losses, day's mean; and on a day of heavy use: ASSUMED
ROOM_HOT, ROOM_COLD = 28.0, 18.0                 # rooms on hot and on cold days: ASSUMED
NIGHT_W, DAY_W = 15.0, 150.0                     # most warmth allowed at night (climate thread), heater when the sun shines (ASSUMED)
LOOP = dict(w_k=2.0, on=34.0, off=32.0, warm_on=4.0, warm_off=7.0, pump_w=5.0)      # tubes on the outside of the tray's two long walls to a radiator in the rooms, one half; hand sum in the report: ASSUMED
BOARD_R, GAP_R = .25, .17                        # m2K/W: 10 mm of fire board and 5 mm of air above the module; 20 or 25 mm of still air: ASSUMED
WAYS = {                                         # foam below, at the sides, above (m); W/K through the floor to the rooms; loop. Tray of the lead thread, gate2/floor-pack 471623c
    "tray as first drawn": (0, .020, 0, .1, False), "25 below, 50 sides, 20 above": (.025, .050, .020, .1, False), "45 below, 80 sides, 40 above": (.045, .080, .040, .1, False),
    "25-50-20, floor passes warmth": (.025, .050, .020, 1.0, False), "tray as first drawn, loop": (0, .020, 0, .1, True), "25-50-20, loop": (.025, .050, .020, .1, True)}


def out_w_k(below, sides, above):
    """One tray to the outside air. Sides counted by the mean of inner and outer area; without foam the gap below or above counts as still air."""
    a, b, c = MODULE_M; inner = 2 * (a + b) * c; outer = 2 * (a + b + 4 * sides) * c
    return a * b / (SKIN + (below / FOAM or GAP_R)) + (inner * outer) ** .5 / (SKIN + sides / FOAM) + a * b / (SKIN + BOARD_R + (above / FOAM or GAP_R)) + BRIDGES


HALVES = {                                       # one half in the pack thread's bays of 05:04: length, width, height of the batteries together (m), kg
    "EPT Svenner 48 V": ((.810, .425, .250), 102), "Expion360 Edge, four": ((1.116, .450, .210), 122), "Epoch 150 Ah, two": ((1.008, .390, .250), 122), "RoyPow S51105L-Z, three": ((1.002, .460, .232), 129), "RoyPow MBmax": ((.800, .465, .247), 112)}
SHIELD_R = .025 / .025                           # 25 mm of microporous fire board on all sides and below, W/mK .025 ASSUMED


def shielded_w_k(size):
    """The same with the fire shield as the only insulation; above it fire board, still air, and the fire floor counted as nothing."""
    a, b, c = size; o = .05; side = (2 * (a + b) * c * 2 * (a + b + 2 * o) * c) ** .5
    return (side + a * b) / (SKIN + SHIELD_R) + a * b / (SKIN + BOARD_R + GAP_R) + BRIDGES


def loop_w_k(plates_m2, inside_w_k, board_between=False, touch=18.0):
    """Hand sum, one half: tubes on plates of this size, pads (18 W/m2K, as in the box study), the battery's own inside, half of the radiator and the flow. Fire board between tubes and battery if they sit outside it."""
    return 1 / (1 / (plates_m2 * touch * .85) + 1 / inside_w_k + 1 / 12.5 + 1 / 52.5 + (SHIELD_R / plates_m2 if board_between else 0))


def run(air, sun, ua, up_w_k, loop, own=OWN_W, add_k=0.0, heater=True, t0=15.0, loop_w_k=None, kj_k=KJ_K, night_w=NIGHT_W, room_hot=ROOM_HOT, sun_from=100.0, air_w_k=0.0):
    """Heater: 15 W at night and 150 W in sunshine while the cells are below 5 C, so that charging can start above 2 C.
    air_w_k: a fan blows outside air along the pack while that air is cooler; its power is not counted."""
    n, dt = 12, 300.0; t = t0; loop_w_k = loop_w_k or LOOP["w_k"]; hot = warm = False; rows = []
    for a, s in zip(air + add_k, sun):
        room = room_hot if a > 23 else ROOM_COLD; used = moved = 0.0; low = high = t
        for _ in range(n):
            q = (DAY_W if s > sun_from else night_w) if heater and t < 5 else 0.0; used += q / n; f = 0.0
            if loop:
                hot = t > LOOP["off"] if hot else t >= LOOP["on"]; warm = t < LOOP["warm_off"] if warm else t <= LOOP["warm_on"]
                if hot and t > room or warm and t < room: f = loop_w_k * (room - t); used += LOOP["pump_w"] / n; moved += f / n
            t += (own + q + f + (ua + (air_w_k if t > 25 and a < t - 2 else 0.0)) * (a - t) + up_w_k * (room - t)) * dt / (kj_k * 1e3); low, high = min(low, t), max(high, t)
        rows.append((low, high, t, used, moved))
    return pd.DataFrame(rows, columns=["low", "high", "t", "w", "loop_w"])


def say(r, sun):
    y = len(r) / 8766
    return dict(highest_c=r.high.max(), h_over_40=(r.high > 40).sum() / y, h_over_45=(r.high > 45).sum() / y, lowest_c=r.low.min(), sun_h_no_charge=((r.low < 2) & (sun > 100)).sum() / y, kwh_year=r.w.sum() / 1000 / y, night_w_most=r.w[sun <= 5].max(), loop_w_most=r.loop_w.abs().max())


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else HERE.parents[1] / "data/weather"; rows = []
    for city in ("Phoenix", "Minneapolis", "Denver"):
        air, sun, _ = C.weather(city, folder); hot = city == "Phoenix"
        for name, (*foam, up, loop) in WAYS.items():
            for case, k in ([("air 3 K warmer", dict(add_k=3.0)), ("air 8 K warmer, heavy use", dict(add_k=8.0, own=HARD_W))] if hot else [("heater", {}), ("heater only in sunshine", dict(night_w=0.0)), ("no heater", dict(heater=False))]):
                rows.append(dict(city=city, air=f"{air.min():.0f} to {air.max():.0f}", case=case, way=name, w_k=out_w_k(*foam), **say(run(air, sun, out_w_k(*foam), up, loop, **k), sun)))
    air, sun, _ = C.weather("Phoenix", folder); *foam, up, loop = WAYS["25-50-20, loop"]; hard = dict(add_k=8.0, own=HARD_W)
    for case, k in (("loop 1.5 W/K", dict(loop_w_k=1.5)), ("loop 3.0 W/K", dict(loop_w_k=3.0)), ("loop 1.0 W/K", dict(loop_w_k=1.0)), ("twice the own heat", dict(own=2 * HARD_W)), ("80 kJ/K", dict(kj_k=80.0)), ("rooms 30 C", dict(room_hot=30.0)), ("rooms 32 C", dict(room_hot=32.0))):
        rows.append(dict(city="Phoenix", air="", case="heavy use, " + case, way="25-50-20, loop", w_k=out_w_k(*foam), **say(run(air, sun, out_w_k(*foam), up, loop, **{**hard, **k}), sun)))
    for case, k in (("air 3 K warmer", dict(add_k=3.0)), ("air 8 K warmer, heavy use", hard)): rows.append(dict(city="Phoenix", air="", case=case, way="25-50-20, fan with cooler outside air, 6 W/K", w_k=out_w_k(*foam), **say(run(air, sun, out_w_k(*foam), up, False, air_w_k=6.0, **k), sun)))
    air, sun, _ = C.weather("Minneapolis", folder)
    for lp in (False, True): rows.append(dict(city="Minneapolis", air="", case="heater only in strong sun, 300 W/m2", way="25-50-20" + ", loop" * lp, w_k=out_w_k(*foam), **say(run(air, sun, out_w_k(*foam), up, lp, night_w=0.0, sun_from=300.0), sun)))
    for name, (size, kg) in HALVES.items():
        ua = shielded_w_k(size); k = dict(kj_k=1.0 * kg)
        for lw in (0, 1.5, 2.0, 3.0):
            air, sun, _ = C.weather("Phoenix", folder)
            for case, c in (("air 3 K warmer", dict(add_k=3.0)), ("air 8 K warmer, heavy use", hard)): rows.append(dict(city="Phoenix", air="", case=case, way=f"fire shield, {name}, loop {lw}", w_k=ua, **say(run(air, sun, ua, .1, lw > 0, loop_w_k=lw or None, **c, **k), sun)))
            air, sun, _ = C.weather("Minneapolis", folder)
            for case, c in (("heater only in sunshine", dict(night_w=0.0)), ("no heater", dict(heater=False)), ("heater 15 W at night", {}), ("heater 40 W at night", dict(night_w=40.0))): rows.append(dict(city="Minneapolis", air="", case=case, way=f"fire shield, {name}, loop {lw}", w_k=ua, **say(run(air, sun, ua, .1, lw > 0, loop_w_k=lw or None, **c, **k), sun)))
    r = pd.DataFrame(rows).round(1); r.to_csv(HERE / "floor_heat.csv", index=False, lineterminator="\n"); print(r.to_string())
    for name, (*foam, up, loop) in WAYS.items():                                       # hand sum: standing still at -34 C, no loop
        u = out_w_k(*foam); print(f"{name}: out {u:.2f} W/K, at -34 C steady rest at {(u * -34 + up * ROOM_COLD + OWN_W + NIGHT_W) / (u + up):.0f} C with 15 W; {u * 39 - up * 13 - OWN_W:.0f} W hold 5 C; cools by half in {KJ_K / 3.6 * .693 / (u + up):.0f} h; at 51 C and 25 W rest at {(u * 51 + up * ROOM_HOT + HARD_W) / (u + up):.0f} C, with the loop {(u * 51 + (up + LOOP['w_k']) * ROOM_HOT + HARD_W) / (u + up + LOOP['w_k']):.0f} C")
