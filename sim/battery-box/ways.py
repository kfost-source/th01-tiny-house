# SPDX-License-Identifier: GPL-3.0-or-later
"""Six ways, the sixth without numbers, to carry the house batteries: weight, load on the hitch, and what a smaller battery costs.
  python sim/battery-box/ways.py             hitch and weight, seconds
  python sim/battery-box/ways.py --energy    three years of weather for each size, about 2 minutes; needs _scratch/weather (tools/rebuild.py unpacks it). Writes ways-energy.csv"""
import csv, sys
from pathlib import Path
ROOT = Path(__file__).parents[2]
PIN, AXLE, LIKELY, HITCH = -2437, 3233, 5458, 1125     # heat shield G at 69 to 91 kg for two units (fire thread) is in 1, 3b and 4b; layout x in mm; likely weight and planned hitch load in kg, with the battery behind the wheels at x 4,160 and 362 kg
NOW = (362, 4160)
FRONT = (550, 1550)                                    # middles of the two places ahead of the wheels; way B under the neck is in neck_gas.py
#       battery, everything around it (ASSUMED), x of each part's middle
WAYS = {"1 two Discover": (272, 136, FRONT), "A as 1, house changed, floor edge open above": (272, 150, FRONT),
        "2 two Pytes V10a": (197, 78, FRONT), "2 four Pytes V10a": (394, 130, FRONT), "3 six packs, open housing behind the wheels": (278, 90, (4160,)),
        "3b six Epoch V2 Elite, open hoods outside the rails, four ahead, two behind": (264, 160, (650, 1200, 650, 1200, 4450, 4450)),
        "4a four packs, open housing behind the wheels": (185, 65, (4160,)), "4b one Discover": (136, 68, (1550,)), "5 two Discover on carts, one carried ahead, one behind": (272, 98, (1550, 4300))}
PACKS = {"six packs, 30.7 kWh": 6, "two Discover, 32.2 kWh": 32.16 / 5.12, "four packs or two Pytes, 20 kWh": 4, "one Discover, 16.1 kWh": 16.08 / 5.12}


def hitch(kg, xs):
    """New load on the hitch, kg, when today's 362 kg at x 4,160 are replaced; axles stay."""
    arm = lambda x: (AXLE - x) / (AXLE - PIN); return HITCH - NOW[0] * arm(NOW[1]) + sum(kg / len(xs) * arm(x) for x in xs)


def axles_forward_mm(too_much_kg, total_kg):
    """How far the axles must go forward to take this much off the hitch again, small steps."""
    return too_much_kg / (total_kg - HITCH) * (AXLE - PIN)


def jacket_w_per_half(area_m2, n, air=-20, cells=8, extra=.1):
    """Warmth to hold n cases at 8 C, each in 45 mm of foam, W; 0.1 W/K for feet and cables each (ASSUMED)."""
    return n * (area_m2 / (.13 + .045 / .034) + extra) * (cells - air)


def energy():
    sys.path.insert(0, str(ROOT / "electronics/power")); import size as Z; rows = []
    for name, n in PACKS.items():
        Z.B["packs"] = n; e = Z.energy(n, 8, 0); s = Z.saver("strict")
        for c, x in e.items():
            b = s[c]["backup heater"]; rows.append(dict(size=name, city=c, light_pct=round(x["light_pct"], 1), outside_kwh_year=round(x["outside_kwh_year"]), outside_days_year=round(x["outside_days_year"]), h72_halves_alone_pct=round(b["pass_apart"]), h72_loads_moved_pct=round(b["pass_moved"]), h72_moved_aged_pct=round(b["pass_moved_aged"])))
    with open(Path(__file__).parent / "ways-energy.csv", "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)
    [print(r) for r in rows]


if __name__ == "__main__":
    for k, (b, extra, xs) in WAYS.items():
        kg = b + extra; h = hitch(kg, xs); t = LIKELY - NOW[0] + kg; print(f"{k}: {kg} kg ({kg - NOW[0]:+d}), hitch {h:.0f} kg ({h - HITCH:+.0f}), {100 * h / t:.1f}% of {t} kg, axles forward to undo it {axles_forward_mm(h - HITCH, t):.0f} mm")
    a = 2 * (.53 * .22 + .53 * .306 + .22 * .306); print(f"six Epoch in single jackets at -20 C: {jacket_w_per_half(a, 6):.0f} W, {jacket_w_per_half(a, 6) * .024:.1f} kWh a day")
    print(f"sideways, two Discover on the sun side: {408 * (1073 + 123) / (LIKELY):.0f} mm")
    if "--energy" in sys.argv: energy()
