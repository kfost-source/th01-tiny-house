# SPDX-License-Identifier: GPL-3.0-or-later
"""Copy tool names and versions from the shared tool list into tools/toolset.lock.json, without any path."""
import json, os
from pathlib import Path

src = json.loads(Path(os.environ["ENGINEERING_TOOLS"]).read_text(encoding="utf-8-sig"))
# Versions the shared list leaves blank, read from the programs themselves on 2026-12-24.
READ = {"Elmer": "26.2 (2026-08-05)", "CalculiX": "2.24", "OpenCourant": "user build 2026-10-11",
        "GitHub command line": "2.108.0", "Graphviz": "14.1.2", "Git": "2.56.1", "Blender": "5.3.1", "EnergyPlus": "25.2.0", "Radiance": "NREL 5.0.a.12 (2016)",
        "Smokeview": "6.11.2 bundle", "OpenModelica editor (OMEdit)": "1.27", "Project Chrono (PyChrono)": "10.0.0"}
SKIP = ("earlier copy", "Shared Python")
lock = {"note": "Versions used for TH-01. An upgrade is a logged decision.", "taken": src["written"],
        "programs": {t["name"]: READ.get(t["name"]) or t["version"] or "not reported"
                     for t in src["tools"] if not any(s in t["name"] for s in SKIP)},
        "python_packages": {t["package"]: t["version"] for t in src["python_tools"]}}
out = Path(__file__).with_name("toolset.lock.json")
out.write_text(json.dumps(lock, indent=1) + "\n", encoding="utf-8")
print(len(lock["programs"]), "programs,", len(lock["python_packages"]), "Python packages")
