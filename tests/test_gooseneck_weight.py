# SPDX-License-Identifier: GPL-3.0-or-later
"""Weight changes of the gooseneck house, DEC-028."""
import json, sys
from pathlib import Path
import pytest, yaml
ROOT = Path(__file__).resolve().parent.parent; HERE = ROOT / "sim/weight/gooseneck"
R = json.loads((HERE / "results.json").read_text(encoding="utf-8")); D = yaml.safe_load((HERE / "savings.yaml").read_text(encoding="utf-8")); TRAILER = json.loads((ROOT / "sim/gooseneck/results.json").read_text(encoding="utf-8"))["options"][D["option"]]


def test_results_belong_to_the_inputs():
    assert R["base"] == pytest.approx(TRAILER["mass"], abs=1)
    for k, p in {**D["add"], **D["save"]}.items():
        if p["kg"]: assert R["changes"][k]["kg"] == p["kg"][1] and p["kg"][0] <= p["kg"][1] <= p["kg"][2], k


def test_sums_by_hand():
    c = R["changes"].values(); kg = lambda *t: sum(x["kg"] for x in c if x["take"] in t)
    assert R["cases"]["cheap ones and the next three"]["kg"] == pytest.approx(R["base"] + kg("add", "now", "next"), abs=.3)
    assert R["cases"]["cheap ones and the next three"]["kg"] < R["goal"] < R["cases"]["cheap ones"]["kg"]


def test_hitch_share_in_every_allowed_state():
    for k, s in R["states"].items():
        if "NOT ALLOWED" not in k: assert .17 <= s["share"] <= .21 and min(s["sway"]) > 1, k


def test_nothing_that_costs_safety_is_taken():
    assert all(p["cost"][0] <= 1 for p in D["save"].values() if p["take"] != "option")
    assert not [k for k in D["save"] if any(w in k for w in ("fire", "alarm", "tie-down", "ladder", "guard rail", "ground panels fewer", "battery"))]
