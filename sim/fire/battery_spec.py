# SPDX-License-Identifier: GPL-3.0-or-later
"""Backwards from the ways out to the battery: how much gas and hydrogen fluoride may come out of a unit in the side notch, and how many cells that is. HAND SUM with the wind rule of open_unit.py.
  python3 sim/fire/battery_spec.py      writes battery_spec.txt here"""
import math, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]
import on_board as B  # noqa: E402
import open_unit as O  # noqa: E402

WAYS = {"front door, 2.5 m": 2.5, "nearer bed window, 5.3 m": 5.3}
HARM, DEATH = 95., 170.      # ppm, 10 minutes, EPA. For shorter times scaled as concentration squared times time, ASSUMED; EPA gives no figure below 10 minutes
YIELD = (16., 36.)           # g of hydrogen fluoride a kWh, unburnt iron phosphate, Sturk 2019
GAS = 881 / 4                # litres of all gas for a cell of 1 kWh, Discover's test. ASSUMED to go with energy
OUTLETS = {"rear edge, middle": (B.X1, 1.073), "side edge, behind the wheels": (4.48, B.Y1), "side edge, right at the rear corner": (4.72, B.Y1)}
NEEDED = ("front door", "bath window", "bed window door side", "bed window sun side")
CELLS = {"small cylinder 3.3 Ah": 3.3, "cylinder 6 Ah": 6, "50 Ah": 50, "100 Ah": 100, "280 Ah": 280, "314 Ah": 314}      # 3.2 V each
TIMES = (30, 300); CALM = 2.7
PIPED = .08 / 220            # % of gas at any opening for each litre let out in 30 s from a pipe 1.5 m above the panels, by gas-in-wind.md (gate3/battery-carts 798aac7); one ASSUMED factor


def dilution(x): w = O.I["wind"]; return math.pi * w["speed"] * w["spread"][0] * w["spread"][1] * x * x      # m3 of air a second at x m
def mark(ppm, seconds): return ppm * math.sqrt(600 / seconds)
def grams(x, ppm, seconds): return ppm / 1e6 * dilution(x) * seconds * 1000 / 24 * 20                        # 24 L and 20 g a mole
def litres(x, seconds): return O.limit() / 4 / 100 * dilution(x) * seconds * 1000                             # to a quarter of the burnable limit
def kwh(ah): return 3.2 * ah / 1000


def report():
    o = ["What may come out of a battery in the side notch. HAND SUM, light wind of 1 m/s straight at the opening, CALCULATED from ASSUMED and SOURCED inputs. No distance and no battery here is safe. Written by sim/fire/battery_spec.py."]
    o.append(f"Marks for hydrogen fluoride, ppm, lasting harm / danger to life: strict, as for 10 minutes {HARM:.0f} / {DEATH:.0f}; scaled to " + ", ".join(f"{s} s {mark(HARM, s):.0f} / {mark(DEATH, s):.0f}" for s in TIMES))
    o.append("\n1 THE MOST THAT MAY COME OUT: hydrogen fluoride to the mark for lasting harm, strict / scaled, g | all gas to a quarter of the burnable limit, L")
    for n, x in WAYS.items():
        for s in TIMES: o.append(f"  {n}, in {s} s | {grams(x, HARM, s):.2f} / {grams(x, mark(HARM, s), s):.1f} g | {litres(x, s):.0f} L")
    o.append(f"  calm night: {CALM ** 2:.0f} times less, by the rough factor of {CALM} in distance")
    o.append("\n2 WHAT ONE CELL GIVES, and how many times too much that is, low outlet, all in 30 s, against the scaled mark for lasting harm: front door | bed window. Then the same through the pipe, ppm and times the scaled mark")
    for n, ah in CELLS.items():
        g = [y * kwh(ah) for y in YIELD]; v = GAS * kwh(ah); c = PIPED * v / 100 * 1e6; p = [c * a / 20 * 24 / v for a in g]
        o.append(f"  {n}, {kwh(ah) * 1000:.0f} Wh | {g[0]:.1f} to {g[1]:.1f} g, {v:.0f} L | " + " | ".join(f"{g[0] / grams(x, mark(HARM, 30), 30):.1f} to {g[1] / grams(x, mark(HARM, 30), 30):.1f}" for x in WAYS.values()) + f" | pipe {p[0]:.0f} to {p[1]:.0f} ppm, {p[0] / mark(HARM, 30):.2f} to {p[1] / mark(HARM, 30):.2f}")
    o.append("\n3 LARGEST CELL that may fail alone, low outlet, 30 s, Ah at 36 / 16 g a kWh")
    for n, x in WAYS.items(): o.append(f"  {n} | strict " + " / ".join(f"{grams(x, HARM, 30) / y / 3.2 * 1000:.0f}" for y in YIELD[::-1]) + " | scaled " + " / ".join(f"{grams(x, mark(HARM, 30), 30) / y / 3.2 * 1000:.0f}" for y in YIELD[::-1]))
    o.append("\n4 WITH THE PIPE: the share that may still leak low at the case, one cell of 100 Ah, 30 s, front door, 36 / 16 g a kWh")
    o.append("  strict " + " / ".join(f"{grams(2.5, HARM, 30) / (y * kwh(100)):.1%}" for y in YIELD[::-1]) + " | scaled " + " / ".join(f"{grams(2.5, mark(HARM, 30), 30) / (y * kwh(100)):.0%}" for y in YIELD[::-1]))
    o.append("\n5 BURST THROUGH A PIPE of 6 m, all gas of one cell in 10 s (ASSUMED), at 300 C: speed, pressure in the pack above the outside")
    for ah in (100, 280):
        for d in (.019, .025, .05, .08):
            q = GAS * kwh(ah) / 1000 / 10 * 573 / 293; v = q / (math.pi * d * d / 4); o.append(f"  {ah} Ah, {d * 1000:.0f} mm | {v:.0f} m/s | {.5 * .5 * v * v * (1.5 + .03 * 6 / d) / 1000:.2f} kPa")
    o.append("\n6 PACK IN THE FLOOR WITH A DUCT, by where the duct ends: the most that may come out in 30 s / 300 s without passing the mark for lasting harm, g, scaled (unscaled), and litres in 30 s to a quarter of the burnable limit")
    for n, p in OUTLETS.items():
        for w in NEEDED: x = math.dist(p, B.EXITS[w]); o.append(f"  {n} | {w} {x:.1f} m | " + " / ".join(f"{grams(x, mark(HARM, s), s):.1f} ({grams(x, HARM, s):.1f})" for s in TIMES) + f" | {litres(x, 30):.0f} L")
    for s in (HARM, mark(HARM, 30)): o.append(f"  1.5 m above the panels, every opening, 30 s, up to {s:.0f} ppm | {s / 1e6 / (PIPED / 100) / 24 * 20:.0f} g | gas to a quarter of the burnable limit {O.limit() / 4 / PIPED:.0f} L")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "battery_spec.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
