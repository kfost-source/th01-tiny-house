# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Where a part group stands: the block that the layout's plan file reserves for it. Without the plan file the places noted in the group's own file count, and compare.py says so."""
import os
from pathlib import Path
import yaml
from spec import HERE


def blocks(group):
    """{block name: [x0, x1, y0, y1, z0, z1]} for the names in the group's file, and where they come from. TH01_PLAN may name another plan file."""
    f = Path(os.environ.get("TH01_PLAN") or HERE / "plans" / f"{group['plan']}.yaml"); noted = group["blocks"]
    if not f.exists():
        if os.environ.get("TH01_PLAN"): raise SystemExit(f"no plan file {f.name}")
        return noted, "the group's own file, no plan file here"
    pl = yaml.safe_load(f.read_text(encoding="utf-8")); out = {}
    for n in noted:
        b = next((b for b in pl["blocks"] if b["name"] == n), None)
        if not b: raise SystemExit(f"the plan has no block {n!r} any more")
        out[n] = [(min if i % 2 == 0 else max)(q[i] for q in b["boxes"]) for i in range(6)]
    return out, f"plan file {f.name}, status {pl.get('status', 'not said')}"


def openings(group):
    """The same for windows and doors: {name: {side, u, v}}, the body they are cut in, and where both come from."""
    f = Path(os.environ.get("TH01_PLAN") or HERE / "plans" / f"{group['plan']}.yaml"); noted = group["openings"]
    if not f.exists(): return noted, group["body"], "the group's own file, no plan file here"
    pl = yaml.safe_load(f.read_text(encoding="utf-8")); there = {o["name"]: o for o in pl["openings"]}; gone = [n for n in noted if n not in there]
    if gone: raise SystemExit(f"the plan has no opening {gone} any more")
    return {n: there[n] for n in noted}, pl["body"], f"plan file {f.name}, status {pl.get('status', 'not said')}"
