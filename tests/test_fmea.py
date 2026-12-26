# SPDX-License-Identifier: GPL-3.0-or-later
"""Checks the form of safety/fmea.csv and that the report agrees with it. It cannot tell whether a score is a good one."""
import csv, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "tests"))
from test_requirements import LABELS, hazards, reqs  # noqa: E402

REPORT = (ROOT / "reports/gate-3/failure-analysis.md").read_text(encoding="utf-8")
SYSTEMS = dict(W="water", P="power", C="climate", K="controls")
STOPS = {"harm", "air", "heat", "cooling", "water", "shutoff", "alarm", "lights", "exit"}
MUST = "id system part function failure_mode cause effect noticed_by still_works hazard_id requirement_id label one_failure basis".split()
split = lambda s: [x for x in s.split("; ") if x]


def rows(): return list(csv.DictReader((ROOT / "safety/fmea.csv").open(encoding="utf-8")))
def score(r): return int(r["severity"]) * int(r["likelihood"]) * int(r["detectability"])
def new_hazards(): return set(re.findall(r"NEW-\d\d", REPORT.split("**New hazards:**")[1].split("\n")[0]))


def cited(text):
    """Row numbers named in the report, 'P04 to P07' written out."""
    out = set()
    for k, a, k2, b in re.findall(r"\b([PCWK])(\d\d)(?: to ([PCWK])(\d\d))?\b", text): out |= {f"FM-{k}{n:02}" for n in range(int(a), int(b or a) + 1)}
    return out


def section(title): return REPORT.split(f"## {title}")[1].split("\n## ")[0]


def faults(rs, q, hz, new):
    bad = [f"{r['id']}: appears twice" for i, r in enumerate(rs) if r["id"] in {x["id"] for x in rs[:i]}]
    for r in rs:
        i = r["id"]
        if None in r or None in r.values(): bad.append(f"{i}: wrong number of columns"); continue
        if not re.fullmatch(r"FM-[PCWK]\d\d", i) or SYSTEMS[i[3]] != r["system"]: bad.append(f"{i}: id and system do not fit")
        bad += [f"{i}: no {k}" for k in MUST if not r[k].strip()]
        bad += [f"{i}: {k} out of range" for k in ("severity", "likelihood", "detectability") if r[k] not in set("12345")]
        bad += [f"{i}: unknown hazard {h}" for h in split(r["hazard_id"]) if h not in hz and h not in new]
        bad += [f"{i}: unknown requirement {x}" for x in split(r["requirement_id"]) if x not in q]
        if r["first_control_without_software"].strip().lower() in ("", "none", "no", "-", "nothing") and not r["gap"].strip(): bad.append(f"{i}: no control and no gap")
        if r["one_failure"] not in ("no", "unknown") and not set(split(r["one_failure"])) <= STOPS: bad.append(f"{i}: one_failure not understood")
        if "ASSUMED" not in split(r["label"]) or not set(split(r["label"])) <= set(LABELS): bad.append(f"{i}: label")
    return bad


def test_table_is_well_formed():
    rs = rows(); assert not faults(rs, reqs(), hazards(), new_hazards())
    assert len(rs) >= 50 and {r["system"] for r in rs} == set(SYSTEMS.values())


def test_planted_errors_are_caught():
    rs = rows(); rs[1]["id"] = rs[0]["id"]; rs[2]["severity"] = "6"; rs[3]["hazard_id"] = "HZ-99"; rs[4]["requirement_id"] = "SAF-99"; rs[5].update(first_control_without_software="None", gap=" ")
    rs[6]["label"] = "SIMULATED"; rs[7]["one_failure"] = "maybe"; text = " | ".join(faults(rs, reqs(), hazards(), new_hazards()))
    for x in ("appears twice", "severity out of range", "unknown hazard HZ-99", "unknown requirement SAF-99", "no control and no gap", "label", "one_failure not understood"): assert x in text


def test_report_names_every_single_failure():
    rs = rows(); part = section("One failure is enough"); known = {r["id"] for r in rs}; assert cited(REPORT) <= known
    names = {"Hurt somebody": "harm", "Stop powered fresh air": "air", "Stop heat": "heat", "Stop cooling": "cooling", "Stop water": "water", "Leave a leak": "shutoff", "Silence an alarm": "alarm", "Leave one way out dark": "lights", "Block one way out": "exit", "Still unknown": "unknown"}
    table = {names[n]: cited(l) for l in part.splitlines() for n in names if l.startswith("| " + n)}; assert set(table) == set(names.values())
    for what, ids in table.items(): assert ids == {r["id"] for r in rs if what in split(r["one_failure"])}, what
    n = sum(r["one_failure"] not in ("no", "unknown") for r in rs); m = sum(r["one_failure"] == "unknown" for r in rs)
    words = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split()
    assert f"Of {len(rs)} failures" in REPORT and f"{n} can alone" in REPORT and f"{words[m].capitalize()} more could not be judged" in REPORT
    assert f"{sum(r['one_failure'] == 'water' for r in rs)} of these only stop the tap water" in REPORT


def test_ranking_follows_the_scores():
    by = {r["id"]: r for r in rows()}; part = section("The ten worst gaps by score"); table = [l for l in part.splitlines() if re.match(r"\| \d+ \|", l)]; assert len(table) == 10
    shown = [int(l.split("|")[2]) for l in table]; assert shown == sorted(shown, reverse=True)
    for l, s in zip(table, shown): assert s == max(score(by[i]) for i in cited(l.split("|")[-2])), l[:60]
    assert {i for i, r in by.items() if score(r) >= shown[-1]} <= cited(part)
    assert all(by[i]["gap"] for l in table for i in cited(l.split("|")[-2]))


def test_every_direct_danger_is_listed_before_the_scores():
    part = section("Can badly hurt or kill somebody directly, on its own")
    assert cited(part) == {r["id"] for r in rows() if "harm" in split(r["one_failure"])}
