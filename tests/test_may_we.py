# SPDX-License-Identifier: GPL-3.0-or-later
"""The pages "May we sleep here tonight?" and "May we tow today?". They may only say "No" or "No reason found against it". With the real Home Assistant: sim/server/rig.py."""
import copy, json, random, re, shutil, sys
from pathlib import Path
import pytest, yaml
ROOT = Path(__file__).resolve().parents[1]; S = ROOT / "software/server"
sys.path[:0] = [str(S), str(ROOT / "software/network")]
import bridge as B, limits, link, make, may_we as W, read_handbook as R, todo as T  # noqa: E402
L = R.built(); WET, DRY = L["sleep_gust"]["straps"]; SETTLED = {**L, "open": []}; H = 3600; TIME = 5e5
HOUSE = {"mode": "HOME", "knob": "AUTO", "alarms": [], "emergency": [], "missing": [], "wind": 3, "t_out": 12, "t_room2": 19, "shore_ok": True, "strict": False, "burner_on": False, "level_waste": 0, "level_grey": 0, "level_fresh": 0, **dict.fromkeys(("soc_shunt_a", "soc_bms_a", "soc_shunt_b", "soc_bms_b"), 96)}
NIGHT = {"s_low": 11, "s_last": 10, "s_high": 20, "s_gust": 15, **{k: "ON" for k in W.TICKS if k[0] == "s"}}; TRIP = {"t_gust": 15, "t_total": 12000, "t_hitch": 2400, **{k: "ON" for k in W.TICKS if k[0] == "t"}}
fahr = lambda c: round(c * 1.8 + 32, 1)      # the page takes °F


def said(a, at=TIME, ago=0):
    s = W.Said()
    for k, x in a.items(): assert s.hear(at - ago * H, f"SAY {k} {fahr(x) if k in ('s_low', 's_high', 's_last') else x}"), k
    return s
def sleep(v=None, a=None, L=SETTLED, wind=(8, 60), ago=0, hour=22, **k): return W.sleep({**HOUSE, **(v or {}), **k}, said({**NIGHT, **(a or {})}, ago=ago), TIME, L, wind, hour)
def tow(v=None, a=None, L=SETTLED, wind=(8, 60), ago=0, **k): return W.tow({**HOUSE, "mode": "TRAVEL", **(v or {}), **k}, said({**TRIP, **(a or {})}, ago=ago), TIME, L, wind)
text = lambda x: json.dumps(x["why"], ensure_ascii=False)
without = lambda d, k: {x: y for x, y in d.items() if x != k}


# --- the limits have one place, the handbook
def test_limits_follow_the_handbook(tmp_path):
    b = tmp_path / "h"; shutil.copytree(ROOT / "handbook", b); f = b / "cards/10-sway-or-burst-tyre.md"; t = f.read_text(encoding="utf-8"); g = R.read(b); old = f"{g['wind'][0]['upto']:.0f} mph"
    f.write_text(re.sub(rf"Up to {old} \(\d+ m/s\)", "Up to 11 mph (5 m/s)", t, count=1), encoding="utf-8"); assert R.read(b)["wind"][0]["upto"] == 11
    for a, z in ((f"Up to {old} (", "Up to twenty mph ("), ("**Stay parked**", "Better not"), (f"Up to {old} (", "Up to 60 mph (")): f.write_text(t.replace(a, z, 1), encoding="utf-8"); pytest.raises(ValueError, R.read, b)
    f.write_text(t, encoding="utf-8"); c = b / "cards/4-heating-lost.md"; u = c.read_text(encoding="utf-8"); c.write_text(u.replace("forecast low is under 50 °F (10 °C)", "forecast low is under 41 °F (5 °C)"), encoding="utf-8"); assert R.read(b)["battery_c"] == 5
    for a, z in (("50 °F (10 °C)", "59 °F (10 °C)"), (both := f"({L['both_c']:g} °C)", "(-7,5 °C)"), (f"{L['both_c'] * 1.8 + 32:g} °F {both}", "-149 °F (-101 °C)")): assert a in u; c.write_text(u.replace(a, z), encoding="utf-8"); pytest.raises(ValueError, lambda: limits.fits({**R.read(b), "tanks_l": L["tanks_l"]}))
    c.write_text(u.replace("None is designed yet", "It hangs at the bed"), encoding="utf-8"); pytest.raises(ValueError, R.read, b)      # a rule that is settled now needs a person, not a guess


def test_a_new_rule_anywhere_in_the_handbook_makes_both_pages_say_no(tmp_path):
    b = tmp_path / "h"; shutil.copytree(ROOT / "handbook", b); assert not [o for o in R.read(b)["open"] if "new rule" in o[1]], R.unread(b); f = b / "guides/2-where-to-park.md"; f.write_text(f.read_text(encoding="utf-8") + "\n- Under a bridge nobody sleeps.\n", encoding="utf-8")
    assert [o[0] for o in R.read(b)["open"] if "new rule" in o[1]] == ["sleep", "tow"]


def test_no_limit_is_written_down_a_second_time():
    """The numbers of the handbook stand in none of our programs."""
    for n in ("may_we.py", "limits.py", "read_handbook.py", "todo.py", "bridge.py"):
        t = (S / n).read_text(encoding="utf-8").replace(",", "")
        for k in ("total_lb", "hitch_lb", "hitch_min_lb", "hitch_pct"): assert not re.search(rf"\b{L[k]:g}\b", t), (n, k)
        assert not re.search(r"\b(22|25|26|29|34|50) mph|\b(27|18) mph|-5 °C|\b35 °C|\b18\.8\b", t), n


def test_without_limits_the_answer_is_no(tmp_path, monkeypatch):
    for x in W.both(HOUSE, said(NIGHT), TIME, None, (3, 60), False).values(): assert x["answer"] == W.NO
    monkeypatch.setattr(limits, "HERE", tmp_path / "a/b"); monkeypatch.setattr(R, "HERE", tmp_path / "a/b"); assert limits.load() is None; (tmp_path / "a/b").mkdir(parents=True); (tmp_path / "a/b/limits.json").write_text("{"); assert limits.load() is None


def test_the_installed_set_carries_the_limits(tmp_path):
    make.bundle(tmp_path / "x"); assert json.loads((tmp_path / "x/th01/server/limits.json").read_text(encoding="utf-8")) == json.loads(json.dumps(L)); assert (tmp_path / "x/th01/server/may_we.py").exists()


# --- today, and one day
def test_today_both_answers_are_no_whatever_people_tick():
    a, b = sleep(L=L), tow(L=L); assert a["answer"] == b["answer"] == W.NO and "anchors are still to be chosen" in text(a) and "Coupler" in text(b)


def test_with_everything_settled_good_and_told(monkeypatch):
    monkeypatch.setattr(W, "TRAY_TESTED", True)      # the older cold lines by themselves, as they count once the warm trays have passed their cold test
    a, b = sleep(), tow(); assert (a["answer"], a["why"]) == (W.NONE, []) and (b["answer"], b["why"]) == (W.NONE, []) and "At most" in b["more"][0]; assert not re.search(r"\b(yes|safe)\b", json.dumps([a, b]), re.I)
    c = sleep(t_out=L["both_c"] + 6, a={"s_low": L["both_c"], "s_gust": 8}); assert c["answer"] == W.NONE and "both climate units" not in text(c)


# --- a missing or old value counts as no
@pytest.mark.parametrize("k", ["mode", "alarms", "emergency", "wind", "t_out", "shore_ok", "strict", "burner_on", "knob"])
def test_house_value_missing_sleep(k): assert sleep(**{k: None})["answer"] == W.NO and W.sleep(without(HOUSE, k), said(NIGHT), TIME, SETTLED, (8, 60), 22)["answer"] == W.NO


@pytest.mark.parametrize("k", ["soc_shunt_a", "soc_bms_b", "t_room2"])
def test_house_value_missing_in_frost(k, monkeypatch):
    monkeypatch.setattr(W, "TRAY_TESTED", True)      # the older cold lines by themselves, as they count once the warm trays have passed their cold test
    assert sleep(t_out=L["both_c"] + 6, a={"s_low": L["both_c"], "s_gust": 8})["answer"] == W.NONE and sleep(t_out=L["both_c"] + 6, a={"s_low": L["both_c"], "s_gust": 8}, **{k: None})["answer"] == W.NO


@pytest.mark.parametrize("k", ["mode", "alarms", "emergency", "wind", "missing", "burner_on", "level_waste", "level_grey", "level_fresh"])
def test_house_value_missing_tow(k): assert tow(**{k: None})["answer"] == W.NO


@pytest.mark.parametrize("k", [k for k in (*NIGHT, *TRIP) if k not in (*W.COLD_TICKS, "s_dry", "t_dry")])
def test_each_answer_is_needed_and_grows_old(k):
    f, base = (W.sleep, NIGHT) if k[0] == "s" else (W.tow, TRIP); v = {**HOUSE, "mode": "HOME" if k[0] == "s" else "TRAVEL"}; hours = {**W.TICKS, **W.NUMBERS}[k][2]
    assert f(v, said(without(base, k)), TIME, SETTLED, (8, 60))["answer"] == W.NO
    s = said(base); s.d[k] = (s.d[k][0], TIME - hours * H + 1); assert f(v, s, TIME, SETTLED, (8, 60))["answer"] == W.NONE; s.d[k] = (s.d[k][0], TIME - hours * H - 1); x = f(v, s, TIME, SETTLED, (8, 60)); assert x["answer"] == W.NO and "too old" in text(x).lower()
    s.d[k] = (s.d[k][0], TIME + 1); assert f(v, s, TIME, SETTLED, (8, 60))["answer"] == W.NO      # from the future: no


def test_a_cold_night_asks_more(monkeypatch):
    monkeypatch.setattr(W, "TRAY_TESTED", True)      # the older cold lines by themselves, as they count once the warm trays have passed their cold test
    cold = {**HOUSE, "t_out": 6}; at = lambda low, base=NIGHT, **k: W.sleep({**cold, **k}, said({**base, "s_gust": 8, "s_low": low}), TIME, SETTLED, (8, 60), 22)["answer"]
    for k in ("s_room", "s_lamps", "s_post"): assert at(5, without(NIGHT, k)) == W.NO and W.sleep(HOUSE, said(without(NIGHT, k)), TIME, SETTLED, (8, 60), 22)["answer"] == W.NONE      # 11 °C is no cold night
    windy = lambda low: W.sleep(cold, said({**NIGHT, "s_gust": 13, "s_low": low}), TIME, SETTLED, (8, 60), 22); assert windy(W.TRAY_WIND_C)["answer"] == W.NONE and windy(W.TRAY_WIND_C - .2)["answer"] == W.NO and "in strong wind" in text(windy(W.TRAY_WIND_C - .2))      # the warm trays hold less frost than the units
    one = without(NIGHT, "s_garden"); assert at(L["room_c"], one) == W.NONE and at(L["room_c"] - .2, one) == W.NO and at(L["both_c"]) == W.NONE and at(L["both_c"] - .2) == W.NO
    assert at(5) == W.NONE and at(5, soc_bms_b=90) == W.NO and at(5, soc_bms_b=91) == W.NONE and at(5, t_room2=15) == W.NO; assert at(5, **dict.fromkeys(("soc_shunt_a", "soc_bms_a", "soc_shunt_b", "soc_bms_b"), 36)) == W.NO


def test_until_the_warm_trays_are_tested_nobody_stays_at_three_degrees():
    assert W.TRAY_C == L["tray_c"] and W.TRAY_TESTED is False and "cold test" in text(sleep(t_out=8, a={"s_low": 3})) and "cold test" in text(sleep(t_out=3)) and "cold test" not in text(sleep(t_out=8, a={"s_low": 3.5})) and sleep(t_out=8, a={"s_low": 3})["answer"] == W.NO


def test_on_battery(monkeypatch):
    monkeypatch.setattr(W, "NIGHT_SWITCH", True)      # the cold line by itself, as it counts once the switch is in
    assert sleep(shore_ok=False, t_out=12, a={"s_low": 10})["answer"] == W.NONE and sleep(shore_ok=False, a={"s_low": 9.8})["answer"] == W.NO and sleep(shore_ok=False, t_out=9.5, a={"s_low": 10})["answer"] == W.NO


# --- forecasts that lie
def test_an_order_to_leave_stands_first_whatever_else_is_missing():
    for v, a, wind in (({}, {"s_gust": 8}, (60, 60)), ({"wind": None}, {"s_gust": 60}, None), ({"alarms": [f"something new {i}" for i in range(12)]}, {"s_gust": 60}, (8, 60))): assert "everybody leaves" in sleep(v, a, wind=wind)["why"][0]["title"]
    x = W.sleep(HOUSE, said({}), TIME, L, (60, 60)); assert "everybody leaves" in x["why"][0]["title"]


def test_forecast_that_the_thermometer_and_the_wind_prove_wrong():
    x = sleep(t_out=-6, a={"s_low": 8}); assert x["answer"] == W.NO and "forecast is wrong" in text(x)
    x = sleep(a={"s_gust": 5}, wind=(20, 60)); assert x["answer"] == W.NO and "forecast is wrong" in text(x); assert "forecast is wrong" in text(sleep(t_out=-6, a={"s_low": 8, "n_low": -7})); x = tow(a={"t_gust": 5}, wind=(20, 60)); assert x["answer"] == W.NO and "forecast is wrong" in text(x)
    x = tow(a={"t_gust": 19}, wind=(23, 60)); assert x["answer"] == W.NO and "nobody sets off" in text(x)      # the higher one counts, also when the forecast is believed


def test_weather_service_only_makes_it_worse():
    assert sleep(a={"n_low": -20, "n_gust": 10})["answer"] == W.NO and sleep(a={"n_gust": 36})["answer"] == W.NO and sleep(a={"n_low": 11, "n_gust": 12})["answer"] == W.NONE
    for k in ("s_low", "s_gust"): assert W.sleep(HOUSE, said({**without(NIGHT, k), "n_low": 11, "n_gust": 12}), TIME, SETTLED, (8, 60), 22)["answer"] == W.NO
    assert W.tow({**HOUSE, "mode": "TRAVEL"}, said({**without(TRIP, "t_gust"), "n_gust": 5}), TIME, SETTLED, (8, 60))["answer"] == W.NO


def test_nonsense_typed_in():
    s = said({"s_low": 5}); assert not s.hear(TIME, "SAY s_low 900") and s.get(TIME, "s_low") is None
    for w in ("SAY", "SAY s_low", "SAY s_low nan", "SAY s_low inf", "SAY s_low 1 2", "SAY s_low ON", "SAY nothing ON", "SAY s_storm yes", "SAY t_gust -1", "SAY s_storm ON ", "say s_storm ON", "SAY x NEW"): assert not s.hear(TIME, w), w
    assert not s.d


# --- wind steps, weights, house
def test_towing_speeds():
    m = lambda g, **a: tow(a={"t_gust": g, **a})["more"]; below = 0
    for s in L["wind"]:                                                      # each line of card 10 at both its ends, whatever its numbers are tonight
        for g in (below + 1 if below else 8, s["upto"]): assert f"{s['speed']:.0f} mph. Bends at most {min(s['bend'], L['bend']):.0f} mph" in m(g)[0]
        assert f"{min(s['speed'], L['wet']):.0f} mph. Bends at most {min(s['bend'], L['wet_bend']):.0f} mph" in m(s["upto"], t_dry="OFF")[0]; below = s["upto"]
    assert "always at least 10 mph less than the yellow sign" in m(8)[0] and "corners at most 10 mph" in m(8)[0] and "corners at most 8 mph" in m(L["gust_go"])[0] and "always at least 15 mph less than the yellow sign" in m(L["gust_go"])[0]
    x = tow(a={"t_gust": L["gust_go"] + 1}); assert x["answer"] == W.NO and not x["more"]


def test_ice_is_no_matter_of_speed(): assert tow(a={"t_ice": "OFF", "t_dry": "OFF"})["answer"] == W.NO


CARD8 = """| Forecast gusts: sleep here only up to | Ground wet or unknown | Ground firm and dry |
| --- | --- | --- |
| **Six straps set*** | 25 mph (11 m/s) | 29 mph (13 m/s) |
| **No straps, or unsure** | 7 mph (3 m/s) | 13 mph (6 m/s) |

| Gust measured at the house | Leave now, awake or asleep |
| --- | --- |
| Six straps set | 34 mph (15 m/s) |
| No straps, or unsure | 18 mph (8 m/s) |

**Everybody is out before a real gust of 40 mph (18 m/s).***
"""
NEW = {**SETTLED, "sleep_gust": {"straps": [25, 29], "none": [7, 13]}, "leave_gust": {"straps": 34, "none": 18}, "gust_out": 40}


def test_wind_tables_of_card_8():
    """The older table and the one with the ground and the straps. A forecast and a measured gust are two numbers."""
    a, b, c = R.gusts(R.plain(CARD8)); assert {"sleep_gust": a, "leave_gust": b, "gust_out": c} == {k: NEW[k] for k in ("sleep_gust", "leave_gust", "gust_out")} and limits.fits(NEW)
    old = "| Over 34 mph (15 m/s) | Nobody sleeps here: x | | 50 mph (22 m/s) or more | Everybody leaves, awake or not |"; assert R.gusts(old) == ({"straps": [0, 34], "none": [0, 0]}, {"straps": 50, "none": 50}, 50)
    x = R.gusts(R.plain(CARD8.replace("7 mph (3 m/s)", "nobody sleeps here").replace("13 mph (6 m/s)", "Nobody sleeps here")))[0]; assert x["none"] == [0, 0] and limits.fits({**NEW, "sleep_gust": x})
    for u, w in (("25 mph", "35 mph"), ("| Six straps set | 34", "| Six straps | 34"), ("firm and dry", "dry"), ("real gust of 40 mph (18 m/s)", "real gust")): assert u in R.plain(CARD8); pytest.raises(ValueError, R.gusts, R.plain(CARD8).replace(u, w))
    pytest.raises(ValueError, R.gusts, R.plain(CARD8 + CARD8)); pytest.raises(ValueError, R.gusts, R.plain(CARD8) + old)
    for k, x in (("sleep_gust", {"straps": [29, 25], "none": [7, 13]}), ("sleep_gust", {"straps": [25, 29], "none": [26, 27]}), ("leave_gust", {"straps": 28, "none": 18}), ("gust_out", 33)): pytest.raises(ValueError, limits.fits, {**NEW, k: x})


def test_ground_and_straps_not_told_count_as_wet_and_none():
    for straps, dry, most in (("ON", "ON", 29), ("ON", "OFF", 25), ("OFF", "ON", 13), ("OFF", "OFF", 7)):
        at = lambda g, roof=1: sleep(a={"s_straps": straps, "s_dry": dry, "s_gust": g}, L=NEW, wind=(roof, 60)); assert at(most)["answer"] == W.NONE and at(most + .1)["answer"] == W.NO and "nobody sleeps" in text(at(most + .1))
        go = 34 if straps == "ON" else 18; assert "everybody leaves" in text(at(most, go)) and "everybody leaves" not in text(at(most, go - .1)) and "everybody leaves" in text(at(40)) and "everybody leaves" not in text(at(39))
    assert sleep(ago=9, L=NEW)["answer"] == W.NO; s = said(without(NIGHT, "s_dry")); assert W.sleep(HOUSE, s, TIME, {**NEW}, (1, 60))["answer"] == W.NONE
    assert "Nobody sleeps here like this" in text(sleep(a={"s_straps": "OFF"})); assert sleep(a={"s_dry": "OFF", "s_gust": WET + 1})["answer"] == W.NO and sleep(a={"s_dry": "OFF", "s_gust": WET})["answer"] == W.NONE      # by today's card


def test_measured_wind_on_the_first_page(monkeypatch):
    monkeypatch.setattr(T, "LIMITS", NEW); lv = lambda w, straps: next((x["level"] for x in T.todo({"wind": w}, 0, 0, straps=straps) if x["card"] == T.STORM), 0)
    assert [lv(w, True) for w in (12, 13, 14.5, 15)] == [0, T.SOON, T.SOON, T.DANGER] and [lv(w, False) for w in (5, 6, 7.5, 8)] == [0, T.SOON, T.SOON, T.DANGER]


def test_wind_for_sleeping():
    for g, words in ((DRY, None), (DRY + 1, "nobody sleeps"), (L["gust_out"] - 1, "nobody sleeps"), (L["gust_out"], "everybody leaves")): x = sleep(a={"s_gust": g}); assert (x["answer"] == W.NONE) is (words is None) and (words or "") in text(x)
    assert sleep(a={"s_gust": DRY - 2}, wind=(DRY + .2, 60))["answer"] == W.NO and sleep(wind=(8, 9))["answer"] == tow(wind=(8, 9))["answer"] == W.NO


def test_weights():
    for t, h, good in ((12000, 2360, 1), (12000, 2359, 0), (12250, 2700, 1), (12251, 2700, 0), (12250, 2701, 0), (12250, 2302, 0), (12250, L["hitch_min_lb"], 1), (12250, L["hitch_min_lb"] - 1, 0), (11500, L["hitch_min_lb"] - 1, 0), (11500, L["hitch_min_lb"], 1)): assert (tow(a={"t_total": t, "t_hitch": h})["answer"] == W.NONE) is bool(good), (t, h)


def test_steps_at_both_doors_are_asked_for():
    x = W.sleep(HOUSE, said(without(NIGHT, "s_steps")), TIME, SETTLED, (8, 60), 22); assert x["answer"] == W.NO and [w["title"] for w in x["why"]] == ["Still to be told: " + W.TICKS["s_steps"][1]] and x["why"][0]["card"] == "1-arriving"
    assert max(len(t[1]) for t in W.TICKS.values()) <= 200 - len("Too old, look again: ")      # a question that is cut off loses its last demand


def test_only_a_house_that_is_lived_in_wakes_people():
    """On Away, Arrival and Maintenance the control program keeps some alarms for people aboard to itself."""
    for k in ("AWAY", "ARRIVAL", "MAINT"): assert sleep(mode=k, knob=k)["answer"] == sleep(knob=k)["answer"] == sleep(mode=k)["answer"] == W.NO and "Turn it to Home" in text(sleep(mode=k, knob=k)), k
    for k in ("TRAVEL", "EMERGENCY"): assert sleep(knob=k)["answer"] == W.NO
    for k in W.LIVED_IN: assert sleep(mode=k, knob=k)["answer"] == sleep(mode=k)["answer"] == W.NONE, k


def test_heat_on_the_thermometer_counts_too():
    hot = L["high_c"]; assert "Too hot" in text(sleep(t_out=hot + 5)) and "forecast is wrong" in text(sleep(t_out=hot + 5)) and "Too hot" in text(sleep(t_out=hot + 1, a={"s_high": hot})); x = sleep(t_out=25); assert x["answer"] == W.NO and "warmer than its high" in text(x); assert sleep(t_out=21)["answer"] == W.NONE


def test_a_frosty_night_counts_on_the_day_after(monkeypatch):
    assert sleep(a={"s_last": 4})["answer"] == W.NONE and "Last night was too cold" in text(sleep(a={"s_last": W.TRAY_C})); monkeypatch.setattr(W, "TRAY_TESTED", True)
    assert sleep(a={"s_last": L["low_c"]})["answer"] == W.NONE and "Last night was too cold" in text(sleep(a={"s_last": L["low_c"] - 1}))


def test_scale_under_the_wheels_alone_or_in_kilograms():
    for t in (1000, 6000, 10300, 11100): x = tow(a={"t_total": t}); assert x["answer"] == W.NO and "too little for the whole house" in text(x), t


def test_last_nights_forecast_is_over_at_nine():
    b, put, _, c = bridge(); b.data(0, report()); tell(b, NIGHT); b.tick(1, 8); assert page(put)["answer"] == W.NONE; c[0] += 60; b.data(60, report()); b.tick(61, 9); x = page(put); assert x["answer"] == W.NO and "Strongest gust until morning: still to be told" in text(x)
    tell(b, NIGHT); 
    for h in (10, 22, 23, 0, 3): c[0] += 60; b.data(62, report()); b.tick(63, h); assert page(put)["answer"] == W.NONE, h


def test_a_changed_demand_stops_the_build(tmp_path):
    for i, (p, a, z) in enumerate((("routines/1-arriving", "9¼ ft (2.8 m)", "12 ft (3.7 m)"), ("routines/16-anchors", "5 V alternating", "2 V alternating"), ("guides/2-where-to-park", "over 95 °F (35 °C)", "over 86 °F (30 °C)"), ("guides/2-where-to-park", "within 10 m (33 ft), your", "within 90 m (295 ft), your"))):
        b = tmp_path / str(i); shutil.copytree(ROOT / "handbook", b); f = b / f"{p}.md"; t = f.read_text(encoding="utf-8"); assert a in t; f.write_text(t.replace(a, z), encoding="utf-8"); pytest.raises(ValueError, R.read, b)


def test_house_against_it():
    assert sleep(alarms=["waste tank 80% full: empty it"])["answer"] == W.NONE
    for a in ("backup heater on: main heating is not keeping up", "an alarm nobody has thought of", "stale air: open a window", "strict saver chosen: warmth from the diesel heater", "a leak: waste tank full", "HEAT ALARM DOES NOT ANSWER"): assert sleep(alarms=[a])["answer"] == W.NO
    for k in ({"emergency": ["person"]}, {"mode": "TRAVEL"}, {"mode": "EMERGENCY"}, {"burner_on": True}, {"strict": True, "shore_ok": False}): assert sleep(**k)["answer"] == W.NO
    for k in ({"missing": ["jacks up"]}, {"mode": "HOME"}, {"level_waste": 5}, {"level_fresh": 10}, {"burner_on": True}, {"alarms": ["waste tank full or its sensor broken"]}): assert tow(**k)["answer"] == W.NO


def test_many_random_evenings_against_a_second_plain_reading_of_the_rules():
    """Written apart from may_we.py, only for "no reason found": whenever the page says it, every one of these must be true."""
    r = random.Random(4); found = [0, 0]; far = lambda good, *bad: good if r.random() < .93 else r.choice(bad)
    for _ in range(30000):
        low = r.choice((-20, -16, -14, -6, -4, 1, 4, 9, 11, 15)); out = low + r.choice((3, 8, 3, 8, -4)); gust = far(r.uniform(0, 17), 31, 45, 60); wind = far(min(gust, r.uniform(0, 17)), 38, None); shore = r.choice((True, True, False, None)); soc = far(97, 60, None); ticks = {k: "ON" for k in W.TICKS if r.random() < .985}
        v = {**HOUSE, "t_out": far(out, None), "wind": None if wind is None else wind * .447, "shore_ok": shore, "soc_bms_a": soc, "burner_on": far(False, True), "mode": far("HOME", "TRAVEL", None), "alarms": far([], ["NO HEAT: come"], None)}; age = far(1, 9)
        s = said({**ticks}); s.d.update({"s_low": (float(low), TIME - age * H), "s_high": (float(far(25, 36)), TIME), "s_last": (10.0, TIME), "s_gust": (gust, TIME - H)}); roof = None if wind is None else (wind, 60); hour = far(r.choice((22, 23, 2)), 19, 12, None); x = W.sleep(v, s, TIME, SETTLED, roof, hour)
        if x["answer"] == W.NONE:
            found[0] += 1; t = v["t_out"]; assert t is not None and t >= low - 1 and age <= 8 and wind is not None and max(gust, wind) <= (DRY if "s_dry" in ticks else WET) and shore is not None and v["burner_on"] is False and v["mode"] == "HOME" and v["alarms"] == [] and s.d["s_high"][0] <= 35 and {k for k in W.TICKS if k[0] == "s" and k not in (*W.COLD_TICKS, "s_dry")} <= set(ticks)      # by today's card nobody sleeps without straps
            assert min(low, t) >= 10 and soc is not None if not shore else (min(low, t) >= 10 or hour in (22, 23, 2) and soc == 97 and {"s_lamps", "s_room", "s_post"} <= set(ticks) and min(low, t) >= (L["both_c"] if "s_garden" in ticks else L["room_c"]))
        total, hitch, g = r.uniform(11000, 12300), r.uniform(2000, 2750), r.uniform(0, 26); s = said(ticks); s.d.update({"t_gust": (g, TIME - far(1, 4) * H), "t_total": (total, TIME), "t_hitch": (hitch, TIME)}); y = W.tow({**v, "mode": "TRAVEL"}, s, TIME, SETTLED, roof)
        if y["answer"] == W.NONE: found[1] += 1; assert max(g, wind) <= 22 and total <= 12250 and max(2360, .188 * total) <= hitch <= 2700 and s.age(TIME, "t_gust") <= 3 and v["alarms"] == [] and "t_ice" in ticks
    assert min(found) > 300, found


# --- through the bridge
def report(**k): return link.pack({**{x: y for x, y in HOUSE.items() if not x.startswith(("soc", "level"))}, **{x: y / 100 for x, y in HOUSE.items() if x.startswith("soc")}, "levels": {"fresh": 0, "grey": 0, "waste": 0, "garden": .2}, **k})
def bridge():
    put = []; wire = []; c = [TIME]; b = B.Bridge(lambda t, x: put.append((t, x)), wire.append, up=lambda: c[0]); b.limits = SETTLED
    for _ in range(11): b.data(0, report()); c[0] += 60
    return b, put, wire, c
def tell(b, a): [b.ask(f"SAY {k} {fahr(x) if k in ('s_low', 's_high', 's_last') else x}") for k, x in a.items()]
def page(put, n="sleep"): return json.loads([x for t, x in put if t == f"th01/house/{n}"][-1])


def test_answers_go_nowhere_but_onto_the_page():
    b, put, wire, _ = bridge(); b.data(0, report()); b.tick(0, 20); assert page(put)["answer"] == W.NO; tell(b, NIGHT); b.data(1, report()); b.tick(1, 20); assert page(put)["answer"] == W.NONE and ("th01/house/said/s_low", "51.8") in put and ("th01/house/said/s_storm", "ON") in put and {k for x in wire for k in link.unpack(x)} == {"forecast_low", "forecast_high", "forecast_gust"}      # only the numbers of the forecast go on to the controllers
    tell(b, TRIP); b.data(2, report(mode="TRAVEL")); b.tick(2, 9); assert page(put, "tow")["answer"] == W.NONE and page(put)["answer"] == W.NO and all(v is None for x in wire for v in link.unpack(x).values())
    tell(b, NIGHT); b.data(3, report()); b.tick(3, 12); assert not b.said.d      # arrived: another place, and the trip is over; what was ticked on the way counts for neither


def test_a_wrong_or_set_clock_makes_no_answer_young():
    b, put, _, c = bridge(); b.data(9e5, report()); tell(b, NIGHT); b.tick(9e5, 20); assert page(put)["answer"] == W.NONE; 
    for _ in range(13 * 15): c[0] += 240; b.data(9e5 + 60, report())
    b.tick(9e5 + 60, 20); assert page(put)["answer"] == W.NO and ("th01/house/said/s_low", "None") in put      # the wall clock stood still for thirteen hours
    b, put, _, c = bridge(); b.data(9e5, report()); tell(b, NIGHT); c[0] += 60; b.data(1e5, report()); b.tick(1e5, 20); assert page(put)["answer"] == W.NONE


def test_blind_or_restarted_is_no():
    b, put, _, c = bridge(); b.data(0, report()); tell(b, NIGHT); b.tick(1, 20); assert page(put)["answer"] == W.NONE; b.tick(40, 20); assert page(put)["answer"] == W.NO and "hear" in text(page(put))
    c[0] += 200; b.data(50, report()); assert b.said.d; c[0] += 301; b.data(60, report()); assert not b.said.d      # five minutes unheard: it may stand somewhere else by now
    b, put, _, _ = bridge(); b.data(0, report()); b.tick(1, 20); assert page(put)["answer"] == W.NO


def test_the_strongest_wind_of_the_last_hour_counts():
    b, put, _, c = bridge(); b.data(0, report(wind=17)); tell(b, NIGHT); c[0] += 240; b.data(600, report()); b.tick(600, 20); assert page(put)["answer"] == W.NO; 
    for i in range(62): c[0] += 60; b.data(600 + 60 * i, report())
    b.tick(4261, 20); assert page(put)["answer"] == W.NONE


def test_after_a_start_the_wind_must_be_watched_first(): b = B.Bridge(lambda t, x: put.append((t, x)), lambda x: None, up=lambda: TIME); put = []; b.limits = SETTLED; b.data(0, report()); tell(b, NIGHT); b.tick(1, 20); assert page(put)["answer"] == W.NO and "1 minutes only" in text(page(put))


def test_a_spoiled_limits_file_stops_neither_bridge_nor_page(tmp_path, monkeypatch):
    monkeypatch.setattr(limits, "HERE", tmp_path)
    for x in ([1], {"battery_c": 10, "both_c": -15}, {**L, "gust_out": None}, {**L, "sleep_gust": {"straps": [0, 400], "none": [0, 0]}}, {**L, "sleep_gust": None}, {**L, "leave_gust": {"straps": 20, "none": 45}}, {**L, "wind": []}, {**L, "both_c": float("nan")}, {**L, "open": [["never"]]}): (tmp_path / "limits.json").write_text(json.dumps(x)); assert limits.load() is None, x
    b, put, _, _ = bridge(); monkeypatch.setattr(T, "LIMITS", {"battery_c": 10}); b.data(1, report()); b.tick(1, 20); assert "fault" in dict(put)["th01/house/todo"]


def test_a_fault_in_the_page_is_a_no(monkeypatch):
    monkeypatch.setattr(W, "house", lambda *a: 1 / 0); x = W.both(HOUSE, said(NIGHT), TIME, SETTLED, (3, 60), False); assert x["sleep"]["answer"] == x["tow"]["answer"] == W.NO


def test_answers_fit_the_broker():
    for v in ({}, {"alarms": [f"{'ü' * 190} {i}" for i in range(12)], "missing": ["x" * 90] * 12}):
        for x in W.both(v, W.Said(), TIME, L, None, False).values(): assert x["answer"] == W.NO and len(json.dumps(x, ensure_ascii=False).encode()) < 4000


# --- the screens
def test_screens_offer_every_question_and_nothing_else():
    ui = (S / "ha/ui-lovelace.yaml").read_text(encoding="utf-8"); made = yaml.safe_load(make.OUT.read_text(encoding="utf-8"))["mqtt"]; asked = set(re.findall(r"(?:switch|number)\.th01_(\w+)", ui)); assert asked == {*W.TICKS, *W.NUMBERS} == {x["unique_id"][5:] for k in ("switch", "number") for x in made[k]}
    s = W.Said()
    for x in made["switch"]: assert s.hear(0, x["payload_on"]) and s.hear(0, x["payload_off"]) and x["command_topic"] == "ask/mode" and len(x["payload_on"]) <= 40
    for x in made["number"]: assert s.hear(0, x["command_template"].replace("{{ value }}", str(float(x["min"]))))
    assert {c for c in (*W.CARD.values(), W.LEAVE, W.WIND, *(c for *_, c in L["open"])) if c} <= {f.stem for f in (ROOT / "handbook").glob("*/*.md")}
    for a in ("sleep", "tow"): assert f"sensor.th01_{a}" in ui
    assert "This is no yes" in ui and not re.search(r"\b(certified|approved|is safe)\b", ui, re.I)


def test_advice_on_the_first_page_uses_the_same_limits():
    for shore, line in ((True, L["both_c"]), (False, L["battery_c"])): assert any("Too cold" in x["title"] for x in T.todo({"t_out": line - .1, "shore_ok": shore}, 0, 0)) and not any("Too cold" in x["title"] for x in T.todo({"t_out": line, "shore_ok": shore}, 0, 0))


def test_no_night_on_battery_before_its_switch():
    full = dict.fromkeys(("soc_shunt_a", "soc_bms_a", "soc_shunt_b", "soc_bms_b"), 100); x = sleep(a={"s_low": 20, "s_high": 34}, t_out=32, **full, shore_ok=False)
    assert W.NIGHT_SWITCH is False and x["answer"] == W.NO and "still to be built" in text(x) and sleep(a={"s_low": 20, "s_high": 34}, t_out=32, **full, shore_ok=True)["answer"] == W.NONE


def test_hot_days_and_the_charge_for_a_mild_night(monkeypatch):
    monkeypatch.setattr(W, "NIGHT_SWITCH", True)      # the charge by itself, as it counts once the switch is in
    hot = L["high_c"]; assert sleep(a={"s_high": hot})["answer"] == W.NONE and "Too hot" in text(sleep(a={"s_high": hot + .2})) and W.sleep(HOUSE, said(without(NIGHT, "s_high")), TIME, SETTLED, (8, 60), 22)["answer"] == W.NO
    for low, say in ((L["low_c"] - .5, True), (L["low_c"] + .5, False)): x = sleep(a={"s_low": low}, t_out=low + 5); assert x["answer"] == W.NO and ("by day either" in text(x)) == say, low      # colder than the quick start's line nobody stays, awake or not
    full = lambda x: dict.fromkeys(("soc_shunt_a", "soc_bms_a", "soc_shunt_b", "soc_bms_b"), x)
    need = L["battery_pct"]; night = lambda x, low=20, **k: sleep(a={"s_low": low, "s_high": 34}, t_out=32, **{**full(x), "shore_ok": False, **k})
    for low in (L["battery_c"], 20, 30): assert night(need + 1, low)["answer"] == W.NONE and "Too little" in text(night(need, low)) and night(need + 1, low, soc_bms_b=need - 5)["answer"] == night(need + 1, low, soc_bms_a=None)["answer"] == W.NO and night(20, low, shore_ok=True)["answer"] == W.NONE, low


def test_a_forecast_proved_wrong_stays_out_until_a_new_one_is_typed():
    for k, bad, good in (("s_high", {"t_out": 32}, None), ("s_gust", {"wind": 9}, None), ("s_low", {"t_out": 8}, None)):
        b, put, wire, c = bridge(); b.data(0, report()); tell(b, NIGHT); b.tick(1, 16); assert page(put)["answer"] == W.NONE
        b.data(2, report(**bad)); b.tick(3, 16); assert page(put)["answer"] == W.NO and "forecast is wrong" in text(page(put)), k
        for i in range(70): c[0] += 60; b.data(4 + 60 * i, report())
        b.tick(4150, 17); assert page(put)["answer"] == W.NO and "forecast is wrong" in text(page(put)) and ("th01/house/said/" + k, "None") in put, k      # an hour later, all is mild again
        f = b.forecast(); assert (f["forecast_high"] >= 32, f["forecast_gust"] >= 9, f["forecast_low"] <= 8)[("s_high", "s_gust", "s_low").index(k)], (k, f)      # the controllers keep the worst that was measured
        tell(b, {k: NIGHT[k]}); b.tick(4151, 17); assert page(put)["answer"] == W.NONE, (k, text(page(put)))
    b, put, _, c = bridge(); b.data(0, report()); tell(b, TRIP); b.data(1, report(mode="TRAVEL", wind=9)); assert b.said.get(c[0], "t_gust") is None


def test_what_the_house_has_measured_since_yesterday_counts():
    s = said(NIGHT); s.out = {TIME // H - 30: (20, 40)}; x = W.sleep(HOUSE, s, TIME, SETTLED, (8, 60), 22); assert x["answer"] == W.NO and "Too hot: 40" in text(x)
    s.out = {TIME // H - 40: (-9, 40)}; assert W.sleep(HOUSE, s, TIME, SETTLED, (8, 60), 22)["answer"] == W.NONE
    s.out = {TIME // H - 14: (-1, 5)}; assert "Last night was too cold: -1" in text(W.sleep(HOUSE, s, TIME, SETTLED, (8, 60), 22))


def test_nine_oclock_counts_when_the_clock_jumps_over_it():
    for a, z, gone in ((22, 10, True), (8, 9, True), (10, 11, False), (22, 23, False), (23, 3, False)):
        b, _, _, _ = bridge(); b.data(0, report()); b.tick(0, a); tell(b, NIGHT); b.tick(1, z); assert ("s_low" not in b.said.d) is gone, (a, z)
    b, _, _, _ = bridge(); b.data(100, report()); b.tick(100, 22); tell(b, NIGHT); b.tick(99.5, 21); assert "s_low" in b.said.d and None not in b.forecast().values()      # set back over a full hour: the evening's forecast stays


def test_an_order_to_leave_stays_after_a_lull():
    """The forecast said 40 mph, the roof has had more: the page may not become milder when the wind drops for an hour."""
    b, put, _, c = bridge(); b.data(0, report()); tell(b, {**NIGHT, "s_gust": 40, "s_low": -8}); b.tick(1, 20); assert "everybody leaves" in text(page(put)); b.data(2, report(wind=21, t_out=-10))
    for i in range(70): c[0] += 60; b.data(4 + 60 * i, report())
    b.tick(4150, 21); x = page(put); assert "everybody leaves" in x["why"][0]["title"] and "Nobody stays aboard" in text(x) and "Too cold: -10" in text(x)
    b, put, _, c = bridge(); b.data(0, report()); tell(b, {**NIGHT, "s_gust": 13}); b.data(2, report(wind=8))      # 17.9 mph, with half a step of the sensor 19
    for i in range(70): c[0] += 60; b.data(4 + 60 * i, report())
    b.tick(4150, 21); assert page(put)["answer"] == W.NO


def test_page_two_says_the_same_in_both_units(tmp_path):
    f = tmp_path / "h/routines/2-before-driving-off.md"; shutil.copytree(ROOT / "handbook", tmp_path / "h"); t = f.read_text(encoding="utf-8"); n = 0
    for a, z in (("3 L (3 qt)", "3 L (5 qt)"), ("2 L (2 qt)", "4 L (2 qt)"), ("4 L (1 gal)", "14 L (1 gal)"), *((x, f"{int(x.split()[0]) + 5}{x[x.index(' '):]}") for x in dict.fromkeys(re.findall(r"\d+ mph \(\d+ km/h\)", t)))):
        assert a in t; f.write_text(t.replace(a, z, 1), encoding="utf-8"); n += 1; pytest.raises(ValueError, R.read, tmp_path / "h")
    assert n >= 7


def test_the_battery_counts_from_ten_in_the_evening():
    """Card 4: 90% at 19:00 proves nothing about the night. Mild nights on outside power are free of it."""
    cold = lambda hour, **k: sleep(t_out=6, a={"s_low": 5, "s_gust": 8}, hour=hour, **k)
    for h in (22, 23, 0, 3, 8): assert cold(h)["answer"] == W.NONE, (h, text(cold(h)))
    for h in (None, 9, 12, 19, 21): x = cold(h); assert x["answer"] == W.NO and x["count"] == 1 and "Not yet" in text(x) and "Read it again at 22:00" in text(x), h
    assert "Not yet" in text(cold(19, soc_shunt_a=60)); x = text(cold(20, soc_shunt_a=60)); assert "leave now" in x and "Not yet" not in x and all("leave now" in text(cold(h, soc_bms_b=88)) for h in (20, 21, 22)); assert sleep(hour=19)["answer"] == W.NONE
    b, put, _, _ = bridge(); b.data(0, report(t_out=6)); tell(b, {**NIGHT, "s_low": 5, "s_gust": 8}); b.tick(1, 19); assert "Not yet" in text(page(put)); b.data(2, report(t_out=6)); b.tick(2, 22); assert "Not yet" not in text(page(put))


def test_the_rear_steps_out_of_use_refuse_the_night_whatever_is_ticked():
    [x] = [o for o in L["open"] if "rear steps are out of use" in o[1]]; assert x[0] == "sleep"; y = sleep(L={**SETTLED, "open": [x]}); assert y["answer"] == W.NO and y["count"] == 1 and "rear steps are out of use" in text(y)


def test_a_half_that_sinks_in_the_night_wakes_nobody_by_this_page():
    cold = lambda hour, soc, **k: text(sleep(t_out=6, a={"s_low": 5, "s_gust": 8}, hour=hour, soc_shunt_a=soc, **k))
    assert "leave now" in cold(21, 85) and "leave now" in cold(23, 85) and "Nobody goes to bed" in cold(3, 85) and "leave now" in cold(3, 78)
    x = cold(23, 85, alarms=["THE FRAME IS LIVE: stay inside"]); assert "Stay inside" in x and "Into the vehicle" not in x
