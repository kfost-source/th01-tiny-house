# SPDX-License-Identifier: GPL-3.0-or-later
"""Exhaust of the diesel heater near openings: carbon monoxide there. python sim/moisture/exhaust_window.py
Least dilution D = 0.0625 U s^2 / Q, the form used for outlets and intakes on one wall (from memory of the ASHRAE handbook, not checked; no use in still air, where a warm plume along the wall is 3 to 4 times stronger by a reviewer's estimate; a factor of 3 either way is likely). CALCULATED."""
FUEL = 0.42 * 0.84                                     # kg/h at 3.5 kW
Q = FUEL * (1 + 14.5 * 2.0) / 3600 / 1.29              # m3/s of cooled exhaust, twice the air needed (ASSUMED)
PLACES = {"0.91 m, rule for gas heaters": 0.91, "bath window": 1.59, "own air pipe": 2.4, "front door": 2.46, "rear window": 3.01, "bed air intake": 3.15}


def dilution(s, wind=1.0): return 0.0625 * wind * s * s / Q


if __name__ == "__main__":
    print(f"exhaust {Q * 1000:.1f} L/s")
    for k, s in PLACES.items(): print(f"{k:30} dilution {dilution(s):4.0f} at 1 m/s; ppm there with 300, 1,500, 10,000 ppm in the pipe:", [round(c / dilution(s), 1) for c in (300, 1500, 10000)])
