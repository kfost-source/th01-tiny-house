# SPDX-License-Identifier: GPL-3.0-or-later
"""Light furniture board: saved figures match the inputs, the joints hold, and the page shows the same numbers."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]; D = ROOT / "interior" / "cabinets"
spec = importlib.util.spec_from_file_location("light_board", D / "light_board.py"); B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
S = json.loads((D / "light-board.json").read_text(encoding="utf-8")); PLAN = "as planned, 15 mm, 0.5 mm skins"


def test_saved_results_match_the_inputs():
    for n in B.L["ways"]: assert B.way(n) == S["ways"][n]
    for n in B.L["cupboards_loaded"]: assert B.joints(n) == S["joints"][n]


def test_planned_way_agrees_with_the_cabinet_study():
    a = json.loads((D / "results.json").read_text(encoding="utf-8"))["aluminium honeycomb"]["house"]; assert S["ways"][PLAN]["ten_blocks"] == a["kg"] and abs(S["ways"][PLAN]["less_furniture"] - a["lean_kg"]) < .2


def test_panel_weight_by_hand():
    assert abs(B.nucomb(12.7) - (2 * .508 * 2.7 + .47 + 11.7 / 1000 * 59)) < .1      # two skins, glue, core


def test_joints_hold_and_a_coarse_core_does_not():
    assert all(j["rivet_reserve"] > 1 and j["floor_glue_holds"] > j["floor_joint"] and j["rail_glue_holds"] > j["rail_joint"] for j in S["joints"].values()); i = S["insert"]; k = i["as planned, 15 mm"]; assert k["two_hinges"] < 1 < k["three_hinges"] and i["NuComb-A, 12.7 mm, coarse core"]["holds"] < 1.5 * S["ways"][PLAN]["hinge_pull"]


def test_page_shows_the_numbers():
    t = (ROOT / "reports/gate-2/light-board.md").read_text(encoding="utf-8")
    for v in S["ways"].values():
        for k in ("all_in", "ten_blocks", "less_furniture"): assert str(v[k]) in t, (k, v[k])
    k = S["joints"]["kitchen"]
    for x in (f"{S['hinges']['clothes cupboard']['two']} N", f"{S['hinges']['clothes cupboard']['three']} N", f"{k['floor_rivet']} N", f"{k['rail_rivet']} N", f"{k['rail_joint']:,} N", f"{k['floor_joint']:,} N", f"{S['joints']['cleaning, mushrooms']['bolt_pull']} N", f"{S['to_count']:.0f} kg"): assert x in t, x
