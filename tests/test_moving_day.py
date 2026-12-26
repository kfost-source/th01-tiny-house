# SPDX-License-Identifier: GPL-3.0-or-later
"""Moving day on a clock: the order that keeps people from harm, and pages that match the sums. It cannot tell whether a minute is right."""
import importlib.util
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; _s = importlib.util.spec_from_file_location("moving_day", ROOT / "sim/moving/day.py"); M = importlib.util.module_from_spec(_s); _s.loader.exec_module(M)


@pytest.mark.parametrize("people", [1, 2])
@pytest.mark.parametrize("pace", [0, 1, 2])
def test_order(people, pace):
    """All out and power off before anybody works at the house; ladders before straps, straps before anchors, prop and hitching; the bed is packed before the truck backs under."""
    o = M.leave(people, pace); chain = ["garden", "lids", "water", "inside", "power", "waste", "ladders", "straps", "anchors", "prop", "bed", "hitch", "part2", "start", "round", "scale"]
    for a, b in zip(chain, chain[1:]): assert o[a][1] <= o[b][0] + 1e-9, (a, b)
    assert o["power"][0] >= o["outside"][1]      # nobody works outside at the house before the power is off


def test_nobody_does_two_things():
    for p in (1, 2):
        o = sorted(M.leave(p).values())
        for w in range(p):
            mine = [(a, b) for a, b, who in o if w in who]; assert all(x[1] <= y[0] + 1e-9 for x, y in zip(mine, mine[1:]))


def test_alone_by_hand():
    """One person does every step after the other, so the morning is the plain sum."""
    assert max(e for _, e, _ in M.leave(1).values()) == sum(s["min"][1] for s in M.D["leave"])


def test_road(): assert M.road(200) == pytest.approx(200 / 45 * 60 + 2 * 20 + 10)       # 267 minutes of driving, stops after 120 and 240


def test_pages_are_current():
    assert (ROOT / "sim/moving/results.md").read_text(encoding="utf-8") == M.report() and M.PAGE.read_text(encoding="utf-8") == M.page()
    t = M.PAGE.read_text(encoding="utf-8")
    for c, n in (("six, new ground", "232 | 291"), ("six, waiting in the ground", "195 | 235")): assert n in t and n == " | ".join(str(M.D["arrive"][c][k][1] + M.D["arrive"]["extra"][1]) for k in ("two", "alone"))
    assert all(M.latest(c, p) in t for c in M.CASES[:1] for p in (1, 2))
