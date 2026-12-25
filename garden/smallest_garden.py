# SPDX-License-Identifier: GPL-3.0-or-later
"""How little lamp power still gives food, shelf by shelf, for a house off the grid (garden/smallest-garden.md).   python garden/smallest_garden.py
CALCULATED from ASSUMED yields (garden/crops.csv); nothing grown."""
import csv
from pathlib import Path
import lamps, rack
HERE = Path(__file__).resolve().parent; C = {r["crop"]: r for r in csv.DictReader(open(HERE / "crops.csv", encoding="utf-8"))}
A = rack.area(); HIGH, LOW = A["high"] / 3, A["low"] / 3                       # m2 of one shelf
EFF = lamps.battery(lamps.LAMPS[0]) * lamps.LANDS * 3.6                        # mol on the pan for each kWh from the battery
CLIMATE = (5.08 - 4.42) / (40 - 19)                                            # kWh more climate power for each mol, winter mean of Minneapolis and Seattle (garden/spore_free_winter.csv, SIMULATED house model)
SHELF_W = 2 * 23.1 / lamps.DRIVER / lamps.CABLE                                 # W from the battery for one shelf, two strips at full current
LOSS = .85                                                                    # share of the chamber harvest that leaves reach in the expected case, as crops.csv does for tomatoes; its low case has a loss already
LEAVES, SHOOTS = ("lettuce", "chard"), ("pea_shoot",)
# name, high shelves of leaves, their mol/m2 a day, low shelves of shoots, theirs, pumps kWh a day (loop_loads.py: leaf loop 0.22 at full, pulses 0.02 to 0.1, ASSUMED)
STEPS = [("Alive, hardly any food", 1, 4, 0, 0, .02), ("Shoots only", 0, 0, 1, 10, .02), ("Smallest with food", 1, 12, 1, 10, .06), ("Small", 2, 12, 2, 10, .10), ("Winter garden", 3, 14, 2, 10, .22)]


def grams(crops, case): return sum(float(C[c][f"yield_{case}"]) for c in crops) / len(crops)      # g for each mol


def step(high, m1, low, m2, pumps):
    a, b = high * HIGH * m1, low * LOW * m2; food = {k: (0 if m1 < 10 else a * grams(LEAVES, k) * (1 if k == "low" else LOSS)) + b * grams(SHOOTS, k) for k in ("low", "exp", "high")}
    lamp = (a + b) / EFF; return dict(m2=high * HIGH + low * LOW, mol=a + b, lamp_kwh=lamp, climate_kwh=(a + b) * CLIMATE, pumps_kwh=pumps, kwh=lamp + (a + b) * CLIMATE + pumps, watts=(high + low) * SHELF_W, hours_leaves=HIGH * m1 / EFF / SHELF_W * 1000, hours_shoots=LOW * m2 / EFF / SHELF_W * 1000, seed_g=b * grams(SHOOTS, "exp") * 150 / 266, **food)


if __name__ == "__main__":
    print(f"one high shelf {HIGH:.2f} m2, one low {LOW:.2f} m2; {EFF:.2f} mol for each kWh")
    for n, *s in STEPS: r = step(*s); print(f"{n:24s}", " ".join(f"{k} {v:.2f}" if v < 10 else f"{k} {v:.0f}" for k, v in r.items()), f"g per kWh {r['exp'] / r['kwh']:.0f}")
