# SPDX-License-Identifier: GPL-3.0-or-later
"""One closed duct from the lead battery box up the rear wall to above the roof edge: does it carry the hydrogen away? Hand sums, CALCULATED, evenly mixed, no wind.
  python sim/battery-box/vent_duct.py"""
import math

HEIGHT, LENGTH = 3.1, 4.0                          # m, from the box to the mouth; whole duct with the run under the floor. From layout's plan af72790
LOSSES, FRICTION = 5.0, .03                        # mesh, two bends, rain cap; ASSUMED
G, RHO = 9.81, 1.25
GAS = {"normal charging": 18, "both strings stuck at 5 A": 101, "both stuck at 20 A": 403}      # litres of hydrogen an hour


def speed(pa, d): return math.copysign(math.sqrt(abs(pa) / (.5 * RHO * (LOSSES + FRICTION * LENGTH / d))), pa)      # m/s in the duct for this pressure
def draught(share, warmer): return RHO * G * HEIGHT * (.93 * share + warmer / 280)                                 # Pa upward: hydrogen is light, a box warmer than outdoors helps, a colder one pulls down


def still(litres, d):
    """Share of hydrogen in the box when only the gas itself drives the air: box as warm as outdoors."""
    lo, hi = 1e-6, 1.
    for _ in range(60):
        c = math.sqrt(lo * hi); q = math.pi * d * d / 4 * speed(draught(c, 0), d)
        lo, hi = (c, hi) if litres / 3.6e6 / q > c else (lo, c)
    return c


def fan_flow(litres, share): return litres / 1000 / share          # m3/h of air needed


if __name__ == "__main__":
    for d in (.08, .1, .125, .15): print(f"{d * 1000:.0f} mm, no fan, no temperature difference: " + ", ".join(f"{k} {still(v, d):.1%}" for k, v in GAS.items()))
    for w in (25, 5, -1, -2, -5, -10):
        q = math.pi * .1**2 / 4 * speed(draught(.01, w), .1) * 3600; print(f"100 mm, box {w:+d} K against outdoors, 1% hydrogen: {q:+.0f} m3/h" + (f", takes {max(q, 0) * .36 * w:.0f} W of heat" if w > 0 else ""))
    print("fan needed: " + ", ".join(f"{k} {fan_flow(v, .01):.0f} m3/h for 1%, {fan_flow(v, .005):.0f} for 0.5%" for k, v in GAS.items()))
    v = 20 / 3600 / (math.pi * .1**2 / 4); print(f"20 m3/h in 100 mm: {v:.2f} m/s, {.5 * RHO * v * v * (LOSSES + FRICTION * LENGTH / .1):.1f} Pa; heat at 25 K {20 * .36 * 25:.0f} W; gust of 20 m/s on the mouth up to {.5 * RHO * 400:.0f} Pa")
    print(f"steel duct 100 mm, 0.6 mm wall: {math.pi * .1 * LENGTH * .0006 * 7900:.1f} kg; mouth to rear door: {math.hypot(.55, 2.935 - 1.93):.2f} m; to skylight {math.hypot(4.811 - 3.562, .3):.2f} m")
