# SPDX-License-Identifier: GPL-3.0-or-later
import json, sys
from pathlib import Path
import pytest
pytest.importorskip("numpy"); pytest.importorskip("scipy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sim" / "towing"))
import reach_105 as A  # noqa: E402
from loads import axle_for, props  # noqa: E402
OUT = Path(A.__file__).parent / "results"; J = lambda n: json.loads((OUT / f"reach_105_{n}.json").read_text(encoding="utf-8"))


def test_moving_things_keeps_the_weight():
    m = sum(i[0] for i in A.load()); assert m == pytest.approx(J("layout")["draft weight|as drawn|19% on the hitch"]["kg"])
    for kw in (dict(locker=A.MID), dict(deck=50), dict(cargo_rear=1)): assert sum(i[0] for i in A.load(**kw)) == pytest.approx(m)


def test_slid_load_leaves_the_lowest_share():
    t, a = A.slid({}, (.20, .18)); assert t["frac"] == pytest.approx(.18) and a == pytest.approx(axle_for(A.load(), .20))
    assert props(A.load(), a)["iz"] < t["iz"]


def test_proposed_package_passes_and_the_drawn_house_does_not():
    p = J("pack")
    assert max(p["draft weight|locker down, 20 / 18%, stiffer springs"]["left"]) < .05 < max(p["draft weight|as drawn, 19 / 17%"]["left"])


def test_wall_items_cost_steadiness():
    r = J("layout"); f = lambda n: max(r[f"draft weight|{n}|17% on the hitch"]["left"]["88"])
    assert f("locker and units spread along the lower floor") < f("as drawn") < f("locker and units over the truck") < .05
