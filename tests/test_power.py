# SPDX-License-Identifier: GPL-3.0-or-later
"""Known-answer tests for electronics/power/size.py, by hand sums and by breaking the design on purpose."""
import copy, csv, sys, yaml
from pathlib import Path
import json, pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "electronics/power"))
import size as S  # noqa: E402
TH = yaml.safe_load((ROOT / "params/th01.yaml").read_text(encoding="utf-8"))["power"]


def test_cold_string_voltage_by_hand():
    """2 panels x 49.8 V x (1 + 0.28% x 59 degrees) = 116.1 V."""
    assert S.strings()["roof A"]["v_cold"] == pytest.approx(116.1, abs=.1); assert all(r["ok"] for r in S.strings().values())


def test_three_panels_on_the_small_controller_are_refused(monkeypatch):
    c = copy.deepcopy(S.C); c["strings"]["roof B"]["s"] = 3; monkeypatch.setattr(S, "C", c); assert not S.strings()["roof B"]["ok"]


def test_cable_drop_agrees_with_the_brief():
    """Brief 7.6: 50 mm2, 3 m each way, 104 A drops 0.21 V. 1/0 AWG is 53.5 mm2 and the table is for hot copper."""
    assert 2 * 3 * S.AWG[-1][1] / 1000 * 104 * 53.5 / 50 == pytest.approx(0.21, abs=.06)


def test_inverter_current_at_the_lowest_voltage():
    w = {r["id"]: r for r in S.circuits(6)}; assert w["W04"]["amps"] == pytest.approx(2400 / .93 / 44.8, abs=.1); assert all(r["ok"] for r in w.values())


def test_thin_wire_behind_a_big_fuse_is_caught(monkeypatch):
    c = copy.deepcopy(S.C); next(x for x in c["circuits"] if x["id"] == "W20")["awg"] = 14; monkeypatch.setattr(S, "C", c); assert not {r["id"]: r for r in S.circuits(6)}["W20"]["ok"]


def test_solar_size_matches_the_shared_file():
    assert sum(r["watts"] for r in S.strings().values()) / 1000 == pytest.approx(TH["solar_total"]["value"], abs=.01) == TH["solar_roof"]["value"]; assert {s["where"] for s in S.C["strings"].values()} == {"roof"}; assert S.autonomy(6)["nominal_kwh"] == pytest.approx(30.72)


def test_a_failed_pause_overloads_and_is_reported():
    assert not S.peaks()["B if the pause fails"]["ok"] and S.peaks()["B cooking"]["ok"]


def test_shore_and_charging_settings_hold_and_a_bad_one_is_caught(monkeypatch):
    l = S.limits(6); assert all(x["ok"] for x in l["shore"].values()) and l["charge_ok"] and l["charge_per_half"]["A, with truck"] == pytest.approx(34 + 25 + 360 / 51.2) and max(l["charge_per_half"].values()) <= 69
    c = copy.deepcopy(S.C); c["shore_limits"]["20 A outlet, post or truck"].update(A=8, B=8); monkeypatch.setattr(S, "C", c); assert not S.limits(6)["shore"]["20 A outlet, post or truck"]["ok"]


def test_with_one_battery_half_lost_only_one_inverter_may_run():
    x = S.limits(6)["one_half_lost"]; assert x["ok"] and x["both_inverters_a"] > x["fuse"]


def test_fuse_outside_the_makers_range_is_caught(monkeypatch):
    c = copy.deepcopy(S.C); next(x for x in c["circuits"] if x["id"] == "W06")["fuse"] = 50; monkeypatch.setattr(S, "C", c); assert not {r["id"]: r for r in S.circuits(6)}["W06"]["ok"]


def test_fault_current_by_hand_and_why_the_tie_stays_open():
    """Three packs of 7 + 1 mohm or so behind a short main cable: near 56.8 V / 4.8 mohm = 11.8 kA. Joined halves pass the 20 kA of a common Class T fuse."""
    f = S.faults(6)["7 mohm"]; assert f["half_bus_ka"] == pytest.approx(11.7, abs=.3) and max(f["half_bus_ka"], f["at_one_pack_from_others_ka"]) < 20 < f["if_tied_ka"]


def test_every_essential_supply_exists_on_both_halves():
    """Only the water valve and pump, the bed-space fan and the refrigerator, which all have a link or second lead to the other half, sit on one half."""
    assert sorted(l["n"] for l in S.C["loads"] if l["shed"] == 0 and l["half"] != "AB") == sorted(["Drinking-water pump", "Essential: bed-space supply fan", "Refrigerator", "Essential: water, salt and refrigerant sensors"])


def test_the_half_that_uses_more_gets_more_sun():
    """Rows of two fixed on half A: nearly the days of the switched row; fixed on half B the house needs a post every day."""
    w = {h: sum(r["watts"] for n, r in S.strings().items() if S.C["strings"][n]["half"] == h) for h in "AB"}; assert w == {"A": 1720, "B": 860}
    R = [r for r in csv.DictReader(open(S.HERE / "roof_split.csv", encoding="utf-8")) if r["case"] == "no garden" and r["worn"] == "False"]; d = lambda way: [int(r["short_days"]) for r in R if r["way"] == way]
    assert d("third pair fixed on half A") == [182, 266, 241, 256, 278] and d("third pair changes over") == [187, 272, 252, 250, 269] and min(d("third pair fixed on half B")) == 365 and all(float(r["use_a_kwh_day"]) > 1.5 * float(r["use_b_kwh_day"]) for r in R)


def test_a_lost_pack_in_half_a_needs_its_sun_off():
    c = S.limits(6)["charge_per_pack"]; assert c["one pack lost in A, nothing switched off"] == pytest.approx((34 + 25 + 360 / 51.2) / 2, abs=.1) and max(v for k, v in c.items() if "nothing" not in k) <= 30


def test_locker_by_hand():
    """Two inverters side by side: 2 x 277 + 3 x 100 + 40 mm of walls = 894 mm, more than the 611 mm offered."""
    l = S.locker(); assert l["two_inverters_mm"][0] == 894 and not l["two_fit"] and not l["two_stacked_fit"]
    assert l["flow_l_s"][5] == pytest.approx(380 / (1.07 * 1.006 * 5), abs=.2)


def test_all_in_one_comparison():
    """Hand sums: two in a row 116 V, five in a row 290 V; 688 + 500 + 100 mm is more than the 980 mm of the bay."""
    import compare_inverters as K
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


def test_a_dark_august_in_phoenix_fails_and_the_half_with_more_sun_lasts_longer():
    import hot as W
    a = W.sunny("Phoenix", "screens", .64, "A"); b = W.sunny("Phoenix", "screens", .64, "B"); assert a["worst_h"] < 72 and 40 < a["hold_pct"] < 60 and b["hold_pct"] < 5


def test_people_only_step_in_deep_cold():
    """Half B, tanks drained: half of 95 W, half of 47 W, half of the box's frost heat, and 6 W for the bed fan. Aged half 9.63 kWh."""
    import hot as W
    if not (S.ROOT / "_scratch/weather").exists(): pytest.skip("weather files missing")
    x = W.people_only(); d = x["tanks_drained_box_10C"]; assert d["aged"] == pytest.approx(9633 / ((x["loads_w"] - 5.6 + d["frost_w"]) / 2 + 5.6), abs=1) and x["all_electric_tanks_too"]["aged"] < d["aged"] and x["no_diesel_1000W"]["aged"]["until_switch_h"] < 9


def test_frost_heat_matches_the_climate_study(monkeypatch):
    """The climate study's frozen Minneapolis file, its assumptions: mean 52.3 W from November to March, 201 W in the worst three days."""
    import numpy as np
    if not (S.ROOT / "_scratch/weather").exists(): pytest.skip("weather files missing")
    monkeypatch.setattr(S, "BOX", dict(foam=20.0, ribs=1.0, own_w=0.0)); H, _ = S.house(); w = H.weather("Minneapolis"); f = S.frost_w(w.temp_air.values); m = w.month.isin((11, 12, 1, 2, 3)).values
    z = np.cumsum(f); assert f[m].mean() == pytest.approx(52.3, abs=1.5) and (z[72:] - z[:-72]).max() / 72 == pytest.approx(201, abs=3)


def test_box_foam_and_lower_hold_save_heat():
    if not (S.ROOT / "_scratch/weather").exists(): pytest.skip("weather files missing")
    import numpy as np
    t = np.full(100, -25.); a = S.frost_w(t, tanks=0.)[-1]; b = S.frost_w(t, tanks=0., hold=1.)[-1]
    assert a == pytest.approx(2.665 / (.17 + .06 / .034) * 1.66 * 30 - .27 * 13 - 8, abs=2) and b < a       # hand sum: 2.67 m2, 60 mm of foam and its ribs, 30 K


def test_winter_strict_mode_by_hand():
    """Minneapolis, warm tanks: 128 W essentials, 38 W small loads and cooking, 47 heater, 9 duct fan, 3 idle, 5 W saved, about 80 W of box warmer and 20 of fans in the worst three days: about 325 W, 23.4 kWh. Two aged halves hold 19.3, new ones 24.1."""
    if not (S.ROOT / "_scratch/weather").exists(): pytest.skip("weather files missing")
    x = json.loads((S.ROOT / "electronics/power/results.json").read_text(encoding="utf-8"))["saver"]["strict"]["Minneapolis"]; w = x["backup heater, warm tanks"]
    assert w["worst_kwh"] == pytest.approx(23.4, abs=.8) and w["jan_new"] == 100 and w["jan_aged"] < 40 and w["jan_aged_cold"] < w["jan_aged"] and x["backup heater"]["jan_new"] < 100


def test_solar_panels_per_half_match_the_system_file():
    import hot as W
    assert W.ROOF == {"A": 4, "B": 2} and 6 == round(TH["solar_roof"]["value"] * 1000 / S.PV["w"])


def test_hot_water_correction_uses_the_file_the_house_model_reads():
    """The climate model reads the frozen bumper-pull file; th01.yaml moved to 2.2 kWh/day in revision 10 and must not change this."""
    sys.path.insert(0, str(S.ROOT / "params")); from check_params import load_bumper_pull
    assert S.HOT == pytest.approx(S.C["hot_water_kwh"] - load_bumper_pull()["energy_full"]["hot_water"]["value"])


def test_house_frame_with_a_broken_earth_link():
    """43 A through 0.05 ohm is 2.15 V; two links halve it; with none left the panels' 122 V stand on the frame."""
    import bond as B
    assert B.frame(1)["volts"] == pytest.approx(43 * .05); assert B.frame(2)["volts"] == pytest.approx(43 * .025); assert B.frame(0)["volts"] == 122
    assert B.body(122) == [122, 244] and B.WATCH < 15


def test_daily_table_is_what_the_saver_sum_uses():
    """The yearly run and the 72-hour sum must not count the same house twice differently, as they did until 2026-12-25."""
    d = S.daily("saver"); one = sum(x["A"] + x["B"] for x in d.values()); s = S.SAVER_W["saver"]; two = (sum(S.ess_half().values()) + S.IDLE_W + S.EXCHANGER_W) * .024 + (sum(s.values()) - s["pumps"]) / .93
    assert abs(one - two) < .15, (one, two)
    load = {l["n"]: l["run"] for l in S.C["loads"]}; now = {n: x["now"].get("w") for n, x in S.C["daily"].items()}
    for a, b in {"Server and Starlink": "dish and server", "Refrigerator": "refrigerator", "Two main valves and hot valve": "water valves held open", "Fresh-air exchanger": "air exchanger", "Essential: small controllers": "small controllers", "Essential: battery and solar contactor coils": "contactor coils"}.items(): assert load[a] == now[b], a


def test_night_lock():
    import night as N
    for p, (outlet, on, sleep) in N.POSITIONS.items():
        assert N.post_amps(p) <= (N.POST[outlet] if outlet else 0), p
        if not sleep: assert N.needs(p) is None and not N.green(p, set(N.W)); continue
        n = N.needs(p); assert not on & N.LOCKED and N.green(p, set(n))
        for x in n: assert not N.green(p, set(n) - {x}), x      # any one thing missing keeps the lamp dark
        assert len(N.false_greens(p, False)) == len(n) and not N.false_greens(p, True)


def test_battery_drop_out():
    import dropout as D
    assert all(D.store(a, 500)["peak"] <= D.WANT for a in D.CASES.values())      # even with a slow stop
    assert D.store(max(D.CASES.values()), 100, farad=520, mohm=1.6, v0=60.)["peak"] < D.LIMIT      # aged row, full battery, stop within 0.1 s
    assert min(D.bare(a, 20, 20) for a in D.CASES.values()) > D.LIMIT             # nothing done is not good enough
    assert 2 * 58 * 1.05 * (1 + .0028 * 59) < 150
