# SPDX-License-Identifier: GPL-3.0-or-later
"""Acceptance test for the level unit between our sensors and the unchanged dosing machine (interfaces/ICD-07-controls.md). For the food thread:
put the rule of the final design into unit() of sim/interfaces/dosing_cases.cpp, then run   NDM=/path/to/nutrient-dosing-machine/v3/controls python -m pytest tests/test_dosing_unit.py
Skipped without NDM or a C++ compiler, because the other project is not copied here. About 15 seconds.
"""
import os, shutil, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; NDM = os.environ.get("NDM", "")
pytestmark = pytest.mark.skipif(not shutil.which("g++") or not (Path(NDM) / "sim/plant.h").exists() if NDM else True, reason="set NDM to v3/controls of the dosing machine's repository")


@pytest.fixture(scope="module")
def results(tmp_path_factory):
    exe = tmp_path_factory.mktemp("dosing") / "cases"
    subprocess.run(["g++", "-std=c++11", "-D_USE_MATH_DEFINES", "-O2", "-w", f"-I{NDM}/core", f"-I{NDM}/sim", str(ROOT / "sim/interfaces/dosing_cases.cpp"), "-o", str(exe), "-pthread"], check=True)
    run = lambda k: subprocess.run([str(exe), str(k)], capture_output=True, text=True, check=True).stdout
    with ThreadPoolExecutor(4) as pool: text = "".join(pool.map(run, range(13, 21)))
    out = {}
    for line in text.splitlines(): case, what, value, _ = line.split(","); out.setdefault(case, {})[what] = float(value)
    return out


@pytest.mark.parametrize("case", ["loops of 43 L nearly empty", "loops of 43 L half full", "permit ends while mixing", "permit ends as a delivery starts", "arrival meters 0.02 L wrong"])
def test_the_chosen_rule(results, case):
    r = results[f"unit IDLE; {case}"]
    assert r["alarms"] == 0 and r["batches begun without the permit"] == 0 and 0 < r["largest delivery"] <= 20.5 and r["highest level"] <= 43 and r["emptiest loop at the end"] > .3 * 43


def test_the_known_wrong_ways_are_still_seen(results):
    """If these ever pass, the test has lost its teeth."""
    assert results["unit CUT; loops of 43 L nearly empty"]["alarms"] > 0 and results["unit FLOW; permit ends as a delivery starts"]["alarms"] > 0 and results["unit IDLE; loops entered as 50 L"]["deliveries in 4 days"] == 0
