# SPDX-License-Identifier: GPL-3.0-or-later
"""Hydrogen in a vented box of sealed lead batteries under the floor. Hand sums, CALCULATED from ASSUMED openings: steady state, evenly mixed, still air, no simulation, no test.
  python3 sim/fire/lead_box.py     writes lead_box.txt"""
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
CELLS, AH = 48, 110                 # eight batteries of 12 V in two strings of 24 cells, one string for each half of the house, both in one box
SLOT, FREE = 2 * .8 * .04, .5       # m2, two slots high up and as much mesh low down; free share behind mesh and guard, ASSUMED
AIR = 100                            # litres of free air in the box, ASSUMED
PLASTIC, HEAT = 8 * 2, 35            # kg of case plastic, 2 kg in each battery ASSUMED; MJ a kg
HEIGHT, CD = .25, .6                # m between low and high openings, flow figure, ASSUMED
BOOST = CELLS * .008 * AH * .42     # litres an hour, 8 mA per Ah (EN IEC 62485-2, as quoted by the battery thread)
CASES = {"boost charge, both strings": BOOST, "both strings stuck at 5 A each": CELLS * 5 * .42, "both strings stuck at 20 A each": CELLS * 20 * .42, "both strings stuck at 35 A each": CELLS * 35 * .42}


def low_and_high(litres_h, area):
    """Share of hydrogen in the box, %, when light gas leaves high and air enters low through equal openings of this free area."""
    return 100 * (litres_h / 3.6e6 / (CD * area * math.sqrt(9.81 * .93 * HEIGHT))) ** (2 / 3)


def high_only(litres_h, area):
    """The same when the low openings are shut by snow: gas and air pass each other in one slot 40 mm high (a third of the flow figure, common rule, from memory)."""
    return 100 * (litres_h / 3.6e6 / (CD / 3 * area * math.sqrt(9.81 * .93 * .04))) ** (2 / 3)


def area_for(litres_h, percent): return litres_h / 3.6e6 / (CD * math.sqrt(9.81 * .93 * HEIGHT) * (percent / 100) ** 1.5)      # m2 free, low and high each


def minutes_shut(litres_h, percent): return AIR * -math.log(1 - percent / 100) / litres_h * 60      # both sides shut by snow or ice: minutes until the box holds this share


def fire_kw():
    """Heat of burning cases when only the air through the openings feeds them, kW: hot gas at 800 C, 3 MJ per kg of air."""
    t0, t1 = 293, 1073; r0, r1 = 1.2, 1.2 * t0 / t1; a = SLOT * FREE
    return CD * a * math.sqrt(2 * 9.81 * HEIGHT * (r0 - r1) / (1 / r0 + 1 / r1)) * 3000


def spark_mm(ma_per_ah=8):
    """Distance from the vent of a battery to a spark, mm: 28.8 x cube root of gas current x capacity, x cube root of the six cells in one case. EN IEC 62485-2, from memory; meant for normal charging, not for faults."""
    return 28.8 * (ma_per_ah * AH) ** (1 / 3) * 6 ** (1 / 3)


def report():
    o = ["Vented box of eight sealed lead batteries, hydrogen in %, burns from 4, limit wanted 1. CALCULATED, evenly mixed, still air.", "",
         "case | litres an hour | slots half free | one side shut by snow, low and high | low openings shut too, one slot left | free area for 1 %, m2 low and high each | everything shut: minutes to 1 % and to 4 %"]
    a = SLOT * FREE
    for n, q in CASES.items(): o.append(f"{n} | {q:.0f} | {low_and_high(q, a):.1f} | {low_and_high(q, a / 2):.1f} | {high_only(q, a / 2):.1f} | {area_for(q, 1):.3f} | {minutes_shut(q, 1):.1f} and {minutes_shut(q, 4):.1f}")
    o += ["", f"free area assumed {a:.3f} m2 low and high each", f"vent to spark {spark_mm():.0f} mm in boost charge; the same formula with 20 and 35 A all making gas {spark_mm(20000 / AH):.0f} and {spark_mm(35000 / AH):.0f} mm",
          f"all gas of the 20 and 35 A cases drawn into 15 L/s of fresh air: {403 / 3600 / 15 * 100:.1f} and {706 / 3600 / 15 * 100:.1f} %",
          f"200 cm2 free on each side, low and high, 5 A a string: {low_and_high(CELLS * 5 * .42, .04):.1f} %, one side shut {low_and_high(CELLS * 5 * .42, .02):.1f}, low ones shut too {high_only(CELLS * 5 * .42, .02):.1f}",
          f"cases hold {PLASTIC * HEAT} MJ; the openings feed about {fire_kw():.0f} kW, so it can burn about {PLASTIC * HEAT * 1000 / fire_kw() / 3600:.1f} hours"]
    return "\n".join(o) + "\n"


if __name__ == "__main__": (HERE / "lead_box.txt").write_text(report(), encoding="utf-8"); print(report())
