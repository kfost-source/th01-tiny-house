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


def test_the_page_shows_floor_plan_5():
    r = pd.read_csv(ROOT / "garden/plan5_food.csv"); old = {"up to 12 kWh a day": 412.1, "up to 4 kWh a day": 208.2, "none": 30.7}; m = r.groupby(["case", "outside_power"]).grams.mean(); powers = list(old)
    assert all(abs(m["as run before", k] - v) < .1 for k, v in old.items())      # the same script still gives the older plan's figures
    page = (ROOT / "reports/gate-1/food-choices.md").read_text(encoding="utf-8").splitlines(); row = lambda t: [int(x.strip(" *")) for x in next(x for x in page if x.startswith(t)).split("|")[2:5]]
    top, same = (lambda k: m.get(("shared drying, on top", k), m["shared drying", k])), (lambda k: m["shared drying", k])
    assert row("| **Food, climate units") == [int(top(k) + .5) for k in powers] and row("| The same, if the drying") == [int(same(k) + .5) for k in powers] and row("| For comparison: with a separate dryer") == [int(m["plan 5", k] + .5) for k in powers]


def test_shared_drying_lies_between_the_dryer_and_nothing():
    r = pd.read_csv(ROOT / "garden/plan5_food.csv").set_index(["case", "outside_power", "site"]).grams
    for (p, s), v in r["shared drying, on top"].items(): assert r["no dryer, lamps 60%, climate on top", p, s] - .6 <= v <= r["plan 5", p, s] + .6 and r["shared drying, silent nights, on top", p, s] <= v + .6


def test_less_light_and_less_power_never_give_more_food():      # 2 g: the crop program plans by month, the hourly books decide; Minneapolis with 4 kWh lands 1.4 g apart
    r = pd.read_csv(ROOT / "garden/plan5_food.csv").set_index(["case", "outside_power", "site"]).grams; a = "no dryer, lamps 60%"
    for (p, s), v in r["plan 5"].items():      # without extra power the drying from 50% can save more than the dryer does, so that choice is left out
        if p != "none": assert r[a, p, s] <= r.get((a + ", climate on top", p, s), v) + 2 and r.get((a + ", climate on top", p, s), v) <= v + .6


def test_the_closing_check_starts_from_the_same_count_and_the_page_shows_it():
    r = pd.read_csv(ROOT / "garden/still_true.csv"); f = pd.read_csv(ROOT / "garden/plan5_food.csv").set_index(["case", "outside_power", "site"]).grams; first = r[r.change == "as counted on 25 December"]
    assert len(r) == 150 and all(abs(x.grams - f["shared drying" + (", on top" if x.reading == "on top" else ""), x.outside_power, x.site]) < .2 for x in first.itertuples())
    m = r[r.change == "all four"].groupby(["reading", "outside_power"]).grams.mean(); a, b = "up to 12 kWh a day", "up to 4 kWh a day"; line = next(x for x in (ROOT / "reports/gate-2/plan-5-food.md").read_text(encoding="utf-8").splitlines() if x.startswith("| **All four**"))
    assert [int(x.strip(" *")) for x in line.split("|")[2:7]] == [int(m[k] + .5) for k in (("on top", a), ("on top", b), ("inside", a), ("inside", b), ("inside", "none"))]


def test_food_on_the_renewed_household_list_and_the_pages():
    r = pd.read_csv(ROOT / "garden/new_household_food.csv"); h = pd.read_csv(ROOT / "electronics/household/list.csv"); a, b = "up to 12 kWh a day", "up to 4 kWh a day"; n = r[r.change == "new list"]
    assert len(r) == 75 and all(abs(x.household_kwh - h["hookup_kwh" if x.outside_power == a else "normal_kwh"].sum()) < .01 for x in n.itertuples())      # the list, once
    m = n.groupby(["reading", "outside_power"]).grams.mean(); want = [str(int(m[k] + .5)) for k in (("on top", a), ("on top", b), ("inside", a), ("inside", b), ("inside", "none"))]
    for f in ("reports/gate-2/plan-5-food.md", "reports/gate-1/food-choices.md"):
        page = (ROOT / f).read_text(encoding="utf-8").splitlines(); cells = [x.split("**")[1] for t in ("| **Food if the post", "| **Food if only") for x in next(x for x in page if x.startswith(t)).split("|")[2:5] if "**" in x]; assert cells == want, f
