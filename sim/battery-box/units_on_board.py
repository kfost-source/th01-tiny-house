# SPDX-License-Identifier: GPL-3.0-or-later
"""The two wall batteries always on board, outside: complete weight, hitch share and length. Hand sums, CALCULATED from the parts below.
  python sim/battery-box/units_on_board.py"""
from ways import LIKELY, NOW, hitch

BARE = LIKELY - NOW[0]
AXLE, FARTHEST, LEAST = 5670, 5700, 0.188          # mm: axles behind the pin as drawn, plates allow; hitch share at least (provisional)
BODY_REAR, FRONT, LONGEST = 4823, -2587, 8600      # mm: outside of the rear wall, front of the coupler (layout's plan), longest allowed
AIR, CRUSH = 100, 300                              # mm: gap to the fire wall; free of hard things to the rear edge, battery-place.md
TARGET = 412                                       # kg, today's battery with wall and cooling in the weight list
UNITS = {"Discover": (272, 465, 247), "EG4": (280, 566, 232)}                           # two units kg, width and depth mm. SOURCED
SIDE = {"Discover": 25, "EG4": 152}                # mm free at each side, makers' manuals
# Fire wall kg: build-up E (22.6 kg/m2, 42 minutes on paper) 0.6 m past the units and 0.9 above; build-up G over the whole wall, the fire thread's careful figure
FIRE_WALL = {"part of the wall": (.465 * 2 + .025 + 1.2) * 1.8 * 22.6, "whole wall": 116}
REAR = {"platform and stronger frame": 45, "brackets, cradles, straps": 20, "crash guard, size not worked out": 40, "stone, sun and spray guards": 10, "fuses, cables, switches, gas detector": 20, "jackets": 6}  # ASSUMED
NICHE = {"platforms": 30, "brackets, cradles, straps": 20, "new wall framing": 25, "stone, sun and spray guards": 12, "cables, fuses, switches, gas detectors": 26, "jackets": 6}           # ASSUMED
NICHE_X, NICHE_WALL = 4478, 2 * (.69 * 1.1 + 2 * .4 * 1.1 + 2 * .4 * .69) * 22.6          # one unit each side, back, sides, top and floor in E


def rear(unit, wall):
    """Weight, house weight, hitch share as drawn and with the axles as far back as the plates allow."""
    kg = UNITS[unit][0] + FIRE_WALL[wall] + sum(REAR.values()); return result(kg, BODY_REAR + AIR + UNITS[unit][2] / 2)


def niche(unit): return result(UNITS[unit][0] + NICHE_WALL + sum(NICHE.values()), NICHE_X)


def result(kg, x):
    house = BARE + kg; share = hitch(kg, (x,)) / house; return kg, house, share, 1 - (1 - share) * AXLE / FARTHEST


# The notch again, lower: units hang from 445 mm under the floor (as today's side boxes) to about 550 above it. kg for both notches, (first count, lean count), ASSUMED but for the units
LONG, DEEP, UP, WALL_MM = .69, .40, .55, 41        # m: notch length, depth from the outer wall, height above the floor; mm: fire wall
LOW = .55                                          # m: how far the back and the end toward the wheel reach under the floor, 0.1 past the unit
E_LOW = 2 * (LONG * (UP + LOW) + DEEP * (UP + LOW) + DEEP * UP + DEEP * LONG) * 22.6       # back, end toward the wheel, rear end, roof
TIRE_PLATE = 2 * DEEP * (UP + LOW) * 3 * 7.85      # 3 mm steel between wheel and notch
NOTCH = {
    "fire wall": (NICHE_WALL, E_LOW),
    "platforms, brackets, cradles, straps": (50, 35),
    "framing round the hole": (25, 15),
    "sheet up the outer wall over the notch": (0, 11),        # 2 x 0.69 x 0.9 m of steel, 1.1 mm
    "stone, sun and spray guards": (12, 8),
    "steel plate against a burst tire": (0, TIRE_PLATE),
    "cables to the inverters": (12, 12),                      # 3.0 and 5.5 m, 1.4 kg for each metre of the pair, electrical
    "fuses, switches, gas detectors": (14, 10),
    "jackets": (6, 6),
}
VICTRON = {"six packs": 246, "gas pipes": 6}


def notch(units_kg=272, count=1, extra=0): return result(units_kg + extra + sum(v[count] for v in NOTCH.values()), NICHE_X)


def clear_mm(): return LONG * 1000 - 2 * WALL_MM - 3 - 20       # 3 mm steel plate and 20 mm for it to give way


def needs_mm(unit): return UNITS[unit][1] + 2 * SIDE[unit]


def three_packs_mm(): return 3 * 173 + 4 * 10      # Victron, upright, narrow face outward, 10 mm between


def tread(kg=2.0, mph=55, stroke=.05):
    """A strip of tread thrown at the speed of the house: energy in J and mean force in kN if the plate gives way by `stroke` m. ASSUMED strip."""
    v = mph * .44704; e = kg * v ** 2 / 2; return e, e / stroke / 1000


def length(unit): return BODY_REAR + AIR + UNITS[unit][2] + CRUSH - FRONT


def fixing_kn(kg, g, factor=1.0): return kg * 9.81 * g * factor / 1000


if __name__ == "__main__":
    line = lambda n, r: print(f"{n}: {r[0]:.0f} kg, {r[0] - TARGET:+.0f} against the list, house {r[1]:.0f}, {5670 - r[1]:.0f} left; hitch {r[2]:.1%}, axles farthest back {r[3]:.1%}")
    for u in UNITS:
        for w in FIRE_WALL: line(f"rear wall, {u}, fire wall over {w}", rear(u, w))
        line(f"niches, one {u} each side", niche(u)); print(f"  length {length(u)} of {LONGEST} mm")
    print(f"one unit of 140 kg: 3 g and 1.5 {fixing_kn(140, 3, 1.5):.1f} kN, 20 g along the road {fixing_kn(140, 20):.0f} kN")
    for n, (a, b) in NOTCH.items(): print(f"  {n}: {a:.0f} -> {b:.0f} kg")
    for n, r in (("notches, Discover, first count", notch(count=0)), ("notches, Discover, lean", notch()), ("notches, Victron, lean", notch(246, extra=6))): line(n, r)
    print(f"clear between the fire walls {clear_mm():.0f} mm; " + ", ".join(f"{u} needs {needs_mm(u)}" for u in UNITS) + f", three Victron {three_packs_mm()}")
    print("tread strip, J and kN: " + ", ".join(f"{k} kg {tread(k)[0]:.0f}, {tread(k)[1]:.0f}" for k in (1, 2, 5)) + f"; underside of the units {837 - 445} mm above the road")
