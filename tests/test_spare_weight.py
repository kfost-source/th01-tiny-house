# SPDX-License-Identifier: GPL-3.0-or-later
"""Checks on the spare weight study (DEC-021). Needs numba and pvlib; skipped where they are missing."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd, pytest
pytest.importorskip("numba"); pytest.importorskip("pvlib")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "garden"))
import spare_weight as W, spare_weight_days as D  # noqa: E402
S = pd.read_csv(W.HERE / "spare_weight_summary.csv").set_index(["garden", "case"]); USE = "damper in use"


def test_weights_by_hand():
    k = [D.kilos(c) for c in list(D.CASES.values())[:7]]; assert k == pytest.approx([0, 0, -20, 6, 20, 20 + 1.275 * 34, 20 + 2.3 * 34 + 5 * 17 + 6 + 5])


def test_stored_results_belong_to_these_inputs():
    for n, c in D.CASES.items(): assert S.loc[(USE, n), "kg"] == pytest.approx(D.kilos(c), abs=0.06), n


def test_shelves_fit_the_floor_plan():
    f = W.fit_check(); assert f == json.load(open(W.HERE / "spare_weight_fit.json")); assert not f["misses"] and f["garden_floor_share"] < .20
    assert sum(f["new_shelves_m2"].values()) >= W.FIT and f["new_shelves_m2"]["shelves at the desk place"] == pytest.approx(D.DESK) and f["panels_in_the_aisle"] == W.FIT_PANELS
    assert "desk" in W.H.K.C["plans"][W.H.K.CHOSEN]["boxes"]           # the plan is put back


def hours(sun, lamp, rest, n=48):
    """Constant sun on both planes in W/m2, lamps and house in W."""
    return pd.DataFrame(dict(flat=[sun] * n, tilt50=[sun] * n, lamp=[lamp] * n, total_w=[rest + lamp * (1 + D.LF)] * n))


def test_battery_books():
    off = np.zeros(48, bool); cap = 6 * D.PACK * D.USABLE
    lost, out, spill, soc = D.dispatch(hours(0., 1000., 500.), off, 8, 6)          # no sun: lamps stop at a quarter full, the house goes on until the battery is empty
    assert (1.0 - lost[0]) == pytest.approx(1.0); used = (1 - lost).sum() * (1 + D.LF); assert used + 24 - out.sum() == pytest.approx(cap / 2, abs=1e-6); assert lost[-1] == 1 and out[-1] == pytest.approx(.5)
    lost, out, spill, soc = D.dispatch(hours(1000., 1000., 500.), off, 8, 6); assert lost.sum() == out.sum() == 0 and soc[-1] == pytest.approx(cap)
    lost, out, *_ = D.dispatch(hours(0., 1000., 500.), ~off, 8, 6); assert lost.sum() == 0 and out.sum() == pytest.approx(48 * (.5 + 1 + D.LF) - cap / 2)          # winter mode: outside power runs the lamps


def test_the_lamp_setting_is_put_through():
    W.lamps(3.2); assert W.C.MOLKWH == W.H.MOLKWH == pytest.approx(3.2 * .9 * 3.6); W.lamps(W.LAMP0); assert W.C.MOLKWH == pytest.approx(2.8 * .9 * 3.6)


def test_today_is_the_crop_study():
    """With nothing added the month averages stay within 1% of the crop report's five-city mean of 535 g/day."""
    assert S.loc[(USE, "today"), "grams_month_average"] == pytest.approx((603 + 619 + 516 + 473 + 463) / 5, rel=.01)


def test_every_step_adds_food():
    g = [S.loc[(USE, n), "grams"] for n in list(D.CASES)[:7]]; assert all(b > a + 5 for a, b in zip(g, g[1:]))
