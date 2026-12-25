# SPDX-License-Identifier: GPL-3.0-or-later
"""Two wall batteries: do they fit and what do they weigh, on the rear wall or in the truck's bed. Hand sums, CALCULATED.
  python sim/battery-box/wall_units.py"""
from ways import LIKELY, NOW, hitch

BARE = LIKELY - NOW[0]                             # house without today's battery, kg
LIMIT, LEAST, MOST, AXLE = 5670, 0.188, 1225, 5670 # house limit; hitch share at least, kg at most (provisional); axles behind the ball, mm
FIXED = (397, 419)                                 # two Discover units on the house with everything, battery-packs.md. ASSUMED parts
UNITS = {"Discover": (900, 465, 247), "EG4": (916, 566, 232)}                 # mm, SOURCED
WALL, DOOR, OPENING, GAP = 2420, 760, 914, 25      # rear wall, glass door, published distance to openings, between units (tested by Discover; EG4 asks 152)
# Truck: sim/loading of the main branch
STICKER, LOAD = 1950, 651                          # kg; load without the hitch: people, hitch kit, tools, anchors, belongings
FRONT = 11 + 44 + 21 + 45 + 79 + 6.7 + 16.4 + 10 + 6                          # what now lies ahead of the ball, where the units would go
IN_BED = {"two units": 272, "steel frame and four legs": 80, "cable of 13 m, plugs, stops": 27}    # units SOURCED, rest ASSUMED
ON_HOUSE = 15                                      # sockets, fuses, alarm battery. ASSUMED
# Six vehicle packs with a threaded gas outlet each, three for each half; gas led away by a pipe
PACKS = {"six packs": 246, "brackets and open frame": 30, "stone and rain guards": 10, "gas pipes and hose": 12, "fuses, cables, switches, gas detector": 20}   # packs SOURCED (41 kg each), rest ASSUMED
SHIELD = (69, 91)                                  # fire thread's shield behind two big units; for six packs not worked out
GAS_4_CELLS, AH, BIG_AH = 881, 100, 314            # litres with carbon dioxide from four 314 Ah cells (Discover test); scaled by size, ASSUMED
BED = {"ahead of the ball": 1317, "width": 1699, "coupler path": 600}         # mm


def rear_width(unit, side_by_side=True):
    w = UNITS[unit][1]; return DOOR + OPENING + (2 * w + GAP if side_by_side else w)


def truck():
    """House weight and the room for the hitch load when the things ahead of the ball move into the house."""
    house = BARE + ON_HOUSE + FRONT; return house, house * LEAST, STICKER - (LOAD - FRONT + sum(IN_BED.values()))


def hose_pa(litres, seconds, bore_mm, length_m, hot=3.0):
    """Pressure the gas needs to go through the hose, Pa: swollen by heat, air's density kept, friction 0.04, five sharp bends. Hot gas, dirt and flame left out."""
    d = bore_mm / 1000; v = litres / 1000 * hot / seconds / (3.1416 * d ** 2 / 4); return (0.04 * length_m / d + 5) * 1.2 * v ** 2 / 2


if __name__ == "__main__":
    for kg in FIXED:
        h = hitch(kg, (4960,)); print(f"rear wall, {kg} kg: house {BARE + kg}, hitch {h:.0f} kg, {h / (BARE + kg):.1%}")
        h = hitch(kg, (-2600,)); print(f"front face over the truck, {kg} kg: hitch {h:.0f} kg, {h / (BARE + kg):.1%}")
    for u in UNITS: print(f"{u}: rear wall needs {rear_width(u)} mm side by side, {rear_width(u, False)} one above the other, of {WALL}")
    house, lo, hi = truck()
    print(f"truck: {sum(IN_BED.values())} kg in the bed; {FRONT:.0f} kg move to the house; house {house:.0f}, {LIMIT - house:.0f} under the limit; hitch must be {lo:.0f} to {min(hi, MOST):.0f} kg")
    print(f"truck with nothing moved to the house: hitch at most {STICKER - LOAD - sum(IN_BED.values())} kg, at least {LEAST * (BARE + ON_HOUSE):.0f}")
    print(f"bed: a unit on each side of the coupler has {(BED['width'] - BED['coupler path']) // 2} mm, needs {UNITS['Discover'][1]}")
    kg = [sum(PACKS.values()) + x for x in SHIELD]; gas = GAS_4_CELLS * AH / BIG_AH
    print(f"six vehicle packs: {kg[0]} to {kg[1]} kg, {sum(PACKS.values())} without a shield; behind the wheels hitch {hitch(kg[1], (4162,)) / (BARE + kg[1]):.1%}")
    for n, l, sec in (("four cells in 5 minutes", gas, 300), ("one cell in 30 s", gas / 4, 30), ("one cell in 5 s", gas / 4, 5)):
        print(f"gas of one pack, {n}: {l:.0f} L; 1 m of 20 mm pipe {hose_pa(l, sec, 20, 1):.0f} Pa, 10 m of 50 mm hose {hose_pa(l, sec, 50, 10):.0f} Pa")
