# SPDX-License-Identifier: GPL-3.0-or-later
"""Tube cupboards: saved figures match the inputs, parts hold, and the page shows the same numbers."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]; D = ROOT / "interior" / "cabinets"
spec = importlib.util.spec_from_file_location("tube_frame", D / "tube_frame.py"); B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
S = json.loads((D / "tube-frame.json").read_text(encoding="utf-8")); HALF = S["cupboards"]["half"]


def test_saved_results_match_the_inputs():
    for n, c in B.T["cupboards"].items(): assert dict(**B.weigh(c), road=B.road(n)) == HALF[n]


def test_tube_by_hand(): assert abs(B.tube("half")[0] - 4 * 11.1125 * 1.5875 * .0027) < 1e-4 and abs(B.tube("half")[1] - 233) < 2


def test_every_part_holds():
    for v in HALF.values(): r = v["road"]; assert min(r["tube_reserve"], r["rivet_reserve"]) > 1.2 and r["rail_mpa"] < 240 / 1.4


def test_only_honeycomb_walls_hold_a_person(): assert S["walls"]["one"]["bath wall"]["reserve"] < 1 < S["walls"]["stock board"]["bath wall"]["reserve"]


def test_page_shows_the_numbers():
    t = (ROOT / "reports/gate-2/tube-frame.md").read_text(encoding="utf-8"); assert str(S["ten_blocks"]["stock board"]) in t and f"{S['ten_blocks']['ordered light board, 19 mm']:.0f} kg" in t
    for v in HALF.values(): assert str(v["total"]) in t
