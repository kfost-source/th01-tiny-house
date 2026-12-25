# SPDX-License-Identifier: GPL-3.0-or-later
"""Germs in the nutrient loops: hand sums behind garden/loop-hygiene.md.   Run: python garden/loop_hygiene.py
CALCULATED from SOURCED and ASSUMED inputs; nothing measured."""
from math import pi
LOOP, LOOPS, USE = 43.0, 3, 20.0                                               # L in a loop, loops, L used by the plants a day (ICD-02)


def uv(hours, dose=100.0, clear=.5):
    """One LED unit as in the drinking line (AquiSense Micro 12C: 40 mJ/cm2 at 3.75 L/min in clear water, 14 W). dose: 100 against bacteria and fungi, SOURCED WUR 403803.
    clear: how much of the light gets through nutrient water, ASSUMED. 5 W for a small pump, ASSUMED."""
    flow = 3.75 * 40 / dose * clear; turns = flow * 60 * hours / LOOP
    return dict(l_min=flow, turns_a_day=turns, kwh_day=(14 + 5) * hours / 1000, fewer_if_dying=(2.3 + turns) / 2.3, fewer_if_slow=(.5 + turns) / .5)      # steady release from roots and walls: free germs fall by (loss + turns) / loss. Holds for passes spread evenly over the day. Losses: 2.3 a day is 90% a day (Salmonella, SOURCED Foods 11, 3508), 0.5 a day ASSUMED for a tougher germ


def sand(turns=2.0, rate=100.0, depth=.9):
    """Slow sand filter: 100 L/m2/h (WUR), 0.9 m of sand (UC Davis: 3 ft) and as much water above it. 1.6 kg/L of dry sand, 0.4 of it water-filled gaps."""
    a = LOOP * turns / 24 / rate; return dict(m2=a, diameter_mm=(4 * a / pi) ** .5 * 1000, kg=a * 1000 * (depth * 2.0 + depth), height_m=2 * depth)


def rhythm(loop, weeks): return dict(l_week=LOOPS * loop / weeks, days_of_reserve=LOOPS * loop / USE, kg=LOOPS * loop)


if __name__ == "__main__":
    for h in (4, 8, 24): print("UV", h, "h", {k: round(v, 2) for k, v in uv(h).items()})
    print("sand, one loop", {k: round(v, 2) for k, v in sand().items()})
    print("peroxide for 37.5 mg/L in one loop, mL of 3%:", round(LOOP * 37.5 / 30, 0))
    for l, w in ((43, 6), (43, 4), (25, 4)): print("rhythm", l, "L every", w, "weeks", {k: round(v, 1) for k, v in rhythm(l, w).items()})
