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
TRAILERS = {"gooseneck": "shorter gooseneck", "bumper": "8.0 m bumper-pull"}
HANDS = {"electrician", "plumber", "refrigeration", "welder", "burner"}      # these do the work themselves; the others read, look and sign on top of the builder's hours
RATE = {"electrician": "electrician", "plumber": "plumber", "welder": "welder", "trailer_engineer": "trailer_engineer", "structural_engineer": "trailer_engineer", "fire_engineer": "trailer_engineer"}
CREW, DAY_H, WEEK_D = 2, 6.0, 5                                             # ASSUMED: two builders, 6 useful hours a day, 5 days a week
FT2 = 10.7639
# outside sizes in metres, from the body lengths and room height in params and the short-gooseneck study. Gross: openings are cut out of whole panels
BODY = {"bumper": dict(length=8.0, wall=2 * 8.0 * 2.44 + 2 * 2.15 * 2.44, glass=7.41 + 2.0),
        "gooseneck": dict(length=7.4, wall=2 * 4.95 * 2.44 + 2 * 2.45 * 1.40 + 2.15 * (2.44 + 1.40 + 1.04), glass=6.68 + 2.0)}
FLAT = 2.42
area = lambda t: BODY[t]["wall"] + 2 * BODY[t]["length"] * FLAT

def steps(trailer=None, module=None):
    return [s for s in P["steps"] if s.get("trailer", trailer) == trailer or trailer is None or "trailer" not in s
            if module is None or PAGE[s["page"]]["module"] == module]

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
    for t in TRAILERS:                                                     # an order exists: nothing waits for itself
        try: order(t)
        except ValueError as e: bad.append(f"{t}: {e}")
    return bad

def order(trailer):
    todo = {s["id"]: [n for n in s["needs"] if n in {x["id"] for x in steps(trailer)}] for s in steps(trailer)}; out = []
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

def total(trailer, module=None):
    x = [split(s) for s in steps(trailer, module)]
    return tuple([round(sum(a[k][i] for a in x)) for i in range(3)] for k in (0, 1))

def calendar(trailer, case=1):
    """List schedule: two builders, paid people come when needed, waiting days keep the next step back but not the crew. Returns working days, start and end of each step."""
    S = {s["id"]: s for s in steps(trailer)}; tail = {}
    dur = lambda s: s["hours"][case] / s["people"] / DAY_H; wait = lambda s: s.get("wait", 0) * WEEK_D / 7
    for i in reversed(order(trailer)):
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

def helpers(trailer):
    """Hours of the third and fourth person, inside the builders' own hours, and the days on which they must come. Likely values."""
    S = [s for s in steps(trailer) if s["people"] > CREW]
    return round(sum(s["hours"][1] * (s["people"] - CREW) / s["people"] for s in S)), round(sum(s["hours"][1] / s["people"] / DAY_H for s in S))

def months(days): return days / WEEK_D / 52 * 12

def hall(cal): return months(cal[0] - cal[1]["P3"][0])                       # the hall is rented from step P3 on

def bom():
    """US dollar prices of the parts list by group letter. E-04 is the second choice for E-03, W-09 and W-10 are stock tanks that do not fit: left out."""
    d = {}
    for r in csv.DictReader(open(ROOT / "bom/parts.csv", encoding="utf-8")):
        if r["price"] and r["currency"] == "USD" and r["id"] not in ("E-04", "W-09", "W-10"): d[r["id"][0]] = d.get(r["id"][0], 0) + float(r["price"]) * float(r["quantity"])
    return d

def lines(trailer):
    b = bom(); out = []
    for l in C["lines"]:
        if "from_bom" in l: v = [sum(b[g] for g in l["from_bom"] if g in b) * f for f in l["factor"]]
        elif l.get("panels"): v = [area(trailer) * FT2 * p for p in C["panel_price_ft2"]["value"]]
        elif l.get("glass"): v = [BODY[trailer]["glass"] * FT2 * p for p in C["glass_price_ft2"]["value"]]
        else: v = l.get("usd") or l[trailer]
        out.append((l["name"], l["module"], v, l["label"], l["basis"]))
    return out

def paid(trailer):
    """Paid hours and dollars by trade, [low, likely, high]. A step with two trades is shared equally."""
    d = {}
    for s in steps(trailer):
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

def draws(trailer, n=40000, seed=7, rho=0.5, only=None):
    """Seeded draws of every bill, as (group, name) -> dollars. rho ties all lines together: whoever guessed one price too low probably guessed them all too low (ASSUMED)."""
    r = np.random.default_rng(seed); common = r.standard_normal(n); cdf = lambda z: 0.5 * (1 + np.vectorize(math.erf)(z / math.sqrt(2)))
    draw = lambda v: triangle(cdf(math.sqrt(rho) * common + math.sqrt(1 - rho) * r.standard_normal(n)), v)
    group = {l["name"]: l.get("group", "parts and materials") for l in C["lines"]}
    D = {(group[l[0]], l[0]): draw(l[2]) for l in lines(trailer) if only is None or l[1] == only}; parts = sum(D.values())
    D["shipping and tax", "Shipping and tax"] = parts * draw(C["shipping_tax"]["value"]); D["reserve", "Things forgotten so far"] = parts * draw(C["forgotten"]["value"])
    if only is None:
        for k, h in paid(trailer).items(): D["licensed trades" if k != "trailer_engineer" else "tests and reviews", f"Paid: {k.replace('_', ' ')}"] = draw(h) * draw(C["rates"][k]["rate"])
        w = C["workshop"]; D["hall rent", "Hall rent"] = draw([hall(calendar(trailer, i)) / 12 * w["area_ft2"] for i in range(3)]) * draw(w["per_ft2_year"])
    D["builders", "Builders' own hours, if paid"] = draw(total(trailer, only)[0]) * draw(C["rates"]["own"]["rate"])
    return D

def cost(trailer, only=None, **k):
    D = draws(trailer, only=only, **k); has = lambda *g: sum((v for (a, _), v in D.items() if a in g), 0.0)
    out = {"parts": sum(v for (a, b), v in D.items() if b in {l["name"] for l in C["lines"]}), "shipping, tax, forgotten things": has("shipping and tax", "reserve")}
    if only is None: out |= {"paid professionals": sum(v for (_, b), v in D.items() if b.startswith("Paid: ")), "workshop rent": has("hall rent")}
    out["all bills"] = sum(out.values()); out["builders' own hours, if they were paid"] = has("builders")
    return {k: [int(round(x, -2)) for x in np.percentile(v, [10, 50, 90])] for k, v in out.items()}

GROUPS = ["parts and materials", "chassis", "tools and jigs", "tests and reviews", "licensed trades", "hall rent", "shipping and tax", "reserve", "builders"]
def share(trailer):
    """The total taken apart. Middles of parts do not add up to the middle of the sum, so each amount is the average over the draws whose total lies in the middle tenth."""
    D = draws(trailer); G = {g: sum(v for (a, _), v in D.items() if a == g) for g in GROUPS}; own = sum(v for g, v in G.items() if g != "builders"); full = own + G["builders"]
    near = lambda t: (t > np.percentile(t, 45)) & (t < np.percentile(t, 55)); p = lambda v: [int(round(x, -2)) for x in np.percentile(v, [10, 50, 90])]
    amount = lambda t: {g: int(round(float(G[g][near(t)].mean()), -2)) for g in GROUPS}
    swing = sorted(((b, int(round(float(np.percentile(v, 90) - np.percentile(v, 10)), -2))) for (g, b), v in D.items() if g != "builders"), key=lambda x: -x[1])[:5]
    return dict(owners=amount(own) | {"builders": 0}, paid=amount(full), owners_total=p(own), paid_total=p(full), no_hall=p(own - G["hall rent"]), guesses=swing)

def home_panels(trailer):
    """Buying flat panels against gluing them at home, likely values and ranges."""
    h = C["panels_at_home"]; w, f = BODY[trailer]["wall"], BODY[trailer]["length"] * FLAT
    xps, pvc = (w + f) * 0.135, f * 0.12; skin = (w + f) * 2.0 + f * 5.4; glue = (w + f) * 4 * 0.3 + f * 2 * 0.3   # skins in m² mm; 0.3 kg/m² a face, two foam boards in walls and floor
    make = [h["table"][i] + xps * h["xps_m3"][i] + pvc * h["pvc_m3"][i] + skin * h["skin_m2_mm"][i] + glue * h["glue_kg"][i] for i in range(3)]
    return [area(trailer) * FT2 * p for p in C["panel_price_ft2"]["value"]], make, h["hours"]

def results():
    R = {}
    for t in TRAILERS:
        own, pro = total(t); cal = [calendar(t, i) for i in range(3)]
        R[t] = dict(helpers=helpers(t), own_hours=own, paid_hours=pro, working_days=[round(c[0]) for c in cal], months=[round(months(c[0]), 1) for c in cal], longest_chain_days=round(cal[1][2]),
                    modules={m: dict(own=total(t, m)[0], paid=total(t, m)[1]) for m in ("house", "garden", "dosing", "controls")}, cost=cost(t), share=share(t), panel_area_m2=round(area(t), 1),
                    panels=[[int(round(x, -2)) for x in v] for v in home_panels(t)[:2]],
                    lines=[[l[0], l[1], [int(round(x, -2)) for x in l[2]], l[3]] for l in lines(t)])
    R["alone"] = {m: cost("bumper", only=m) for m in ("garden", "dosing", "controls")}
    return R

money = lambda v: f"${v:,.0f}"
span = lambda v: f"{money(v[1])} ({money(v[0])} to {money(v[2])})"
hrs = lambda v: f"{v[1]:,.0f} ({v[0]:,.0f} to {v[2]:,.0f})"

def tables(R):
    g, b = R["gooseneck"], R["bumper"]; o = ["# Tables of the build plan", "", "Made by `python manufacturing/plan.py` from `plan.yaml` and `cost.yaml`. Do not edit by hand. **DO NOT BUILD FROM THIS.** Hours ASSUMED, sums CALCULATED.", "",
         "## Hours and calendar", "", "| | Shorter gooseneck | 8.0 m bumper-pull |", "| --- | --- | --- |",
         f"| Builders' own hours | {hrs(g['own_hours'])} | {hrs(b['own_hours'])} |", f"| Of these, hours of a third and fourth person, likely | {g['helpers'][0]} on about {g['helpers'][1]} days | {b['helpers'][0]} on about {b['helpers'][1]} days |", f"| Paid professionals' hours | {hrs(g['paid_hours'])} | {hrs(b['paid_hours'])} |",
         f"| Calendar, two builders, five days a week, months | {g['months'][1]} ({g['months'][0]} to {g['months'][2]}) | {b['months'][1]} ({b['months'][0]} to {b['months'][2]}) |", "",
         "| Module, builders' own hours | Shorter gooseneck | 8.0 m bumper-pull |", "| --- | --- | --- |"]
    o += [f"| {m} | {hrs(g['modules'][m]['own'])} | {hrs(b['modules'][m]['own'])} |" for m in g["modules"]]
    label = {"builders": "building work without a licence", "tests and reviews": "tests, inspections and engineers' reviews", "reserve": "reserve for forgotten things"}
    o += ["", "## Where the money goes, US dollars", "", "Each amount is the average over the draws near the middle total, so the columns add up.", "", "| | Gooseneck, two owners do all work that needs no licence | Gooseneck, everybody is paid | Bumper-pull, two owners | Bumper-pull, everybody is paid |", "| --- | --- | --- | --- | --- |"]
    o += [f"| {label.get(k, k)} | " + " | ".join(money(x["share"][c][k]) for x in (g, b) for c in ("owners", "paid")) + " |" for k in GROUPS]
    o += ["| **total, middle and range** | " + " | ".join(span(x["share"][c]) for x in (g, b) for c in ("owners_total", "paid_total")) + " |", "| two owners with a hall of their own | " + " |  | ".join(span(x["share"]["no_hall"]) for x in (g, b)) + " |  |", "",
          "Largest guesses, by how far each alone moves the bills between its low and high end (8 of 10 draws): " + "; ".join(f"{a} {money(v)}" for a, v in b["share"]["guesses"]) + " (bumper-pull)."]
    o += ["", "## Cost, US dollars", "", "Middle value, and the range that holds 8 of 10 draws.", "", "| | Shorter gooseneck | 8.0 m bumper-pull |", "| --- | --- | --- |"]
    o += [f"| {k if k != 'all bills' else '**All bills**'} | {span(g['cost'][k])} | {span(b['cost'][k])} |" for k in g["cost"]]
    o += ["", "| One module alone, parts with shipping and forgotten things | |", "| --- | --- |"] + [f"| {m} | {span(v['all bills'])} |" for m, v in R["alone"].items()]
    o += ["", "### Every cost line", "", "Likely (low to high), before shipping and tax.", "", "| Line | Module | Shorter gooseneck | 8.0 m bumper-pull | Label | Basis |", "| --- | --- | --- | --- | --- | --- |"]
    o += [f"| {x[0]} | {x[1]} | {span(x[2])} | {span(y[2]) if x[2] != y[2] else 'same'} | {x[3]} | {l[4]} |" for x, y, l in zip(g["lines"], b["lines"], lines("gooseneck"))]
    o += ["", "| Rate per hour | | Label | Basis |", "| --- | --- | --- | --- |"] + [f"| {k.replace('_', ' ')} | {span(v['rate'])} | {v['label']} | {v['basis']} |" for k, v in C["rates"].items()]
    o += ["", "## Every inspection point", "", "Hold: work stops until someone other than the worker signs. Witness: an outside inspector should see it before it is covered. Record: write it down.", "", "| Step | Kind | What | Limit | Source |", "| --- | --- | --- | --- | --- |"]
    o += [f"| {s['id']} | {s['check']['kind']} | {s['check']['what']} | {s['check']['limit']} | {s['check']['source']} |" for s in P["steps"]]
    o += ["", "## Every step", "", "Skill: 1 careful beginner, 2 experienced hobby builder, 3 trade level. Own and paid hours are the likely ones.", "", "| Step | Title | Trailer | After | People | Skill | Own hours | Paid hours | Licensed |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    o += [f"| {s['id']} | {s['title']} | {TRAILERS.get(s.get('trailer'), 'both')} | {', '.join(s['needs']) or 'none'} | {s['people']} | {s['skill']} | {split(s)[0][1]} | {split(s)[1][1]} | {', '.join(P['trades'][x]['name'] for x in s.get('licensed') or []) or 'no'} |" for s in P["steps"]]
    o += ["", "## Jigs", "", "| Jig | What it does | How good it must be | Trailer |", "| --- | --- | --- | --- |"] + [f"| {k}. {j['name']} | {j['does']} | {j['good']} | {TRAILERS.get(j.get('trailer'), 'both')} |" for k, j in P["jigs"].items()]
    return "\n".join(o) + "\n"

WARN = ">!! **DO NOT BUILD FROM THIS.** This house exists only on paper. No drawing is released, no licensed person has read it, and nothing here has been built or tested."
SKILL = {1: "careful beginner", 2: "experienced hobby builder", 3: "trade level"}

def guide():
    """All generated files of the guide, path -> text. Pages written by hand stay as they are."""
    F = {}; tool = lambda k: P["tools"][k]
    for pid, pg in PAGE.items():
        S = [s for s in P["steps"] if s["page"] == pid]; libs = {}
        o = [f"# {pg['title']}", "", WARN, "", pg["intro"], "", "{{BOM}}", ""]
        for s in S:
            only = f" (only the {TRAILERS[s['trailer']]})" if "trailer" in s else ""
            o += [f"## {s['id']}. {s['title']}{only} {{pagestep}}", ""]
            o += [f"**Time:** {s['hours'][1]} person-hours ({s['hours'][0]} to {s['hours'][2]}), a guess. **People:** {s['people']}. **Skill:** {SKILL[s['skill']]}." + (f" **Then wait** {s['wait']} days." if s.get("wait") else ""),
                  "", f"**First finish:** {', '.join(s['needs']) or 'nothing'}.", ""]
            if s.get("licensed"): o += [">! **Licensed person:** " + "; ".join(f"{P['trades'][x]['name'].lower()}" for x in s["licensed"]) + ". See [who must do what](licensed.md).", ""]
            o += [">!! " + ". ".join(x.replace("**", "") for x in s["hazards"]) + ".", ""]
            for k in s.get("parts") or []:
                p = PARTS[k]; libs[p["name"]] = f"Parts.yaml#{k}"; q = f"{{Qty: {p['qty']}}}" if "qty" in p else "{Qty: Some}"; o.append(f"* [{p['name']}]{q}")
            for k in s["tools"]: n = tool(k); libs[n] = f"Tools.yaml#{k}"; o.append(f"* [{n}]{{Qty: 1, Cat: tool}}")
            for k in s.get("jigs") or []: n = P["jigs"][k]["name"]; libs[n] = f"Tools.yaml#{k}"; o.append(f"* [{n}]{{Qty: 1, Cat: tool}}")
            o += [""] + [f"{i}. {x}" for i, x in enumerate(s["do"], 1)] + [""]
            if s.get("diff"): o += [">i **The two trailers differ.** " + s["diff"], ""]
            c = s["check"]; o += [f"**{c['kind'].capitalize()} point:** {c['what']}. **Limit:** {c['limit']}. (Source: {c['source']})", ""]
        o += [""] + [f"[{n}]: {t}" for n, t in libs.items()]
        F[f"{pid}.md"] = "\n".join(o) + "\n"
    q = lambda x: json.dumps(x, ensure_ascii=False)
    F["Parts.yaml"] = "# Made by manufacturing/plan.py\n" + "".join(f"{k}:\n    Name: {q(p['name'])}\n    Description: {q(p.get('note', 'No type chosen yet. See bom/parts.csv in the repository.'))}\n" for k, p in PARTS.items())
    F["Tools.yaml"] = "# Made by manufacturing/plan.py\n" + "".join(f"{k}:\n    Name: {q(tool(k))}\n    Description: \"Common shop tool. Any good make.\"\n" for k, v in P["tools"].items()) + "".join(f"{k}:\n    Name: {q(j['name'])}\n    Description: {q(j['does'] + '. How good: ' + j['good'] + '.')}\n" for k, j in P["jigs"].items())
    F["licensed.md"] = "\n".join(["# Who must do what", "", WARN, "", "Rules differ by state and country. What is marked UNREAD was not read. Where the law allows you to do it yourself, this plan still asks for the professional in the steps listed.", "", "| Who | Steps | Why | What the law says, as far as read |", "| --- | --- | --- | --- |"]
        + [f"| {v['name']} | {', '.join(s['id'] for s in P['steps'] if k in (s.get('licensed') or []))} | {v['why']}. | {v['law']} |" for k, v in P["trades"].items()]) + "\n"
    F["substitutes.md"] = "\n".join(["# Cheaper or easier parts, and what you lose", "", WARN, "", "Each change alters weight, warmth or safety. Do the sums again before you use one. Unless a study is named, these are judgments. Nobody has tried them.", "", "| Special part | Instead | What you lose |", "| --- | --- | --- |"] + [f"| {a} | {b} | {c} |" for a, b, c in SUBS]
        + ["", "**Never replace:** alarms, relief valves, ground-fault protection, the battery's own protection, the breakaway switch, escape windows and brakes. For these there is only the same kind of part with the same rating."]) + "\n"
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
    for t in TRAILERS: print(t, "own", R[t]["own_hours"], "paid", R[t]["paid_hours"], "months", R[t]["months"], "bills", R[t]["cost"]["all bills"])
    print(f"{len(STEPS)} steps, {len(files)} files written")
