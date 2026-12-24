# SPDX-License-Identifier: GPL-3.0-or-later
import copy, sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "layout"))
import check_layout as K  # noqa: E402


def test_chosen_plan_has_no_misses():
    assert K.check(K.CHOSEN)["misses"] == []


def test_masses_match_the_budget():
    assert sum(i[0] for i in K.items(K.CHOSEN)) == pytest.approx(4110, abs=1)


@pytest.mark.parametrize("item, box, word", [
    ("kitchen", [1760, 3600, 1546, 2146, 0, 900], "overlaps"),                      # pushed into the dosing machine
    ("dosing machine", [3500, 4497, 1326, 1936, 100, 1180], "free in front"),       # moved into the aisle
    ("bed", [5126, 6526, 0, 2146, 450, 600], "leaves the room"),
    ("drinking water", [2960, 3920, 80, 720, 100, 300], "holds only"),
    ("battery box", [1950, 3050, 298, 1848, -400, -140], "frame rails"),
    ("battery box", [1950, 3050, 373, 1773, -400, -140], "crosses the battery"),
    ("battery box", [1560, 3100, 326, 796, -500, -140], "axle tube"),               # the place before the second review
    ("battery box", [1560, 3100, 326, 796, -500, -140], "packs"),
    ("battery box", [1320, 2980, 350, 880, -560, -140], "too close to the road"),
    ("treated greywater", [3270, 4170, 423, 1723, -330, -140], "axle tube"),
    ("garden tanks", [2080, 2920, 20, 780, 0, 490], "wheel box"),
    ("garden tanks", [2060, 2850, 20, 780, 0, 490], "wheel box"),                   # clear as drawn, in the way once the axles move forward
    ("water heater", [1780, 2180, 1726, 2126, 100, 950], "does not fit in kitchen"),
    ("stacked shelves", [3975, 4975, 0, 400, 100, 2140], "shelves only"),
])
def test_bad_plans_are_caught(monkeypatch, item, box, word):
    c = copy.deepcopy(K.C); c["plans"][K.CHOSEN]["boxes"][item]["box"] = box; monkeypatch.setattr(K, "C", c)
    assert any(word in m for m in K.check(K.CHOSEN)["misses"])


def test_narrow_way_and_trapped_machine_are_caught(monkeypatch):
    c = copy.deepcopy(K.C); c["plans"][K.CHOSEN]["boxes"]["crate"] = dict(box=[2300, 2700, 850, 1300, 0, 1500], kind="living"); monkeypatch.setattr(K, "C", c)
    r = K.check(K.CHOSEN); assert any("narrowest" in m for m in r["misses"]) and not r["machine_can_leave"]
