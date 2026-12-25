# SPDX-License-Identifier: GPL-3.0-or-later
"""Escape ladders: limits, statics a second way, and the report quotes the script."""
import csv, importlib.util, math
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
_s = importlib.util.spec_from_file_location("ladders", ROOT / "sim/ladders/ladders.py"); L = importlib.util.module_from_spec(_s); _s.loader.exec_module(L)
TEXT = (ROOT / "reports/gate-2/escape-ladder-design.md").read_text(encoding="utf-8"); k = lambda n: f"{n / 1000:.1f}"


def test_stored_results_are_fresh():
    with open(ROOT / "sim/ladders/results.csv", encoding="utf-8") as f: assert [tuple(r.values()) for r in csv.DictReader(f)] == [tuple(map(str, r)) for r in L.rows()]
    assert (ROOT / "sim/ladders/ladder.svg").read_text(encoding="utf-8") == L.svg()


@pytest.mark.parametrize("way", L.WAY)
def test_stands_and_stays_below_the_sill(way):
    w = L.WAY[way]; a, d = L.lean(way); assert L.ANGLE[0] <= a <= L.ANGLE[1] and math.hypot(d, w["sill"] - w["below"]) == pytest.approx(w["length"] - L.TOP, abs=0.01)
    assert w["below"] - L.TOP * math.sin(math.radians(a)) > 0.05 and w["sill"] - w["below"] - L.PLATE["rows"] / 2 - L.PLATE["edge"] > L.DECK and w["below"] < w["sill"] - w["wall_end"]      # window clears the rails; the plate is on the wall


def test_ground_15_cm_either_way():
    for g, long in ((0.15, False), (0.0, False), (-0.15, True), (-0.20, True)):
        a = math.degrees(math.asin((2.127 - g) / (2.26 + 0.15 * long))); assert L.lean("bed", g, long)[0] == pytest.approx(a, abs=0.06) and L.ANGLE[0] <= a <= L.ANGLE[1]
        assert f"| {a:.0f}° | {L.lean('bed', g, long)[1] + L.OFF:.2f} m | {L.last_step('bed', g, long):.2f} m |" in TEXT
    lo, hi = L.tape("bed"); lo2, hi2 = L.tape("bed", True); wet, wet2 = L.tape("bed", False, 0.05)[1], L.tape("bed", True, 0.05)[1]
    assert lo2 < 2.24 <= wet and lo <= 2.227 - 0.15 and wet2 >= 2.227 + 0.15 and "less than **2.08 m**" in TEXT and f"**2.24 to {wet2:.2f} m**" in TEXT and lo < 2.08 and L.lean("bed", 2.227 - 2.08)[1] + L.OFF <= 1.20      # the page keeps 5 cm for a sinking foot; both checks of the owner agree at the short end
    near, far = L.foot_range(); assert near <= 0.70 and far >= 1.20 and all(0.70 <= L.lean('bed', g, l)[1] + L.OFF <= 1.2001 for g, l in ((0.15, False), (0.0, False), (-0.15, True), (-0.20, True)))
    assert L.pull_out()[2] >= L.ASK and "{} MPa in the tube, {} at the pin, {} times to breaking".format(*L.pull_out()) in TEXT and 0.25 < L.reach("bed") - L.FIRST - 6 * L.STEP - L.RUNG["od"] / 2000      # pushed in, the foot ends below the lowest rung


def test_bath_ground():
    b = L.bath(); end, rung = b["lowest_end_m"], b["lowest_rung_m"]
    for n, g in (("15 cm higher", 0.15), ("Level", 0), ("15 cm lower", -0.15)): assert f"| {n} | {end - g:.2f}" in TEXT and f"{rung - g:.2f}" in TEXT and end - g > 0.03


def test_lever_by_statics():
    """Foot on ice: moments about the pivot give the foot's push, and the moment in the ladder just below the person's rung is that push times the way back to the foot."""
    a = math.radians(60); free = L.reach("bed", True); best = 0
    for n in range(1, 200):
        t = n * free / 200; foot = (t * math.cos(a) + L.OUT) / (free * math.cos(a)); best = max(best, foot * math.cos(a) * (free - t))
    assert best == pytest.approx(L.lever("bed", 60), rel=0.01)


def test_foot_and_pivot_balance():
    up, foot = L.lowest_rung("bed"); assert foot - L.PERSON * L.G * L.HARD == pytest.approx(up / L.WORSE, abs=3)


def test_factors():
    p = L.pivots("bed"); assert p["insert_factor"] >= 1.5 and p["tongue_factor"] >= 1.5 and L.post_factor() >= L.ASK and L.ALU / L.plate_mpa() >= 1.5 and L.rung()[1] >= 1.5
    for w in L.WAY: b = L.bend(w, L.ANGLE[0]); assert b["rail_factor"] >= L.ASK and b["all_on_one_rail_factor"] >= 2 and b["fallback_share_of_label"] > 1      # so the bought one is for lighter people, as the page says
    assert L.FOOT[1] > L.RUNG["span"] + 2 * L.RAIL["high"] / 1000 and max(L.lowest_rung(w, L.ANGLE[1])[0] for w in L.WAY) + L.shove() < 5000      # plate wider than the ladder; what each hold against lifting must carry


def test_bath_by_moments():
    b = L.BATH; r = L.bath(); assert (r["leg_pushes_n"] * b["legs"]) / L.WORSE == pytest.approx(L.PERSON * L.G * L.HARD * (L.OUT + b["off"]), rel=0.01)
    assert r["insert_factor"] >= 1.5 and b["below"] + b["legs"] < b["sill"] - b["wall_end"] and b["below"] - L.TOP > 0.05


def test_seconds_by_hand():
    down = 2.227 / 0.3; head = 20 + 2.4 + 3 + 10 + 10
    assert L.seconds() == pytest.approx((head, head + down)) and L.seconds(jammed=True) == pytest.approx((head + down + 10, head + 2 * down + 10))      # the one who crosses over has to wait anyway
    assert L.seconds(helped=True) == pytest.approx((head + 20 + 2 * down + 10, head + 20 + 3 * down + 10))
    assert L.seconds(jammed=True, together=True)[1] > 60 and L.seconds(helped=True, together=True, quick=True)[1] > 60      # not met, as the report says


def test_report_quotes_the_script():
    p = L.pivots("bed"); B = L.bend("bed", 60.0); bed = L.WAY["bed"]["kg"] + sum(L.KG.values()); h = L.hanging(); b = L.bath()
    for x in (f"{k(p['down_n'])} kN down, {k(p['out_or_in_n'])} kN out or in", f"{k(L.edge()['bed_apart_n'])} kN pull on the harder one and {k(p['shear_per_bolt_n'])} kN shear", f"{L.PLATE['insert'] / (L.edge()['bed_apart_n'] + p['shear_per_bolt_n']):.1f} times, if", f"{B['rail_mpa']} MPa | {B['rail_factor']} times", f"uses {B['fallback_share_of_label']:.0%} of its label", f"{B['sag_mm']} mm | springy", "{} MPa | {} times to yield".format(*L.rung()),
              f"**{2 * bed + b['kg']:.1f} kg in the truck,**", f"with {k(h[0])} kN m; on pivots {k(h[1])}.", f"in by {L.sinks('bed', 0.05)} m if it sinks 50 mm, by {L.sinks('bed', 0.10)} at 100",
              f"{k(L.lowest_rung('bed', L.ANGLE[1])[0] + L.shove())} kN together", f"{k(b['down_n'])} kN down, {k(b['out_n'])} out", f"| {b['insert_factor']:.1f} times far from any edge, both rows", " | ".join(f"{x}{' m' if i == 0 else ''}" for i, x in enumerate(L.drop(L.WAY["bed"]["sill"]).values()))): assert x in TEXT, x
    for c in L.CASES.values():
        a, q = L.seconds(**c), L.seconds(quick=True, **c); assert f"| {a[0]:.0f} | **{a[1]:.0f}** | {q[1]:.0f} |" in TEXT, c
    assert f"{L.share()}% of random mixes" in TEXT and f"only {L.share('slow_climb')}%" in TEXT and f"held {L.post_factor()} times" in TEXT and f"lowest rung {b['lowest_rung_m']:.2f} m above" in TEXT and f"{3 * sum(L.WALL_KG.values()) + sum(L.EDGE_KG.values()):.1f} kg in the house" in TEXT


def test_leak_by_hand():
    """Resistance = length / (conductivity x wetted area); the page must say plainly that salt water fails without skirts."""
    film = 2 * 4 * 0.0603 * 1e-4; assert L.leak(0.6) == pytest.approx(0.6 / film, rel=0.01) and L.shock(0.6) == pytest.approx(122e3 / (0.6 / film + 1000), abs=0.06)
    for n, l, tubes in L.PLACES: assert f"{float(f'{L.leak(l, tubes):.2g}'):,.0f}" in TEXT and f"{L.shock(l, tubes)}" in TEXT, n; assert L.leak(l, tubes, "rain") > L.WET["ask"]
    assert min(L.leak(l, t) for _, l, t in L.PLACES) < L.WET["ask"] and "no window is shown as a way out" in TEXT


def test_inserts_at_the_edge():
    e = L.edge(); assert min(e["bed_apart"], e["bath"]) >= 1 and .98 <= e["bed_low"] < 1.05 and "no spare, not checked by a second person" in TEXT      # allowed pull, shell's own factor is in it; the lower row has nothing left
    assert f"{e['bed_apart']} times inside" in TEXT and f"{e['bath_n'] / 1000:.2f} kN of 1.55" in TEXT and L.BATH["rows"] == 0.6 and L.BATH["hook"] == 0.2


def test_plates_bars_and_uplift():
    assert L.bed_plate(5.0) > 205 > 1.2 * L.bed_plate(8.0) and f"{L.bed_plate(5.0)} MPa | **fails.** 8 mm: {L.bed_plate(8.0)}" in TEXT
    s, f = L.bath_bar(); assert f >= L.ASK and f"{s} MPa | {f} times to breaking" in TEXT
    up, low = L.lower_row(); assert up < 5000 and f"gets {k(low)} kN: **shell allows 2.4" in TEXT and f"uplift is {k(up / 4)} on each bolt" in TEXT


def test_bath_bolts_by_statics():
    """Four springs in a row under two unequal hooks: forces and moments add up, and the hardest bolt is the script's."""
    r, b = L.bath(), L.BATH; row = r["down_n"] * b["off"] / b["rows"] + r["out_n"] + r["down_n"] * L.PULL; total = row / L.WORSE; x = [-0.3, -0.1, 0.1, 0.3]; m = total * (L.WORSE - (1 - L.WORSE)) * b["hook"]
    f = [total / 4 + m * a / sum(c * c for c in x) for a in x]; assert sum(f) == pytest.approx(total) and sum(a * c for a, c in zip(f, x)) == pytest.approx(m) and max(f) == pytest.approx(r["pull_per_bolt_n"], abs=2) and min(f) > 0


def test_a_metal_ladder_with_an_insulated_top_is_not_enough():
    assert f"{float(f'{L.leak(0.10):.2g}'):,.0f}" == "2,100" and f"| 2,100 | **{L.shock(0.10)}** / {L.shock(0.10, 2, 'rain')} |" in TEXT and f"**{L.shock(0):.0f}** / 122" in TEXT
    assert L.leak(1.2) > L.WET["ask"] > L.leak(1.1) and L.shock(0.10) > 4 * L.shock(0.60)
