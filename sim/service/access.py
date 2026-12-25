# SPDX-License-Identifier: GPL-3.0-or-later
"""VT-19 for the shorter gooseneck: what brings each service job under 10 minutes. python sim/service/access.py writes access.md beside it."""
import importlib.util, math, sys
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; A = yaml.safe_load((HERE / "access.yaml").read_text(encoding="utf-8"))["jobs"]
_s = importlib.util.spec_from_file_location("service", HERE / "service.py"); service = importlib.util.module_from_spec(_s); _s.loader.exec_module(service)
OLD = {j["id"]: j for j in service.D["jobs"]}; NEW = {j["id"]: j for j in A}; LIMIT = service.D["limit_job"]

def minutes(i):
    """[quick, likely, slow] after the change: the steps added up, spread as widely as today's guess."""
    old = OLD[i]["minutes"]
    if i not in NEW or not NEW[i].get("steps"): return old
    m = sum(s[1] for s in NEW[i]["steps"]); return [m * old[0] / old[1], m, m * old[2] / old[1]]

def verdict(i):
    if service.verdict(OLD[i]) == "fits on paper": return "fits already"
    if NEW[i]["how"] == "none" or minutes(i)[1] > LIMIT: return "cannot"
    if NEW[i].get("open"): return "not shown"
    return "fits" if round(minutes(i)[2], 1) <= LIMIT else "fits, but not at the slow end"

def total(key): return [sum(j.get(key, [0, 0, 0])[k] for j in A) for k in range(3)]

def tank(litres=200, head=0.3, bore=0.025, loss=0.6):
    """Minutes for a tank to run empty: a level tank falls half as fast on average as at the start."""
    return litres / 1000 / (loss * math.pi * bore ** 2 / 4 * math.sqrt(2 * 9.81 * head) / 2) / 60

tri = lambda v: f"{v[1]:g} ({v[0]:g} to {v[2]:g})"; mins = lambda v: f"{v[1]:.0f} ({v[0]:.0f} to {v[2]:.0f})" if v[1] >= 20 else f"{v[1]:g} ({v[0]:.1f} to {v[2]:.1f})"
def page():
    V = {i: verdict(i) for i in OLD}; count = {v: list(V.values()).count(v) for v in ("fits already", "fits", "fits, but not at the slow end", "not shown", "cannot")}
    o = ["# The 20 service jobs with a change for each", "", "Made by `python sim/service/access.py` from `access.yaml` and `service.yaml`, for the shorter gooseneck. **On paper only.** Every minute ASSUMED, sums CALCULATED. Read [the report](../../reports/gate-4/service-access.md) first.", "",
         "Sum: " + ", ".join(f"{n} {v}" for v, n in count.items()) + ".", "", "| Job | Today, minutes | With the change | Verdict | How | Weight, kg | Price, $ |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for i, j in OLD.items():
        n = NEW.get(i, {}); o.append(f"| {i}. {j['name']} | {mins(j['minutes'])} | {mins(minutes(i)) if n.get('steps') else 'as today'} | {V[i]} | {n.get('how', '')} | {tri(n['kg']) if 'kg' in n else ''} | {tri(n['usd']) if 'usd' in n else ''} |")
    o += [f"| **All changes** | | | | | **{tri([round(x, 1) for x in total('kg')])}** | **{tri(total('usd'))}** |", "", "## What changes", "", "| Job | Change | Steps after it, likely minutes | Must be shown | Role |", "| --- | --- | --- | --- | --- |"]
    o += [f"| {i} | {n['change']} | " + "; ".join(f"{a} {b:g}" for a, b in n.get("steps", [])) + f" | {(n['open'] + '. ') if n.get('open') else ''}{n['proof']} | {n.get('role', '')} |" for i, n in NEW.items()]
    o += ["", f"**Emptying 200 L** (hand sum, CALCULATED, level 0.3 m above the outlet, short pipe): {tank():.0f} minutes through 25 mm, {tank(bore=0.038):.0f} through 38 mm; the water study says 3 to 5 through 25 mm. A full grey tank, 120 L, takes {tank(120, 0.15, 0.038):.0f} minutes through 38 mm and {tank(120, 0.15, 0.05):.0f} through 50 mm, only 0.15 m above its outlet."]
    return "\n".join(o) + "\n"

if __name__ == "__main__":
    t = page(); f = HERE / "access.md"
    if "--check" in sys.argv: ok = f.exists() and f.read_text(encoding="utf-8") == t; print("service access tables up to date" if ok else "out of date"); sys.exit(not ok)
    f.write_text(t, encoding="utf-8", newline="\n"); print(t)
