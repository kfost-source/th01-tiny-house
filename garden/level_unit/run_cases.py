# SPDX-License-Identifier: GPL-3.0-or-later
"""Builds unit_cases.cpp against a clone of the dosing machine's project, runs every case and writes unit_cases.csv.   python garden/level_unit/run_cases.py /path/to/nutrient-dosing-machine/v3/controls"""
import subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent


def run(ndm, exe):
    subprocess.run(["g++", "-std=gnu++11", "-O2", "-w", f"-I{ndm}/core", f"-I{ndm}/sim", f"-I{HERE}", str(HERE / "unit_cases.cpp"), "-o", str(exe), "-pthread"], check=True)
    go = lambda k: subprocess.run([str(exe), str(k)], capture_output=True, text=True, timeout=900)
    with ThreadPoolExecutor(12) as p: R = list(p.map(go, range(60)))
    bad = [k for k, r in enumerate(R) if r.returncode not in (0, 1)]; assert not bad, f"cases that crashed: {bad}"
    T = pd.DataFrame([x.split(";")[:3] for r in R for x in r.stdout.splitlines()], columns=["case", "what", "value"]); return T.pivot(index="case", columns="what", values="value").reindex(T.case.unique())[list(T.what.unique())]


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d: T = run(sys.argv[1], Path(d) / "unit_cases.exe")
    T.to_csv(HERE / "unit_cases.csv", lineterminator="\n"); print(T.T.to_string())
