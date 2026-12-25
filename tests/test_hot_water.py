# SPDX-License-Identifier: GPL-3.0-or-later
"""Hot water power: sums agree with a hand estimate, results on file are current."""
import json, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "water/hotwater"))
pytest.importorskip("networkx")
import heat_use as H  # noqa: E402


def test_showers_by_hand(): assert H.day(H.UA_STUDY)["shower"] == pytest.approx(24 * 1.163 * 22 / 1000, abs=.01)
def test_the_jacket_helps_even_at_worst(): assert H.day(H.jacket(H.UA_STUDY, k=.045, fittings=.53)[0])["total"] < H.day(H.UA_STUDY)["total"] - .1
def test_the_goal_of_0_9_is_not_met_every_day(): assert H.day(H.jacket(H.UA_STUDY)[0], sink_l=6, visits={"KIT": 2, "BAS": 0})["total"] > .9
def test_saver_mode_serves_the_afternoon_only(): r = H.saver(H.jacket(H.UA_STUDY)[0]); assert r["showers_refused"] == r["showers_cool"] == 0 and r["hot_valve_shut_h_a_day"] > 18
def test_results_on_file_are_current(): old = json.loads((ROOT / "water/hotwater/heat_use.json").read_text(encoding="utf-8")); assert old == json.loads(json.dumps(H.main()))
