# SPDX-License-Identifier: GPL-3.0-or-later
"""Finds the models the twin joins. A model that is not on main yet is read from a checkout of its own branch, never copied."""
import os, subprocess, sys
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent
I = yaml.safe_load((HERE / "inputs.yaml").read_text(encoding="utf-8"))
os.environ.setdefault("TH01_PARAMS", str(ROOT / "params/th01.yaml"))      # one set of shared numbers for every model, also for the ones that still read the old bumper-pull's


def where(name):
    s = I["sources"][name]
    for root in (ROOT, ROOT / "_scratch/open" / name):
        if (root / s["needs"]).exists(): return root
    raise SystemExit(f"Missing {s['needs']}. It is not on this branch yet. Run once:\n  git fetch origin && git worktree add _scratch/open/{name} origin/{s['branch']}")


def version(root):
    r = subprocess.run(["git", "log", "-1", "--format=%h"], cwd=root, capture_output=True, text=True); return r.stdout.strip() or "unknown"


CONTROLS, WATER = where("controls"), where("dark-days")
if not (ROOT / "_scratch/weather").exists(): raise SystemExit("Missing _scratch/weather: run reports/gate-0/budget_check.py first")
sys.path[:0] = [str(HERE), str(ROOT / "electronics/power"), str(ROOT / "sim/moisture")]
