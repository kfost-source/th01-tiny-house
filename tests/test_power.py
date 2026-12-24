# SPDX-License-Identifier: GPL-3.0-or-later
"""Known-answer tests for electronics/power/size.py, by hand sums and by breaking the design on purpose."""
import copy, sys
from pathlib import Path
import json, pytest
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
    """Only the water valve and pump, the bed-space fan and the refrigerator, which all have a link or second lead to the other half, sit on one half."""
    assert sorted(l["n"] for l in S.C["loads"] if l["shed"] == 0 and l["half"] != "AB") == sorted(["Drinking-water pump", "Essential: bed-space supply fan", "Refrigerator", "Essential: water, salt and refrigerant sensors"])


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
    """Hand sum, aged: 9.63 kWh in half A, never more than about 1.12 kW drawn (cooling peak and other loads), so more than 8 h; no more than the flat 3-day average would give."""
    import hot as W
    d = W.no_sun("Phoenix", "no_shades", .64); q = W.summer("Phoenix"); peak = q.no_shades.max() / .93 + W.load_w(0)["A"]
    assert W.cap(.64) / peak < d["on_a_h"] < W.cap(.64) / W.load_w(14.0)["A"] and 8 < d["on_a_h"] < 10 and d["on_a_h"] < d["moved_h"] and W.alarm()["ok"] and d["warning_h"] < 3
    assert len(q) == 3 * 214 * 24 and (q.no_shades.sum() > q.screens.sum())


def test_hours_by_a_simple_loop():
    import hot as W, numpy as np
    w = np.array([[100., 300., 200.] * 60]); h = W.hours(1000, w); assert h[0, 0] == pytest.approx(5.0) and h[0, 1] == pytest.approx(4.5)      # from 300: 300 + 200 + 100 + 300, then half of 200


def test_a_dark_august_in_phoenix_fails_and_the_ground_panels_matter():
    import hot as W
    a = W.sunny("Phoenix", "screens", .64, "B"); b = W.sunny("Phoenix", "screens", .64, "B", ground=False); assert a["worst_h"] < 72 and a["hold_pct"] > 95 and b["hold_pct"] < 40


def test_people_only_step_in_deep_cold():
    """Half B: half of 98 W, 47 W for the diesel heater's battery and half of 100 W for the battery box, 146 W at most. 9.63 kWh over that is about 67 h; shared evenly, 123 W, 78 h."""
    import hot as W
    if not (S.ROOT / "_scratch/weather").exists(): pytest.skip("weather files missing")
    x = W.people_only(); assert x["tanks_drained"]["aged"] == pytest.approx(67, abs=2) and x["tanks_drained_heater_fed_by_both_halves"]["aged"] == pytest.approx(78, abs=2) and x["no_diesel_1000W"]["aged"]["until_switch_h"] < 9


def test_winter_strict_mode_by_hand():
    """Minneapolis, diesel heater, warm ducts: 128 W essentials, 53 W small loads, 47 W for the heater, 11 W duct fan, 5 W frost, 3 W idle: about 247 W, 17.8 kWh in 72 h; aged halves hold 19.3."""
    if not (S.ROOT / "_scratch/weather").exists(): pytest.skip("weather files missing")
    x = json.loads((S.ROOT / "electronics/power/results.json").read_text(encoding="utf-8"))["saver"]["strict"]["Minneapolis"]
    assert x["backup heater, warm ducts"]["january_kwh"] == pytest.approx(17.8, abs=.6) and x["backup heater, warm ducts"]["jan_moved_aged"] == 100 and x["backup heater"]["jan_moved"] < 90


def test_solar_panels_per_half_match_the_system_file():
    import hot as W
    assert sum(W.ROOF.values()) == 5 and sum(W.ROOF.values()) + sum(W.GROUND.values()) == round(S.P["power"]["solar_total"]["value"] * 1000 / S.PV["w"])


def test_hot_water_correction_uses_the_file_the_house_model_reads():
    """The climate model reads the frozen bumper-pull file; th01.yaml moved to 2.2 kWh/day in revision 10 and must not change this."""
    sys.path.insert(0, str(S.ROOT / "params")); from check_params import load_bumper_pull
    assert S.HOT == pytest.approx(S.C["hot_water_kwh"] - load_bumper_pull()["energy_full"]["hot_water"]["value"])
