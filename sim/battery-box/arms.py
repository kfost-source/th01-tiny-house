# SPDX-License-Identifier: GPL-3.0-or-later
"""Units that swing out from the trailer on an arm: reach, steel, hitch, distances. Hand sums, CALCULATED from ASSUMED sections and places.
  python sim/battery-box/arms.py"""
import math
from ways import LIKELY, NOW, WAYS, hitch
from neck_gas import neck

UNIT, LENGTH, THICK, G = 136, .900, .247, 9.81       # kg, m, m, m/s2
STRIP = 2.0                                          # m free along the sun side ahead of the wheels, layout x 100 to 2,100
SKIN = .137                                          # m from inner to outer face of the wall
SHAKE, YIELD, STEEL = 3, 250e6, 7850                 # ASSUMED load factor for the road and handling; Pa; kg/m3


def tube(b, t):
    """Square tube: section modulus m3, kg/m."""
    i = b - 2 * t; return (b**4 - i**4) / (6 * b), (b * b - i * i) * STEEL


def gap(out=0.0):
    """Clear distance from the wall to the unit when the arm stands square, 0.1 m lost at the hinge; `out` is the pull-out part."""
    return STRIP + out - LENGTH - .1


def arm_kg(out=0.0, b=.08, t=.005):
    """Stress over yield at the hinge with the unit at its end and no foot, and the arm's steel; the pull-out part overlaps 0.5 m."""
    z, m = tube(b, t); lever = gap(out) + .1 + LENGTH / 2
    return UNIT * G * SHAKE * lever / z / YIELD, m * (STRIP + (out + .5 if out else 0))


def ride(parts):
    """House's centre of mass moved by the change: mm toward the door side, mm up. parts: kg, y, height above the road, mm. Today's box 362 kg at y 1,073 and 501, house 1.53 m."""
    total = LIKELY - NOW[0] + sum(p[0] for p in parts); old = NOW[0] * (501 - 1530)
    return sum(k * (y - 1073) for k, y, _ in parts) / total, (sum(k * (z - 1530) for k, _, z in parts) - old) / total


SUN, DOOR = -14, 2160                                # y of a unit on edge in the strip outside the rails, outer face flush with the wall; middle 460 above the road


if __name__ == "__main__":
    for name, parts in (("carts, one ahead on the sun side, one behind on the door side", [(185, SUN, 460), (185, DOOR, 460)]), ("carts, both on the sun side", [(370, SUN, 460)]), ("carts, both across the middle line", [(370, 1073, 460)]), ("carts, one sun side ahead, one on the middle line behind", [(185, SUN, 460), (185, 1073, 460)]), ("two arms, second across the rear", [(211, SUN, 460), (211, 1073, 460)]),
                        ("one unit on an arm", [(226, SUN, 460)]), ("one unit on a cart, middle line behind the wheels", [(185, 1073, 460)]), ("under the neck", [(508, 1195, 1127)])):
        print("%s: %+.0f mm toward the door side, %+.0f mm up" % (name, *ride(parts)))
    for out, b in ((0, .08), (1.0, .1)):
        s, kg = arm_kg(out, b); y = gap(out)
        print(f"pull-out {out} m: gap to wall {y:.1f} m, {b * 1000:.0f} mm tube, stress {s:.0%} of yield, steel {kg:.0f} kg; bath window {math.hypot(1.85 - 1.16, y + SKIN, 1.085):.1f} m, front door across the house {2.146 + SKIN + y:.1f} m")
    for name, extra, xs in (("two arms, side and rear", 150, (550, 4950)), ("one unit on one arm", 90, (550,))):
        kg = 136 * len(xs) + extra; h = hitch(kg, xs); t = LIKELY - NOW[0] + kg; print(f"{name}: {kg} kg, hitch {h:.0f} kg, {h / t:.1%} of {t}")
    b, e, x = WAYS["5 two Discover on carts, one carried ahead, one behind"]; h = hitch(185, (4300,)); print(f"one unit on one cart, carried behind: 185 kg, hitch {h:.0f}, {h / (LIKELY - 362 + 185):.1%}")
    k = neck(236); print(f"neck with 6.9 m2 of E, 40 kg of doors, 40 of brackets: {272 + 236} kg, house {k[0]}, hitch {k[1]:.0f}, {k[2]:.1%}")
