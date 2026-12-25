# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand sums behind interface sheets ICD-08 to ICD-11 (garden and bed, shell and chassis, solar roof, towing and tanks), shorter gooseneck.
python sim/interfaces/more_sheets.py [--write]     (seconds, plain Python)
CALCULATED from inputs that are mostly ASSUMED. They show whether two designs fit together, and replace no simulation. --write renews more_sheets.csv."""
import csv, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; G = 9.81; RHO = 1.225       # kg/m3, air at sea level, 15 C
IN = dict(
    room0_m=2.437,      # room x = 0 lies this far behind the hitch pin: sim/towing/layout_final.py, branch gate2/sway-105
    axle_m=5.67,        # axle centre behind the pin. PROVISIONAL, trailer study's rerun, not in the repository yet; the plan file of branch gate2/interior-short has 5.55
    hitch_kg=1125.0, hitch_max_kg=1420.0,       # planned load on the truck and its limit. PROVISIONAL, same rerun
    frame_kg=4181.0,    # what the frame carries at the full 5,670 kg: chassis/frame3d.txt, branch gate1/neck-frame. Tanks and battery hang on the frame itself, so the bolts see less
    bolts=16, bolt_kn=3.0,      # eight fixed M8 a side; allowed 3.0 kN each, ASSUMED: branch gate2/deck-shell
    panel_m2=2.245, panel_rated_pa=2400.0, suction=1.4,     # Sunman SMF430F data sheet; wind factor for panels, reports/gate-1/1c-roof-plan.md, ASSUMED (it has 0.7 for the whole roof)
    room_c=21.0, room_rh=0.50, garden_c=22.0, garden_rh=0.70, swap_ls=21.0,     # air traded through the two openings nobody can shut: interfaces/mismatches.md M-02
    lamp_umol=14.0 / 16 / 3600 * 1e6, lux_per_umol=70.0,    # 14 mol/m2 over 16 h, garden/recipes.md; 70 lux per umol for white lamps, ASSUMED
    sway_hz=0.5)        # the house's own swing: reports/gate-1/tongue-load-and-sway.md
# name: litres full, litres on the road, centre x in the room (mm), then parts (length mm, width across the house mm, height mm): interior/short/plan.py, branch gate2/interior-short
TANKS = {
    "drinking water": (200, 30, 2725, [(1110, 700, 257)]),      # height is only what 200 L need
    "grey water": (120, 0, 3350, [(900, 1300, 150)]),
    "waste": (120, 5, 430, [(620, 1200, 205)]),
    "garden": (156, 25, 1790, [(360, 790, 490), (192, 545, 490)]),
    "caught water": (25, 0, 565, [(270, 490, 300)])}


def hitch_change(kg, x_mm, i=IN): return kg * (1 - (i["room0_m"] + x_mm / 1000) / i["axle_m"])     # lever about the axles
def slosh_hz(width_m, depth_m): return math.sqrt(G * math.pi / width_m * math.tanh(math.pi * depth_m / width_m)) / (2 * math.pi)       # first sideways wave in a flat box
def slosh_share(width_m, depth_m): r = depth_m / width_m; return 8 * math.tanh(math.pi * r) / (math.pi ** 3 * r)       # part of the water that swings with it
def gust_pa(v_ms): return 0.5 * RHO * v_ms ** 2
def vapour(c, rh): return 216.7 * rh * 6.112 * math.exp(17.62 * c / (243.12 + c)) / (273.15 + c)       # g/m3 (Magnus)
def left_over_db(total, one): return 10 * math.log10(10 ** (total / 10) - 10 ** (one / 10))
def leak_ls(hole_mm, head_m): return 1000 * 0.6 * math.pi * (hole_mm / 2000) ** 2 * math.sqrt(2 * G * head_m)


def tank_rows(i=IN):
    out = []
    for n, (full, road, x, parts) in TANKS.items():
        area = sum(l * w for l, w, _ in parts) / 1e6; wide = max(w for _, w, _ in parts) / 1000
        for what, litres in (("on the road", road), ("half", full / 2), ("full", full)):
            if not litres: continue
            d = litres / 1000 / area
            out.append(dict(tank=n, fill=what, litres=litres, hitch_kg=round(hitch_change(litres, x, i), 1), width_m=wide, depth_mm=round(d * 1000), wave_hz=round(slosh_hz(wide, d), 2), swings_kg=round(litres * slosh_share(wide, d))))
    return out


def sums(i=IN):
    r = {}
    r["water damp carried into the rooms, L/day"] = (vapour(i["garden_c"], i["garden_rh"]) - vapour(i["room_c"], i["room_rh"])) * i["swap_ls"] * 86400 / 1e6
    r["light at the shelves, lux"] = i["lamp_umol"] * i["lux_per_umol"]
    r["noise left for all others beside a 25 dBA garden, dBA"] = left_over_db(30, 25)
    r["bolt load at 0.8 g braking, glue gone, kN each"] = 0.8 * G * i["frame_kg"] / 1000 / i["bolts"]
    r["safety of that bolt on its allowed load"] = i["bolt_kn"] / r["bolt load at 0.8 g braking, glue gone, kN each"]
    for n, v in (("105 km/h + 20 m/s head wind", 105 / 3.6 + 20), ("88 km/h + 20 m/s head wind", 88 / 3.6 + 20), ("parked, 45 m/s", 45.0)):
        p = gust_pa(v) * i["suction"]; r[f"lift on a roof panel, {n}, Pa"] = p; r[f"lift on a roof panel, {n}, kN"] = p * i["panel_m2"] / 1000; r[f"panel's rated load over that lift, {n}"] = i["panel_rated_pa"] / p
    r["drinking tank with a 25 mm hole, L/s at first"] = leak_ls(25, 0.257)
    full = {n: t for n, t in TANKS.items()}
    r["hitch share with the waste tank full, %"] = 100 * (i["hitch_kg"] + hitch_change(115, 430, i)) / (5670 + 115)
    r["hitch with the waste tank full, kg"] = i["hitch_kg"] + hitch_change(full["waste"][0] - 5, full["waste"][2], i)
    r["weight added with every tank full, kg"] = sum(t[0] - t[1] for t in full.values())
    r["hitch with every tank full, kg"] = i["hitch_kg"] + sum(hitch_change(t[0] - t[1], t[2], i) for t in full.values())
    return r


if __name__ == "__main__":
    rows = tank_rows(); s = sums()
    print(*rows[0], sep=" | ")
    for t in rows: print(*t.values(), sep=" | ")
    for k, v in s.items(): print(f"{k}: {v:.3g}" if v < 100 else f"{k}: {v:,.0f}")
    if "--write" in sys.argv:
        with open(HERE / "more_sheets.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n"); w.writerow(rows[0]); w.writerows(t.values() for t in rows); w.writerow([]); w.writerow(["sum", "value"]); w.writerows((k, f"{v:.4g}") for k, v in s.items())
