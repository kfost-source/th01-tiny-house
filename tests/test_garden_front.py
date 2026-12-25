# SPDX-License-Identifier: GPL-3.0-or-later
"""The garden's front: fits its place, holds on paper, and the report prints the computed numbers."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "interior" / "front"))
import combined as X  # noqa: E402
import front as F  # noqa: E402

REPORT = (ROOT / "reports" / "gate-2" / "garden-front.md").read_text(encoding="utf-8")
SAVED = json.loads((ROOT / "interior" / "front" / "results.json").read_text(encoding="utf-8"))
CHOSEN = F.C["chosen"]


def test_saved_results_are_current():
    for n in F.C["panes"]:
        assert round(sum(r[1] * r[2] for r in F.parts(n)), 1) == SAVED["panes"][n]["kg"]


def test_stands_clear_of_the_rack():
    assert F.C["place"]["y"][0] > 800 and F.C["place"]["beams_z"][0] >= 543


def test_openings():
    s = F.sizes()
    assert s["one_open"] > 640      # a tray's liner comes out beside one slid leaf
    assert s["slot_cm2"] > 850 and F.C["slot"][0] > 603                       # over the trays' rims, SAF-25
    assert F.C["slot"][0] > F.C["place"]["beams_z"][0] + F.C["tube"]["a"] + F.C["film_frame"]["wide"]      # clear of beam and bottom rail
    assert f"{s['slot_cm2']:,.0f} cm²" in REPORT


def test_holds_on_the_road():
    c = F.checks(CHOSEN)
    assert min(c["reserve"].values()) >= F.C["factor"]
    assert c["leaf_reserve"] >= F.C["factor"]
    assert max(c["insert"].values()) <= 900      # N, the simple sum; combined.py gives the bolts


def test_report_prints_the_results():
    for r in SAVED["panes"].values():
        for t in (f"{r['kg']} kg", f"{r['leaf_kg']:.1f} kg", f"{r['heat_mj']} MJ", f"{r['usd']:,.0f}"):
            assert t in REPORT, t
    c = SAVED["panes"][CHOSEN]["checks"]
    for v in c["insert"].values():
        if v > 100: assert f"{v:.0f} N" in REPORT, v
    for v in c["reserve"].values(): assert f"| {v:.1f} |" in REPORT, v


ALL = json.loads((ROOT / "interior" / "front" / "combined.json").read_text(encoding="utf-8"))
NOW = "posts with 1/8 in walls"


def test_small_frame_agrees_with_hand_sums():
    f = X.Front(F.C["tube"], 1.0, 1e6, False)
    u, r, load = f.answers()
    bolts = sum((u[2] @ b) for b in f.bolts)
    assert abs(load[2, 2::6].sum() - bolts) < .01      # what goes in at 3 g comes out at the four floor bolts
    n, e = [f.beams[1][i] for i in (0, X.PARTS // 2)], F.checks(CHOSEN)
    sag = abs(u[2, 6 * n[1] + 2] - u[2, 6 * n[0] + 2]) / 3
    assert .9 < sag / e["sag_mm"]["upper"] < 1.3
    along = f.solve([1, 0, 0, 0, 0, 0, 0])["post"][0]
    assert .5 < 2 * along / e["stress"]["one post alone, 0.8 g along the house"] < 1.5


def test_holds_all_directions_at_once():
    now, k = X.worst(F.C["tube"]), F.C["factor"] / 1000
    assert now["reserve"] == ALL[NOW]["reserve"]      # saved file is current
    assert all(min(r["reserve"].values()) >= F.C["factor"] for r in ALL.values())
    assert all(k * r["floor_bolt_pull_n"]["value"] <= 3.5 for r in ALL.values())      # kN, what the page asks of a floor bolt
    assert all(r["gap_closes_mm"]["value"] < F.C["leaves"]["play"] for r in ALL.values())
    for n, r in ALL.items():
        for v in r["reserve"].values(): assert f"{v:.2f}" in REPORT, v
        if n in (NOW, "as chosen, one floor bolt gone"): assert f"{k * r['floor_bolt_pull_n']['value']:.1f} kN" in REPORT


def test_fits_floor_plan_5():
    p, r = F.C["place"], F.C["head_rail"]
    assert p["x"] == [1562, 3188] and [x + s * F.C["combined"]["floor_bolt"] for x in (p["x"][0] + 19, p["x"][1] - 19) for s in (-1, 1)] == [1532, 1630, 3120, 3218]      # the garden's floor plates
    assert p["skylight"][0] < p["x"][1] < p["skylight"][1] < r["to"] - 40      # no ceiling over the rear post, but over the rail's far end


def test_rail_is_free_to_grow():
    f = X.Front(F.C["tube"], 1e10, 2e4, True)
    assert 6 * f.heads[1] + 1 in f.fixed and 6 * f.heads[1] not in f.fixed      # held sideways only, else heat pushes some 30 kN
    assert 6 * X.Front(F.C["tube"], 1e10, 2e4, True, ("ceiling", 0)).heads[1] in X.Front(F.C["tube"], 1e10, 2e4, True, ("ceiling", 0)).fixed      # its end stop takes over


def test_one_pin_alone():
    assert F.checks(CHOSEN)["one_pin_alone"] <= 650


def test_two_bolts_of_a_post_do_not_add_up():
    r = ALL[NOW]; bolt, post = r["floor_bolt_pull_n"]["value"], r["rear_post_pull_n"]["value"]
    assert post < .6 * bolt and f"**{1.5 * post / 1000:.1f} kN**" in REPORT and f"{1.5 * bolt / 1000:.1f} kN" in REPORT


def test_top_closes_and_holds():
    import upper as V
    r, saved, p, z = V.main(), json.loads((ROOT / "interior/front/upper.json").read_text(encoding="utf-8")), V.U["panels"], V.U["rail"]["z"]
    assert json.loads(json.dumps(r)) == saved
    top = F.C["place"]["beams_z"][1] + F.C["tube"]["a"] + p["foot"] + V.panel()[1]
    assert abs(z[0] - top - p["above"]) < .1 and p["step"] < 12 < p["above"] and r["swing_needs_mm"] < p["inside"]      # comes out by lifting 12 mm, and stays under the rail
    assert all(min(f["reserve"].values()) >= F.C["factor"] and f["bolt_kn"] <= 3.5 and f["gap_mm"] < F.C["leaves"]["play"] for f in r["frame"].values())
    assert r["jump_n"] < 650 and f"{r['total_kg']} kg" in REPORT and all(f"{v} g" in REPORT for n, v in r["film_g"].items() if n != "panels") and "ETFE" not in F.C["chosen"] and f"{r['panel_mm'][0]} x {r['panel_mm'][1]} mm" in REPORT
    assert X.Front.__module__ == "combined" and "blind with tube" in F.C["hangs_on_upper_beam"]      # the plain front is left as it was
