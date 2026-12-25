# SPDX-License-Identifier: GPL-3.0-or-later
"""Both outdoor units one above the other at the rear, door side, floor plan 5: pipes, gas, noise, air. python sim/moisture/rear_stack.py
Hand sums, CALCULATED from the boxes of cad/route/plans/gooseneck-7400.yaml (gate2/interior-short dcef124) and the maker's sheet; what is guessed says ASSUMED."""
import csv, math, pathlib
INDOOR = {"rooms' unit": (.030, .759, 1.998), "garden's unit": (1.387, 2.116, 1.998)}      # y, y, underside; pipes leave at the end nearest to the units outdoors
UNIT_Y, LOWER, HOLE = (1.500, 2.220), .29, 1.56      # outdoor units; height of the lower unit's valves; pipe band
GAPS = (.05, .15)                                    # between the two units: as drawn; wanted, ASSUMED
TAIL = (.3, .6)                                      # m of bends and tails, both ends, ASSUMED
FILLED, LEAST, ADD, KG = 7.5, 3.0, .015, .49         # m, m (sister manual), kg/m, kg: SOURCED
rows = []; add = lambda **k: (rows.append(k), print(" | ".join(f"{a}: {b}" for a, b in k.items())))
for gap in GAPS:
    for name, (a, b, z) in INDOOR.items():
        for place, top in (("lower", LOWER), ("upper", LOWER + .495 + gap)):
            run = max(0, HOLE - b if b < HOLE else a - HOLE) + z - top; lo, hi = run + TAIL[0], run + TAIL[1]
            add(what="pipe", gap_mm=round(gap * 1000), indoor=name, outdoor=place, metres=f"{lo:.1f} to {hi:.1f}", added_gas_g=round(1000 * ADD * max(0, hi - FILLED)), shortest_allowed="met" if lo >= LEAST else f"{max(0, LEAST - hi):.1f} to {LEAST - lo:.1f} m missing")
for m in (8.2, 11.0): add(what="pipe to the front instead", metres=m, charge_kg=round(KG + ADD * (m - FILLED), 3), garden_pct=round(100 * (KG + ADD * (m - FILLED)) / 4.2 / .303))
two = 54 + 10 * math.log10(2)                        # dBA, figure of the sheet taken at 1 m, ASSUMED; both at full power
for where, metres, less in (("pillow, wall 22 to 28 dB, bed 7 m ahead round the corner of the house", 7.0, (22 + 5, 28 + 5)), ("rear part of the rooms, through the rear wall and glass door", 1.0, (22, 28)), ("neighbour at 10 m behind the house", 10.0, (0, 0))):
    v = two - 20 * math.log10(metres); add(what="noise at full power", where=where, dBA=f"{v - less[1]:.0f} to {v - less[0]:.0f}")
air = .85; add(what="air", each_l_s=850, speed_m_s=round(air / (math.pi * .2 ** 2), 1), warmer_in_cooling_k=round(3300 / (air * 1207), 1), colder_in_heating_k=round(1000 / (air * 1207), 1))   # 3.3 kW given off in cooling, 1.0 kW taken up at -10 C
add(what="melt water of the upper unit", litres_an_hour=round(1000 * .3 / 2.83e6 * 3600, 1), note="1.0 kW drawn from the air at -10 C, 30% of it as frost, ASSUMED")
add(what="rear wall", kg=60, arm_m=.2, moment_nm_at_3_g=round(60 * 9.81 * 3 * .2), note="shell checks the fixing under SAF-08")
keys = list(dict.fromkeys(k for r in rows for k in r))
with open(pathlib.Path(__file__).with_name("rear_stack.csv"), "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, keys, lineterminator="\n"); w.writeheader(); w.writerows(rows)
