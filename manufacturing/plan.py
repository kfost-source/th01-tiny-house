# SPDX-License-Identifier: GPL-3.0-or-later
"""Build plan: checks plan.yaml, adds up hours, makes a calendar and a cost range, and writes the tables and the GitBuilding guide.
python manufacturing/plan.py          write manufacturing/results.md, results.json and docs/build-guide/
python manufacturing/plan.py --check  only say whether those files are up to date"""
import csv, json, math, sys
from pathlib import Path
import numpy as np, yaml
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; GUIDE = ROOT / "docs/build-guide"
load = lambda n: yaml.safe_load((HERE / n).read_text(encoding="utf-8"))
P, C, PARTS, SUBS = load("plan.yaml"), load("cost.yaml"), load("parts.yaml"), load("substitutes.yaml")
STEPS = {s["id"]: s for s in P["steps"]}; PAGE = P["pages"]
HANDS = {"electrician", "plumber", "refrigeration", "welder"}      # these do the work themselves; the others read, look and sign on top of the builder's hours
RATE = {"electrician": "electrician", "plumber": "plumber", "welder": "welder", "trailer_engineer": "trailer_engineer", "structural_engineer": "trailer_engineer", "fire_engineer": "trailer_engineer"}
CREW, DAY_H, WEEK_D = 2, 6.0, 5                                             # ASSUMED: two builders, 6 useful hours a day, 5 days a week
FT2 = 10.7639
# outside sizes in metres, from the body lengths and room height in params and the short-gooseneck study. Gross: openings are cut out of whole panels
BODY = dict(length=7.4, wall=2 * 4.95 * 2.44 + 2 * 2.45 * 1.40 + 2.15 * (2.44 + 1.40 + 1.04), glass=2.0)          # shorter gooseneck; glass: only the skylight, the windows have their own line
FLAT = 2.42
area = lambda: BODY["wall"] + 2 * BODY["length"] * FLAT

def steps(module=None): return [s for s in P["steps"] if module is None or PAGE[s["page"]]["module"] == module]

def check():
    bad = []; seen = [s["id"] for s in P["steps"]]
    if len(set(seen)) != len(seen): bad.append("two steps share an id")
    for s in P["steps"]:
        w = s["id"]
        for k in ("page", "title", "needs", "hours", "people", "skill", "tools", "hazards", "do", "check"):
            if k not in s: bad.append(f"{w}: no {k}")
        for k, lib in (("needs", STEPS), ("tools", P["tools"]), ("jigs", P["jigs"]), ("parts", PARTS), ("licensed", P["trades"])):
            bad += [f"{w}: unknown {k} {x}" for x in s.get(k) or [] if x not in lib]
        if s["page"] not in PAGE: bad.append(f"{w}: unknown page")
        for k in ("hours", "pro"):
            if k in s and not s[k][0] <= s[k][1] <= s[k][2]: bad.append(f"{w}: {k} not in order")
        if s["check"]["kind"] not in ("hold", "witness", "record") or not all(s["check"].get(k) for k in ("what", "limit", "source")): bad.append(f"{w}: check incomplete")
        if s.get("licensed") and "pro" not in s and not {"welder", "inspector"} & set(s["licensed"]): bad.append(f"{w}: licensed work without hours")
    used = {j for s in P["steps"] for j in s.get("jigs") or []}
    bad += [f"blocker without a step: {b[0]}" for b in P["blockers"] if b[3] not in STEPS]
    bad += [f"jig {j} is never used" for j in P["jigs"] if j not in used | {"J4"}]
    for i, (stop, what, hide, who) in P["inspector"].items():                   # nothing may hide a point before it was seen
        if i not in STEPS or not what or who not in ("us", *P["trades"]): bad.append(f"inspector {i}: incomplete"); continue
        if bool(stop) == (who == "us") or stop and STEPS[i]["check"]["kind"] == "record": bad.append(f"inspector {i}: a stop needs an outsider and a hold")
        bad += [f"inspector {i}: {h} can hide it before it was seen" for h in hide if h not in STEPS or i not in after(h)]
    bad += [f"{s['id']}: empty note on the missing drawing" for s in P["steps"] if "undrawn" in s and not s["undrawn"]]
    try: order()                                                           # an order exists: nothing waits for itself
    except ValueError as e: bad.append(str(e))
    return bad

def after(step):
    """All steps that are finished before this one can start."""
    seen, todo = set(), [step]
    while todo:
        for n in STEPS[todo.pop()]["needs"]:
            if n in STEPS and n not in seen: seen.add(n); todo.append(n)
    return seen

def look(i):
    """The inspector's point of a step, in words."""
    stop, what, hide, who = P["inspector"][i]
    return (f"**STOP {stop}**, {P['trades'][who]['name'].lower()}" if stop else "Our own photograph or film"), what, ", ".join(hide)

def order():
    todo = {s["id"]: [n for n in s["needs"] if n in STEPS] for s in steps()}; out = []
    while todo:
        ready = [i for i, n in todo.items() if all(x in out for x in n)]
        if not ready: raise ValueError("steps wait for each other: " + ", ".join(todo))
        out.append(ready[0]); del todo[ready[0]]
    return out

def split(s):
    """Hours of the builders and of paid people for one step, [low, likely, high]."""
    lic = set(s.get("licensed") or []); h = s["hours"]
    if "welder" in lic: return [0, 0, 0], h
    pro = s.get("pro") or [0, 0, 0]
    return ([max(0, a - b) for a, b in zip(h, pro)] if lic & HANDS else h), pro

def total(module=None):
    x = [split(s) for s in steps(module)]
    return tuple([round(sum(a[k][i] for a in x)) for i in range(3)] for k in (0, 1))

def calendar(case=1):
    """List schedule: two builders, paid people come when needed, waiting days keep the next step back but not the crew. Returns working days, start and end of each step."""
    S = {s["id"]: s for s in steps()}; tail = {}
    dur = lambda s: s["hours"][case] / s["people"] / DAY_H; wait = lambda s: s.get("wait", 0) * WEEK_D / 7
    for i in reversed(order()):
        tail[i] = dur(S[i]) + wait(S[i]) + max([tail[j] for j in S if i in S[j]["needs"]] or [0])
    free = [0.0] * CREW; end, rows, todo = {}, {}, set(S)
    while todo:
        can = [i for i in todo if all(n in end for n in S[i]["needs"] if n in S)]
        at = {i: max([end[n] for n in S[i]["needs"] if n in S] or [0]) for i in can}
        need = lambda i: min(CREW, S[i]["people"])
        start = {i: max(at[i], sorted(free)[need(i) - 1]) for i in can}
        i = min(can, key=lambda k: (round(start[k], 6), -tail[k], k)); st = start[i]; fin = st + dur(S[i])
        for _ in range(need(i)): free.remove(min(free))
        free += [fin] * need(i); end[i] = fin + wait(S[i]); rows[i] = (st, fin); todo.remove(i)
    last = max(rows[i][1] for i in rows)
    return max(last, rows["R8"][1]), rows, max(tail.values())

def helpers():
    """Hours of the third and fourth person, inside the builders' own hours, and the days on which they must come. Likely values."""
    S = [s for s in steps() if s["people"] > CREW]
    return round(sum(s["hours"][1] * (s["people"] - CREW) / s["people"] for s in S)), round(sum(s["hours"][1] / s["people"] / DAY_H for s in S))

def months(days): return days / WEEK_D / 52 * 12

def hall(cal): return months(cal[0] - cal[1]["P3"][0])                       # the hall is rented from step P3 on

def bom():
    """US dollar prices of the parts list by group letter. E-04 is the second choice for E-03, W-09 and W-10 are stock tanks that do not fit: left out. The diesel heater and its cans (C-03, C-07) are out, the battery (E-01) has its own cost line. Both climate units are the ACiQ now: C-02 counts twice, C-01 not."""
    d = {}
    for r in csv.DictReader(open(ROOT / "bom/parts.csv", encoding="utf-8")):
        if r["price"] and r["currency"] == "USD" and r["id"] not in ("E-04", "W-09", "W-10", "C-03", "C-07", "E-01", "C-01"): d[r["id"][0]] = d.get(r["id"][0], 0) + float(r["price"]) * float(r["quantity"]) * (2 if r["id"] == "C-02" else 1)
    return d

def lines():
    b = bom(); out = []
    for l in C["lines"]:
        if "from_bom" in l: v = [sum(b[g] for g in l["from_bom"] if g in b) * f for f in l["factor"]]
        elif l.get("panels"): v = [area() * FT2 * p for p in C["panel_price_ft2"]["value"]]
        elif l.get("glass"): v = [BODY["glass"] * FT2 * p for p in C["glass_price_ft2"]["value"]]
        else: v = l["usd"]
        out.append((l["name"], l["module"], v, l["label"], l["basis"]))
    return out

def paid():
    """Paid hours and dollars by trade, [low, likely, high]. A step with two trades is shared equally."""
    d = {}
    for s in steps():
        lic = [RATE.get(x, "other") for x in s.get("licensed") or []]; h = split(s)[1]
        for x in lic:
            v = d.setdefault(x, [0, 0, 0])
            for i in range(3): v[i] += h[i] / len(lic)
    return d

def triangle(u, v):
    lo, m, hi = v
    if hi <= lo: return np.full_like(u, lo)
    c = (m - lo) / (hi - lo)
    return np.where(u < c, lo + np.sqrt(u * (hi - lo) * (m - lo)), hi - np.sqrt((1 - u) * (hi - lo) * (hi - m)))

def draws(n=40000, seed=7, rho=0.5, only=None):
    """Seeded draws of every bill, as (group, name) -> dollars. rho ties all lines together: whoever guessed one price too low probably guessed them all too low (ASSUMED)."""
    r = np.random.default_rng(seed); common = r.standard_normal(n); cdf = lambda z: 0.5 * (1 + np.vectorize(math.erf)(z / math.sqrt(2)))
    draw = lambda v: triangle(cdf(math.sqrt(rho) * common + math.sqrt(1 - rho) * r.standard_normal(n)), v)
    group = {l["name"]: l.get("group", "parts and materials") for l in C["lines"]}
    D = {(group[l[0]], l[0]): draw(l[2]) for l in lines() if only is None or l[1] == only}; parts = sum(D.values())
    D["shipping and tax", "Shipping and tax"] = parts * draw(C["shipping_tax"]["value"]); D["reserve", "Things forgotten so far"] = parts * draw(C["forgotten"]["value"])
    if only is None:
        for k, h in paid().items(): D["licensed trades" if k != "trailer_engineer" else "tests and reviews", f"Paid: {k.replace('_', ' ')}"] = draw(h) * draw(C["rates"][k]["rate"])
        w = C["workshop"]; D["hall rent", "Hall rent"] = draw([hall(calendar(i)) / 12 * w["area_ft2"] for i in range(3)]) * draw(w["per_ft2_year"])
    D["builders", "Builders' own hours, if paid"] = draw(total(only)[0]) * draw(C["rates"]["own"]["rate"])
    return D

def cost(only=None, **k):
    D = draws(only=only, **k); has = lambda *g: sum((v for (a, _), v in D.items() if a in g), 0.0)
    out = {"parts": sum(v for (a, b), v in D.items() if b in {l["name"] for l in C["lines"]}), "shipping, tax, forgotten things": has("shipping and tax", "reserve")}
    if only is None: out |= {"paid professionals": sum(v for (_, b), v in D.items() if b.startswith("Paid: ")), "workshop rent": has("hall rent")}
    out["all bills"] = sum(out.values()); out["builders' own hours, if they were paid"] = has("builders")
    return {k: [int(round(x, -2)) for x in np.percentile(v, [10, 50, 90])] for k, v in out.items()}

GROUPS = ["parts and materials", "chassis", "tools and jigs", "tests and reviews", "licensed trades", "hall rent", "shipping and tax", "reserve", "builders"]
def share():
    """The total taken apart. Middles of parts do not add up to the middle of the sum, so each amount is the average over the draws whose total lies in the middle tenth."""
    D = draws(); G = {g: sum(v for (a, _), v in D.items() if a == g) for g in GROUPS}; own = sum(v for g, v in G.items() if g != "builders"); full = own + G["builders"]
    near = lambda t: (t > np.percentile(t, 45)) & (t < np.percentile(t, 55)); p = lambda v: [int(round(x, -2)) for x in np.percentile(v, [10, 50, 90])]
    amount = lambda t: {g: int(round(float(G[g][near(t)].mean()), -2)) for g in GROUPS}
    swing = sorted(((b, int(round(float(np.percentile(v, 90) - np.percentile(v, 10)), -2))) for (g, b), v in D.items() if g != "builders"), key=lambda x: -x[1])[:5]
    return dict(owners=amount(own) | {"builders": 0}, paid=amount(full), owners_total=p(own), paid_total=p(full), no_hall=p(own - G["hall rent"]), guesses=swing)

def home_panels():
    """Buying flat panels against gluing them at home, likely values and ranges."""
    h = C["panels_at_home"]; w, f = BODY["wall"], BODY["length"] * FLAT
    xps, pvc = (w + f) * 0.135, f * 0.12; skin = (w + f) * 2.0 + f * 5.4; glue = (w + f) * 4 * 0.3 + f * 2 * 0.3   # skins in m² mm; 0.3 kg/m² a face, two foam boards in walls and floor
    make = [h["table"][i] + xps * h["xps_m3"][i] + pvc * h["pvc_m3"][i] + skin * h["skin_m2_mm"][i] + glue * h["glue_kg"][i] for i in range(3)]
    return [area() * FT2 * p for p in C["panel_price_ft2"]["value"]], make, h["hours"]

def results():
    own, pro = total(); cal = [calendar(i) for i in range(3)]
    return dict(helpers=helpers(), own_hours=own, paid_hours=pro, working_days=[round(c[0]) for c in cal], months=[round(months(c[0]), 1) for c in cal], longest_chain_days=round(cal[1][2]),
                modules={m: dict(own=total(m)[0], paid=total(m)[1]) for m in ("house", "garden", "dosing", "controls")}, cost=cost(), share=share(), panel_area_m2=round(area(), 1),
                panels=[[int(round(x, -2)) for x in v] for v in home_panels()[:2]], lines=[[l[0], l[1], [int(round(x, -2)) for x in l[2]], l[3]] for l in lines()],
                alone={m: cost(only=m) for m in ("garden", "dosing", "controls")})

money = lambda v: f"${v:,.0f}"
span = lambda v: f"{money(v[1])} ({money(v[0])} to {money(v[2])})"
hrs = lambda v: f"{v[1]:,.0f} ({v[0]:,.0f} to {v[2]:,.0f})"

def tables(R):
    o = ["# Tables of the build plan", "", "Made by `python manufacturing/plan.py` from `plan.yaml` and `cost.yaml`. Edit those two only. **DRAFT, FOR READING ONLY. BUILDING FROM THIS IS FORBIDDEN.** For the shorter gooseneck. Hours ASSUMED, sums CALCULATED.", "",
         "## Hours and calendar", "", "| | Likely (low to high) |", "| --- | --- |",
         f"| Builders' own hours | {hrs(R['own_hours'])} |", f"| Of these, hours of a third and fourth person, likely | {R['helpers'][0]} on about {R['helpers'][1]} days |", f"| Paid professionals' hours | {hrs(R['paid_hours'])} |",
         f"| Calendar, two builders, five days a week, months | {R['months'][1]} ({R['months'][0]} to {R['months'][2]}) |", "",
         "| Module, builders' own hours | Likely (low to high) |", "| --- | --- |"]
    o += [f"| {m} | {hrs(v['own'])} |" for m, v in R["modules"].items()]
    label = {"builders": "building work without a licence", "tests and reviews": "tests, inspections and engineers' reviews", "reserve": "reserve for forgotten things"}; S = R["share"]
    o += ["", "## Where the money goes, US dollars", "", "Each amount is the average over the draws near the middle total, so the columns add up.", "", "| | Two owners do all work that needs no licence | Everybody is paid |", "| --- | --- | --- |"]
    o += [f"| {label.get(k, k)} | {money(S['owners'][k])} | {money(S['paid'][k])} |" for k in GROUPS]
    o += [f"| **total, middle and range** | {span(S['owners_total'])} | {span(S['paid_total'])} |", f"| two owners with a hall of their own | {span(S['no_hall'])} |  |", "",
          "Largest guesses, by how far each alone moves the bills between its low and high end (8 of 10 draws): " + "; ".join(f"{a} {money(v)}" for a, v in S["guesses"]) + "."]
    o += ["", "## Cost, US dollars", "", "Middle value, and the range that holds 8 of 10 draws.", "", "| | |", "| --- | --- |"]
    o += [f"| {k if k != 'all bills' else '**All bills**'} | {span(v)} |" for k, v in R["cost"].items()]
    o += ["", "| One module alone, parts with shipping and forgotten things | |", "| --- | --- |"] + [f"| {m} | {span(v['all bills'])} |" for m, v in R["alone"].items()]
    o += ["", "### Every cost line", "", "Likely (low to high), before shipping and tax.", "", "| Line | Module | Dollars | Label | Basis |", "| --- | --- | --- | --- | --- |"]
    o += [f"| {x[0]} | {x[1]} | {span(x[2])} | {x[3]} | {l[4]} |" for x, l in zip(R["lines"], lines())]
    o += ["", "| Rate per hour | | Label | Basis |", "| --- | --- | --- | --- |"] + [f"| {k.replace('_', ' ')} | {span(v['rate'])} | {v['label']} | {v['basis']} |" for k, v in C["rates"].items()]
    o += ["", "## Every inspection point", "", "Hold: work stops until someone other than the worker signs. Witness: an outside inspector should see it before it is covered. Record: write it down.", "", "| Step | Kind | What | Limit | Source |", "| --- | --- | --- | --- | --- |"]
    o += [f"| {s['id']} | {s['check']['kind']} | {s['check']['what']} | {s['check']['limit']} | {s['check']['source']} |" for s in P["steps"]]
    o += ["", "## What must be seen before it is covered", "", "From the [list before the build](../reports/gate-3/before-the-build.md). The chosen inspector's own list replaces it; nobody was asked. Doing all of it does not make the house certified, safe or road legal.", "", "| Step | Who looks | What must be open to see | Hidden by step |", "| --- | --- | --- | --- |"]
    o += [f"| {i} | " + " | ".join(look(i)) + " |" for i in STEPS if i in P["inspector"]]
    o += ["", "## Steps whose drawing is still to come", "", "No drawing of the whole house is released, so no step may be built. In these steps something has not even been drawn, or only in a study's sketch.", "", "| Step | Title | What is missing |", "| --- | --- | --- |"]
    o += [f"| {s['id']} | {s['title']} | {s['undrawn']} |" for s in P["steps"] if s.get("undrawn")]
    o += ["", "## Every step", "", "Skill: 1 careful beginner, 2 experienced hobby builder, 3 trade level. Own and paid hours are the likely ones.", "", "| Step | Title | After | People | Skill | Own hours | Paid hours | Licensed |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    o += [f"| {s['id']} | {s['title']} | {', '.join(s['needs']) or 'none'} | {s['people']} | {s['skill']} | {split(s)[0][1]} | {split(s)[1][1]} | {', '.join(P['trades'][x]['name'] for x in s.get('licensed') or []) or 'no'} |" for s in P["steps"]]
    o += ["", "## Jigs", "", "| Jig | What it does | How good it must be |", "| --- | --- | --- |"] + [f"| {k}. {j['name']} | {j['does']} | {j['good']} |" for k, j in P["jigs"].items()]
    return "\n".join(o) + "\n"

WARN = ">!! **DRAFT, FOR READING ONLY. BUILDING FROM THIS IS FORBIDDEN.** This house exists only on paper. Released drawings, a reading by licensed people, building and testing are all still to come."
SKILL = {1: "careful beginner", 2: "experienced hobby builder", 3: "trade level"}

def guide():
    """All generated files of the guide, path -> text. Pages written by hand stay as they are."""
    F = {}; tool = lambda k: P["tools"][k]
    for pid, pg in PAGE.items():
        S = [s for s in P["steps"] if s["page"] == pid]; libs = {}
        o = [f"# {pg['title']}", "", WARN, "", pg["intro"], "", "{{BOM}}", ""]
        for s in S:
            o += [f"## {s['id']}. {s['title']} {{pagestep}}", ""]
            o += [f"**Time:** {s['hours'][1]} person-hours ({s['hours'][0]} to {s['hours'][2]}), a guess. **People:** {s['people']}. **Skill:** {SKILL[s['skill']]}." + (f" **Then wait** {s['wait']} days." if s.get("wait") else ""),
                  "", f"**First finish:** {', '.join(s['needs']) or 'nothing'}.", ""]
            if s.get("licensed"): o += [">! **Licensed person:** " + "; ".join(f"{P['trades'][x]['name'].lower()}" for x in s["licensed"]) + ". See [who must do what](licensed.md).", ""]
            o += [">!! " + ". ".join(x.replace("**", "") for x in s["hazards"]) + ".", ""]
            for k in s.get("parts") or []:
                p = PARTS[k]; libs[p["name"]] = f"Parts.yaml#{k}"; q = f"{{Qty: {p['qty']}}}" if "qty" in p else "{Qty: Some}"; o.append(f"* [{p['name']}]{q}")
            for k in s["tools"]: n = tool(k); libs[n] = f"Tools.yaml#{k}"; o.append(f"* [{n}]{{Qty: 1, Cat: tool}}")
            for k in s.get("jigs") or []: n = P["jigs"][k]["name"]; libs[n] = f"Tools.yaml#{k}"; o.append(f"* [{n}]{{Qty: 1, Cat: tool}}")
            o += [""] + [f"{i}. {x}" for i, x in enumerate(s["do"], 1)] + [""]
            if s.get("undrawn"): o += [">! **STILL TO BE DRAWN:** " + s["undrawn"] + ".", ""]
            if s.get("note"): o += [">i " + s["note"], ""]
            c = s["check"]; o += [f"**{c['kind'].capitalize()} point:** {c['what']}. **Limit:** {c['limit']}. (Source: {c['source']})", ""]
            if s["id"] in P["inspector"]: a, b, h = look(s["id"]); o += [f"**Before it is covered:** {a}. {b}. Hidden by {h}.", ""]
        o += [""] + [f"[{n}]: {t}" for n, t in libs.items()]
        F[f"{pid}.md"] = "\n".join(o) + "\n"
    q = lambda x: json.dumps(x, ensure_ascii=False)
    F["Parts.yaml"] = "# Made by manufacturing/plan.py\n" + "".join(f"{k}:\n    Name: {q(p['name'])}\n    Description: {q(p.get('note', 'No type chosen yet. See bom/parts.csv in the repository.'))}\n" for k, p in PARTS.items())
    F["Tools.yaml"] = "# Made by manufacturing/plan.py\n" + "".join(f"{k}:\n    Name: {q(tool(k))}\n    Description: \"Common shop tool. Any good make.\"\n" for k, v in P["tools"].items()) + "".join(f"{k}:\n    Name: {q(j['name'])}\n    Description: {q(j['does'] + '. How good: ' + j['good'] + '.')}\n" for k, j in P["jigs"].items())
    F["licensed.md"] = "\n".join(["# Who must do what", "", WARN, "", "Rules differ by state and country. What is marked UNREAD is still to be read. Where the law allows you to do it yourself, this plan still asks for the professional in the steps listed.", "", "| Who | Steps | Why | What the law says, as far as read |", "| --- | --- | --- | --- |"]
        + [f"| {v['name']} | {', '.join(s['id'] for s in P['steps'] if k in (s.get('licensed') or []))} | {v['why']}. | {v['law']} |" for k, v in P["trades"].items()]) + "\n"
    F["substitutes.md"] = "\n".join(["# Cheaper or easier parts, and what you lose", "", WARN, "", "Each change alters weight, warmth or safety. Do the sums again before you use one. Unless a study is named, these are judgments. They are still to be tried.", "", "| Special part | Instead | What you lose |", "| --- | --- | --- |"] + [f"| {a} | {b} | {c} |" for a, b, c in SUBS]
        + ["", "**Replacing these is forbidden:** alarms, relief valves, ground-fault protection, the battery's own protection, the breakaway switch, escape windows and brakes. For these there is only the same kind of part with the same rating."]) + "\n"
    F["blockers.md"] = "\n".join(["# What stops a build today", "", WARN, "", "Every line needs a written answer first.", "", "| What | Where it is written | Who closes it | Closed before step |", "| --- | --- | --- | --- |"] + [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in P["blockers"]]) + "\n"
    return F

if __name__ == "__main__":
    bad = check(); [print("FAIL", x) for x in bad]
    if bad: sys.exit(1)
    R = results(); files = {HERE / "results.md": tables(R), HERE / "results.json": json.dumps(R, indent=1) + "\n", **{GUIDE / k: v for k, v in guide().items()}}
    if "--check" in sys.argv:
        old = [str(f.relative_to(ROOT)) for f, t in files.items() if not f.exists() or f.read_text(encoding="utf-8") != t]
        print("out of date: " + ", ".join(old) if old else f"build plan: {len(STEPS)} steps, all links good, {len(files)} files up to date"); sys.exit(bool(old))
    for f, t in files.items(): f.parent.mkdir(parents=True, exist_ok=True); f.write_text(t, encoding="utf-8", newline="\n")
    print("own", R["own_hours"], "paid", R["paid_hours"], "months", R["months"], "bills", R["cost"]["all bills"])
    print(f"{len(STEPS)} steps, {len(files)} files written")
