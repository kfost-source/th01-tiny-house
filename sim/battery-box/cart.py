# SPDX-License-Identifier: GPL-3.0-or-later
"""The battery cart on paper: place, hitch, push, wind, cable. Hand sums, CALCULATED from ASSUMED sizes and the interior plan; nothing drawn or built.
  python sim/battery-box/cart.py             seconds
  python sim/battery-box/cart.py --winter    jacket and warmer in three years of weather, SIMULATED, half a minute; needs data/weather"""
import math, sys
from ways import LIKELY, NOW, axles_forward_mm, hitch

UNIT = (900, 465, 247)                               # mm, lying on its back; SOURCED
CART = (1150, 500, 387)                              # mm with the unit: 80 under the frame, 60 frame. Wheels at the two ends
PLACES = ((1110, 1610), (1620, 2120))                # x, both between the rails on the middle line, ahead of the wheels
RAIL_UNDERSIDE, FLOOR_UNDERSIDE, ROAD = 446, 697, 300      # mm above the road; rail from an older frame file
PARTS = {"two units": 272, "two cart frames with wheels": 44, "two drive wheels with own small battery": 24, "lift under the floor": 24, "two cables of 8 m": 14, "plugs in boxes": 8,
         "fuses and contactors": 6, "shades, jackets": 14, "alarm battery": 4}
LOADED = 160                                         # kg, one cart
ROLL = {"hard ground": .02, "short grass": .10, "soft lawn": .20}        # share of the weight, ASSUMED
COPPER = .0175                                       # ohm mm2/m


def push(kg, ground, slope=0.): return kg * 9.81 * (ROLL[ground] + slope)          # N
def wind(speed=45, cd=1.3):
    """Side wind on one cart: push in N, tipping over holding moment."""
    n = .613 * speed**2 * cd * CART[0] * CART[2] / 1e6; return n, n * CART[2] / 2000 / (LOADED * 9.81 * CART[1] / 2000)
def cable(metres, amps, mm2=33.6): r = COPPER * 2 * metres / mm2; return amps * r, amps**2 * r, amps * r / 51.2      # V, W, share


def winter():
    """One unit outdoors, in shade: days a year with cells under 4 C, bare and without warmer; what the unit's 250 W warmer uses, bare and in the jacket."""
    import numpy as np, packs as P
    jacket = P.JACKET_W_K + .9 * .247 * (1 / (.13 + .25) - 1 / (.13 + .045 / .034))      # one long side only a loose cloth, so gas can get out there (ASSUMED)
    print(f"jacket {jacket:.1f} W/K, bare {10 * P.SKIN_M2:.0f}; to hold 8 C at -20: {28 * jacket:.0f} and {280 * P.SKIN_M2:.0f} W")
    for c in ("Minneapolis", "Denver", "Seattle", "Atlanta", "Phoenix"):
        bare = P.outdoors(c)[1]; days = sum((bare[i:i + 24] < 4).any() for i in range(0, len(bare), 24)) / 3; use = [P.outdoors(c, w_k=w, warmer_w=250)[2] for w in (10 * P.SKIN_M2, jacket)]
        print(f"{c}: {days:.0f} days a year under 4 C; warmer {use[0].sum() / 3:.0f} kWh a year bare, {use[1].sum() / 3:.0f} in the jacket; its worst 72 h {np.convolve(use[1], np.ones(72), 'valid').max():.1f} kWh")
    for air in (-10, 0):
        t, m = air, 0
        while t < 8: t += (257 - (t - air) * jacket) * 60 / (P.KJ_K * 1000); m += 1
        print(f"in the jacket, cells and air at {air} C: {m} minutes to 8 C with 250 W")


if __name__ == "__main__":
    kg = sum(PARTS.values()); xs = [sum(p) / 2 for p in PLACES]; h = hitch(kg, xs); t = LIKELY - NOW[0] + kg
    print(f"{kg} kg, house {t}, hitch {h:.0f} kg, {h / t:.1%}; axles forward for 21%: {axles_forward_mm(h - .21 * t, t):.0f} mm")
    print(f"height left under the rail {RAIL_UNDERSIDE - CART[2]} mm; in the bay on the road {FLOOR_UNDERSIDE - ROAD - (CART[2] - 80)} mm")
    for m in (60, 110, LOADED): print(f"{m} kg: " + ", ".join(f"{g} {push(m, g):.0f} N, 1 in 20 up {push(m, g, .05):.0f}" for g in ROLL))
    print("wind 45 m/s: %.0f N, tips at %.0f%% of what holds it; to slide with 0.4 friction needs %.0f N" % (wind()[0], wind()[1] * 100, .4 * LOADED * 9.81))
    for m in (8, 13): print(f"cable {m} m: " + "; ".join("%d A %.1f V, %.0f W, %.1f%%" % (a, *cable(m, a)[:2], cable(m, a)[2] * 100) for a in (20, 80, 125)))
    if "--winter" in sys.argv: winter()
