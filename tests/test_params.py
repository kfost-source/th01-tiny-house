# SPDX-License-Identifier: GPL-3.0-or-later
import copy, sys
from pathlib import Path
import pytest, yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "params"))
from check_params import Strict, check, load, load_bumper_pull  # noqa: E402


def test_released_file_passes():
    errors, n = check(load())
    assert not errors and n > 100


@pytest.mark.parametrize("change", [
    lambda p: p["limits"]["loaded_mass"].update(value=5700),
    lambda p: p["power"]["battery_nominal"].update(value=20),
    lambda p: p["shell"]["wall_core"].pop("owner"),
    lambda p: p["shell"]["wall_core"].pop("label"),
    lambda p: p["shell"]["wall_core"].update(label="GUESS"),
    lambda p: p["shell"].update(extra=5),
])
def test_bad_values_are_rejected(change):
    p = copy.deepcopy(load()); change(p)
    assert check(p)[0]


def test_name_typed_twice_is_rejected():
    with pytest.raises(yaml.YAMLError):
        yaml.load("a: {b: 1, b: 2}", Loader=Strict)


def test_first_budget_matches_the_brief():
    p = load(Path(__file__).resolve().parent.parent / "reports/gate-0/params-gate0.yaml"); s = lambda k: sum(v["value"] for v in p[k].values())
    assert s("mass_budget") == 3660 and s("load_budget") == 370
    assert round(s("energy_full") * 1.09, 1) == 23.1 and round(s("energy_winter") * 1.09, 1) in (10.3, 10.4)
    assert sum(p["water"][k]["value"] for k in ("shower", "sinks", "drinking", "plants_net", "toilet", "cleaning")) == 63


def test_live_masses_add_up_and_stay_under_the_cap():
    # chassis 1242, shell 1112, raised part 93, windows 356, battery 316, solar 180, wiring 116, climate 132, water 156, bathroom 92,
    # garden 318, interior 326, automation 35, safety 25, rear guard 35, small items 301, then travel water 55 and cargo 270
    p = load(); s = lambda k: sum(v["value"] for v in p[k].values())
    assert s("mass_budget") == 4850 and s("mass_budget") + s("load_budget") == 5175 <= p["limits"]["loaded_mass"]["value"]


def test_weight_limit_is_12500_lb_and_the_drawn_frame_is_only_good_for_less():
    p = load(); cap, frame = p["limits"]["loaded_mass"]["value"], p["chassis"]["design_mass"]["value"]
    assert round(cap * 2.20462, -1) == 12500 and p["limits"]["target_mass"]["value"] == round(cap * (1 - p["limits"]["mass_margin_pdr"]["value"]))
    assert frame == 4536 < cap       # change this line only together with a chassis that has been checked for the new weight


def test_hitch_load_lies_between_its_shares():
    p = load(); s = sum(v["value"] for k in ("mass_budget", "load_budget") for v in p[k].values()); lo, hi = (p["limits"][f"tongue_fraction_{x}"]["value"] for x in ("min", "max")); t = p["layout"]["tongue_load"]
    assert round(t["value"] / s, 2) == .19 and lo * s <= t["value"] <= hi * s and t["max"] == round(hi * p["limits"]["loaded_mass"]["value"])


def test_old_bumper_pull_numbers_stay_as_they_were(monkeypatch):
    monkeypatch.delenv("TH01_PARAMS", raising=False); p = load_bumper_pull(); s = lambda k: sum(v["value"] for v in p[k].values())
    assert not check(p)[0] and p["meta"]["revision"] == 9 and s("mass_budget") + s("load_budget") == 4368 and p["layout"]["axle_x"]["value"] == 5640 and p["layout"]["tongue_load"]["value"] == 472


def test_solar_parts_add_up():
    p = load()["power"]; assert abs(p["solar_roof"]["value"] + p["solar_fold"]["value"] - p["solar_total"]["value"]) < 1e-9


def test_live_energy_and_water_match_the_moisture_and_water_studies():
    p = load(); w = p["water"]       # 28.4 in the moisture study, then hot water from 0.9 to 2.2 (DEC-023)
    assert round(sum(v["value"] for v in p["energy_full"].values()) * 1.09, 1) == 29.9 and round(sum(v["value"] for v in load_bumper_pull()["energy_full"].values()) * 1.09, 1) == 28.4
    assert sum(w[k]["value"] for k in ("shower", "sinks", "drinking", "plants_net", "toilet", "cleaning")) + 1 == 65.5     # 1 L rinse; 5 L more for the gravity toilet than the moisture study counted
