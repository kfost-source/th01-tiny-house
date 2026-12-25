# SPDX-License-Identifier: GPL-3.0-or-later
"""The surface list holds together: finishes exist, screen colors fit the linear ones, and no wood stands near the pan or at the bed."""
from pathlib import Path

import pytest
import yaml

S = yaml.safe_load((Path(__file__).resolve().parents[1] / "interior/scheme/surfaces.yaml").read_text(encoding="utf-8"))
NO_WOOD = ["hob block", "kitchen", "worktop over the fridge", "bay panel 2", "power bay", "breaker panel", "bed", "clothes shelf", "bed door"]


def screen(c):
    return round(255 * (12.92 * c if c <= .0031308 else 1.055 * c ** (1 / 2.4) - .055))


def test_every_part_has_a_known_finish():
    for group in ("parts", "surfaces"):
        for name, (finish, _) in S[group].items():
            assert finish in S["finishes"], name


def test_screen_colors_fit_the_linear_ones():
    for name, f in S["finishes"].items():
        shown = [int(f["hex"][i:i + 2], 16) for i in (1, 3, 5)]
        assert shown == pytest.approx([screen(c) for c in f["color"]], abs=1), name


def test_no_wood_near_the_pan_or_at_the_bed():
    for name in NO_WOOD:
        assert "oak" not in S["finishes"][S["parts"][name][0]]["material"], name
