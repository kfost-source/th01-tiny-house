# SPDX-License-Identifier: GPL-3.0-or-later
"""How many 1 L bottles of 1 N acid a year, and where the chemical boxes can stand (reports/gate-3/garden-chemicals.md).
python garden/acid/acid.py                                              the sums from the stored results
python garden/acid/acid.py /path/to/nutrient-dosing-machine/v3/controls   runs the machine's own simulator first (about 2 minutes) and stores them"""
import subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from math import hypot, log
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; FILE = HERE / "acid.csv"; COLUMNS = "alkalinity_meq_l use_l_day first_l days batches last_batch_day sent_l warned_at_l left_l end_l waits alarms".split()
CASES = [(.1, 20, 1, 35), (.3, 20, 1, 35), (.5, 20, 1, 35), (.75, 20, 1, 35), (1, 20, 1, 35), (1.5, 20, 1, 35), (2.5, 20, 1, 20), (1.5, 20, .45, 14)]      # alkalinity, L a day the plants drink, L of acid at first, days
STOPS, CHANGE = .15, .20                                                        # L: no new batch below the first (read in ndm3_core.h, SIMULATED here); a person changes the bottle at the second
TAP = 1.5; SENT = dict(eleven=5.57 * 25.7 / 29.0, full=23 * 25.7 / 29.0)          # meq/L; L a day that reach the loops: garden_care.feed(), level unit's simulation, less the drain's share
FEED = dict(eleven=5.57, full=23.0)


def run(ndm):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        exe = Path(d) / "acid"; subprocess.run(["g++", "-std=gnu++11", "-O2", "-w", f"-I{ndm}/core", f"-I{ndm}/sim", f"-I{HERE.parent / 'level_unit'}", str(HERE / "acid_cases.cpp"), "-o", str(exe), "-pthread"], check=True)
        with ThreadPoolExecutor(4) as p: R = list(p.map(lambda c: subprocess.run([str(exe), *map(str, c)], capture_output=True, text=True, check=True).stdout.strip().split(";"), CASES))
    pd.DataFrame(R, columns=COLUMNS).to_csv(FILE, index=False, lineterminator="\n")


def per_litre():
    """mL of acid for each litre sent to the loops, by alkalinity; cases that began with a full litre."""
    d = pd.read_csv(FILE); d = d[d.first_l == 1]; return dict(zip(d.alkalinity_meq_l, (d.first_l - d.left_l) / d.sent_l * 1000))


def bottles(garden, tap_share, tap=TAP):
    """Water from the coils (hardly any alkalinity) with a fixed share of tap water: L of acid a year, bottles a year, days for a bottle."""
    p = per_litre(); x = sorted(p); a = tap * tap_share; lo = max([k for k in x if k <= a], default=x[0]); hi = min([k for k in x if k >= a], default=x[-1])
    ml = p[lo] if hi == lo else p[lo] + (p[hi] - p[lo]) * (a - lo) / (hi - lo); year = SENT[garden] * 365 * ml / 1000; return dict(ml=ml, litres=year, bottles=year / (1 - CHANGE), days=365 * (1 - CHANGE) / year)


def slack(tap_share, tap=TAP):
    """The machine stops when alkalinity moves by more than 15% and 0.1 meq/L: the shares of tap water between which it goes on."""
    a = tap * tap_share; d = .15 * a + .1; return max(0, (a - d) / tap), (a + d) / tap


BOX = (40, 640, 1933, 2283, -445, -145)                                         # proposed, mm: x along the house, y across from the sun side, z from the floor; the plan's box began at x 100
THINGS = {  # places to stay away from: floor plan version 3 (d357b2d), battery study (gate2/floor-pack d709f03)
    "battery, half A with its tire shield": (2709, 3264, 0, 2146), "low power box": (100, 1100, -137, 213), "front door's opening": (1040, 1946, 2146, 2146), "bed window, door side": (-1800, -850, 2146, 2146),
    "bath window and its ladder": (500, 1160, 0, 0), "gas pipe at the sun-side rear corner": (4676, 4676, 0, 0), "outdoor unit at the front": (-487, -157, 743, 1463), "inverter bay": (2184, 3366, 1536, 2146), "kitchen": (3366, 4676, 1516, 2146)}


def distances():
    """Seen from above, mm between the box and each thing."""
    gap = lambda a, b, c, d: max(0, c - b, a - d); return {k: round(hypot(gap(BOX[0], BOX[1], v[0], v[1]), gap(BOX[2], BOX[3], v[2], v[3]))) for k, v in THINGS.items()}


def freezing(mol_l=.5, water_kg_l=.98):
    """Freezing point of 1 N acid, by hand: 1.86 K for each mol of particles in a kg of water, three particles each, 0.68 of the ideal effect (osmotic coefficient near 0.5 mol/kg, ASSUMED)."""
    return -1.86 * 3 * .68 * mol_l / water_kg_l


def hours_to_zero(outside, foam_mm, acid_l=.5, jug_l=0, start=20, inner=(.30, .20, .35)):
    """Hours until a foam tub, with the bottle and perhaps a jug of warm water in it, falls to 0 C. One lump, foam 0.033 W/mK, 0.17 m2K/W for the air on both sides (ASSUMED)."""
    a, b, c = (x + foam_mm / 1000 for x in inner); ua = 2 * (a * b + b * c + a * c) / (foam_mm / 1000 / .033 + .17); heat = (acid_l * 3.95 + jug_l * 4.18) * 1000
    return heat / ua * log((start - outside) / -outside) / 3600


if __name__ == "__main__":
    print("freezes at", round(freezing(), 1), "hours to zero", {(t, f, j): round(hours_to_zero(t, f, jug_l=j), 1) for t in (-5, -10, -20) for f in (30, 50) for j in (0, 2)})
    if len(sys.argv) > 1: run(sys.argv[1])
    print(pd.read_csv(FILE).to_string()); print("mL of acid a litre", {k: round(v, 2) for k, v in per_litre().items()})
    for g in SENT:
        for s in (1, .5, 1 / 3, .1): print(g, f"tap share {s:.2f}", {k: round(v, 2) for k, v in bottles(g, s).items()}, "goes on between", [round(v, 2) for v in slack(s)])
    print(distances())
