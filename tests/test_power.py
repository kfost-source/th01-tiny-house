# SPDX-License-Identifier: GPL-3.0-or-later
"""Known-answer tests for electronics/power/size.py, by hand sums and by breaking the design on purpose."""
import copy, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "electronics/power"))
import size as S  # noqa: E402


def test_cold_string_voltage_by_hand():
    """2 panels x 49.8 V x (1 + 0.28% x 59 degrees) = 116.1 V."""
    assert S.strings()["ground A"]["v_cold"] == pytest.approx(116.1, abs=.1); assert all(r["ok"] for r in S.strings().values())


def test_three_panels_on_the_small_controller_are_refused(monkeypatch):
    c = copy.deepcopy(S.C); c["strings"]["roof 3"]["mppt"] = "150/35"; monkeypatch.setattr(S, "C", c); assert not S.strings()["roof 3"]["ok"]


def test_cable_drop_agrees_with_the_brief():
    """Brief 7.6: 50 mm2, 3 m each way, 104 A drops 0.21 V. 1/0 AWG is 53.5 mm2 and the table is for hot copper."""
    assert 2 * 3 * S.AWG[-1][1] / 1000 * 104 * 53.5 / 50 == pytest.approx(0.21, abs=.06)


def test_inverter_current_at_the_lowest_voltage():
    w = {r["id"]: r for r in S.circuits(6)}; assert w["W04"]["amps"] == pytest.approx(2400 / .93 / 44.8, abs=.1); assert all(r["ok"] for r in w.values())


def test_thin_wire_behind_a_big_fuse_is_caught(monkeypatch):
    c = copy.deepcopy(S.C); next(x for x in c["circuits"] if x["id"] == "W20")["awg"] = 14; monkeypatch.setattr(S, "C", c); assert not {r["id"]: r for r in S.circuits(6)}["W20"]["ok"]


def test_solar_size_matches_the_shared_file():
    assert sum(r["watts"] for r in S.strings().values()) / 1000 == pytest.approx(S.P["power"]["solar_total"]["value"], abs=.01); assert S.autonomy(6)["nominal_kwh"] == pytest.approx(30.72)


def test_a_failed_pause_overloads_and_is_reported():
    assert not S.peaks()["B if the pause fails"]["ok"] and S.peaks()["B cooking"]["ok"]


def test_shore_and_charging_settings_hold_and_a_bad_one_is_caught(monkeypatch):
    l = S.limits(6); assert all(x["ok"] for x in l["shore"].values()) and l["charge_ok"]
    c = copy.deepcopy(S.C); c["shore_limits"]["20 A outlet, post or truck"]["A"] = 12; monkeypatch.setattr(S, "C", c); assert not S.limits(6)["shore"]["20 A outlet, post or truck"]["ok"]


def test_with_one_battery_half_lost_only_one_inverter_may_run():
    x = S.limits(6)["one_half_lost"]; assert x["ok"] and x["both_inverters_a"] > x["fuse"]


def test_fuse_outside_the_makers_range_is_caught(monkeypatch):
    c = copy.deepcopy(S.C); next(x for x in c["circuits"] if x["id"] == "W05")["fuse"] = 50; monkeypatch.setattr(S, "C", c); assert not {r["id"]: r for r in S.circuits(6)}["W05"]["ok"]


def test_fault_current_by_hand_and_why_the_tie_stays_open():
    """Three packs of 7 + 1 mohm or so behind a short main cable: near 56.8 V / 4.8 mohm = 11.8 kA. Joined halves pass the 20 kA of a common Class T fuse."""
    f = S.faults(6)["7 mohm"]; assert f["half_bus_ka"] == pytest.approx(11.7, abs=.3) and max(f["half_bus_ka"], f["at_one_pack_from_others_ka"]) < 20 < f["if_tied_ka"]


def test_every_essential_supply_exists_on_both_halves():
    """Only the water valve, which closes when its power is lost, and the refrigerator, which has a second lead, sit on one half."""
    assert [l["n"] for l in S.C["loads"] if l["shed"] == 0 and l["half"] != "AB"] == ["Refrigerator", "Essential: water shutoff valve"]


def test_solar_is_shared_between_the_halves():
    w = {h: sum(r["watts"] for n, r in S.strings().items() if S.C["strings"][n]["half"] == h) for h in "AB"}; assert min(w.values()) / sum(w.values()) > .4


def test_a_lost_pack_needs_the_ground_panels_off():
    c = S.limits(6)["charge_per_pack"]; assert c["one pack lost in A, nothing switched off"] == pytest.approx((18 + 34 + 30 + 360 / 51.2) / 2, abs=.1) and max(v for k, v in c.items() if "its ground group off" in k) <= 30


def test_locker_by_hand():
    """Two inverters side by side: 2 x 277 + 3 x 100 + 40 mm of walls = 894 mm, more than the 611 mm offered."""
    l = S.locker(); assert l["two_inverters_mm"][0] == 894 and not l["two_fit"] and not l["two_stacked_fit"]
    assert l["flow_l_s"][5] == pytest.approx(380 / (1.07 * 1.006 * 5), abs=.2)


def test_all_in_one_comparison():
    """Hand sums: two in a row 116 V, five in a row 290 V; 688 + 500 + 100 mm is more than the 980 mm of the bay."""
    import compare as K
    s = K.strings(); w = K.weights(); assert max(r["v_cold_tol"] for n, r in s.items() if n.startswith("two")) < K.CLASSIC["v_max"]
    assert s["all-in-one, roof: 5 in a row"]["v_cold"] == pytest.approx(290.1, abs=.2) and w["all-in-one and small spare"] < w["present"]
    f = K.fit(); assert f["inverter_on_side_wall"]["ok"] and f["controllers_side_by_side"]["ok"] and not f["all_in_one"]["ok"]
    c = K.cables(); assert c["awg_2_0"]["kg"] == pytest.approx(2 * 4 * 2.8 * 67.4 * .00896, abs=.1) and c["inverter_run_m"] > 5


def test_heat_wave_without_sun():
    """Hand sum: 24.1 kWh usable, half A with the room unit at 9.5 kWh/day draws about 484 W, so about 25 h."""
    import hot as W
    a, b = W.load_w(9.5); d = W.dark(9.5, .8); assert a > b and d["alone_h"] == pytest.approx(24.4, abs=.5) and d["alone_h"] < d["moved_h"] < 72
