# SPDX-License-Identifier: GPL-3.0-or-later
"""Battery box cooling (sim/battery-cooling): hand sums against the model, and the claims the report rests on. Invented steady weather, so no weather file is needed."""
import importlib.util
from pathlib import Path
import numpy as np
import pytest
F = Path(__file__).parents[1] / "sim/battery-cooling/cool.py"
_s = importlib.util.spec_from_file_location("battery_cool", F); B = importlib.util.module_from_spec(_s); _s.loader.exec_module(B)
H = 24 * 14; HOT = 38.0 + 7.5 * np.sin((np.arange(H) - 9) * np.pi / 12); SUN = np.maximum(0, 950 * np.sin((np.arange(H) - 6) * np.pi / 12)); DARK = np.zeros(H)


def test_steady_box_by_hand():
    b = B.I["box"]; r = B.run(np.full(H, 40.0), DARK, add_k=0, load=0.0, room=28); q = B.I["packs"]["own_w"] + B.I["extra_w"]
    assert r.t.iloc[-1] == pytest.approx((b["ua_out_w_k"] * 40 + q + b["ua_floor_w_k"] * 28) / (b["ua_out_w_k"] + b["ua_floor_w_k"]), abs=.05)


def test_loop_conductance_is_the_series_sum():
    assert B.loop_w_k() == pytest.approx(4.02, abs=.03)


def test_uncooled_box_is_blocked_and_loop_is_not():
    last = slice(-24 * 7, None)
    assert B.run(HOT, SUN).blocked[last].mean() > .9
    r = B.run(HOT, SUN, way="loop")[last]; assert r.blocked.sum() == 0 and r.t.max() < 40


def test_loop_never_heats_the_box_from_hot_rooms():
    assert B.run(np.full(H, 25.0), DARK, way="loop", room=45).cool_w.max() == 0


def test_stop_leaves_room_for_the_errors():
    assert B.I["stop"]["opens_c"] + sum(B.I["errors_k"].values()) <= B.I["limit_cell_c"]
