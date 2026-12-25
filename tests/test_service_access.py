# SPDX-License-Identifier: GPL-3.0-or-later
"""VT-19: a change may not make a job look better than its steps, drop it, or hide its weight."""
import importlib.util
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
s = importlib.util.spec_from_file_location("access", ROOT / "sim/service/access.py"); access = importlib.util.module_from_spec(s); s.loader.exec_module(access)

def test_every_job_that_did_not_fit_has_an_answer():
    assert set(access.NEW) == {i for i, j in access.OLD.items() if access.service.verdict(j) != "fits on paper"} and len(access.NEW) == 17
    assert all(n["change"] and n["proof"] for n in access.NEW.values())

def test_minutes_are_the_sum_of_the_steps_and_keep_their_spread():
    for i, n in access.NEW.items():
        if n["how"] == "none": assert access.minutes(i) == access.OLD[i]["minutes"] and access.verdict(i) == "cannot"; continue
        a, b = access.OLD[i]["minutes"], access.minutes(i)
        assert b[1] == pytest.approx(sum(x[1] for x in n["steps"])) and (b[1] < a[1] or access.verdict(i) == "cannot")
        assert b[2] / b[1] == pytest.approx(a[2] / a[1]) and b[0] / b[1] == pytest.approx(a[0] / a[1])
        assert n["kg"][0] <= n["kg"][1] <= n["kg"][2] and n["usd"][0] <= n["usd"][1] <= n["usd"][2] and n["role"]

def test_weight_stays_near_zero(): assert abs(access.total("kg")[1]) < 5

def test_verdict_follows_the_limit():
    assert {i for i in access.OLD if access.verdict(i) == "cannot"} == {"J12", "J13", "J17", "J20"}
    assert all(access.minutes(i)[2] > access.LIMIT - 0.05 for i in access.OLD if access.verdict(i).endswith("slow end"))

def test_page_is_up_to_date(): assert (access.HERE / "access.md").read_text(encoding="utf-8") == access.page()
