# SPDX-License-Identifier: GPL-3.0-or-later
"""First part of three tests of interfaces/test-plan.md.   python interfaces/first_tests.py [--write]

IT-16: which functions of the house survive the loss of one supply, and each charge step. From loads.yaml, which follows today's electrical design.
IT-12: which single faults and pairs of faults flood an open drop. From barriers.yaml and water/system.yaml. A table of logic, not a flow model.
M-13:  what the load list adds up to, and its gaps. --write renews first-tests.md.
"""
import itertools, sys
from pathlib import Path
import yaml
ROOT = Path(__file__).resolve().parent.parent
load = lambda p: yaml.safe_load((ROOT / p).read_text(encoding="utf-8"))
LOADS, VESSELS = load("interfaces/loads.yaml")["loads"], load("interfaces/barriers.yaml")["vessels"]
# a function works if every load of each group has power ("all"), or if one of them has ("any")
FUNCTIONS = {"tap water": "all", "plants watered": "all", "nutrient feed": "all", "fresh air": "any", "air at the bed": "all", "refrigerator": "all", "escape lights": "any", "alarms": "any", "hot water": "all", "cooling": "any", "drying": "any", "heating": "any", "remote messages": "all",
             "plants lit": "any", "flush": "all", "cooking": "all", "frost": "any", "garden cooling": "all", "gas fans": "all", "thaw water": "all"}
LOSS = {"half A": lambda l: l["half"] == "A", "half B": lambda l: l["half"] == "B", "24 V supply A": lambda l: l["half"] == "A" and l["bus"] == "24 V", "24 V supply B": lambda l: l["half"] == "B" and l["bus"] == "24 V",
        "inverter A": lambda l: l["half"] == "A" and l["bus"] == "120 V", "inverter B": lambda l: l["half"] == "B" and l["bus"] == "120 V", "all house power": lambda l: l["half"] != "own"}
STEPS = {"below 45%": 1, "below 35%": 2, "below 25%": 3, "below 12%": 4}


def works(dead, loads=None):
    """For each function: True, False, or None when a load it needs has no half or step yet, so that nobody can tell. dead(l) says whether that load is off."""
    out = {}
    for f, rule in FUNCTIONS.items():
        L = [l for l in loads or LOADS if f in l["does"]]; state = [None if dead(l) is None else not dead(l) for l in L]
        if f == "hot water": state.append(out["tap water"])          # no hot water without tap water
        if rule == "all": out[f] = False if False in state else None if None in state else True
        else: out[f] = True if True in state else None if None in state else False
    return out


def survive(loads=None):
    def off(t):      # a load without a half: unknown only if this loss could reach a load on its supply
        return lambda l: None if l["half"] is None and (l["bus"] is None or any(t({**l, "half": h}) for h in "AB")) else l["half"] is not None and t(l)
    rows = {f"{n} lost": works((lambda l: l["half"] != "own") if n == "all house power" else off(t), loads) for n, t in LOSS.items()}
    # step 1 only halves the lamps, so that it takes nothing on this list away
    rows.update({f"charge {n}": works(lambda l, s=s: None if l["shed"] is None else 1 < l["shed"] <= s or (l["shed"] == 1 and s > 1), loads) for n, s in STEPS.items()}); return rows


def flooded(vessels, faults):
    """Vessels whose open drop is under water: the overflow is blocked and at least one inflow is not stopped."""
    out = {}
    for v, d in vessels.items():
        if d["overflow"] != "none by design" and f"overflow of {v}" not in faults: continue
        open_ = [i for i, stop in d["in"].items() if stop is None or set(stop) & set(faults)]
        if open_: out[v] = open_
    return out


def fault_list(vessels):
    f = [f"overflow of {v}" for v, d in vessels.items() if d["overflow"] != "none by design"]
    return f + sorted({s for d in vessels.values() for stop in d["in"].values() for s in stop or []})


def left_over(vessel, faults):
    """A stuck valve is no barrier, and neither is a valve that its failed level switch holds open."""
    last = vessel["last"]; held = any(stop and last in stop and set(stop) & set(faults) for stop in vessel["in"].values())
    return "**nothing: open path when the pressure is lost**" if held else last


def backflow(vessels=None):
    """(faults, vessel, inflow, what is left). A pair is listed only if neither fault floods that vessel alone."""
    V = vessels or VESSELS; F = fault_list(V); alone = {f: flooded(V, [f]) for f in F}; rows = []
    base = flooded(V, [])
    for v, i in base.items(): rows.append((("none, only a full tank",), v, i, V[v]["last"]))
    for f in F: rows += [((f,), v, i, V[v]["last"]) for v, i in alone[f].items() if v not in base]
    for a, b in itertools.combinations(F, 2):
        for v, i in flooded(V, [a, b]).items():
            single = v in base or v in alone[a] or v in alone[b]; left = left_over(V[v], (a, b))
            if not single or "nothing" in left: rows.append(((a, b), v, i, left))
    return rows


def report():
    t = ["# First tests of the connections", "", "Made by `python interfaces/first_tests.py --write`; do not edit. CALCULATED as tables of logic from the designs in main. Nothing was simulated or measured here.", ""]
    S = survive(); mark = {True: "works", False: "**lost**", None: "?"}
    t += ["## IT-16, in part: what survives", "", "Before anybody touches a switch. The charge rows take **both** halves as equally low; in the house each half sheds by its own charge. **Heating is the rooms' unit alone:** no burner and no electric heater is aboard, so with it lost everybody leaves (ICD-13). The gas fans carry a battery of their own on top. **?** = a load it needs has no half or step yet (`loads.yaml`). \"Works\" says only that every load on the list has power.", "",
          "| | " + " | ".join(FUNCTIONS) + " |", "| --- |" + " --- |" * len(FUNCTIONS)] + ["| " + n + " | " + " | ".join(mark[r[f]] for f in FUNCTIONS) + " |" for n, r in S.items()]
    t += ["", "**Not in this table:** the hand switches (panel to the other inverter, plug-in links), lights in lux, opening the exits, and the eight modes.", ""]
    t += ["## IT-12, scheme: faults that flood an open drop", "", "First the drops that guard drinking water, then the others. **Floods only if** the vessel is closed, or the inlet ends below its open rim; with the inlet 25 mm above an open rim the water spills over the rim first. The water design does not say which. An open path also needs lost pressure: the line normally stands at 1.4 to 2.7 bar.", "", "| Fault | Vessel | Filled by | What is left |", "| --- | --- | --- | --- |"]
    rows = sorted(backflow(), key=lambda r: VESSELS[r[1]].get("tap", True) is False)
    t += [f"| {' and '.join(f)} | {v}, {VESSELS[v]['name']} | {', '.join(i)} | {left} |" for f, v, i, left in rows]
    gaps = [l for l in LOADS if l.get("gap")]; known = [l for l in LOADS if l["run"] is not None and l["h"] is not None]
    t += ["", "## M-13: the load list", "", f"{len(LOADS)} loads, **{len(gaps)} with a gap**; {sum(l['run'] is None for l in LOADS)} without watts, {sum(l['half'] is None for l in LOADS)} without a half.", "",
          f"The {len(known)} loads with watts and hours add up to {sum(l['run'] * l['h'] for l in known) / 1000:.1f} kWh/day at full run. That is a ceiling for these, not a day's use: lamps rarely run at their full figure, and the dosing machine's 36 W is an average for a garden of 40 m². **It says nothing about battery nights:** those have their own sums.", "",
          "| Owner | Load | Missing |", "| --- | --- | --- |"] + [f"| {l['owner']} | {l['n']} | {l['gap']} |" for l in sorted(gaps, key=lambda l: l["owner"])]
    return "\n".join(t) + "\n"


if __name__ == "__main__":
    r = report(); print(r)
    if "--write" in sys.argv: (ROOT / "interfaces/first-tests.md").write_text(r, encoding="utf-8")
