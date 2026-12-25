#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""The can for the dosing machine's rejected water: size, baking soda, gas (reports/gate-3/dosing-rejects.md).
python garden/acid/reject_can.py                                              the sums from the stored runs
python garden/acid/reject_can.py /path/to/nutrient-dosing-machine/v3/controls   runs the machine's own simulator first (3 to 4 minutes) and stores them"""
import shutil, subprocess, sys, tempfile
from math import log10
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; FILE = HERE / "drain_acid.csv"
SODA, MOL_L = 84.0, 24.0                                                       # g of sodium bicarbonate for one equivalent of acid; L of gas from one mol at 20 °C
BOTTLE = 1.0                                                                    # equivalents: 1 L of 1 N acid, all that may be aboard
FREE, DAILY, CAN, DOSE, FEED, DEAD = 33.0, 4.2, 50.0, 120.0, 15.0, 46.0                     # L: largest reject by the machine's own limit (ICD-01); L of rinse water a day (M-12); L inside; g of soda after each emptying; L at which the first float stops the feed and the second cuts the machine's 24 V


# The machine's simulator forgets acid that is pumped while nothing flows. In a temporary copy of it that acid reaches the mixing tank: the careful reading.
LOST = "{ trapped += q; continue; }"; KEPT = "{ trapped += q; if (i == P_ACID) { Water a; a.x = .03f; a.alk = -1000 * acidX; t.mix(a, q); } continue; }"


def run(ndm):
    root = HERE.parent.parent
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        [shutil.copytree(ndm / n, Path(d) / n) for n in ("sim", "core", "boards")]; h = Path(d) / "sim/plant.h"; t = h.read_text(encoding="utf-8"); assert t.count(LOST) == 1; h.write_text(t.replace(LOST, KEPT), encoding="utf-8"); ndm = Path(d)
        exe = Path(d) / "drain"; subprocess.run(["g++", "-std=gnu++17", "-O2", "-w", f"-I{ndm}/core", f"-I{ndm}/sim", f"-I{root / 'garden/level_unit'}", f"-I{root / 'sim/interfaces'}", str(HERE / "drain_acid.cpp"), "-o", str(exe), "-pthread"], check=True)
        FILE.write_text(subprocess.run([str(exe)], capture_output=True, text=True, check=True).stdout, encoding="utf-8")


def worst(): d = pd.read_csv(FILE); return d.groupby("fault")[["worst_go_net_acid_meq", "longest_go_l", "all_sour_water_meq"]].max().join(d.groupby("fault").lowest_ph.min()).sort_values("all_sour_water_meq", ascending=False)


def ph_after(acid=BOTTLE, soda=DOSE, litres=FREE):
    """pH of the water once acid and soda have met: at once, still full of gas (at most what dissolves under one atmosphere of it, 0.034 mol/L), and after the gas has gone down to a tenth."""
    left = (soda / SODA - acid) / litres; gas = min(.034, acid / litres); return tuple(6.35 + log10(left / g) for g in (gas, gas / 10))


def days(): return (FEED - 1) / DAILY                                            # 1 L is the soda's own water


if __name__ == "__main__":
    if len(sys.argv) > 1: run(Path(sys.argv[1]))
    print(worst().head(8).round(2).to_string()); print(f"soda for the whole bottle {BOTTLE * SODA:.0f} g, put in {DOSE:.0f}; gas {BOTTLE * MOL_L:.0f} L; pH at once and later {ph_after()[0]:.1f} {ph_after()[1]:.1f}; emptied every {days():.1f} days; {DOSE * 365 / 3 / 1000:.0f} kg of soda a year at three days")
