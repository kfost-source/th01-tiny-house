# SPDX-License-Identifier: GPL-3.0-or-later
"""Room light: the saved run covers every change of the input, and the page shows its numbers. The simulation itself is not run here."""
import csv
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]; D = ROOT / "interior" / "light"
C = yaml.safe_load((D / "light.yaml").read_text(encoding="utf-8")); S = {r["change"]: r for r in csv.DictReader((D / "light.csv").open(encoding="utf-8"))}
gain = lambda n: float(S[n]["three_quarters_gain_pct"])


def test_every_change_was_run(): assert {*C["changes"], *C["sets"]} - set(C["base"]) <= set(S)


def test_order_of_the_list():
    assert min(gain("fronts .73 to .82"), gain("garden posts and frames pale")) > gain("steel wall behind the hob white") > gain("floor .45 to .55")
    assert all(gain(n) < 2 for n in ("shelf over the rear door out", "cleaning cupboard 1,300 high", "bath wall frosted above 1,100", "power bay 300 mm shorter"))


def test_page_shows_the_numbers():
    t = (ROOT / "reports/gate-2/room-light.md").read_text(encoding="utf-8")
    for n in ("the three best paints", "all paints and covers", "all paints, skylight 2.00", "1.74 m2 skylight to 2.00", "fronts .73 to .82"): assert f"+{gain(n):.0f}%" in t, n
