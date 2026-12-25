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
    assert w["below"] - L.TOP * math.sin(math.radians(a)) > 0.05 and w["below"] < w["sill"] - w["wall_end"]      # window clears the rails; the plate is on the wall


def test_lever_by_statics():
    """Foot on ice: moments about the pivot give the foot's push, and the moment in the ladder just below the person's rung is that push times the way back to the foot."""
    a = math.radians(60); free = L.WAY["bed"]["length"] - L.TOP; best = 0
    for n in range(1, 200):
        t = n * free / 200; foot = (t * math.cos(a) + L.OUT) / (free * math.cos(a)); best = max(best, foot * math.cos(a) * (free - t))
    assert best == pytest.approx(L.lever("bed", 60), rel=0.01)


def test_foot_and_pivot_balance():
    up, foot = L.lowest_rung("bed"); assert foot - L.PERSON * L.G * L.HARD == pytest.approx(up / L.WORSE, abs=3)


def test_factors():
    p = L.pivots("bed"); assert p["insert_factor"] >= 1.5 and p["tongue_factor"] >= 1.5 and L.post_factor() >= 1.5 and L.RAIL["limit"] / L.plate_mpa() >= 1.5
    for w in L.WAY: b = L.bend(w, L.ANGLE[0]); assert b["rail_factor"] >= 1.5 and b["all_on_one_rail_factor"] >= 1 and b["share_of_label_same_use"] <= 1
    assert L.FOOT[1] > 0.483 and max(L.lowest_rung(w, L.ANGLE[1])[0] for w in L.WAY) + L.shove() < 3500      # plate wider than the ladder; what each hold against lifting must carry


def test_report_quotes_the_script():
    p = L.pivots("bed"); B = L.bend("bed", 60.0); t = {w: L.WAY[w]["kg"] + sum(L.KG.values()) for w in L.WAY}; h = L.hanging(); r = {w: L.ground_range(w) for w in L.WAY}
    for x in (f"{k(p['down_n'])} kN down, {k(p['out_or_in_n'])} kN out or in", f"{k(p['pull_per_bolt_n'])} kN pull and {k(p['shear_per_bolt_n'])} kN shear", f"{p['insert_factor']:.1f} times, if", f"{B['rail_mpa']} MPa | {B['rail_factor']} times", f"ours uses {B['share_of_label_same_use']:.0%}", f"it would be {B['share_of_label_bench']:.1f} times",
              " | ".join(f"**{-r[w][0]:.2f} / {r[w][1]:.2f}{' m' if w == 'bed' else ''}**" for w in L.WAY), " | ".join(f"{L.lean(w)[0]:.0f}°" for w in L.WAY), f"| {L.lean('bed')[1] + L.OFF:.2f} m | {L.lean('bath')[1] + L.OFF:.2f} |", f"**{2 * t['bed'] + t['bath']:.1f} kg in the truck;**", f"with {k(h[0])} kN m; on pivots {k(h[1])}.", f"in by {L.sinks('bed', 0.05)} m if it sinks 50 mm, by {L.sinks('bed', 0.10)} at 100",
              f"{k(max(L.lowest_rung(w, L.ANGLE[1])[0] for w in L.WAY) + L.shove())} kN together"): assert x in TEXT, x
