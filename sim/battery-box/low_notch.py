# SPDX-License-Identifier: GPL-3.0-or-later
"""Low notch in each long side behind the wheels, with everything the fire thread and the review ask for. Hand sums, CALCULATED; parts marked ASSUMED are guesses.
  python sim/battery-box/low_notch.py"""
from units_on_board import BARE, NICHE_X, result

LONG, DEEP = .69, .37                              # m: wheel zone to the outside of the rear wall; beside the frame rail (trailer thread)
LOW, FLOOR, ROOF_EDGE = .53, .837, 2.55            # m: shield under the floor so that 300 mm stay above the road; floor above the road; roof edge above the floor
E, WALL = 22.6, 41                                 # kg/m2 and mm, the fire thread's build-up E
AIR, FOAM = 50, 50                                 # mm: least air behind the unit, foam climate asks for round the unit
TRAILER, LIST = 316, 412                           # kg: battery in the trailer thread's limit case at 5,670 kg; in the weight list

# two halves: kg of all units, own gas pipes and controls kg, height, length, depth in mm of what stands in one notch, room at each side, kWh, price
PRODUCTS = {
    "Discover, two": (272, 1, 900, 465, 247, 25, 32.2, "$6,500 to 8,550"),
    "Victron SuperPack NG, six": (246, 12, 871, 559, 198, 0, 30.7, "$18,400"),
    "MG RS230, two, on end": (190, 18, 653, 389, 288, 10, 23.6, "EUR 11,000 to 12,000, controls EUR 1,600"),     # room at the side ASSUMED; standing on end NOT shown to be allowed
}
PARTS = {"cradles, brackets, straps": 50, "framing round the hole": 25, "flap to the ground": 3, "stone, sun and spray guards": 8, "crash guard, placeholder": 40,
         "cables to the inverters": 12, "fuses, switches, heat and gas sensors": 14, "foam, 50 mm": 8}            # both notches, ASSUMED but the cables


def shield(high_mm, over=None):
    """Both notches, kg: back, two ends, sloping ceiling, outer wall above it up to the roof edge or `over` m."""
    up = high_mm / 1000 - .445 + .10; above = ROOF_EDGE - up if over is None else over
    return 2 * E * (LONG * (up + LOW) + 2 * DEEP * (up + LOW) + 1.12 * DEEP * LONG + above * (LONG + .4))


def tire_plate(high_mm): return 2 * DEEP * (high_mm / 1000 - .445 + .10 + LOW) * 3 * 7.85


def weight(name, over=None, halves=2):
    kg, extra, high = PRODUCTS[name][:3]; both = kg + extra + shield(high, over) + tire_plate(high) + sum(PARTS.values())
    return both * halves / 2 if halves == 2 else both / 2 + 12          # one notch only: half, and the crash guard and cables are not quite half


def spare_mm(name):
    """Depth left with 50 mm of air and no foam, and length left between the walls, without and with foam."""
    _, _, _, long, deep, side = PRODUCTS[name][:6]; clear = LONG * 1000 - 2 * WALL - 23
    return DEEP * 1000 - WALL - AIR - deep, clear - long - 2 * side, clear - long - 2 * FOAM


if __name__ == "__main__":
    print("parts besides unit, shield and tire plate:", sum(PARTS.values()), "kg")
    for n in PRODUCTS:
        for label, over in (("shield to the roof edge", None), ("0.9 m above", .9)):
            kg = weight(n, over); _, house, share, _ = result(kg, NICHE_X)
            print(f"{n}, {label}: shield {shield(PRODUCTS[n][2], over):.0f}, together {kg:.0f} kg; {kg - TRAILER:+.0f} to 316, {kg - LIST:+.0f} to 412; house {house:.0f}, limit {5670 - house:+.0f}; hitch {share:.1%}")
        one = weight(n, None, 1); print(f"  one notch only: {one:.0f} kg, {one - TRAILER:+.0f} to 316, house {BARE + one:.0f}; spare mm in depth, in length bare, in length with foam: {[round(x) for x in spare_mm(n)]}")
