# SPDX-License-Identifier: GPL-3.0-or-later
"""Checks the hand sums behind SAF-18, that no event or fault is skipped, and that text and report are up to date.
It cannot tell whether a real mixer behaves as its sheet says."""
import importlib.util
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parent.parent; HERE = ROOT / "sim/safety"
spec = importlib.util.spec_from_file_location("tap_temperature", HERE / "tap_temperature.py"); tt = importlib.util.module_from_spec(spec); spec.loader.exec_module(tt)
A, B, C, DD = tt.D["designs"]; NORMAL = "normal use at every setting"
bad = lambda rows: [r for r in rows if r["verdict"] != "PASS"]


def test_hand_sums():
    # 3 L vessel from 2.7 to 1.2 bar: 3 * (1 - 2.2 / 3.7) = 1.216 L; at 5 L/min 14.6 s
    assert tt.vessel_l(3, 2.7, 1.2) == pytest.approx(1.216, abs=0.001)
    # Heater inlet without check valve: 1.216 - 0.43 L of cold pipe = 0.786 L of tank water = 9.4 s at 5 L/min
    assert tt.run(B, "shower", "leak alarm shuts main valve and XV-102")["over_s"] == pytest.approx(9.4, abs=0.2)
    # 1.7 kW into 8 L/min: 1700 * 60 / (8 * 4186) = 3.05 K, so water that cools 3 K stays near 40 °C for 10 minutes
    assert tt.loop(lambda t: 8, drop=3.046)["peak"] == pytest.approx(40, abs=0.2)


def test_burn_times():
    assert tt.burn_time(60, "adult_deep") == pytest.approx(5) and tt.burn_time(60, "child_deep") == pytest.approx(1)
    assert tt.burn_time(52.5, "adult_deep") == pytest.approx((300 * 30) ** 0.5)      # half way on a logarithmic line
    for x in range(44, 90): assert tt.burn_time(x, "child_deep") <= tt.burn_time(x, "adult_deep")


def test_nothing_is_skipped():
    for d in tt.D["designs"]:
        r = tt.singles(d, "shower"); f = tt.faults_of(d)
        assert {x["event"] for x in r} == set(tt.D["events"]) and {y for x in r for y in x["faults"]} == set(f)
        assert len(tt.pairs(d, "shower")) == len(f) * (len(tt.D["events"]) - 1) + len(f) * (len(f) - 1) // 2


def test_known_faults_are_found():
    assert tt.run(A, "basin", NORMAL)["peak"] == 51
    assert tt.run(B, "shower", NORMAL, (tt.STUCK,))["child"]
    assert tt.run(DD, "shower", NORMAL, (tt.STUCK, tt.CSTUCK))["peak"] == 60
    assert tt.run(B, "shower", "hot water lost")["verdict"] == "PASS"


def test_change_passes_single_faults_and_each_part_is_needed(monkeypatch):
    every = lambda: [r for t in tt.D["taps"] for r in tt.singles(DD, t)]
    assert not bad(every()) and not any(r["early"] for r in every())
    for key, worse in dict(central=None, heater_check=False, cutout_c=88, open_shut_taps=False, topup_limited=False).items():
        with monkeypatch.context() as m:
            m.setitem(tt.D["designs"][DD], key, worse)
            assert bad(every()), key + " could be left out"


def test_text_and_report_are_up_to_date():
    assert (HERE / "tap_temperature.txt").read_text(encoding="utf-8") == tt.text()
    rep = (ROOT / "reports/gate-3/tap-temperature.md").read_text(encoding="utf-8")
    n = lambda d, t: (len(bad(tt.singles(d, t))), len(tt.singles(d, t)))
    assert "At the shower %d of %d single events do not pass, at the basin %d of %d" % (*n(A, "shower"), *n(A, "basin")) in rep
    p = tt.pairs(DD, "shower"); assert f"{len(bad(p))} of {len(p)} pairs" in rep
    assert "%.0f °C for 2 s" % tt.loop(tt.pause, False)["peak"] in rep
