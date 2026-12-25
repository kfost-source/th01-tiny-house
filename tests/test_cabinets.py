# SPDX-License-Identifier: GPL-3.0-or-later
"""Cupboards: saved figures match the inputs, the cut list closes, and the report shows the same numbers."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]; D = ROOT / "interior" / "cabinets"
spec = importlib.util.spec_from_file_location("cabinets", D / "cabinets.py"); K = importlib.util.module_from_spec(spec); spec.loader.exec_module(K)
SAVED = json.loads((D / "results.json").read_text(encoding="utf-8")); AL, FOAM, BIRCH = "aluminium honeycomb", "foam core, poplar faces", "thin birch on ribs"


def test_saved_results_match_the_inputs():
    for b in (AL, FOAM, BIRCH):
        for n in K.C["cupboards"]: assert K.cupboard(n, b) == SAVED[b][n]
        assert K.road(b) == SAVED[b]["road"]


def test_overhead_panel_by_hand():
    thick = 2 * .75 * .30 + .565 * .30 + 2 * .565 * .09 + 2 * .744 * .2935; thin = .565 * .30 + .565 * .28 + 2 * .565 * .04
    assert abs(SAVED[AL]["overhead cupboard"]["kg"]["panel"] - (thick * 4.3 + thin * 4.0)) < .02


def test_a_wider_type_is_heavier():
    q = K.C["cupboards"]["hob cupboard"]["outer"]; old = K.cupboard("hob cupboard", AL)["total"]; q["W"] += 100; new = K.cupboard("hob cupboard", AL)["total"]; q["W"] -= 100
    assert .5 < new - old < 3


def test_hinge_holds_in_aluminium_but_not_in_foam_core():
    assert SAVED[AL]["road"]["hinge_reserve"] > 1 > SAVED[FOAM]["road"]["hinge_reserve"]


def test_drawer_fits_between_its_supports():
    q = K.C["cupboards"]["hob cupboard"]; assert 0 <= (q["outer"]["W"] + 5 - 140) - (K.size(q["drawers"]["width"], q) + 2 * 12.7) < 3


def test_choice_and_report():
    a, f, b = (SAVED[k]["house"] for k in (AL, FOAM, BIRCH)); assert a["heat_mj"] < f["heat_mj"] / 5 and a["kg"] < b["kg"] and abs(sum(K.C["lean"].values()) - a["lean_saves"]) < .05
    t = (ROOT / "reports/gate-2/cabinets.md").read_text(encoding="utf-8")
    for x in (f"{a['kg']} kg", f"{f['kg']} kg", f"{b['kg']} kg", f"{a['heat_mj']} MJ", f"about {a['lean_kg']:.0f} kg", f"**{SAVED['shower']['kg']}**", f"{SAVED[AL]['overhead cupboard']['total']} kg", f"{SAVED[AL]['hob cupboard']['total']} kg", f"{SAVED[AL]['road']['hinge_screw_pull']} N"): assert x in t, x
