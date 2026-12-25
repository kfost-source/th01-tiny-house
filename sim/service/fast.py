# SPDX-License-Identifier: GPL-3.0-or-later
"""SYS-002: parked to Home mode, by one person and by two, today and with the changes of fast.yaml. python sim/service/fast.py writes fast.md beside it."""
import importlib.util, sys
from functools import lru_cache
from pathlib import Path
import numpy as np, yaml
from scipy.stats import norm
HERE = Path(__file__).resolve().parent; F = yaml.safe_load((HERE / "fast.yaml").read_text(encoding="utf-8"))
_s = importlib.util.spec_from_file_location("service", HERE / "service.py"); service = importlib.util.module_from_spec(_s); _s.loader.exec_module(service)
OLD = {s["id"]: s for s in service.D["setup"]}; STEPS = {s["id"]: s for s in F["steps"]}; CHANGES = {c["id"]: c for c in F["changes"]}
ORDER = list(F["clocks"]); ALL = tuple(CHANGES); BEST = tuple(F["recommended"]); INSIDE = ("S06", "S08")
name = lambda i: STEPS[i].get("name") or OLD[i]["name"]
rule = lambda i: STEPS[i].get("rule") or OLD[i]["rule"]

def minutes(i, changes=(), number=F["anchors"]["number"]):
    if i == "S11": a = F["anchors"]; return [k + number * (s + t) for k, s, t in zip(a["kit"], a["set"], a["test"])]
    for c in changes:
        if i in CHANGES[c]["steps"]: return CHANGES[c]["steps"][i]
    return STEPS[i].get("today") or OLD[i]["gooseneck"]

def needs(i, windy=False):
    """ENTER stands for every step before people may go in. When the ground or the wind asks for them, the anchors come before the first person sets foot inside."""
    enter = [k for k, s in STEPS.items() if s["clock"] == "enter"] + (["S11"] if windy else [])
    said = {"ENTER": enter, "CALM": [] if windy else ["S19"]}                       # CALM: on a calm day the anchors come after Home mode, still before the night
    return [n for x in STEPS[i]["needs"] for n in said.get(x, [x])] + (["S11"] if windy and i in INSIDE else [])

def schedule(d, people, windy=False):
    """{step: (start, end of the hands, who)}. Whoever is free first takes the first step on the list that can start; earlier clocks go first."""
    clock = lambda i: "enter" if windy and i == "S11" else STEPS[i]["clock"]
    todo = sorted(STEPS, key=lambda i: ORDER.index(clock(i))); free = [0.0] * people; out = {}
    def after(n):                                                               # when a needed step lets go; "S09+3" is three minutes after its hands
        k, _, more = n.partition("+"); return out[k][1] + (float(more) if more else STEPS[k].get("wait", 0))
    while todo:
        ready = [i for i in todo if all(n.partition("+")[0] in out for n in needs(i, windy))]
        both = lambda i: i == "S11" and people == 2
        begin = lambda i: max([max(free) if both(i) else min(free)] + [after(n) for n in needs(i, windy)])
        first = min(begin(i) for i in ready); i = next(k for k in ready if begin(k) == first); t = first + d[i] * (F["pair_anchor"] if both(i) else 1)
        who = list(range(people)) if both(i) else [free.index(min(free))]
        for w in who: free[w] = t
        out[i] = (first, t, who); todo.remove(i)
    return out

def clocks(out, windy=False):
    ends = {c: max(e[1] for i, e in out.items() if STEPS[i]["clock"] == c or (windy and c == "enter" and i == "S11")) for c in ORDER}
    return {c: max(ends[k] for k in ORDER[:n + 1]) for n, c in enumerate(ORDER)}

def draws(ids, changes, n, number, seed=5):
    """Triangular minutes that partly move together."""
    r = np.random.default_rng(seed); w = F["together"]; shared = r.standard_normal(n); d = {}
    for i in ids:
        a, m, b = minutes(i, changes, number); u = norm.cdf(np.sqrt(w) * shared + np.sqrt(1 - w) * r.standard_normal(n)); k = (m - a) / (b - a)
        d[i] = np.where(u < k, a + np.sqrt(u * (b - a) * (m - a)), b - np.sqrt((1 - u) * (b - a) * (b - m)))
    return d

@lru_cache(None)
def result(people, changes=(), windy=False, slow=1.0, number=F["anchors"]["number"], n=800):
    """{clock: (10%, middle, 90%, share within the limit)}. Waits do not get longer in the rain."""
    d = draws(STEPS, changes, n, number); T = [clocks(schedule({i: slow * float(v[k]) for i, v in d.items()}, people, windy), windy) for k in range(n)]
    return {c: (*(float(x) for x in np.percentile([t[c] for t in T], [10, 50, 90])), float(np.mean([t[c] <= F["limit"] for t in T]))) for c in ORDER}

def total(key, which=ALL): return [sum(CHANGES[c][key][k] for c in which) for k in range(3)]

span = lambda v: f"{v[1]:.0f} ({v[0]:.0f} to {v[2]:.0f})"; tri = lambda v: f"{v[1]:g} ({v[0]:g} to {v[2]:g})"
def page():
    sets = {"today": (), "recommended changes": BEST, "all changes": ALL}; head = "| | " + " | ".join(sets) + " |"; line = "| --- |" + " --- |" * 3
    o = ["# Parked to Home mode: the tables", "", "Made by `python sim/service/fast.py` from `fast.yaml` and `service.yaml`, for the shorter gooseneck. **On paper only.** Every minute ASSUMED, times SIMULATED from them with a fixed seed. Read [the report](../../reports/gate-4/fast-setup.md) first.", "",
         "## The three clocks", "", "Dry daylight, firm ground, slope 3% or less, forecast gust below 15 m/s: ten anchors, which wet, soft or steep ground asks for, come after Home mode, before the night; with six, see below. Minutes from the truck stopping: middle, and the range of 8 out of 10 draws.", "", f"Recommended: {', '.join(BEST)}. All: also " + " and ".join(k for k in ALL if k not in BEST) + ".", "", head, line]
    for p, who in ((1, "One person"), (2, "Two people")):
        R = [result(p, c) for c in sets.values()]
        for c in ORDER: o.append(f"| {who}: {F['clocks'][c]} | " + " | ".join(span(r[c]) for r in R) + " |")
        for c in ORDER[:2]: o.append(f"| {who}: {F['clocks'][c]} within {F['limit']} minutes | " + " | ".join(f"{100 * r[c][3]:.0f}%" for r in R) + " |")
    o += ["", F["alone"], "", "## With the weather", "", "Anchors at every stop where people sleep (SAF-17): **six on firm dry ground, level or up to 4 degrees; ten on wet, soft or steeper ground; no sleeping on ice** (shell study, reviewed, provisional). Before anyone goes in when the ground is wet, icy or sloping or the forecast gust is 15 m/s or more. Today's steps, no changes.", "", "| Weather | Who | " + " | ".join(F["clocks"].values()) + f" | the same with {F['anchors']['firm_dry']} anchors, firm dry ground only: in / Home / night |", "| --- | --- | --- | --- | --- | --- |"]
    for w, first, s in (("Calm and dry, anchors before the night", False, 1.0), ("Windy and dry, anchors first", True, 1.0), ("Windy, rain after dark, anchors first", True, F["night"])):
        for p, who in ((1, "one person"), (2, "two people")):
            r, q = result(p, (), first, s), result(p, (), first, s, F["anchors"]["firm_dry"]); o.append(f"| {w} | {who} | " + " | ".join(span(r[c]) for c in ORDER) + " | " + ("rain: ten" if s != 1 else " / ".join(f"{q[c][1]:.0f}" for c in ORDER)) + " |")
    o += ["", "## Every step", "", "Likely minutes for one adult, quickest and slowest in brackets.", "", "| Step | Waits | Today | All changes | Rule |", "| --- | --- | --- | --- | --- |"]
    for i, s in STEPS.items(): o.append(f"| {i}. {name(i)} | {F['clocks'][s['clock']]} | {tri(minutes(i))} | {tri(minutes(i, ALL))} | {rule(i)} |")
    hands = lambda c: sum(minutes(i, c)[1] for i, s in STEPS.items() if s["clock"] == "enter")
    o += ["", f"Likely hands-on minutes before people may go in: {hands(()):.1f} today, {hands(BEST):.1f} recommended, {hands(ALL):.1f} with all changes, plus what is left of the 10 minutes of airing.", "", "S15 (eight ground panels) and S17 (outside screens) are not in Home mode here: next day, or when wanted.", "", "## Who does what, recommended changes, likely minutes", ""]
    for p, who in ((1, "One person"), (2, "Two people")):
        out = schedule({i: minutes(i, BEST)[1] for i in STEPS}, p); c = clocks(out)
        o += [f"**{who}.** In after {c['enter']:.1f}, Home after {c['home']:.1f} minutes if every step takes its likely time.", "", "| From | To | Person | Step |", "| --- | --- | --- | --- |"] + [f"| {a:.1f} | {b:.1f} | {' and '.join('AB'[w] for w in w_)} | {i}. {name(i)} |" for i, (a, b, w_) in sorted(out.items(), key=lambda x: x[1][:2]) if STEPS[i]["clock"] != "night"] + [""]
    o += ["## The changes", "", "Minutes saved: the middle time with all changes, against all but this one.", "", "| Change | One person: in / Home | Two people: in / Home | Weight, kg | Price, $ |", "| --- | --- | --- | --- | --- |"]
    for k, c in CHANGES.items():
        less = tuple(x for x in ALL if x != k); g = lambda p: " / ".join(f"{max(0, result(p, less)[x][1] - result(p, ALL)[x][1]):.1f}" for x in ORDER[:2])
        o.append(f"| {k}. {c['name']} | {g(1)} | {g(2)} | {tri(c['kg'])} | {tri(c['usd'])} |")
    for w, c in (("Recommended", BEST), ("All", ALL)): o.append(f"| **{w}** | | | **{tri(total('kg', c))}** | **{tri(total('usd', c))}** |")
    o += ["", "| Change | What it is | Source | Must be shown |", "| --- | --- | --- | --- |"] + [f"| {k} | {c['what']} | {c['source']} | {c['proof']} |" for k, c in CHANGES.items()]
    o += ["", F["waits"]["anchors"] + ".", "", "## Looked at and dropped", "", "| Idea | Why | Source |", "| --- | --- | --- |"] + [f"| {a} | {b} | {c} |" for a, b, c in F["dropped"]]
    return "\n".join(o) + "\n"

if __name__ == "__main__":
    t = page(); f = HERE / "fast.md"
    if "--check" in sys.argv: ok = f.exists() and f.read_text(encoding="utf-8") == t; print("fast set-up tables up to date" if ok else "out of date"); sys.exit(not ok)
    f.write_text(t, encoding="utf-8", newline="\n"); print(t)
