# SPDX-License-Identifier: GPL-3.0-or-later
"""VT-19 (20 commonest service jobs) and VT-20 (set-up and pack-down by one person), on paper. python sim/service/service.py writes results.md beside it."""
import sys
from pathlib import Path
import numpy as np, yaml
HERE = Path(__file__).resolve().parent; D = yaml.safe_load((HERE / "service.yaml").read_text(encoding="utf-8"))
TRAILERS = {"gooseneck": "shorter gooseneck", "bumper": "8.0 m bumper-pull"}
NIGHT = 1.5                                                                 # ASSUMED: everything takes half as long again in the rain after dark

def verdict(j):
    if j["minutes"][1] > D["limit_job"] or j.get("gap") == "fail": return "fails"
    return "not shown" if j.get("gap") or j["minutes"][2] > D["limit_job"] else "fits on paper"

def rows(kind, trailer, fixed=False):
    """[id, stage, name, [low, likely, high]] of the set-up or the pack-down."""
    new = {f["step"]: f["to"] for f in D[kind + "_fixes"]} if fixed else {}
    return [(s["id"], s["stage"], s["name"], new.get(s["id"], s[trailer])) for s in D[kind]]

def spread(R, n=40000, seed=3, limit=None):
    """Middle and the range of 8 out of 10 draws; steps drawn apart, each as a triangle. With a limit: share of draws inside it."""
    r = np.random.default_rng(seed); t = sum(r.triangular(*v, n) for *_, v in R)
    p = [float(x) for x in np.percentile(t, [10, 50, 90])]
    return (p, float((t <= limit).mean())) if limit else p

def stages(kind, trailer, fixed=False):
    R = rows(kind, trailer, fixed); return {s: spread([x for x in R if x[1] == s]) for s in dict.fromkeys(x[1] for x in R)} | {"all": spread(R)}

f0 = lambda v: f"{v[1]:.0f} ({v[0]:.0f} to {v[2]:.0f})"
def tables():
    count = {}; o = ["# Tables of VT-19 and VT-20", "", "Made by `python sim/service/service.py` from `service.yaml`. **On paper only.** Every minute ASSUMED, sums SIMULATED with a fixed seed.", "", "## VT-19: the 20 commonest service jobs", "",
         f"Limit: {D['limit_job']} minutes of work for one person with {D['common_tools']}.", "", "| Job | A year | Access | Minutes | Verdict | Why | What would help |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for j in D["jobs"]:
        v = verdict(j); count[v] = count.get(v, 0) + 1
        why = ". ".join(x for x in (j.get("why") or ("The slow end is over the limit" if v == "not shown" else ""), j.get("differs")) if x)
        o.append(f"| {j['id']}. {j['name']} | {j['a_year']} | {j['access']} | {f0(j['minutes'])} | {v} | {why} | {j.get('fix', '')} |")
    o += ["", "Sum: " + ", ".join(f"{n} {k}" for k, n in count.items()) + ".", "", "**Rarer jobs that stop the house**", "", "| Job | On the present plans |", "| --- | --- |"] + [f"| {a} | {b}. |" for a, b in D["rare"]]
    names = {"enter": "until people may enter", "evening": "then, before sleeping", "later": "next day, or when wanted", "before": "the day before", "go": "on the day", "all": "**all of it**"}
    for kind, title in (("setup", "Set-up"), ("pack", "Pack-down")):
        o += ["", f"## VT-20: {title.lower()} by one person", "", "Minutes: middle, and the range of 8 out of 10 draws.", "", "| | " + " | ".join(f"{n}, today | {n}, with the fixes" for n in TRAILERS.values()) + " |", "| --- |" + " --- |" * 4]
        S = [stages(kind, t, x) for t in TRAILERS for x in (False, True)]
        o += [f"| {title} {names[k]} | " + " | ".join(f0(s[k]) for s in S) + " |" for k in S[0]]
        if kind == "setup":
            q = [spread([x for x in rows(kind, t, x) if x[1] == "enter"], limit=D["limit_setup"])[1] for t in TRAILERS for x in (False, True)]
            w = [spread([(*x[:3], [NIGHT * y for y in x[3]]) for x in rows(kind, t, x) if x[1] == "enter" or x[0] == "S11"]) for t in TRAILERS for x in (False, True)]
            o += [f"| Draws in which people may enter within {D['limit_setup']} minutes | " + " | ".join(f"{100 * x:.0f}%" for x in q) + " |", "| Until people may enter in rain, dark or wind: anchors first, everything half as long again (ASSUMED) | " + " | ".join(map(f0, w)) + " |"]
        o += ["", "| Step | When | Shorter gooseneck | 8.0 m bumper-pull | Rule |", "| --- | --- | --- | --- | --- |"] + [f"| {s['id']}. {s['name']} | {names[s['stage']]} | {f0(s['gooseneck'])} | {f0(s['bumper'])} | {s['rule']} |" for s in D[kind]]
        o += ["", "| Fix | Step | New minutes | Added weight |", "| --- | --- | --- | --- |"] + [f"| {x['what']} | {x['step']} | {f0(x['to'])} | {x['kg']} kg |" for x in D[kind + "_fixes"]]
    return "\n".join(o) + "\n"

if __name__ == "__main__":
    t = tables(); f = HERE / "results.md"
    if "--check" in sys.argv: ok = f.exists() and f.read_text(encoding="utf-8") == t; print("service tables up to date" if ok else "out of date"); sys.exit(not ok)
    f.write_text(t, encoding="utf-8", newline="\n"); print(t)
