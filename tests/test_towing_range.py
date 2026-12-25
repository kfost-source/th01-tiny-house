# SPDX-License-Identifier: GPL-3.0-or-later
"""The towing range study (VT-06): hand sum against script, units, directions, saved results, and a planted error that must be caught."""
import importlib.util
import json
from pathlib import Path
import pytest

HERE = Path(__file__).resolve().parent.parent / "sim/range"
_s = importlib.util.spec_from_file_location("towing_range", HERE / "range.py"); R = importlib.util.module_from_spec(_s); _s.loader.exec_module(R)


def hand(pounds_by_mistake=False):
    """Electric truck and shorter gooseneck, calm and flat, 88 km/h. Every number typed here again, nothing taken from the script."""
    house = 5420 * (2.20462 if pounds_by_mistake else 1)
    air = 0.5 * 1.204 * 24.444 ** 2 * 0.60 * (2.42 * (3.399 - 0.70 + 0.14) + 0.13 + 0.21)      # N
    roll = 0.0095 * 9.81 * (house + 4000 + 210)                                        # N
    kwh = (air + roll) * 100_000 / 3_600_000 / 0.86 + 1.5 * 100 / 88                   # per 100 km
    return air, roll, kwh, 170 * 0.85 / kwh * 100


def agrees(h):
    s = R.trip("electric"); return all(a == pytest.approx(b, rel=.01) for a, b in zip(h, (s["air"], s["roll"], s["per100"], s["range_km"])))


def test_hand_sum_matches_the_script():
    assert agrees(hand())


def test_planted_error_pounds_for_kilograms_is_caught():
    assert not agrees(hand(pounds_by_mistake=True))


def test_units():
    assert R.density(15) == pytest.approx(1.225, abs=.001)
    assert R.use("electric", 36, 88, 1, 0) == pytest.approx(1)                         # 36 N over 100 km is 1 kWh
    assert R.use("diesel", 359, 88, 1, 0) == pytest.approx(1)                          # 35.9 MJ is one litre
    assert sum(R.force(0, 0, 1000, grade=.06)) == pytest.approx(588.6)
    assert R.SPEED == 88 and R.front_area() == pytest.approx(7.21, abs=.02)


def test_directions():
    b = R.trip("electric")["range_km"]
    assert R.trip("electric", wind=20)["range_km"] < b and R.trip("electric", cold=True)["range_km"] < b and R.trip("electric", hills=1000)["range_km"] < b
    assert R.trip("electric", R.BUMPER)["range_km"] == pytest.approx(b, rel=.01)
    assert R.trip("electric", slope=-.06)["per100"] < 0 < R.trip("diesel", slope=-.06)["per100"]


def test_every_input_has_a_label_and_a_source():
    def walk(d):
        for k, v in d.items():
            if isinstance(v, dict) and ("value" in v or "mass" in v and "label" in v): assert v["label"] in ("MEASURED", "SIMULATED", "CALCULATED", "SOURCED", "ASSUMED") and v["basis"] and v["unit"], k
            elif isinstance(v, dict): walk(v)
    walk({k: v for k, v in R.I.items() if k != "published"})
    assert all(t["url"].startswith("https://") and t["known"] and t["guessed"] for t in R.I["published"].values())


def test_saved_results_are_current():
    s = json.loads((HERE / "results.json").read_text(encoding="utf-8")); c = s["cases"][f"calm, flat | electric | {R.GOOSE}"]
    assert c["range_km"] == pytest.approx(R.trip("electric")["range_km"]) and c["p10"] == pytest.approx(R.spread("electric")[0])
    assert [q["gain"] for q in s["nose"]] == pytest.approx([q["gain"] for q in R.nose()])
    assert s["fit"]["mean"] == pytest.approx(R.fitted()[1]) and s["savings"] == pytest.approx(R.savings())

def test_nose_geometry_by_hand():
    n = {q["radius"]: q for q in R.nose()}
    assert n[0]["gap_with_cap"] == pytest.approx(117, abs=1)                            # the gooseneck study's own figure
    assert n[300]["floor_m2"] == pytest.approx(2 * .2146 * .163 ** 2, rel=.01) and n[200]["bed_gooseneck"] == 0
    assert n[300]["gap_with_cap"] == pytest.approx(1377 - (350 ** 2 + 910 ** 2) ** .5 - 300, abs=1)


def test_diesel_efficiency_lies_inside_what_the_tests_ask_for():
    e = [x for n, x in R.engines(.5).items() if "diesel" in n]; lo, mid, hi = R.I["trucks"]["diesel"]["efficiency"]["value"]
    assert len(e) == 5 and mid == pytest.approx(sum(e) / 5, abs=.01) and lo <= sorted(e)[1] and max(e) <= hi + .01


def test_cold_works_the_same_way_in_a_case_and_in_the_weather():
    assert R.weather("electric", -10) == pytest.approx((1.18, 5.0, 0.90)) and R.weather("diesel", 20) == pytest.approx((1, 1, 1))
