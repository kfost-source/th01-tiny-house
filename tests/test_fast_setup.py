# SPDX-License-Identifier: GPL-3.0-or-later
"""SYS-002 on paper: nobody goes in before the safety steps, and no change drops or postpones one."""
import importlib.util
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
s = importlib.util.spec_from_file_location("fast", ROOT / "sim/service/fast.py"); fast = importlib.util.module_from_spec(s); s.loader.exec_module(fast)
SAFETY = {"S00", "S01", "S02", "S03", "S04", "S05", "S06", "S07", "S08", "S18", "S20", "S21"}
likely = lambda c=fast.ALL: {i: fast.minutes(i, c)[1] for i in fast.STEPS}

@pytest.mark.parametrize("people", [1, 2])
@pytest.mark.parametrize("windy", [False, True])
@pytest.mark.parametrize("changes", [(), fast.BEST, fast.ALL])
def test_safety_comes_before_going_in(people, windy, changes):
    out = fast.schedule(likely(changes), people, windy); inside = fast.clocks(out, windy)["enter"]
    assert fast.F["anchors"]["firm_dry"] == 6 and out["S11"][1] <= fast.clocks(out, windy)["night"], "SAF-17: anchors before the night, ten where the ground is not firm and dry"
    assert all(out[i][1] <= inside for i in SAFETY | ({"S11"} if windy else set()))
    assert all(out[i][0] >= inside for i in ("S09", "S10", "S12", "S13", "S16", "S14", "S23", "S25", "S26"))
    first = min(out[i][0] for i in fast.INSIDE)
    assert first >= out["S18"][1] + 10, "SAF-23: ten minutes of airing after the engine"
    assert first >= max(out[i][1] for i in ("S03", "S04", "S05", "S21")), "legs, steps and meter before the first foot inside"
    if not windy: assert out["S11"][0] >= max(out["S26"][1] + 19, out["S22"][1]), "no pull while somebody watches the refill or the hose is on"
    if windy: assert min(out[i][0] for i in fast.AFTER_ANCHORS) >= out["S11"][1], "anchors before entry steps, house power and the first foot inside"
    for i in ("S02", "S18"): assert not [k for k, (a, b, _) in out.items() if k != i and a < out[i][1] - 1e-9 and b > out[i][0] + 1e-9], "nobody works at the house while it or the truck moves"
    assert out["S07"][0] >= max(out[i][1] for i in ("S18", "S05", "S06")), "vents are looked at last"
    assert out["S26"][0] >= max(out["S19"][1], out["S09"][1] + 20) and out["S22"][0] >= out["S26"][1] + 19, "garden refilled after Home mode, from a full tank, before the hose goes"
    assert out["S22"][0] >= out["S09"][1] + 20, "hose off only when the tank is full"
    assert out["S10"][0] >= out["S09"][1] + 3, "no leak test without water"
    for w in range(people):
        mine = sorted((a, b) for a, b, who in out.values() if w in who); assert all(x[1] <= y[0] + 1e-9 for x, y in zip(mine, mine[1:])), "one job at a time"

def test_same_steps_as_the_older_list():
    assert set(fast.OLD) - set(fast.STEPS) == {"S15", "S17"}
    assert all(fast.STEPS[i]["clock"] == "enter" for i, x in fast.OLD.items() if x["stage"] == "enter")

def test_changes_never_remove_a_step_or_add_time():
    for i in fast.STEPS:
        a, b = fast.minutes(i), fast.minutes(i, fast.ALL); assert 0 < b[0] < b[1] < b[2] and all(x <= y for x, y in zip(b, a)), i
    assert "wait" not in str([c["steps"] for c in fast.CHANGES.values()])

def test_nobody_makes_twenty_minutes():
    """If this ever fails, the report's main sentence is out of date."""
    for p in (1, 2): r = fast.result(p, fast.ALL); assert r["enter"][1] > 20 and r["home"][3] == 0

def test_page_is_up_to_date():
    assert (fast.HERE / "fast.md").read_text(encoding="utf-8") == fast.page()
