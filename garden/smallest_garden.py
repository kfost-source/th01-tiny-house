# SPDX-License-Identifier: GPL-3.0-or-later
"""How little lamp power still gives food, shelf by shelf, for a house off the grid (garden/smallest-garden.md).   python garden/smallest_garden.py
CALCULATED from ASSUMED yields (garden/crops.csv); nothing grown."""
import csv
from pathlib import Path
import lamps, rack_plan4 as rack
HERE = Path(__file__).resolve().parent; C = {r["crop"]: r for r in csv.DictReader(open(HERE / "crops.csv", encoding="utf-8"))}
A = rack.area(); HIGH, LOW = rack.mat(), A["low"] / 3                       # m2 of one shelf. The high ones as one large mat; with the loose trays now planned 0.44, 5% fewer leaves
EFF = lamps.battery(lamps.LAMPS[0]) * lamps.LANDS * 3.6                        # mol on the pan for each kWh from the battery
CLIMATE = (5.08 - 4.42) / (40 - 19)                                            # kWh more climate power for each mol, winter mean of Minneapolis and Seattle (garden/spore_free_winter.csv, SIMULATED house model)
SHELF_W = 2 * 23.1 / lamps.DRIVER / lamps.CABLE                                 # W from the battery for one shelf, two strips at full current
LOSS = .85                                                                    # share of the chamber harvest that leaves reach in the expected case, as crops.csv does for tomatoes; its low case has a loss already. Shoots lose the same 15% in the expected and high case: one rule for all, 2026-12-25
LEAVES, SHOOTS = ("lettuce", "chard"), ("pea_shoot",)
# name, high shelves of leaves, their mol/m2 a day, low shelves of shoots, theirs, pumps kWh a day (loop_loads.py: leaf loop 0.22 at full, pulses 0.02 to 0.1, ASSUMED)
STEPS = [("Alive, hardly any food", 1, 4, 0, 0, .02), ("Shoots only", 0, 0, 1, 10, .02), ("Smallest with food", 1, 12, 1, 10, .06), ("Small", 2, 12, 2, 10, .10), ("Winter garden", 2, 14, 2, 10, .22)]


def grams(crops, case): return sum(float(C[c][f"yield_{case}"]) for c in crops) / len(crops)      # g for each mol


def step(high, m1, low, m2, pumps):
    a, b = high * HIGH * m1, low * LOW * m2; food = {k: (0 if m1 < 10 else a * grams(LEAVES, k) * (1 if k == "low" else LOSS)) + b * grams(SHOOTS, k) * (1 if k == "low" else LOSS) for k in ("low", "exp", "high")}
    lamp = (a + b) / EFF; return dict(m2=high * HIGH + low * LOW, mol=a + b, lamp_kwh=lamp, climate_kwh=(a + b) * CLIMATE, pumps_kwh=pumps, kwh=lamp + (a + b) * CLIMATE + pumps, watts=(high + low) * SHELF_W, hours_leaves=HIGH * m1 / EFF / SHELF_W * 1000, hours_shoots=LOW * m2 / EFF / SHELF_W * 1000, seed_g=b * grams(SHOOTS, "exp") * 150 / 266, **food)


# Many crops instead of two: m2 of each crop. Vines take what the sun gives through the garden window first
TRAY_EFF = lamps.battery(next(x for x in lamps.LAMPS if x[0].startswith("Philips"))) * lamps.LANDS * 3.6       # mol for each kWh of the bars over trays and vines
SUN = 7.5                                                                      # mol/m2 a day on the sun wall in spring and autumn, Denver, Minneapolis, Seattle (garden/year/lamp_light.csv, SIMULATED for an older floor plan); 3.5 to 4.7 in summer, 6.7 to 12.6 in winter
BOX = dict(low=51, exp=69, high=86, fan_kwh=.13, straw_kwh=.05)                # one mushroom box with the spore-free strain (garden/mushroom_box.py)
SHELF3, LOW2 = HIGH / 4, LOW / 2
MIXES = {"1.4 kWh": ({"lettuce": SHELF3, "chard": SHELF3, "basil": SHELF3, "green_onion": SHELF3, "pea_shoot": LOW2, "radish_microgreen": LOW2}, .06),
         "2.8 kWh": ({"lettuce": SHELF3, "chard": SHELF3, "basil": SHELF3, "green_onion": SHELF3, "pea_shoot": LOW2, "radish_microgreen": LOW2, "radish": LOW / 3, "baby_carrot": LOW / 3, "beet": LOW / 3, "cucumber": .175, "tomato": .175}, .15)}


def lossy(c): return C[c]["dry_exp"] == "0.42" or C[c]["zone"] == "microgreens"      # leaves, herbs, beet with its leaves, shoots


def crop(c):
    """Of one crop in the middle case: g for each mol after loss, g for each m2 a day, lamp kWh for each m2 a day, g for each lamp kWh."""
    r = C[c]; leaf = r["dry_exp"] == "0.42"; y = float(r["yield_exp"]) * (LOSS if lossy(c) else 1); light = 12.0 if leaf and r["zone"] == "shelves" and c != "beet" else float(r["light_plan"]); sun = SUN if r["zone"] == "sun_wall" else 0
    k = (light - sun) / (EFF if r["zone"] in ("shelves", "microgreens") else TRAY_EFF); return y, y * light, k, y * light / k


def mix(name):
    areas, pumps = MIXES[name]; out = dict(low=0.0, exp=0.0, high=0.0); lamp = mol = 0.0
    for c, a in areas.items():
        y, g, k, _ = crop(c); light = g / y; lamp += a * k; mol += a * light; out["exp"] += a * g
        for q in ("low", "high"): out[q] += a * light * float(C[c][f"yield_{q}"]) * (LOSS if q == "high" and lossy(c) else 1)
    return dict(lamp_kwh=lamp, kwh=lamp + mol * CLIMATE + pumps, crops=len(areas), **out)


if __name__ == "__main__":
    print(f"one high shelf {HIGH:.2f} m2, one low {LOW:.2f} m2; {EFF:.2f} mol for each kWh")
    for n, *s in STEPS: r = step(*s); print(f"{n:24s}", " ".join(f"{k} {v:.2f}" if v < 10 else f"{k} {v:.0f}" for k, v in r.items()), f"g per kWh {r['exp'] / r['kwh']:.0f}")
    for c in sorted(C, key=lambda c: -crop(c)[3]): y, g, k, e = crop(c); print(f"{c:18s} {g:4.0f} g/m2 a day, {k:4.1f} kWh/m2 a day, {e:4.0f} g/kWh")
    for n in MIXES: print(n, {k: round(v, 2) for k, v in mix(n).items()})
