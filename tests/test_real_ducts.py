# SPDX-License-Identifier: GPL-3.0-or-later
"""The exchanger with the ducts as fitted: pressure, dirty filters and noise as rear-wall-leak.md prints them."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "sim/air-exchanger"))
import real_ducts as R  # noqa: E402


def test_45_l_s_fit_with_dirty_filters():
    assert [round(v) for v in R.need(45)] == [132, 123] and round(R.fan(45)) == 181
    assert R.most() > 45 > R.most(k=1.33) > 40 and max(R.need(15)) < 20


def test_shorter_silencer_is_enough_and_a_bare_fresh_duct_is_too_loud():
    short, long = R.bed()["all"], R.bed(used_m=1.0)["all"]
    assert short - long < .5 and short < R.Q.LIMIT < R.bed(lined=0)["all"] and R.bed(cap=15, skin=15)["all"] > R.Q.LIMIT
