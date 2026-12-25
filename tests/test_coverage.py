# SPDX-License-Identifier: GPL-3.0-or-later
"""The coverage table names every safety rule and only real tests, and is up to date. It cannot tell whether a judgment is right."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "interfaces"
spec = importlib.util.spec_from_file_location("interfaces_coverage", HERE / "coverage.py")
cov = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cov)


def test_every_rule_is_judged_and_every_test_is_real():
    rs = cov.rules()
    assert len([u for u in rs if u.startswith("SAF-")]) == 50
    for u, r in rs.items():
        assert r["test"] in cov.TEST and r["part"] in cov.PART and set(r["its"]) <= set(cov.plan()), u
        assert (r["test"] == "none") == (not r["its"]) and (r["test"] == "words") <= (r["its"] == ["IT-26"]), u
        assert r["hole"] and r["first"], u


def test_a_test_that_names_a_rule_in_the_plan_is_in_the_table():
    rs = cov.rules()
    for line in (HERE / "test-plan.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("| **IT-"):
            cells = line.split("|")
            for u in cov.re.findall(r"S(?:AF|YS)-\d+", cells[2]):
                assert u not in rs or cells[1].strip(" *") in rs[u]["its"], (cells[1], u)


def test_worst_come_first():
    rs = cov.rules()
    order = [u for u in cov.ranked(rs) if rs[u]["test"] in cov.WEAK]
    assert [rs[u]["harm"] for u in order] == sorted((rs[u]["harm"] for u in order), reverse=True)


def test_page_is_up_to_date():
    assert (HERE / "safety-coverage.md").read_text(encoding="utf-8") == cov.page(cov.rules())
