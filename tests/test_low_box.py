# SPDX-License-Identifier: GPL-3.0-or-later
"""Hatch of the low power box, the coil sums and the hours on a 30 A post keep what reports/gate-3/wiring-post-and-relays.md says."""
import json, math, sys
from pathlib import Path
import pytest, yaml
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "electronics/power")); import coil_hold as K, wiring as W
load = lambda p: yaml.safe_load((ROOT / p).read_text(encoding="utf-8")); Q = load("electronics/power/low_box.yaml"); P = load("cad/route/plans/gooseneck-7400.yaml")


def test_hatch_clear_of_ice_and_ladder():
    at = lambda k, n: next(x for x in P[k] if x["name"] == n)
    assert at("blocks", "low power box")["boxes"] == [Q["box"]] and next(o for k in P.values() if isinstance(k, list) for o in k if isinstance(o, dict) and o.get("name") == "bath window")["u"] == Q["window"]
    x0, x1 = Q["hatch"]["x"]; z0, z1 = Q["hatch"]["z"]; b = Q["box"]
    assert Q["ice"][1] + 15 <= x0 and x1 + 15 <= Q["window"][0] and b[0] < x0 and x1 < b[1] and b[4] < z0 and z1 < b[5]


def test_open_lid_covers_the_hands_and_leaves_room():
    """The hinge lies at the lid's plate, inside the pocket. Reach is measured from the wall's face."""
    L = Q["lid"]; z0, z1 = Q["hatch"]["z"]; a = math.radians(L["props"]); long = z1 - z0 - 2 * L["gap"]; deep = L["back"] + L["rim"]; reach = long * math.cos(a) + L["rim"] * math.sin(a) - deep
    assert reach == pytest.approx(233, abs=1) and long - long * math.sin(a) > 170


def test_shut_lid_lies_inside_the_wall_and_the_open_rim_clears_it():
    L = Q["lid"]; deep = L["back"] + L["rim"]; assert L["back"] >= 0 and deep + L["t"] == L["recess"]
    for deg in range(0, 71):      # from shut to open: a rim point that rises over the hinge has to be outside the wall's face
        t = math.radians(deg); s, r = L["rim_starts"], L["rim"]; out, up = s * math.sin(t) + r * math.cos(t), -s * math.cos(t) + r * math.sin(t); assert up < 0 or out >= deep + 5, deg
    x0, x1 = Q["hatch"]["x"]; z0, z1 = Q["hatch"]["z"]; assert x1 - x0 - 2 * L["seat"] == 256 and z1 - z0 - L["seat"] == 258
    a, b = L["slot"]["x"]; assert b - a >= L["slot"]["cable"] + 4 and x0 + L["seat"] <= a and b + L["seat"] <= x1 and z0 - Q["box"][4] == 13


def test_the_lid_shuts_with_the_cord_in():
    q, L = Q["plugged_in"], Q["lid"]; x0, x1 = Q["hatch"]["x"]; low = Q["hatch"]["z"][0]; i, p, s = q["inlet"], q["plug"], L["slot"]
    assert q["pocket"] - L["recess"] - max(i["y"], p["y"]) >= q["free"] and q["pocket"] < Q["box"][3] - Q["box"][2]
    assert x0 + L["seat"] <= min(a for a, _ in q["others"].values()) and max(b for _, b in q["others"].values()) + 10 <= i["x"][0] and i["x"][1] <= x1 - L["seat"] and i["z"][1] < Q["box"][5]
    y = s["y"]; mid = q["pocket"] - 5 - i["y"] / 2; assert y[0] == 0 and y[1] >= mid + s["cable"] / 2 + 4 and Q["box"][5] - i["z"][1] >= q["wires"]      # the cord hangs under the plug's middle, 5 from the back
    assert sum(p["x"]) == sum(s["x"]) == sum(i["x"]) and p["z"][1] == i["z"][0] and p["z"][0] - q["pull"] > low + L["seat"]      # plug right over the slot, room to pull it


def test_ice_energy(): assert .2 * 9.81 * (Q["ice_z"] - Q["hatch"]["z"][1]) / 1000 == pytest.approx(4.2, abs=.1)


def test_saving_of_the_small_relays():
    T = W.tally(); m = "off the grid, room unit only"; w = {k: K.ways(v["pull"], v["hold"]) for k, v in K.RELAYS.items()}; save = lambda x: sum(T[k]["w"][m] * (1 - w[k][x] / K.RELAYS[k]["pull"]) for k in w)
    assert save("circuit") == pytest.approx(21.5, abs=.6) and save("linear") == pytest.approx(15.7, abs=.6) and save("resistor") == pytest.approx(5.6, abs=.5) and all(v["dark_ms"] > 100 for v in w.values())


def test_highest_hour_on_a_30_A_post():
    R = json.loads((ROOT / "electronics/power/post_hour.json").read_text(encoding="utf-8")); assert len(R) == 5 and max(r["all"]["kw"] for r in R) == 3.96 and max(r["lived in"]["kw"] for r in R) == 3.78
    assert all(r["walk, 120 V, garden unit helps"]["A"]["lowest_percent"] >= 49 and r["walk, 108 V, garden unit helps"][b]["all_heat_kwh_a_year"] == 0 for r in R for b in "AB")


def test_doorway_fan_waits_for_a_press():
    h = W.running(); assert "DOORFAN" in h.run and "DOORFAN" not in h.copy().set(DFOFF=False).set(DFOFF=True).run
    g = h.set(RGR=False).set(RGR=True); assert "DOORFAN" not in g.run      # gas gone again: it rests until somebody presses ON


@pytest.mark.parametrize("event", [dict(CAN13=False), dict(DTAPE=False), dict(DTROF=False)])
def test_full_can_or_wet_tray_darkens_the_dosing_machine(event):
    all_ = {"DOSING", "XVREJECT", "GARDENFEED"}; h = W.running(); assert all_ <= h.run and "CANLAMP" not in h.run
    h.set(**event); assert not all_ & h.run and {"CANLAMP", "GARDENPUMPS"} <= h.run; h.set(**dict.fromkeys(event, True)); assert not all_ & h.run and "CANLAMP" in h.run
    assert all_ <= h.set(CANR=True).set(CANR=False).run
    g = W.running().set(**event).set(CANR=True); assert "DOSING" not in g.run      # reset held down while the can is full


def test_can_taken_out_and_gas_at_the_dosing_machine():
    all_ = {"DOSING", "XVREJECT"}; h = W.running().set(CANIN=False); assert not (all_ | {"CANLAMP"}) & h.run and all_ <= h.set(CANIN=True).run
    g = W.running().set(RGR=False); assert not (all_ | {"CANLAMP"}) & g.run and not (all_ | {"CANLAMP"}) & g.set(CANR=True).run


BACK = dict(DTROF=True, CAN13=True, CAN9=True)
def pull(h): return h.set(DPLG=False).set(DTROF=False, CAN13=False, CAN9=False)      # both plugs: the short pins part first, then floats and trough read "bad"


def test_daily_emptying_ends_without_a_reset():
    """Handbook page 17: plugs first, trough, can; back: can, trough, plugs last."""
    all_ = {"DOSING", "XVREJECT"}; h = pull(W.running()); assert not (all_ | {"CANLAMP"}) & h.run
    h.set(CANIN=False); assert not (all_ | {"CANLAMP"}) & h.run; h.set(CANIN=True); assert not (all_ | {"CANLAMP"}) & h.run
    assert "CANLAMP" in h.copy().set(DTAPE=False).run      # the tray is watched all the time
    h.set(**BACK); assert not all_ & h.run; assert all_ <= h.set(DPLG=True).run and "CANLAMP" not in h.run


@pytest.mark.parametrize("event", [dict(CAN13=False), dict(DTAPE=False), dict(DTROF=False)])
def test_a_real_stop_outlives_the_emptying(event):
    """Wet or full first, then everything pulled, reset pressed too early, everything dry and back: dark until a reset with all in place."""
    all_ = {"DOSING", "XVREJECT"}; h = pull(W.running().set(**event)).set(CANIN=False).set(CANR=True).set(CANR=False).set(DTAPE=True, **BACK).set(CANIN=True).set(DPLG=True)
    assert not all_ & h.run and "CANLAMP" in h.run and all_ <= h.set(CANR=True).set(CANR=False).run


def test_wet_trough_plugged_in_again_stops():
    h = pull(W.running()).set(CAN13=True, CAN9=True).set(DPLG=True); assert "DOSING" not in h.run and "CANLAMP" in h.run


def test_every_line_has_its_own_number():
    n = [l["n"] for s in W.C["sheets"] for l in s["lines"]]; assert len(n) == len(set(n))


def test_nine_litres_stop_the_water_only():
    h = W.running().set(CAN9=False); assert "GARDENFEED" not in h.run and "DOSING" in h.run
