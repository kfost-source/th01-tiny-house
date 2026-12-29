# SPDX-License-Identifier: GPL-3.0-or-later
"""Checks on the garden calendar, the VT-21 table, the menu and the grow trial. Reads the stored results; needs only pandas."""
import importlib.util, sys
from pathlib import Path
import pandas as pd, pytest
ROOT = Path(__file__).resolve().parent.parent; Y = ROOT / "garden/year"; sys.path.insert(0, str(ROOT / "garden"))
import garden_year as G  # noqa: E402
_spec = importlib.util.spec_from_file_location("grow_trial_size", ROOT / "tests/grow-trial/size.py"); size = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(size)  # own name: electronics/power has a size.py too
D, R = G.books()


def test_vt21_adds_up_to_the_food_study():
    t = pd.read_csv(Y / "vt21_seasons.csv").set_index(["site", "season"]); days = {"winter": 90, "spring": 92, "summer": 92, "autumn": 91}
    for y in ("low", "exp", "high"):
        for s in G.SITES: assert sum(t.loc[(s, k), y] * n for k, n in days.items()) / 365 == pytest.approx(R.loc[s, y].mean(), rel=.01)
    assert (t.exp - t.exp_without_mushrooms == 220).all()


def test_beds_fit_their_zones():
    p = pd.read_csv(Y / "plots.csv"); C = G.C; room = dict(sun_wall=2.0, shelves=2.5, root_trays=1.0, microgreens=.5)
    beds = p.groupby(["site", "crop", "plot"]).m2.max().reset_index(); beds["zone"] = beds.crop.map(C.zone); a = beds.groupby(["site", "zone"]).m2.sum()
    for (s, z), x in a.items(): assert x <= room[z] + .01, (s, z, x)


def test_no_harvest_out_of_nothing():
    """Over a settled year the calendar never gives more than the food study's harvest, but for what one season hands to the next."""
    k = pd.read_csv(Y / "calendar_check.csv"); assert (k.calendar <= 1.005 * k.steady).all() and (k.calendar > .97 * k.steady).all()


def test_a_plot_is_picked_only_after_its_growing_time():
    import numpy as np
    mix = pd.read_csv(Y / "mix.csv"); V = G.vt21(mix, D, R)
    for s in ("Denver", "Minneapolis"):
        h, t = G.year(s, mix, V, D, start=59); assert (t.harvest_from - t.bed >= t.crop.map(G.S.first_harvest_days)).all(); assert h.iloc[:59 + 9].values.sum() == 0
        for c, q in t.groupby("crop"):
            for _, w in q.groupby("plot"): assert (w.bed.values[1:] > w.harvest_to.values[:-1]).all(), c          # never two crops in one plot
        assert h.oyster_mushroom[:59 + 40].sum() == 0 and h.oyster_mushroom[200:300].mean() == pytest.approx(220, rel=.01)


def test_small_trial_fits_its_lamp_and_price():
    x = size.small(); assert x["usd"] < 500 and x["lamp_umol_s"] < .7 * 249 and x["share_of_plant_harvest"] > .5


def test_spore_free_winter_by_hand():
    t = pd.read_csv(ROOT / "garden/spore_free_winter.csv", index_col=0); c = G.C.yield_exp
    assert t.exp["all 2.5 m2 of shelves open"] == pytest.approx(14 * c.lettuce + 14 * c.chard + 7 * c.basil + 5 * c.pea_shoot, abs=1)
    assert t.exp["all 2.5 m2 of shelves open, 0.5 m2 a crop"] < 300 < t.exp["all 2.5 m2 of shelves open"]             # the answer hangs on allowing 1.0 m2 of one crop


@pytest.mark.parametrize("mode,full", [("full garden", True), ("winter mode", False)])
def test_menu_uses_what_the_garden_gives(mode, full):
    V = G.vt21(pd.read_csv(Y / "mix.csv"), D, R); V = V[(V.yields == "exp") & (V.full_garden == full)]; week = V.groupby("crop").g_day.sum() / len(V.drop_duplicates(["site", "month"])) * 7
    m = pd.read_csv(ROOT / "garden/menu_week.csv"); use = {}
    for x in m[m["mode"] == mode]["items"]:
        for k in x.split(";"): c, g = k.split(":"); use[c] = use.get(c, 0) + float(g)
    for c, g in use.items(): assert g <= week[c] * 1.02, (c, g, week[c])
    assert sum(use.values()) > .9 * week.sum()


def test_nutrients_by_hand():
    n = pd.read_csv(Y / "nutrients.csv").set_index("loop"); assert n.N_mg_l["leaves"] == pytest.approx(1.6 / .348 * 2.44 * 14.007, abs=.1)          # EC 1.6 needs 4.60 mL of each stock in a litre


def test_grow_trial_table_is_current():
    pd.testing.assert_frame_equal(size.beds(), pd.read_csv(ROOT / "tests/grow-trial/expected.csv"), check_dtype=False); b = size.beds().set_index("crop")
    assert b.g_day_exp["lettuce"] == pytest.approx(.25 * 14 * 8.37, abs=.06)
    assert b.week9_kg_exp["lettuce"] == pytest.approx(3 * 26 * .25 / 3 * 14 * 8.37 / 1000, abs=.01)                     # three batches of a third of the tub, 26 days each
    assert b.week9_kg_exp["chard"] < .6 * b.g_day_exp["chard"] * 45 / 1000                                           # most of what chard earned in 45 days is still on the plant


def test_moving_day_page_agrees_with_its_sums():
    import moving_day as m
    text = (ROOT / "garden/moving-day.md").read_text(encoding="utf-8"); hot = m.DRINK["driving, lamps off, hot bright day"]
    assert sum(l["moves"] for l in m.LOOPS.values()) == 25 and [round(m.lasts(l["moves"], n, hot)) for n, l in m.LOOPS.items()] == [40, 27, 27] and "| **40** | **27** | **27** |" in text
    assert round(sum(m.need(n, hot) for n in m.LOOPS)) == 22 and m.tipped(8, .4, .28, .76)[1] > .03 and m.tipped(8, .4, .76, .28)[1] == 0
    h = m.harvest(); assert round(h["mushrooms_none_taken"], 1) == 9.9 and round(h["mushrooms_dark_bags_taken"], 1) == 1.1
    assert [round(m.after_drive(n, 22.5), 1) for n in m.LOOPS] == [5.0, .8, .8] and "| 5.0 | **0.8** | **0.8** |" in text
    assert round(sum(m.let_out(v, n) for v, n in zip((41, 31, 21), m.LOOPS))) in (45, 46) and round(m.strength_with_last_day("sun_wall", 21), 1) == 3.0 and round(m.strength_with_last_day("sun_wall", 41), 1) == 2.6
    bag = 220 * 7 / 2 / 1000; assert round(bag, 2) == .77 and round(4 * 4 * bag * 1000 / 365) == 34    # two bags a week; four bags on each of four moves
    assert [round(m.trapped(x)) for x in (.01, .03, .06)] == [8, 24, 12] and round(m.without_pump("sun_wall")) == 12 and round(m.without_pump("leaves")) == 24


def test_garden_rack_holds_and_its_list_is_current():
    import csv, rack
    text = (ROOT / "reports/gate-3/garden-rack.md").read_text(encoding="utf-8"); rows = list(csv.DictReader(open(ROOT / "garden/rack_parts.csv", encoding="utf-8")))
    assert abs(sum(float(r["kg"]) for r in rows) - rack.total()) < .3 and rack.total() < 131 and len([r for r in rows if r['group'] == 'high']) == 5 and f"{rack.total():.0f} kg" in text
    R, F, _ = rack.checks(); assert min(k for *_, k in R) >= rack.SF
    for f in F.values(): assert f"{f:,.0f} N" in text


def test_lamp_choice_is_the_best_that_fits():
    spec = importlib.util.spec_from_file_location("garden_lamps_t", ROOT / "garden/lamps.py"); lamps = importlib.util.module_from_spec(spec); spec.loader.exec_module(lamps)
    fits = [x for x in lamps.LAMPS if x[1] <= lamps.LENGTH]; best = lamps.LAMPS[0]; need = sum(lamps.NEED) / 2 / lamps.LANDS; text = (ROOT / "reports/gate-3/garden-lamps.md").read_text(encoding="utf-8")
    assert lamps.battery(best) > max(lamps.battery(x) for x in fits if x[0][:10] != best[0][:10]) and round(lamps.battery(best), 1) == 2.7 and round(lamps.garden()[2], 1) == 2.8 and "2.8 µmol of light per joule" in text
    assert 2 * 23.1 * 3.30 * lamps.WARM > need and f"{lamps.shelf(best, need):.0f} W" in text


def test_dosing_base():
    sys.path.insert(0, str(ROOT / "garden")); import dosing_base as b; text = (ROOT / "reports/gate-3/garden-dosing-base.md").read_text(encoding="utf-8")
    assert "**338**" in text and b.gap() == 338 and b.gap() > b.COVER["top"] + 100                            # the first version did not reach the machine
    h = b.held()
    for k in ("3 g, each tongue when one is out", "3 g, each of the two supports of an end bar", "braking, push on one end bar"): assert f"{h[k]:,.0f}" in text


def test_smallest_garden():
    sys.path.insert(0, str(ROOT / "garden")); import smallest_garden as m; text = (ROOT / "garden/smallest-garden.md").read_text(encoding="utf-8")
    for n, *x in m.STEPS:
        r = m.step(*x); row = [q for q in text.split("\n") if q.startswith("| ") and n == q.split("|")[1].strip()][0]; assert f"{r['lamp_kwh']:.2f}" in row and f"**{r['kwh']:.1f}**" in row and f"{r['exp']:.0f}" in row
    for n in m.MIXES: q = m.mix(n); assert f"| {q['crops']} | {q['exp']:.0f} ({q['low']:.0f} to {q['high']:.0f}) |" in text


def test_mushroom_box():
    sys.path.insert(0, str(ROOT / "garden")); import mushroom_box as m, smallest_garden as g; text = (ROOT / "garden/mushroom-box.md").read_text(encoding="utf-8"); f = m.food()
    assert f"{f['low']:.0f} to {f['high']:.0f} g a day" in text and f"{f['low_moves']:.0f} to {f['high_moves']:.0f} g a day on average" in text and g.BOX["exp"] == round(f["mid"])
    a = m.air(); assert f"{a['whole_door']:.0f} L/s" in text and f"fan for {a['fan']:.1f} L/s" in text and f"Fan {m.fan_w(a['fan']):.0f} W" in text


def test_reach_and_top_shelf():
    import fit_plan as F; text = (ROOT / "reports/gate-3/garden-rack.md").read_text(encoding="utf-8")
    for step in (0, 200, 400): assert " | ".join(str(F.deepest(z, 642, step)) for z in list(F.HEIGHT.values())[:2]) in text
    assert F.deepest(2200, 642, 200) is None and F.deepest(1890, 642, 200) > 285 and f"{F.CLEAR:.0f} mm;" in text          # the back tray's rim, 285 in, is within reach
    t = F.top_shelf(); a = t["no top shelf"]; assert f"{a['all_m2']:.2f} m² instead of 2.79" in text and a["with_side"] < 1100 < t["half a top shelf"]["with_side"] and F.rack.area()["high"] == pytest.approx(a["high_m2"])
    for r in t.values(): assert f"{r['with_side']:,.0f} N" in text and f"{r['g_day']:.0f}" in text
    plan = dict(blocks=[dict(name="shelf over the rear window", boxes=[[4426, 4676, 620, 1450, 2110, 2400]])]); assert [c[0] for c in F.clashes(plan)] == ["leaves of the high shelves"]


def test_a_year_of_care():
    import garden_care as K; text = (ROOT / "garden/garden-care.md").read_text(encoding="utf-8"); m = K.minutes(); usd = sum(x[2] for x in K.supplies()); lab = sum(x[1] for x in K.LAB)
    assert f"about {m['all']:.0f} minutes a day, {m['hours_week']:.1f} hours a week" in text and f"${round(usd + lab, -1):,.0f} a year and {sum(x[1] for x in K.supplies()):.0f} kg" in text
    for heat, start, row in ((1, 23, "leaves 17, vines 15"), (2, 23, "8 and 8"), (1, 41, "36 and 31"), (2, 41, "18 and 15")):
        d = K.days_away(heat, start); assert row in text and all(str(int(d[k] + .5)) in row or str(int(d[k])) in row for k in ("leaves", "vines"))


def test_what_a_kilogram_costs():
    import care_cases as V, garden_care as K; text = (ROOT / "garden/garden-care.md").read_text(encoding="utf-8"); m = V.minutes(1); own = K.minutes()
    assert abs(m["all"] - own["all"]) < .01 and abs(m["plants"] - own["plants"]) < .01       # the eleven crops are the same garden in both files
    dark = sum(V.TWIN_DARK.values()) / 5 * V.KEPT
    for i, food, name in ((0, None, "living normally"), (0, dark, "nearly empty |"), (1, None, "**At a post,** eleven"), (2, None, "**At a post,** full"), (3, None, "shoots only, no machine")):
        c = V.case(i, food=food); row = next(x for x in text.splitlines() if x.startswith("|") and name in x); cut = "–" if i == 3 else f"{V.case(i, True, food)['minutes']:.0f}"
        hours = f"**{c['hours_kg']:.0f}**" if c["hours_kg"] > 10 else f"**{c['hours_kg']:.1f}**"
        assert f"| {c['minutes']:.0f} / {cut} | {round(c['usd'], -1):,.0f} | {hours}" in row and f"**{c['usd_kg']:.0f}**" in row, (row, c)
    for d, name in ((V.SHOOTS, "shoots only,** cooked"), (V.SHOOTS_DARK, "shoots only,** until")):
        c = V.shoots_off_grid(sum(d.values()) / 5); row = next(x for x in text.splitlines() if x.startswith("|") and name in x); assert f"| {c['minutes']:.0f} / – | {round(c['usd'], -1):.0f} | **{c['hours_kg']:.1f}** | **{c['usd_kg']:.0f}** |" in row, (row, c)
    for k in V.CUT:
        a, b = (x[k][1][0] * x[k][1][1] / 365 for x in (V.TIMES, V.CUT)); assert f"| {k} | {a:.1f} | {b:.1f} |" in text, k
    w = V.switch(); assert f"about {w['away'] + w['after']:.0f} kg of food are lost" in text and 4.5 < (w["away"] + w["after"]) / (V.G_DAY[1] * 7 / 1000) < 5.8
    assert not {"Scrub a loop", "Machine once a month", "Eye rinse", "Check the hand meters", "Probes in second liquids", "Shoots: cut, scald, sow"} & set(V.CUT)       # food and acid safety: never cut


def test_why_less_than_the_full_garden():
    import pytest, why_less as W; f = ROOT / "garden/spare_weight_mix.csv"
    if not f.exists(): pytest.skip("the food study's mix is not on this branch")
    r = W.steps(f); text = (ROOT / "garden/garden-care.md").read_text(encoding="utf-8")
    assert all(f"{r[k]:.0f}" in text for k in ("full", "area", "light", "loss", "small")) and r["area"] < r["full"] / 2


def test_acid_and_the_chemical_box():
    sys.path.insert(0, str(ROOT / "garden/acid")); import acid as A, garden_care as K; text = (ROOT / "reports/gate-3/garden-chemicals.md").read_text(encoding="utf-8"); p = A.per_litre(); d = pd.read_csv(A.FILE)
    assert all(abs(p[k] / k - .93) < .2 for k in p) and d.waits.sum() == 0 and d.left_l.min() < A.STOPS < d.warned_at_l.max() < .41         # acid follows alkalinity; below 0.15 L no new batch
    for name, share in (("Tap water only", 1), ("Half tap", .5), ("One part tap", 1 / 3), ("Nearly all", .1)):
        f, e = A.bottles("full", share), A.bottles("eleven", share); row = next(x for x in text.splitlines() if x.startswith("|") and name in x); assert f"{f['litres']:.1f} / {-(-f['bottles'] // 1):.0f} / " in row and f"{f['days']:.0f}" in row and f"{e['litres']:.1f} / {-(-e['bottles'] // 1):.0f}" in row, (row, f, e)
    lo, hi = A.slack(1 / 3); assert f"between {100 * lo:.0f} and {100 * hi:.0f}%" in text and next(x[1] for x in K.supplies() if x[0].startswith("Acid")) == pytest.approx(4.4)
    for k, v in A.distances().items(): assert k in ("bath window and its ladder", "inverter bay", "kitchen") or f"{v:,}" in text, (k, v)


def test_two_gardens_side_by_side():
    sys.path.insert(0, str(ROOT / "garden")); import care_cases as V; text = (ROOT / "garden/garden-care.md").read_text(encoding="utf-8"); a, b = V.case(1), V.case(2); ten = lambda x: f"{round(x, -1):,.0f}"
    assert f"| **All together** | **${ten(a['usd'] + a['power_usd'])}** | **${ten(b['usd'] + b['power_usd'])}** |" in text and f"| **For a kilogram** | **${a['usd_kg']:.0f}** | **${b['usd_kg']:.0f}** |" in text


def test_dosing_machine_holds_with_one_bolt_open():
    sys.path.insert(0, str(ROOT / "garden")); import dosing_base as B, rack; text = (ROOT / "reports/gate-3/garden-dosing-base.md").read_text(encoding="utf-8")
    F = {k: (B.wall_bolt(k), B.feet(k)[1]) for k in B.CASES}; alone, both, net, old = F.values(); row = lambda n: next(x for x in text.splitlines() if x.startswith("|") and n in x)
    assert max(alone[0], both[0], net[0]) < 2.4 and max(alone[1], both[1], net[1]) < 3.6 < old[1] and "still to be shown to meet SAF-08" in text              # shell's plates: wall 2.4, floor 3.6 kN, the long one 8.1
    for n, v in (("Each direction alone", alone), ("All together at 60%", both), ("without gravity's help", net), ("first careful count", old)): assert f"{v[0]:.1f}" in row(n) and f"{v[1]:.1f}" in row(n), (n, v)
    assert B.supports((0, 0, 3), False)[:, 2].sum() == pytest.approx(181 * 9.81 * 4.5 / 1000) and next(x[3] for x in rack.checks()[0] if "Top rail" in x[0]) > 1.5


def test_acid_in_frost():
    sys.path.insert(0, str(ROOT / "garden/acid")); import acid as A; text = (ROOT / "reports/gate-3/acid-in-frost.md").read_text(encoding="utf-8"); h = A.hours_to_zero
    assert -2.3 < A.freezing() < -1.6 and "about -2 °C" in text and "0.5 M" in text
    assert 1 < h(-10, 30) < h(-10, 50) < 2 and round(h(-10, 30, jug_l=2)) == 6 and round(h(-10, 50, jug_l=2)) == 8 and "6 to 8 hours" in text
    assert "no acid travels with the house" in text and "nobody opens the tank" in text and round(A.bottles("full", 1)["days"]) == 28 and "28 days" in text


def test_rejected_water_and_its_can():
    sys.path.insert(0, str(ROOT / "garden/acid")); import reject_can as R; text = (ROOT / "reports/gate-3/dosing-rejects.md").read_text(encoding="utf-8"); w = R.worst()
    assert 900 < w.loc["acid pump", "worst_go_net_acid_meq"] <= w.all_sour_water_meq.max() <= 1000 * R.BOTTLE and w.longest_go_l.max() < 33 and w.loc["no fault", "all_sour_water_meq"] == 0
    assert R.DOSE > 1.3 * R.BOTTLE * R.SODA and R.FEED + R.RINSE < R.DEAD < R.CAN < .33 * .525 * .12 * 1000 and 2 < R.days() < 2.1 and R.ph_after()[0] > 6 and R.ph_after()[1] >= 7
    assert all(k in text for k in ("120 g", "At 9 L", "At 13 L", "No pipe leads to a dirty tank", "Stir first", "x 3,640 to 4,165, y 310 to 640, z 10 to 130"))


def test_food_safety_plan_agrees_with_itself():
    s = (ROOT / "garden/food-safety.md").read_text(encoding="utf-8"); assert len([x for x in s.split("\n") if x[:2].rstrip(".").isdigit() and ". **" in x[:6]]) == 10 or s.count("\n10. ") == 1
    for k in ("cleaned and refilled", "Wash all food", "Eat shoots and cut leaves the same day"): assert k not in s
    assert "Shoots are always cooked" in s and "STEC" in s and "Emergency" in s and "Legionella" in s and "4 hours" in s and "each new seed lot" in s


def test_floor_under_the_garden():
    sys.path.insert(0, str(ROOT / "garden")); import floor_points as F, dosing_base as B; text = (ROOT / "reports/gate-3/floor-under-garden.md").read_text(encoding="utf-8"); edge, both, more = F.misses()
    assert not edge and not both and not more and "**5.5 kN** of 6.3" in text and f"{F.WITH} kg" in text and F.kg() < F.WITH
    feet = [g for g in F.G if "dosing" in g[0]]; assert [g[2] for g in feet] == [[(x, y) for x in X for y in B.FOOT_Y] for X in B.FOOT_X] and feet[0][1] == 3.4 > max(B.feet(k)[1] for k in list(B.CASES)[:3])          # DEC-089, 3.05 to 3.39 by how stiff the floor is, sum of three screws; the older study had 2.51
    assert F.draw() == F.OUT.read_text(encoding="utf-8")


def test_outlet_hoses():
    """A bent hose does not fit in the 42 mm behind side wall 1; stubs through a sheet on the machine's side do."""
    import importlib.util
    q = importlib.util.spec_from_file_location("outlet_hoses", ROOT / "garden/outlet_hoses.py"); H = importlib.util.module_from_spec(q); q.loader.exec_module(H)
    gap = H.FACE - H.WALL[1]; c = H.crop()
    assert gap == 42 and H.straight_bend() > gap and c["to tray"] == 19 and H.crop(H.WALL[0])["to tray"] < 0 and c["stub"] == 98
    assert H.corner(c["axis"])[1] > 5 and H.past_next_elbow() > 3 and round(H.reject()["to sheet"]) == 10 and H.reject()["to next outlet, middle to middle"] > 40
    h = H.hooks(); assert h["angle MPa"] < 160 / 2 and h["seal holds down N"] > h["thrown up at 3 g N"]


def test_front_head():
    """Two rails hold the rear post's head under the skylight; one alone hangs on its end plate."""
    import importlib.util
    q = importlib.util.spec_from_file_location("front_head", ROOT / "garden/front_head.py"); H = importlib.util.module_from_spec(q); q.loader.exec_module(H)
    both = H.worst("AB", False, H.BOLTS); alone = H.worst("A")
    assert both["lowest"] == 1.74 and both["moves"] < 10 and both["rail A pulls N"] * 1.5 < 450 and alone["moves"] > 100


def test_open_points_of_the_garden():
    sys.path.insert(0, str(ROOT / "garden")); import open_points as O; text = (ROOT / "reports/gate-3/garden-open-points.md").read_text(encoding="utf-8")
    g = O.gaps(); assert min(g.values()) > 2.5 and g["far return over the shoe"] > 5 and f"shoe {g['far return over the shoe']:.1f}, back rail {g['highest feed under the back rail']:.1f}, wheel cover {g['far return over the wheel cover']:.1f}" in text
    assert O.FALL >= .15 and all(f"**{O.Z[k]:g}**" in text for k in O.Z)
    for k, (stop, second) in O.STOP.items(): edge = O.BRIM[k][0]; assert stop < second < edge and f"{stop:g} L" in text and f"{second:g} L" in text                   # read with the pump at rest
    assert O.STOP["leaf"][0] + O.IN_FLIGHT["leaf"][1] - O.BRIM["leaf"][0] == pytest.approx(5.6) and round(O.height(38.9, True)) == round(O.height(40)) and "5.6 L go over the edge" in text
    q = O.lost(); assert q["with the inner box"] < 3.5 < 20 < q["as drawn before"]; assert O.standing(.03) == 0 and 6 < O.standing(.05) < 8
    assert O.under(3104, 0) + O.PAN["rim"] < O.GUTTER - 20 and O.under(2367, 762) - 25.4 > O.TANK_TOP + 10
    b = O.BAG; assert b[0] - O.UPPER["x"][1] >= 150 and max(O.UPPER["y"]) + O.UPPER["wide"] <= 500 and max(O.LOWER["y"]) + O.LOWER["wide"] <= 500 and O.CATCH[0] < b[0] and O.CATCH[2] < b[2] and O.CATCH[3] > b[3]
    l = O.light(); assert abs(l["now"] / l["before"] - 1) < .02 and f"{l['now']:,.0f} for {l['before']:,.0f}" in text
