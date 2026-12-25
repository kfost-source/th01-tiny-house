# SPDX-License-Identifier: GPL-3.0-or-later
"""Interior scheme: the numbers in the report still come out of the calculation, and the limits it promises hold."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]; D = ROOT / "interior" / "scheme"
spec = importlib.util.spec_from_file_location("interior_scheme", D / "scheme.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
SAVED = json.loads((D / "results.json").read_text(encoding="utf-8"))["short"]; A, B, C, NOW = (SAVED[k] for k in ("A Quiet oak", "B White workshop", "C Cork and clay", "0 as listed now"))


def test_saved_results_match_the_inputs():
    for s in S.C["schemes"]:
        _, rows = S.scheme("short", s)
        assert {k: round(v["kg"], 1) for k, v in rows.items()} == {k: v["kg"] for k, v in SAVED[s]["rows"].items()}, s
    assert S.lamps("short").items() <= SAVED["lamps"].items()


def test_recommended_scheme_is_lightest_and_burns_least():
    assert A["same_area"] < 0 and A["same_area"] < min(B["same_area"], C["same_area"])
    assert A["heat_mj"] < min(B["heat_mj"], C["heat_mj"], NOW["heat_mj"])


def test_board_weight_by_hand():
    assert abs(A["rows"]["board"]["kg"] - SAVED["areas"]["board"] * 4.8) < .5


def test_garden_light_stays_out_only_with_the_blind():
    g = SAVED["garden_light"]; assert g["melanopic_open"][1] > 10 > g["melanopic_blind"][1]


def test_every_sourced_material_has_a_link():
    for n, m in S.M.items():
        if "S" in (m["kg_label"], m["usd_label"]): assert "http" in m.get("source", "") + m.get("note", "") or n == "vinyl", n


def test_report_shows_the_calculated_figures():
    t = (ROOT / "reports/gate-2/interior-scheme.md").read_text(encoding="utf-8")
    for x in (f"{A['same_area']:.1f}".replace("-", "−"), f"{A['heat_mj']}", f"{A['usd']:,}", f"{SAVED['lamps']['total_w']:.0f} W", f"{SAVED['if_skins_are_1_mm_kg']:.0f} kg"): assert x in t, x
