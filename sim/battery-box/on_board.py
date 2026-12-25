# SPDX-License-Identifier: GPL-3.0-or-later
"""The two wall batteries always on board, outside: complete weight, hitch share and length. Hand sums, CALCULATED from the parts below.
  python sim/battery-box/on_board.py"""
from ways import LIKELY, NOW, hitch

BARE = LIKELY - NOW[0]
AXLE, FARTHEST, LEAST = 5670, 5700, 0.188          # mm: axles behind the pin as drawn, plates allow; hitch share at least (provisional)
BODY_REAR, FRONT, LONGEST = 4823, -2587, 8600      # mm: outside of the rear wall, front of the coupler (layout's plan), longest allowed
AIR, CRUSH = 100, 300                              # mm: gap to the fire wall; free of hard things to the rear edge, battery-place.md
TARGET = 412                                       # kg, today's battery with wall and cooling in the weight list
UNITS = {"Discover": (272, 465, 247), "EG4": (280, 566, 232)}                           # two units kg, width and depth mm. SOURCED
# Fire wall kg: build-up E (22.6 kg/m2, 42 minutes on paper) 0.6 m past the units and 0.9 above; build-up G over the whole wall, the fire thread's careful figure
FIRE_WALL = {"part of the wall": (.465 * 2 + .025 + 1.2) * 1.8 * 22.6, "whole wall": 116}
REAR = {"platform and stronger frame": 45, "brackets, cradles, straps": 20, "crash guard, size not worked out": 40, "stone, sun and spray guards": 10, "fuses, cables, switches, gas detector": 20, "jackets": 6}  # ASSUMED
NICHE = {"platforms": 30, "brackets, cradles, straps": 20, "new wall framing": 25, "stone, sun and spray guards": 12, "fuses, cables, switches, gas detector": 26, "jackets": 6}           # ASSUMED
NICHE_X, NICHE_WALL = 4478, 2 * (.69 * 1.1 + 2 * .4 * 1.1 + 2 * .4 * .69) * 22.6          # one unit each side, back, sides, top and floor in E


def rear(unit, wall):
    """Weight, house weight, hitch share as drawn and with the axles as far back as the plates allow."""
    kg = UNITS[unit][0] + FIRE_WALL[wall] + sum(REAR.values()); return result(kg, BODY_REAR + AIR + UNITS[unit][2] / 2)


def niche(unit): return result(UNITS[unit][0] + NICHE_WALL + sum(NICHE.values()), NICHE_X)


def result(kg, x):
    house = BARE + kg; share = hitch(kg, (x,)) / house; return kg, house, share, 1 - (1 - share) * AXLE / FARTHEST


def length(unit): return BODY_REAR + AIR + UNITS[unit][2] + CRUSH - FRONT


def fixing_kn(kg, g, factor=1.0): return kg * 9.81 * g * factor / 1000


if __name__ == "__main__":
    line = lambda n, r: print(f"{n}: {r[0]:.0f} kg, {r[0] - TARGET:+.0f} against the list, house {r[1]:.0f}, {5670 - r[1]:.0f} left; hitch {r[2]:.1%}, axles farthest back {r[3]:.1%}")
    for u in UNITS:
        for w in FIRE_WALL: line(f"rear wall, {u}, fire wall over {w}", rear(u, w))
        line(f"niches, one {u} each side", niche(u)); print(f"  length {length(u)} of {LONGEST} mm")
    print(f"one unit of 140 kg: 3 g and 1.5 {fixing_kn(140, 3, 1.5):.1f} kN, 20 g along the road {fixing_kn(140, 20):.0f} kN")
