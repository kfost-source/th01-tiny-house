#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Lamps for the garden shelves: light per joule taken from the 48 V battery, and what one 1.0 m shelf needs (reports/gate-3/garden-lamps.md).   python garden/lamps.py
Efficacies, watts and lengths are SOURCED (links in the report). The steps from battery to lamp are marked."""
INVERTER = .93          # electronics/power/system.yaml (gate1/electrical), ASSUMED there; 95% is the best point
DRIVER = .855            # electrical's choice: a separated 48 to 28 V supply (Mean Well DDR-240C-24, about 91%, SOURCED) and a small driver behind it for each strip (RCDE-48-1.05); both together ASSUMED by the electrical thread
CABLE = .995            # 1 A over 2 x 4 m of 1.5 mm2 (CALCULATED)
WARM = .97              # strip at about 50 C on its anodised rail against 25 C on the bench (CALCULATED by the reviewer, 0.10 to 0.15% for each degree)
NEED = (110, 130)       # umol/s at the leaves of a high shelf: 0.45 m2 net, 14 to 17 mol/m2 a day over 16 h (CALCULATED)
LANDS = .85             # share of the light that lands on the pan (ASSUMED)
LENGTH = 950            # mm free between the posts of a 1.0 m shelf

# name, length mm, watts, umol/J of the product, steps to the battery, short enough
LAMPS = [
    ("Crescience FLUXstrip cSpec Enhanced, 1.0 A", 480, 23.1, (3.30, 3.35), DRIVER * CABLE * WARM),
    ("Crescience FLUXstrip 3000 K, 0.65 A", 480, 12.6, (3.13, 3.13), DRIVER * CABLE * WARM),
    ("Bridgelux strip under a cover (rack as drawn)", 560, 27.0, (2.8 * .92, 2.8 * .92), .95 * CABLE),
    ("Fluence RAY 22", 559, 40.0, (2.33, 2.33), INVERTER),
    ("Spider Farmer 2 ft", 585, 20.0, (2.2, 2.2), INVERTER),
    ("Spider Farmer 3 ft", 885, 25.0, (2.2, 2.2), INVERTER),
    ("TotalGrow Mezzo 44 in", 1118, 100.0, (2.8, 2.8), INVERTER),
    ("Thrive Infinity XE", 1140, 60.0, (2.8, 2.8), INVERTER),
    ("Philips production module 3.1, 1.2 m", 1200, 70.0, (219 / 70, 3.50), INVERTER),
    ("Arize Life2 4 ft, full spectrum", 1201, 30.0, (3.0, 3.0), INVERTER),
    ("Photontek 100 W", 1148, 100.0, (2.9, 2.9), INVERTER),
]


def battery(lamp):
    """Light per joule from the battery, by the lower of the maker's figures."""
    return min(lamp[3]) * lamp[4]


def shelf(lamp, umol_s):
    """Watts from the battery for this much lamp light; all of it ends as heat in the garden."""
    return umol_s / battery(lamp)


def garden(strips=12, bars=6):
    """The whole garden: strips on the six shelves, 1.2 m bars over root trays and vines. Light in umol/s, watts from the battery, light per joule."""
    a, b = LAMPS[0], next(x for x in LAMPS if x[0].startswith("Philips")); light = strips * a[2] * a[3][0] * WARM + bars * b[2] * b[3][0]; watts = strips * a[2] / DRIVER / CABLE + bars * b[2] / INVERTER; return light, watts, light / watts


if __name__ == "__main__":
    need = sum(NEED) / 2 / LANDS; print(f"lamp light for one high shelf: {need:.0f} umol/s")
    print("whole garden: %.0f umol/s, %.0f W, %.2f umol/J" % garden())
    for x in LAMPS:
        print(f"{x[0]:48s} {x[1]:5d} mm  {'fits' if x[1] <= LENGTH else 'too long':8s}  battery {battery(x):.2f} umol/J ({x[3][0] * x[4]:.2f} to {x[3][1] * x[4]:.2f})  shelf {shelf(x, need):.0f} W")
