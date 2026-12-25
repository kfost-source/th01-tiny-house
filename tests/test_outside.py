# SPDX-License-Identifier: GPL-3.0-or-later
"""Outside colors: the page prints the computed numbers, and the recommended wall keeps its foam cool enough."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "interior" / "outside"))
import outside as O  # noqa: E402

PAGE = (ROOT / "reports/gate-2/outside.md").read_text(encoding="utf-8")
R = {n: v[0] for n, v in O.C["heat"]["reflect"].items()}


def test_saved_results_are_current():
    assert (O.HERE / "results.txt").read_text(encoding="utf-8").splitlines() == O.results()


def test_recommended_wall_stays_under_the_foam_limit():
    assert R["pale grey, dirty"] >= O.least_reflect() and max(O.skin(R["white, dirty"], "roof")) < O.C["heat"]["roof_foam_limit"]
    assert max(O.skin(R["white, dirty"])) < O.C["heat"]["foam_limit"] < max(O.skin(R["slate grey"]))


def test_page_prints_the_sums():
    new, old, sage, worn = (O.skin(R[n]) for n in ("white, new", "white, dirty", "pale sage, new", "pale sage, dirty"))
    assert f"**{new[0]:.0f} / {old[0]:.0f} °C** in light wind, {new[1]:.0f} / {old[1]:.0f} in nearly still air" in PAGE
    assert f"{sage[0]:.0f} / {worn[0]:.0f} °C, and {sage[1]:.0f} / **{worn[1]:.0f}**" in PAGE


def test_tape_covers_half_the_length_at_the_right_height():
    s = O.C["shape"]
    tape, whole = s["body"]["x"][1] - s["body"]["x"][0] - 20, s["deck"]["x"][1] - s["deck"]["x"][0]
    assert tape >= whole / 2 and all(375 <= z - s["ground"] <= 1525 for z in s["tape"])
