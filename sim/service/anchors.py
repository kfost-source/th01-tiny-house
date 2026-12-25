# SPDX-License-Identifier: GPL-3.0-or-later
"""SAF-17 and SYS-002: how long one person needs to anchor the house in different ways. python sim/service/anchors.py writes anchors.md beside it."""
import importlib.util, sys
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; A = yaml.safe_load((HERE / "anchors.yaml").read_text(encoding="utf-8")); WAYS = {w["id"]: w for w in A["ways"]}
_s = importlib.util.spec_from_file_location("fast", HERE / "fast.py"); fast = importlib.util.module_from_spec(_s); _s.loader.exec_module(fast)
TEN, SIX = fast.F["anchors"]["number"], fast.F["anchors"]["firm_dry"]; NEED_LB = A["need_kn"] * 224.809

def each(w): return w["place"] + w["drive"] + w["strap"] + w["test"]
def alone(w, n=SIX): return w["kit"] + n * each(w)
def two(w, n=SIX): return (w["kit"] + n * (each(w) - w["test"])) * fast.F["pair_anchor"] + n * w["test"]      # one test at a time, the second person only watches

def evening(w, people, windy=False, number=SIX):
    """Middle minutes until people may go in and until the night, with this way in the full arrival list."""
    a = fast.F["anchors"]; old = dict(a); s = A["spread"]
    a.update(kit=[w["kit"] * f for f in s], set=[(each(w) - w["test"]) * f for f in s], test=[w["test"] * f for f in s]); fast.result.cache_clear()
    try: r = fast.result(people, (), windy, 1.0, number); return r["enter"][1], r["night"][1]
    finally: a.update(old); fast.result.cache_clear()

def ranged(w, n=SIX): return f"{alone(w, n)} ({A['spread'][0] * alone(w, n):.0f} to {A['spread'][2] * alone(w, n):.0f})"
def passes(w): return [None if h is None else h >= NEED_LB for h in w["rated"]]

def page():
    o = ["# Quicker anchors: the tables", "", "Made by `python sim/service/anchors.py` from `anchors.yaml`, `fast.yaml` and `service.yaml`. **On paper only.** Every minute ASSUMED. Read [the report](../../reports/gate-4/faster-anchors.md) first.", "",
         "## Minutes", "", f"Each anchor pull-tested to {A['need_kn']:g} kN. Likely minutes for the anchors only, without the {fast.F['anchors']['power'][1]} minutes for switching the power off and measuring. The evening: middle of the draws for the whole arrival list, power included, daylight, anchors first, for the case that every anchor passes at once. **{SIX} are for firm dry ground, level or up to 4 degrees. {TEN} would be for wet, soft or steeper ground, but only {SIX} places can exist on this house: a comparison, not a plan.** Not in it: marking buried lines days before, an anchor that fails or meets a stone.", "", "**Not a job for one person alone:** in the first column one works and somebody else keeps the other side of the house clear.", "",
         f"| Way | Tools out and away | One anchor: place + drive + strap + test | **{SIX} anchors, one works** | {SIX}, two share the work | {SIX}, people may go in / ready for the night: one works | the same, two share | {TEN}, one works | Verdict |", "| --- |" + " --- |" * 8]
    for k, w in WAYS.items():
        e = [" / ".join(f"{x:.0f}" for x in evening(w, p, True)) for p in (1, 2)]
        o.append(f"| {k}. {w['name']} | {w['kit']} | {w['place']} + {w['drive']} + {w['strap']} + {w['test']} | **{ranged(w)}** | {two(w):.0f} | {e[0]} | {e[1]} | {alone(w, TEN)} | {w['verdict']} |")
    say = lambda h: "no figure" if h is None else f"{h:,} lb, {h / 224.809:.1f} kN" + ("" if h >= NEED_LB else ", **too weak**")
    o += ["", "## Rated force and weight", "", f"Smallest pull to failure that the listing asks for, or the maker's average, along the shaft. Not a measured hold at our place. The test asks for {A['need_kn']:g} kN ({NEED_LB:,.0f} lb).", "", "| Way | " + " | ".join(s[0].upper() + s[1:] for s in A["soils"]) + f" | In the truck, {SIX} anchors with strap gear, stand and tools, kg (ASSUMED) | Ground | Verdict |", "| --- |" + " --- |" * 6]
    o += [f"| {k} | " + " | ".join(map(say, w["rated"])) + f" | {w['truck_kg']} | {w['ground']} | {w['verdict']} |" for k, w in WAYS.items()]
    o += ["", "| Way | Source of the force |", "| --- | --- |"] + [f"| {k} | {w['source']} |" for k, w in WAYS.items()]
    o += ["", "## Looked at and dropped", "", "| Idea | Why | Source |", "| --- | --- | --- |"] + [f"| {a} | {b} | {c} |" for a, b, c in A["dropped"]] + ["", "## Sources", ""] + [f"- {k}: {u}" for k, u in A["sources"].items()]
    return "\n".join(o) + "\n"

if __name__ == "__main__":
    t = page(); f = HERE / "anchors.md"
    if "--check" in sys.argv: ok = f.exists() and f.read_text(encoding="utf-8") == t; print("anchor tables up to date" if ok else "out of date"); sys.exit(not ok)
    f.write_text(t, encoding="utf-8", newline="\n"); print(t)
