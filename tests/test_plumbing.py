# SPDX-License-Identifier: GPL-3.0-or-later
"""Plumbing: every section empties, planted faults are caught, no single fault scalds, results on file are current."""
import copy, csv, json, math, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "water/plumbing"))
pytest.importorskip("networkx")
import empties as C  # noqa: E402
import scald as S  # noqa: E402
D = C.load(); BEST = next(w for w in S.WAYS if w.startswith("5"))


def test_every_section_empties(): assert C.empties(D)[0] == []


@pytest.mark.parametrize("name", [n for n, v in D["nodes"].items() if v.get("drain")])
def test_a_missing_drain_is_caught(name): d = copy.deepcopy(D); d["nodes"][name]["drain"] = False; assert C.empties(d)[0]


@pytest.mark.parametrize("name", [n for n, v in D["nodes"].items() if v.get("air")])
def test_a_missing_air_inlet_is_caught(name): d = copy.deepcopy(D); d["nodes"][name]["air"] = False; assert C.empties(d)[0]


@pytest.mark.parametrize("name", ["CB", "CS", "HB", "HS", "CK", "HK"])
def test_a_sag_is_caught(name): d = copy.deepcopy(D); d["nodes"][name]["z"] = 0.05; assert C.empties(d)[0]


def test_long_runs_still_fall_with_the_house_one_degree_out():
    N = D["nodes"]
    for q in C.pipes(D):
        if q["m"] > .5 and q["bore"] != "vessel": assert abs(N[q["a"]]["z"] - N[q["b"]]["z"]) / q["m"] > math.tan(math.radians(D["rules"]["tilt_deg"]))


def test_drain_time_by_hand():
    a = math.pi / 4 * .008 ** 2 * .6; assert C.drain_minutes(D, 17, .55, .04) == pytest.approx(.017 / a / math.sqrt(2 * 9.81 * (.255 + .1)) / 60, rel=.12)


def test_water_behind_the_central_mixer(): assert max(C.behind_mixer(D).values()) < 3.0
def test_one_tap_gets_its_flow(): assert all(C.at_tap(D, t, h)["l_min"] >= w[0] for t, w in C.OUT.items() for h in (True, False))
def test_no_single_fault_scalds_with_the_chosen_way(): assert all(v["peak_c"] <= 49 for v in S.table()[BEST].values())
def test_the_old_ways_fail(): t = S.table(); assert all(max(v["peak_c"] for v in t[w].values()) > 49 for w in S.WAYS if w[0] in "1234")
def test_probe_must_be_quick(): assert S.slug(1) < S.COIL < S.slug(1.5)
def test_no_dead_part_and_ordinary_loss_of_cold_water_scalds(): h = S.hidden(BEST); assert len(h) == 30 and max(h.values()) <= 49
def test_the_second_trip_is_needed(): assert any({"trip A dead", "trip B dead"} == set(p[:2]) for p in S.pairs(BEST))
def test_drain_card_needs_no_power(): assert not any(w in s["what"] for s in D["steps"] for w in ("Press", "pump runs", "button"))


def test_results_on_file_are_current():
    r = json.loads((ROOT / "water/plumbing/results.json").read_text(encoding="utf-8")); assert r["litres_behind_central_mixer"] == C.behind_mixer(D)
    assert json.loads((ROOT / "water/plumbing/scald.json").read_text(encoding="utf-8"))["single_faults"] == json.loads(json.dumps(S.table()))


def test_parts_cover_every_valve():
    rows = list(csv.DictReader((ROOT / "water/plumbing/parts.csv").open(encoding="utf-8"))); n = lambda t: next(int(r["number"]) for r in rows if t in r["tags"])
    assert n("DV-101") == 1 + sum(bool(v.get("drain")) for v in D["nodes"].values()) and n("VB-102") == sum(bool(v.get("air")) for v in D["nodes"].values()) - 1
