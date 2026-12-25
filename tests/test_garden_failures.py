# SPDX-License-Identifier: GPL-3.0-or-later
"""Form of safety/fmea-garden.csv, the fault trees, and that the report agrees with both. It cannot tell whether a score is a good one."""
import csv, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "tests"), str(ROOT / "safety")]
import garden_trees as gt  # noqa: E402
from test_fmea import MUST, STOPS, score, split  # noqa: E402
from test_requirements import LABELS, hazards, reqs  # noqa: E402
REPORT = (ROOT / "reports/gate-3/garden-failure-analysis.md").read_text(encoding="utf-8"); NUMBER = {14: "Fourteen", 11: "eleven"}


def rows(name="fmea-garden.csv"): return list(csv.DictReader((ROOT / "safety" / name).open(encoding="utf-8")))


def test_table_is_well_formed():
    rs, q, hz = rows(), reqs(), hazards(); assert len({r["id"] for r in rs}) == len(rs) == 42 and list(rs[0]) == list(rows("fmea.csv")[0])
    for r in rs:
        i = r["id"]; assert None not in r and None not in r.values() and all(r[k].strip() for k in MUST), i
        assert re.fullmatch(r"FM-[DG]\d\d", i) and r["system"] == dict(D="dosing", G="garden")[i[3]], i
        assert all(r[k] in set("12345") for k in ("severity", "likelihood", "detectability")) and set(split(r["hazard_id"])) <= set(hz) and set(split(r["requirement_id"])) <= set(q), i
        assert r["first_control_without_software"].split(":")[0].lower() not in ("", "none") or r["gap"].strip(), i
        assert (r["one_failure"] in ("no", "unknown") or set(split(r["one_failure"])) <= STOPS) and "ASSUMED" in split(r["label"]) and set(split(r["label"])) <= set(LABELS), i


def test_report_agrees_with_the_table():
    by = {r["id"]: r for r in rows()}; n = sum(r["one_failure"] == "harm" for r in by.values()); m = sum(r["one_failure"] == "unknown" for r in by.values())
    assert f"{NUMBER[n]} of the {len(by)} failures" in REPORT and f"{NUMBER[m]} more could not be judged" in REPORT
    table = re.findall(r"^\| (\d+) \|.*\| ([DG]\d\d) \|$", REPORT, re.M); assert len(table) == 9 and all(int(s) == score(by["FM-" + i]) for s, i in table) and [int(s) for s, _ in table] == sorted((int(s) for s, _ in table), reverse=True)
    assert {i for i, r in by.items() if score(r) >= int(table[-1][0])} == {"FM-" + i for _, i in table}


def test_trees():
    fewest = {k: min(map(len, gt.cuts(t))) for k, t in gt.TREES.items()}; assert list(fewest.values()) == [2, 1, 1]
    pipes = gt.TREES["Garden water at a drinking tap"]["kids"][2]; caught = gt.TREES["Garden water at a drinking tap"]["kids"][3]; assert min(map(len, gt.cuts(pipes))) == 7 and min(map(len, gt.cuts(caught))) == 3
    ids = {r["id"] for r in rows()} | {r["id"] for r in rows("fmea.csv")}; assert all(x["row"] in ids for t in gt.TREES.values() for x in gt.leaves(t) if x["row"])
