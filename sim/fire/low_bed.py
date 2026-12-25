# SPDX-License-Identifier: GPL-3.0-or-later
"""A bed 0.4 m above the floor at the rear, 1.5 m from the glass door: how long until a person who needs help is outside? HAND SUM with random mixes; steps in place, way clear.
  python3 sim/fire/low_bed.py        writes low_bed.txt here. Ranges marked S come from bed_fire.yaml or kitchen_fire.yaml, the others are ASSUMED"""
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; N = 20000; g = np.random.default_rng(3)
even = lambda a, b: g.uniform(a, b, N); logs = lambda a, b: np.exp(g.uniform(np.log(a), np.log(b), N))
wake, crawl, push, glass = logs(8, 50), even(.46, .87), logs(1, 5), logs(3, 10)      # S, S (m/s), S, S
helper = wake + 1.8 / crawl + push + even(4, 8) + 4.0 / crawl      # bed to bed door 1.8 m, the shut door, four treads, 4 m of aisle. Lengths from the draft plan
lift, out, last = even(8, 25), even(4, 10), even(1.5, 3.5)      # get the person up; two abreast or one led down the steps; S: the helper
alone = logs(8, 50) + even(5, 15) + 1.5 / even(.25, .6) + glass + even(4, 10)      # sits up, stands with a hold, 1.5 m, the door, the steps
front = logs(8, 50) + even(5, 15) + .8 / even(.25, .6) + logs(2, 8) + even(4, 10)      # sofa bed with its head beside the front door: 0.8 m, one handle, the steps; all ASSUMED but waking
heat = {d: .35 * 300 / (4 * np.pi * d ** 2) for d in (.636, 1.0)}      # kW/m2 from a 300 kW pan or oil fire, 35% of it as rays, no wall between (ASSUMED)
CASES = {"helper from the raised bed, both outside": helper + lift + glass + out + last, "helper sleeps low beside, both outside": wake + even(2, 4) + lift + glass + out + last, "the person alone, can stand with a hold": alone, "helper reaches the low bed": helper, "sofa bed at the front door, the person alone": front}


def report():
    o = ["Low bed at the rear, seconds after the alarm. HAND SUM, CALCULATED from ASSUMED and SOURCED ranges. Shares are shares of our guesses. Written by sim/fire/low_bed.py.", "  case | 10/50/90 | within 60 s"]
    return "\n".join(o + [f"  {k} | {'/'.join(f'{x:.0f}' for x in np.percentile(v, (10, 50, 90)))} | {(v <= 60).mean():.0%}" for k, v in CASES.items()] + ["  heat from a 300 kW pan fire without a wall, kW/m2 | " + ", ".join(f"{d:.2f} m: {q:.0f}" for d, q in heat.items())]) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "low_bed.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
