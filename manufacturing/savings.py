# SPDX-License-Identifier: GPL-3.0-or-later
"""Published prices behind the 20 dearest parts lines, and nine ways to pay less. python manufacturing/savings.py writes savings.md; --check compares. Shorter gooseneck."""
import csv, importlib.util, sys
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("th01_plan", HERE / "plan.py"); plan = importlib.util.module_from_spec(spec); spec.loader.exec_module(plan)
D = yaml.safe_load((HERE / "savings.yaml").read_text(encoding="utf-8"))
LINES = {l[0]: l[2][1] for l in plan.lines()}
BOM = {r["id"]: float(r["price"]) * float(r["quantity"]) for r in csv.DictReader(open(plan.ROOT / "bom/parts.csv", encoding="utf-8")) if r["price"]}
ON_TOP = 1 + plan.C["shipping_tax"]["value"][1] + plan.C["forgotten"]["value"][1]      # less parts, less shipping, tax and reserve

def likely(x):
    if "line" in x: return LINES[x["line"]]
    if "bom" in x: return sum(BOM[i] for i in x["bom"])
    if "glass" in x: return x["glass"] * plan.FT2 * plan.C["glass_price_ft2"]["value"][1]
    return x["likely"]

def parts_total():
    group = {l["name"]: l.get("group", "parts and materials") for l in plan.C["lines"]}
    return sum(v for k, v in LINES.items() if group[k] == "parts and materials")

def saving(w):
    """Likely dollars saved, one way taken alone."""
    if "parts" in w: return w["parts"] * ON_TOP
    if "hours" in w: h = w["hours"]; return sum(h[i + 1] * plan.C["rates"][h[i]]["rate"][1] for i in range(0, len(h), 2))
    if "landed" in w:
        x = w["landed"]; price = x["m2"] * x["per_m2"]; reserve = plan.C["forgotten"]["value"][1]
        walls = plan.BODY["wall"] / plan.area()                                    # roof and floor are still bought here
        return LINES["Flat body panels, bought cut to size"] * walls * ON_TOP - (price * (1 + x["duty"]) + x["freight"] + x["inland"]) * (1 + reserve)
    if "short_hall" in w:
        c = plan.calendar(); r = plan.C["workshop"]; farm = next(x["rent_per_ft2"] for x in D["ways"] if "rent_per_ft2" in x); return r["area_ft2"] * farm * (plan.hall(c) - plan.months(c[1]["R9"][1] - c[1]["P5"][0])) / 12
    r = plan.C["workshop"]; return r["area_ft2"] * (r["per_ft2_year"][1] - w["rent_per_ft2"]) * plan.hall(plan.calendar()) / 12

def ranked(): return sorted(D["ways"], key=lambda w: (w["loss"], -saving(w)))

k = lambda v: f"${round(v + 0.01, -2):,.0f}"
KIND = {"price": "**published price**", "near": "near: price of something like it", "guess": "guess"}; LOSS = {1: "little", 2: "you will notice", 3: "much"}
def page():
    top = sorted(D["top"], key=lambda x: -likely(x)); s = sum(map(likely, top)); by = {c: sum(likely(x) for x in top if x["kind"] == c) for c in KIND}; W = ranked(); cum = {n: sum(saving(w) for w in W if w["loss"] == n) for n in LOSS}
    bills = plan.cost()["all bills"][1]; real = sum(plan.bom().values()) + LINES["14 solar panels"]
    o = ["# What the parts cost, and nine ways to pay less", "", "> **DRAFT, FOR READING ONLY. BUILDING FROM THIS IS FORBIDDEN.** Made by `python manufacturing/savings.py` from `savings.yaml`. Numbers for the shorter gooseneck. Prices as read on the web on the day given; nobody was contacted, no quote exists.", "",
         "## Answers", "", f"- **Only about {k(real)} of the {k(parts_total())} for parts rests on a published price of the very part.** The 20 dearest lines make up {k(s)}: {k(by['price'])} with such a price, {k(by['near'])} with the price of something like it, {k(by['guess'])} pure guess. Looking the prices up did not move the total. (The cost page shows more for parts, {k(plan.share()['owners']['parts and materials'])}: that is the average near the middle of the draws, and guesses run over more often than under. This page adds up the likely values.) \"Published\" is not the same as right: it includes solar panels at an exchange rate from memory, and a hood, a pressure tank and lamps that do not fully do what the design needs.",
         f"- **Ways that lose little save about {k(cum[1])},** from about {k(bills)} to {k(bills - cum[1])}. Those you will notice save up to {k(cum[2])} more. The rest cost warmth, weight, an unsolved safety question or the machine the owner chose; they are not recommended as things stand.",
         "- None is meant to weaken a safety rule, but all except those on hall and tools need a new check or a new signature first. Several add weight, and the house has none to spare.", "", "## The 20 dearest parts lines", "", "| | Line | Likely | Kind | What was found | Read |", "| --- | --- | --- | --- | --- | --- |"]
    o += [f"| {i} | {x['name']} | {k(likely(x))} | {KIND[x['kind']]} | {x['found']} | {x['read']} |" for i, x in enumerate(top, 1)]
    o += ["", D["chassis_note"], "", "## Nine ways to pay less", "", f"Ranked by what is lost, then by dollars. Each taken alone. Less for parts also means less shipping, tax and reserve ({ON_TOP - 1:.0%} on top). All savings CALCULATED from mostly ASSUMED numbers; read them as rough.", "", "| | Way | Saves | Lost | Weight | What you lose | What must stay for safety | Evidence |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    o += [f"| {i} | {w['name']} | **{k(saving(w))}** | {LOSS[w['loss']]} | {w['weight']} | {w['lose']} | {w['safety']} | {w['evidence']} |" for i, w in enumerate(W, 1)]
    o += ["", "**Own hall instead of a rented one:** saves the whole rent, about " + k(plan.C["workshop"]["area_ft2"] * plan.C["workshop"]["per_ft2_year"][1] * plan.hall(plan.calendar()) / 12) + ".", "", "## Looked at, not among the nine", ""] + [f"- {x}" for x in D["also"]]
    o += ["", "A cheaper stand-in for each special part, with what it loses: [the guide's list](../docs/build-guide/substitutes.md).", "", "**Checked:** by a separate reviewer, 10 findings, acted on. The first version promised $48,600 for little loss; that was wrong. The corrected version still needs a second review.", "", "## Not known", "", "- Whether any of these sellers would sell one house's worth, or at that price.", "- Savings overlap a little: a shorter build also shortens the rent.", "- **Missing in the cost so far:** heat and electricity for the hall. It has no line and would come out of the reserve.", "- Exchange rates are from memory. Several items were sold out."]
    return "\n".join(o) + "\n"

if __name__ == "__main__":
    f = HERE / "savings.md"; t = page()
    if "--check" in sys.argv: ok = f.exists() and f.read_text(encoding="utf-8") == t; print("savings page up to date" if ok else "out of date"); sys.exit(not ok)
    f.write_text(t, encoding="utf-8", newline="\n"); print(t)
