# SPDX-License-Identifier: GPL-3.0-or-later
"""Warm trays of the outdoor units: the notch at the far end runs before any rim, collar or the kitchen funnel, and the floor stays free of ice where the page says so."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sim/moisture"))
import tray_fit as TF  # noqa: E402


@pytest.mark.parametrize("which", ["lower", "upper"])
def test_notch_runs_first_when_the_house_leans(which):
    for lean in (0, .0175, .03):
        q = TF.levels(lean, which, 24)
        assert q["rim"] > 3 and q["collar"] > 5
        if which == "lower": assert q["funnel"] > 5


@pytest.mark.parametrize("which", ["lower", "upper"])
def test_floor_stays_above_freezing_to_the_stated_cold(which):
    assert TF.limit(which) <= -8 and TF.limit(which, 25.) <= -2.8      # whole floor wet
    h = TF.heat(which, 0.)
    assert h["watts"] + TF.TAIL[which] * TF.TAIL_W <= 93 and np.nanmax(h["T"]) < 40


def test_cable_keeps_clear_of_the_collars():
    r = TF.COLLAR["d"] / 2 + 2.5
    for way in TF.CABLE.values():
        for a, b in zip(way, way[1:]):
            a, b = np.array(a, float), np.array(b, float)
            for c in TF.COLLAR["at"]:
                t = np.clip((np.array(c) - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1)
                assert np.hypot(*(a + t * (b - a) - c)) > r
