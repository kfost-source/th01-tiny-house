# SPDX-License-Identifier: GPL-3.0-or-later
"""A bed dies after more than four dark days in a row and feeds again only after its wait; the page's figures come from the saved results."""
from pathlib import Path
import sys
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "garden"))
import spare_weight, spare_weight_days, crop_optimizer, house  # noqa: E401,E402  spare_weight first, it finds the house model

KEPT = [(m, dict(vars(m))) for m in (crop_optimizer, house, spare_weight, spare_weight_days)]
import dark_spells as K  # noqa: E402  changes the sun in the shared house model as soon as it is loaded

for m, was in KEPT: vars(m).update(was)      # so that the tests after this one get the plain model back


def test_four_dark_days_are_survived():
    assert K.fed([0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0], 10).all()


def test_the_fifth_kills_and_the_wait_starts_again():
    x = K.fed([0] + [1] * 5 + [0] * 12, 10); assert x[:5].all() and not x[5:15].any() and x[15:].all()


def test_a_short_dark_spell_stops_young_plants_but_does_not_kill_them():
    x = K.fed([1] * 5 + [0] * 5 + [1] * 2 + [0] * 6, 10); assert not x[4:16].any() and x[16:].all()


def test_saved_results_and_the_page():
    r = pd.read_csv(ROOT / "garden/dark_spells.csv"); f = pd.read_csv(ROOT / "garden/shore_power_food.csv")
    assert (r[r.outside_power != "none"].dark_days_a_year_lamps == 0).all() and (r.dead_after_dark_lamps <= r.as_before + .1).all()
    f = f[(f.lamp_umol_j == 2.8) & (f.skylight_m2 == 2.0) & (f.leaf_m2 == 2.28)]; m = r.merge(f, on=["place", "outside_power", "site"]); assert len(m) == 30 and ((m.as_before - m.year_after_losses).abs() < 1.5).all()
    row = next(x for x in (ROOT / "reports/gate-1/food-choices.md").read_text(encoding="utf-8").splitlines() if x.startswith("| **Food, g/day**")); a = r[r.place == "6 panels"].groupby("outside_power").dead_after_dark_lamps.mean()
    assert [int(x.strip(" *")) for x in row.split("|")[2:5]] == [round(a[k]) for k in ("up to 12 kWh a day", "up to 4 kWh a day", "none")]
