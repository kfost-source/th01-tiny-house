# SPDX-License-Identifier: GPL-3.0-or-later
"""The boxes over the rear door stay clear of way out, units, fans and each other; every cable has its place in the wall holes."""
import math
from itertools import combinations
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
load = lambda p: yaml.safe_load((ROOT / p).read_text(encoding="utf-8"))
Q = load("electronics/power/rear_boxes.yaml"); H, B = Q["house"], Q["boxes"]


def test_house_as_drawn():
    f = load("cad/route/fixtures.yaml")["tray"]["units"]; ways = load("cad/route/climate_draft12.yaml")["ways"]      # draft 13: the holes stand in rear_boxes.yaml alone, the pipes' ways in the climate file
    for u in ("rooms", "garden"):
        assert [round(v) for v in f[u]["box_y"]] == H["fans_y"][u] and abs(f[u]["pan_y"][0] - H["trays_y"][u][0]) <= 3 and abs(f[u]["pan_y"][1] - H["trays_y"][u][1]) <= 3
        a, b, c, d = Q["holes"][u]["hole"]; start = ways[{"garden": "garden to coil"}.get(u, u)]["points"][0]
        assert [sum(q[i] for q in Q["holes"][u]["pipes"].values()) / 2 for i in (0, 1)] == start[1:] and a < start[1] < b and c < start[2] < d


def test_clear_of_way_out_units_and_fans():
    assert B["z"][0] > H["door_top"] and B["x"][1] < H["wall_x"]
    r, g = B["y"]["rooms"], B["y"]["garden"]; free = H["free_beside_a_unit"]
    assert r[0] - H["units_y"]["rooms"][1] >= free and H["units_y"]["garden"][0] - g[1] >= free and g[0] - r[1] >= 100
    assert r[0] > H["trays_y"]["rooms"][1] + 50 and g[1] < H["trays_y"]["garden"][0] - 50      # over no tray, beside no fan
    assert r[0] - H["fans_y"]["rooms"][1] > 200 and H["fans_y"]["garden"][0] - g[1] > 200


def test_devices_fit_low_enough_to_reach():
    s = B["slots"]; d = s["device"]; t = B["sheet"]; high = B["z"][1] - B["z"][0]
    for u in ("rooms", "garden"):
        y = s["y"][u]; wide = B["y"][u][1] - B["y"][u][0]
        assert y[0] > t and all(b - a > d[1] for a, b in zip(y, y[1:])) and y[-1] + d[1] < wide - t and all(len(s[u][r]) <= len(y) for r in ("low", "high"))
    assert B["x"][1] - B["x"][0] > d[0] + 2 * t + 20 and s["z"]["low"] + d[2] < s["z"]["high"] and s["z"]["high"] + d[2] < high - t
    assert B["z"][0] + s["z"]["low"] + d[2] / 2 <= 2000


def test_one_bar_holds_both_lockable_switches():
    """Middle of the first low slot in each box; the bar reaches past both handles, stays over the boxes and off the units' free space."""
    s, b, r = B["slots"], B["bar"], B["bar"]["reach_y"]
    for u in ("rooms", "garden"):
        assert "locks this feed" in s[u]["low"][0]; mid = B["y"][u][0] + s["y"][u][0] + s["device"][1] / 2
        assert abs(mid - b["handles"][u]) <= 1 and r[0] <= mid - 18 and mid + 18 <= r[1]
    assert B["y"]["rooms"][0] <= r[0] and r[1] <= B["y"]["garden"][1] and abs(B["z"][0] + s["z"]["low"] + s["device"][2] / 2 - b["handles"]["z"]) <= 1 and b["handles"]["z"] - 30 > H["door_top"]
    assert b["kg"] == pytest.approx(b["size"][0] * b["size"][1] * (r[1] - r[0]) * 7.85e-6 + .056, abs=.01)      # the flat, and 56 g of hinges


def test_glands_have_room_between_the_rows():
    s, g = B["slots"], B["glands"]; low = B["z"][0] + s["z"]["low"] + s["device"][2]; high = B["z"][0] + s["z"]["high"]
    assert low + g["nut"] / 2 < g["z"] < high - g["nut"] / 2 and all(b - a > g["nut"] for a, b in zip(g["x"], g["x"][1:])) and B["x"][0] + g["nut"] / 2 < g["x"][0] and g["x"][-1] < B["x"][1] - g["nut"] / 2


def test_every_cable_has_its_own_place_in_the_wall():
    k = Q["holes"]["between"]
    for u in ("rooms", "garden"):
        h = Q["holes"][u]; y0, y1, z0, z1 = h["hole"]; o = [tuple(v) for v in h["pipes"].values()] + [(*at, Q["cables"][c]["d"]) for c, at in h["cables"].items()]; assert set(h["cables"]) == set(Q["cables"])
        for a, b in combinations(o, 2):
            if a[2] < 20 or b[2] < 20: assert math.dist(a[:2], b[:2]) >= (a[2] + b[2]) / 2 + k - .5, (u, a, b)
        assert all(z - d / 2 > max(p[1] + p[2] / 2 for p in o[:2]) for _, z, d in o[2:])      # over the pipes, which bend away below
        for y, z, d in o[2:]: assert min(y - y0, y1 - y, z - z0, z1 - z) >= d / 2 + k, (u, y, z)
