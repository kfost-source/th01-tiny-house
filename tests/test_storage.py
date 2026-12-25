# SPDX-License-Identifier: GPL-3.0-or-later
"""Two people's things: the sums stay inside the limits and the page prints them."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "interior" / "storage"))
import storage as T  # noqa: E402

R = T.study()


def test_inside_the_limits():
    assert [k for k, v in R["full"].items() if v > 1] == ["clothes cupboard, kg"]      # the one gap that needs a new label
    assert {"all, kg", "house, kg"} <= set(R["too_full_at_30_more"])


def test_page_and_saved_file():
    page = (ROOT / "reports" / "gate-2" / "storage.md").read_text(encoding="utf-8")
    assert json.loads((ROOT / "interior" / "storage" / "results.json").read_text(encoding="utf-8")) == json.loads(json.dumps(R))
    for t in (f"{R['litres']:,}", f"{R['kg']}", f"{R['place_l']:,} L", f"{R['lost_l']} L", f"{R['overhead_l']} of them", f"{R['pantry_l']} L", *(f"{v:,} N" for v in R["pull_n"].values())): assert t in page, t
    for l, kg in R["groups"].values(): assert f"| {l} | {kg:g} |" in page, (l, kg)
