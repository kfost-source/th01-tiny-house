# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Kitchen and garden fittings together with the garden rack and front of a built house draft, for one file to look at: python cad/route/build.py kitchen_garden

TH01_DRAFT names the job folder of that draft (job.json and .brep files, only read). Without it the two groups stand alone. House axes, as the draft.
"""
import json, os
from pathlib import Path
import yaml
from build123d import Location, Plane, import_brep
from spec import FINISHES, Model, Part
from models import garden_fittings, kitchen

TAKEN = ("GRW-SHV-3", "GRW-SUN-3")      # rack and front; the lamp outline LED-3301 is replaced by ours


def location(m):
    return Location(Plane(origin=[r[3] for r in m], x_dir=[r[0] for r in m], z_dir=[r[2] for r in m]))


def model(p):
    parts = kitchen.model(p).parts + garden_fittings.model(p).parts; f = os.environ.get("TH01_DRAFT"); old = []
    if f:
        plan = yaml.safe_load((Path(f) / "plan.yaml").read_text(encoding="utf-8")); b = plan["body"]; home = Location((-plan["coupler_x"], -b["width"] / 2, b["floor_above_road"]))
        for q in parts: q.at = [a and home * a for a in q.at]; q.states = {k: [a and home * a for a in v] for k, v in q.states.items()}
        for q in json.loads((Path(f) / "job.json").read_text(encoding="utf-8"))["parts"]:
            if not q["number"][5:].startswith(TAKEN): continue
            v = q["props"]; FINISHES.setdefault(v["FinishID"], q["look"]); s = import_brep(str(Path(f) / q["brep"])).solids()[0]; typed = q["mass"] is not None
            old.append(Part(q["number"], v["Description"], s, v["FinishID"], [m and location(m) for m in q["at"]], material="" if typed else v["MaterialID"], mass=q["mass"], mass_label=v["MassLabel"] if typed else "", supplier="" if v["Supplier"] == "none" else v["Supplier"], fidelity=v["Fidelity"], maintenance=v["Maintenance"], points={k: tuple(c) for k, c in q["points"].items()}))
    return Model("kitchen_garden", parts + old, ("travel", "home", "open"))
