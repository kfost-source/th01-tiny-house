# SPDX-License-Identifier: GPL-3.0-or-later
import json, sys
from pathlib import Path
import pytest
pytest.importorskip("numpy"); pytest.importorskip("scipy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sim" / "towing"))
import gooseneck as Q  # noqa: E402
import linear as L  # noqa: E402
from loads import axle_for, props  # noqa: E402
R = json.loads((Path(Q.__file__).parent / "results" / "gooseneck.json").read_text(encoding="utf-8"))


@pytest.fixture()
def house(monkeypatch):
    monkeypatch.setitem(Q.T, "aero_area", 0); monkeypatch.setitem(Q.T, "aero_x", 0)
    it = Q.items(total=Q.CAP); a = axle_for(it, .18); return props(it, a, Q.W), a


def test_filled_house_weighs_the_cap_and_loads_the_hitch(house):
    assert house[0]["m"] == pytest.approx(Q.CAP) and house[0]["frac"] == pytest.approx(.18)


def test_ball_over_the_axle_matches_the_separate_hand_model(house):
    t, a = house; tk = Q.truck(Q.MAIN, t["tongue"], overhang=0.0); r = L.rig(t, a, truck=tk, relax=False, aero=False)
    r.update(m1=1e-3, J1=1e-3, trailer_axles=[(a, sum(c for _, c in r["trailer_axles"]))])
    assert L.sway(r, 29.17)[0] == pytest.approx(Q.light_truck(t, a, 29.17, r["truck_axles"][1][1], tk["wheelbase"]), rel=.01)


def test_more_load_on_the_hitch_is_steadier():
    z = [m["planned"]["left105"] for m in R["map"] if m["rear"] == 8.25 and m["weight"] == "cap"]
    assert z == sorted(z, reverse=True)


def test_bumper_pull_numbers_come_back():
    assert R["old"] == pytest.approx([.046, .010], abs=.002)


def test_big_model_stays_close_to_the_flat_one():
    assert all(-.01 < c["damping"] - c["chrono_damping"] < .04 for c in R["cases"].values())
