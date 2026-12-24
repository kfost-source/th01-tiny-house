# SPDX-License-Identifier: GPL-3.0-or-later
"""Weight changes of the gooseneck house, DEC-028."""
import csv, hashlib, json
from pathlib import Path
import pytest, yaml
ROOT = Path(__file__).resolve().parent.parent; HERE = ROOT / "sim/weight/gooseneck"; LIST = ROOT / "interior/masses.csv"
R = json.loads((HERE / "results.json").read_text(encoding="utf-8")); D = yaml.safe_load((HERE / "savings.yaml").read_text(encoding="utf-8")); CHOSEN = "CHOSEN: with the savings taken now"


@pytest.mark.skipif(not LIST.exists(), reason="the interior is not merged yet")
def test_results_belong_to_the_interior_list():
    assert R["list_sha256"] == hashlib.sha256(LIST.read_bytes().replace(b"\r\n", b"\n")).hexdigest(), "interior/masses.csv has changed: run sim/weight/gooseneck/weigh.py again"


def test_results_belong_to_the_inputs():
    for k, p in {**D["food"], **D["save"]}.items(): assert R["changes"][k]["kg"] == p["kg"][1] and p["kg"][0] <= p["kg"][1] <= p["kg"][2], k


def test_sum_by_hand():
    assert R["steps"][CHOSEN] == pytest.approx(R["list_kg"] + sum(x["kg"] for x in R["changes"].values() if x["take"] in ("add", "food", "now")), abs=.5)


def test_hitch_share_in_every_allowed_state():
    for k, s in R["states"].items():
        if "NOT ALLOWED" not in k: assert .17 <= s["share"] <= .21 and s["sway"] > 1, k


def test_nothing_that_costs_safety_is_taken():
    assert all(p["cost"][0] <= 1 for p in D["save"].values() if p["take"] != "never")


def test_control_sheet_adds_up_to_the_chosen_house():
    rows = list(csv.DictReader((HERE / "mass_control.csv").open(encoding="utf-8"))); main = [r for r in rows if r["rank"]]
    assert sum(float(r["likely_kg"]) for r in main) == pytest.approx(R["steps"][CHOSEN] - D["targets"]["chassis"] + D["reviewed"]["gooseneck as drawn, 8.4 m"][1], abs=1)
    assert all(r["owner"] and r["how_known"] and r["what_settles_it"] for r in rows) and all(float(r["low_kg"]) <= float(r["likely_kg"]) <= float(r["high_kg"]) for r in rows)
