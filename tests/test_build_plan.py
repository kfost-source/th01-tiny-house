# SPDX-License-Identifier: GPL-3.0-or-later
"""The build plan hangs together, keeps the order the studies ask for, and its pages are up to date. It cannot tell whether an hour or a price is right."""
import importlib.util, json, re
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parent.parent

def load(path):
    spec = importlib.util.spec_from_file_location(path.replace("/", "_"), ROOT / path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

plan, service, savings = load("manufacturing/plan.py"), load("sim/service/service.py"), load("manufacturing/savings.py")

def before(a, b):
    """True when b can start only after a."""
    ids = {s["id"]: s for s in plan.steps()}; seen, todo = set(), [b]
    while todo:
        for n in ids[todo.pop()]["needs"]:
            if n in ids and n not in seen: seen.add(n); todo.append(n)
    return a in seen

def test_no_loose_ends():
    assert plan.check() == []

def test_loops_and_typing_mistakes_are_found(monkeypatch):
    s = plan.STEPS["T1"]; monkeypatch.setitem(s, "needs", ["R8"]); assert any("wait for each other" in x for x in plan.check())
    monkeypatch.setitem(s, "needs", ["P5", "XX"]); assert any("unknown needs XX" in x for x in plan.check())

def test_order_of_the_studies():
    for a, b, why in [("P4", "S3", "test pieces before glue"), ("R1", "R2", "weigh before the axles"), ("R2", "R3", "hanger bolts before the boards"), ("R3", "E6", "tray before the packs"), ("E5", "E6", "tests before first power"),
                      ("W4", "I1", "pressure test before closing"), ("E1", "I1", "wires seen before closing"), ("C1", "I1", "ducts seen before closing"), ("K3", "I1", "sensors before closing"), ("E2", "E6", "battery box first"),
                      ("K4", "D4", "protections before chemicals"), ("W7", "D4", "chlorine out before acid in"), ("R4", "C4", "legs before sleeping"), ("R4", "K4", "legs before living in it"), ("I4", "C4", "alarms before sleeping"), ("E8", "W5", "a supply before the heater test"), ("E3", "E4", "red switch before its test"), ("K2", "I1", "protection wires before closing"), ("P4", "P6", "test pieces before the release"), ("P6", "P5", "release before ordering"), ("S12", "S7", "hold-down bars"), ("W7", "G6", "clean water before planting"), ("R6", "R7", "trials before the scale"), ("R7", "R8", "scale before towing"), ("I4", "R6", "alarms before trials"), ("R4", "R9", "legs and chocks before moving out"), ("R9", "E10", "outdoors before the sun"), ("R9", "R10", "outdoors before anchors"), ("R10", "C4", "anchors before sleeping"), ("G6", "R7", "plants aboard on the scale"),
                      ("E11", "I1", "high-voltage test before the linings"), ("C6", "I1", "refrigerant pipes tested before the linings"), ("E12", "I1", "roof entries before the linings"), ("E3", "I1", "power bay seen before the linings"), ("E11", "E8", "tested before any supply"),
                      *[(x, "E5", "fixed before the second high-voltage test") for x in ("I2", "I3", "W5", "W6", "G5", "D2", "C2")], ("E6", "R4", "battery up before the house comes down"), ("D5", "D4", "eye rinse before acid"),
                      ("R5", "E5", "nobody works on the lamps during the test"), ("E5", "C5", "high voltage before burnable gas"), ("K6", "C5", "alarms tried before burnable gas"), ("K6", "E6", "protections before the battery"),
                      ("R4", "E9", "house down before shore power"), ("E9", "R9", "shore power before the move"), ("E9", "E10", "shore before sun"), ("E11", "E4", "no panel on the roof in the first test"), ("W4", "E11", "water test before the voltage test"), ("I1", "E8", "no supply while linings are drilled")]:
        assert before(a, b), why

def test_calendar_keeps_order_and_crew():
    days, rows, _ = plan.calendar(); S = {s["id"]: s for s in plan.steps()}
    assert days == max(b for _, b in rows.values())
    for i, (a, b) in rows.items():
        for n in S[i]["needs"]:
            if n in S: assert a >= rows[n][1] - 1e-9
        assert sum(min(plan.CREW, S[j]["people"]) for j, (x, y) in rows.items() if x <= a + 1e-6 < y) <= plan.CREW

def test_only_the_chosen_trailer_is_left():
    assert {"T2G", "S8", "S11"} <= set(plan.STEPS) and "T2B" not in plan.STEPS
    made = [plan.HERE / x for x in ("results.md", "savings.md", "inspection.md", "README.md", "plan.yaml", "cost.yaml", "parts.yaml")] + list((ROOT / "docs/build-guide").glob("*.*"))
    for f in made: assert not re.search(r"bumper|tongue|two trailers", f.read_text(encoding="utf-8"), re.I), f.name

def test_open_work_is_not_dressed_up_as_an_instruction():
    """The neck joint, the legs, the hitch share and the battery box are still being designed."""
    N = plan.STEPS; assert "engineer still has to read it" in N["T3"]["note"] and "are forbidden until the joint is released" in N["T3"]["note"] and "open" in N["R1"]["note"] and "open" in N["R4"]["note"].lower()
    assert all("open" in N[i]["check"]["limit"].lower() for i in ("S11", "R4", "T3")) and any("neck and its joint to the aluminium rail" in b[0] for b in plan.P["blockers"])

def test_raised_floor_before_walls():
    assert before("S11", "S4") and before("S4", "S8") and before("S8", "S6")

def test_licensed_work_is_marked():
    lic = lambda i: set(plan.STEPS[i].get("licensed") or [])
    assert "refrigeration" in lic("C2") and "welder" in lic("T2G") and "trailer_engineer" in lic("R1") & lic("R2") & lic("R8")
    assert all("electrician" in lic(i) for i in ("E1", "E2", "E3", "E4", "E5", "E6", "E8", "E11", "E12", "K2"))

def test_cost_draw():
    c = plan.cost(n=4000); lo, mid, hi = c["all bills"]; likely = sum(l[2][1] for l in plan.lines())
    assert lo < mid < hi and c["parts"][0] < likely < c["parts"][2]
    assert plan.cost(n=4000) == c, "same seed, same answer"

def test_cost_split_adds_up():
    x = plan.share(); c = plan.cost()
    assert x["owners_total"] == c["all bills"] and x["owners"]["builders"] == 0
    for k in ("owners", "paid"): assert abs(sum(x[k].values()) - x[k + "_total"][1]) < 1500
    assert x["paid_total"][1] > x["owners_total"][1] > x["no_hall"][1] and len(x["guesses"]) == 5

def test_savings_page():
    D = savings.D; top = D["top"]; whole = {l["name"] for l in plan.C["lines"]}
    assert len(top) == 20 and len(D["ways"]) == 9 and all(x.get("line", x.get("of", "")) in whole | {""} for x in top)
    assert all("](http" in x["found"] or "bom/parts.csv" in x["found"] for x in top if x["kind"] != "guess")
    assert all(w["weight"] and w["safety"] and savings.saving(w) > 0 for w in D["ways"])
    split = sum(x["likely"] for x in top if x.get("of") == "Door, outside screens, gutters"); assert split == savings.LINES["Door, outside screens, gutters"]
    glass = sum(savings.likely(x) for x in top if "glass" in x); assert abs(glass - savings.LINES["Skylight"]) < 1
    assert sum(map(savings.likely, top)) < savings.parts_total()
    assert (savings.HERE / "savings.md").read_text(encoding="utf-8") == savings.page()

def test_service_verdicts():
    J = {j["id"]: j for j in service.D["jobs"]}
    assert len(J) == 20 and all(j["a_year"] >= service.D["jobs"][-1]["a_year"] for j in J.values())
    assert all(j.get("why") and j.get("fix") for j in J.values() if service.verdict(j) == "fails")
    assert service.verdict({"minutes": [1, 11, 12]}) == "fails" and service.verdict({"minutes": [1, 5, 11]}) == "not shown" and service.verdict({"minutes": [1, 5, 9]}) == "fits on paper"

def test_pages_say_do_not_build():
    for f in list((ROOT / "docs/build-guide").glob("*.md")) + [plan.HERE / "README.md"]:
        assert "BUILDING FROM THIS IS FORBIDDEN" in "\n".join(f.read_text(encoding="utf-8").splitlines()[:6]), f.name

def test_files_are_up_to_date():
    R = plan.results(); assert json.loads((plan.HERE / "results.json").read_text(encoding="utf-8")) == json.loads(json.dumps(R))
    assert (plan.HERE / "results.md").read_text(encoding="utf-8") == plan.tables(R)
    for k, t in plan.guide().items(): assert (plan.GUIDE / k).read_text(encoding="utf-8") == t, k
    assert (service.HERE / "results.md").read_text(encoding="utf-8") == service.tables()

def test_links_in_the_guide_lead_somewhere():
    for f in (ROOT / "docs/build-guide").glob("*.md"):
        for x in re.findall(r"\]\(([^)#]+)\)", f.read_text(encoding="utf-8")):
            if not x.startswith("http"): assert (f.parent / x).exists(), (f.name, x)

def test_every_stop_has_an_inspection():
    spec = importlib.util.spec_from_file_location("inspection", plan.HERE / "inspection.py"); I = importlib.util.module_from_spec(spec); spec.loader.exec_module(I)
    assert I.check() == [] and (plan.HERE / "inspection.md").read_text(encoding="utf-8") == I.page()
    gone = I.D["rest"].pop("I3"); assert any("I3" in b for b in I.check()), "a missing point must be caught"; I.D["rest"]["I3"] = gone
    assert all(r[7] and ("SAF-" in r[5] or "SYS-" in r[5] or any(k in r[5] for k in (".md", "ASSUMED", "SOURCED", "DEC-", "maker", "Maker", "sheet", "LEG-", "engineer", "UNREAD", "As above"))) for r in I.rows)

def test_chocks_go_in_before_the_stands_go():
    d = plan.STEPS["R4"]["do"]; at = lambda x: next(i for i, y in enumerate(d) if x in y); assert at("Chock the wheels first") < at("Lower front legs and rear stands together") < at("Lock the front legs")
    assert "Chocks out last" in " ".join(plan.STEPS["R9"]["do"]) and "buried lines marked" in plan.STEPS["R10"]["do"][0]

def test_front_legs_stand_before_the_raised_floor():
    assert "frontlegs" in plan.STEPS["S11"]["parts"] and "holdbars" in plan.STEPS["S12"]["parts"]
    assert "too weak to catch a fall" in " ".join(plan.STEPS["S6"]["do"]) and "harness on the anchor" not in " ".join(plan.STEPS["E4"]["do"])

def test_gas_and_sun_come_last():
    N = plan.STEPS; assert {"K2", "G5"} <= set(N["C5"]["needs"]) and "R9" in N["E10"]["needs"]
    assert N["W1"]["check"]["kind"] == "hold" and "frontlegs" in N["S11"]["parts"] and "1.5 m" in " ".join(N["C2"]["do"]) and "open" in N["C2"]["check"]["limit"]

def test_nothing_hides_a_point_before_the_inspector_saw_it(monkeypatch):
    stops = {v[0] for v in plan.P["inspector"].values()}; assert {"1a", "1b", "1c", "2", "2b", "3", "3b", "3c", "4"} <= stops
    monkeypatch.setitem(plan.STEPS["S3"], "needs", ["S2"]); assert any("inspector T4: S3 can hide it" in x for x in plan.check())

def test_battery_in_the_floor_in_the_right_order():
    """Both batteries in one ring between the axles: ring and fire floor from above before the house floor, boards after the axles, pipes proven before the battery, guard last."""
    for a, b in [("F1", "W1"), ("F1", "R3"), ("F4", "T3"), ("T3", "F1"), ("F1", "S3"), ("R2", "R3"), ("R3", "F2"), ("F2", "E6"), ("E6", "F3"), ("F3", "R4"), ("F1", "E1"), ("F4", "E2"), ("F4", "R3"), ("I5", "I4"), ("I5", "E5"), ("K2", "I5"), ("R12", "E9"), ("R10", "R13"), ("R13", "R11"), ("R13", "C4")]: assert before(a, b), (a, b)
    text = str(plan.P).lower(); assert "wall unit" not in text and "leak-tested as its drawing asks" not in text
    assert "fire engineer has allowed sleeping" in " ".join(plan.STEPS["C4"]["do"]) and "gas outlet stays out" in " ".join(plan.STEPS["E6"]["do"])
    for old in ["half a alone", "two battery bays", "1 kpa", "open steel frames"]: assert old not in text, old
    assert "blind" in plan.STEPS["F1"]["note"] and "2,540 and 3,760" in " ".join(plan.STEPS["W2"]["do"])

def test_steps_without_a_drawing_are_marked():
    U = {s["id"] for s in plan.steps() if s.get("undrawn")}; assert {"F1", "F2", "F3", "R3", "E2", "E3", "E6", "C2", "S2", "I3", "R12", "T3", "W1"} <= U
    R = plan.tables(plan.results()); G = "".join(plan.guide().values()); assert "## Steps whose drawing is still to come" in R and G.count("STILL TO BE DRAWN") == len(U)

def test_why_page_has_today_s_total():
    t = (plan.HERE / "why-it-costs.md").read_text(encoding="utf-8"); mid = plan.cost()["all bills"][1]
    assert f"${round(mid / 1000)},000**" in t and "protects people" in t

def test_ground_panels_are_never_wired():
    """DEC-093: solar panels on the roof only, no step carries or connects others."""
    assert "E7" not in plan.STEPS and "groundpanels" not in plan.PARTS and not any("ground panel" in x.lower() for s in plan.STEPS.values() for x in s["do"])

def test_order_sheets_say_do_not_send():
    d = ROOT / "manufacturing/order-sheets"; F = sorted(d.glob("[01][0-9]-*.md")); assert len(F) == 10
    for f in d.glob("*.md"):                                              # the detail sheets 07a to 07e too
        t = f.read_text(encoding="utf-8"); assert "**KEEP UNSENT." in t[:400], f.name
        for x in re.findall(r"\]\(([^)#]+)\)", t): assert x.startswith("http") or (f.parent / x).exists(), (f.name, x)
    for f in F:
        t = f.read_text(encoding="utf-8")
        for h in ("**Not before:**", "## Sizes and loads", "## Still open", "## Papers to ask for", "## When it arrives"): assert h in t, (f.name, h)

def test_first_money_adds_up():
    import re
    t = (plan.HERE / "first-money.md").read_text(encoding="utf-8"); cost = {}
    for n, row in re.findall(r"^\| (\d+) \|(.*)$", t, re.M):
        a = re.match(r"\s*\$([\d,]+)(?: to ([\d,]+))?", row.split("|")[1])
        if a: cost[int(n)] = [int((x or a[1]).replace(",", "")) for x in a.groups()]
    assert sorted(cost) == [*range(1, 17), 18]
    for lines in (range(1, 17), (1, 2), (1, 2, 3, 6)):
        low, high = (sum(cost[n][i] for n in lines) for i in (0, 1)); assert f"${low:,} to ${high:,}" in t
