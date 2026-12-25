# SPDX-License-Identifier: GPL-3.0-or-later
"""Thin panels on the sun wall against hand sums and the plan."""
import pathlib, sys
import numpy as np
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "electronics/ground-panels"))
import walls as S


def test_places_are_on_the_wall_and_off_the_glass():
    B = list(S.boxes().values()); hit = lambda a, b: a[0] < b[1] and b[0] < a[1] and a[2] < b[3] and b[2] < a[3]
    for i, a in enumerate(B):
        assert any(w["x"][0] <= a[0] and a[1] <= w["x"][1] and w["z"][0] <= a[2] and a[3] <= w["z"][1] for w in S.I["wall"].values())
        assert not any(hit(a, g) for g in S.I["openings"].values()) and not any(hit(a, b) for b in B[i + 1:])
    free = [k for k, a in S.boxes().items() if not any(hit(a, g) for g in S.I["blocked"].values())]
    assert free == S.I["used"]


def test_hand_sums():
    assert S.weigh() == pytest.approx(6 + 2 * 1.19 + 6.3, abs=.01) and S.volts() == pytest.approx(47.8 * 1.1652, abs=.1) and S.width() == [2440, 2443]


def test_upright_wall_is_half_the_sky_and_a_tenth_of_the_ground():
    N = S.D.load("Seattle"); p = S.L.plane(N, 90); up = N["up"] > 0
    assert p[up] == pytest.approx((N["beam"] * np.clip(N["south"], 0, None) + N["sky"] / 2 + .1 * N["g"])[up])
