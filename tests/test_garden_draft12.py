# SPDX-License-Identifier: GPL-3.0-or-later
"""Garden after house draft 12: the feed tank in the rear corner, the floor tray, spout, catch tray and weight hold together with their page."""
import re, sys
from math import hypot
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "garden")]
import feed_tank as T, floor_points as F, open_points as O                     # noqa: E402
PAGE = (ROOT / "reports/gate-3/garden-draft12.md").read_text(encoding="utf-8")


def test_a_batch_fits_and_the_overflow_wins():
    t, o = T.tank(), T.overflow(); assert T.START > T.BATCH and T.STOP < T.EDGE < t["litres_to_the_rim"] and t["z_start"] < t["z_stop"] < t["z_edge"] < T.TANK["box"][5]
    assert o["head_mm"] < o["to_rim_mm"] and T.LINES["top-up"][-1][2] - T.TANK["box"][5] >= 25 and T.OVER[0][2] == t["z_edge"]
    for v in (t["z_start"], t["z_stop"], t["z_edge"], t["top_under_fan_mm"]): assert f"{v:,}" in PAGE
    assert t["left_after_a_batch"] > .5 and T.START - t["cannot_be_drawn"] > T.BATCH and t["bulge_in_years_mm"] < 10 and T.hitch() == -5.6


def test_the_tank_hangs_on_two_walls_and_leaves_the_floor_free():
    x0, x1, y0, y1, z0, _ = T.PAN; assert T.RAIL[5] == T.LEDGE[1][5] == T.STRUT[5] == z0 and T.RAIL[2] < y1 and T.LEDGE[1][3] > y0 and T.TANK["box"][4] == z0 + 1 and T.RAIL[1] == T.PLATE[0]
    t = T.tank(); assert t["tube_mpa_road_full"] < 100 and t["rail_mpa"] < 100 and t["tie_mpa"] < 50 and t["strut_n"] * 2 < t["strut_buckles_n"] and t["ledge_screw_n"] < 500
    for v in (t["tie_n"], t["strut_n"], t["strut_buckles_n"], t["rear_plate_n"]): assert f"{v} " in PAGE
    stand = [*T.CROSS, T.RAIL, T.PLATE, T.STRUT, *T.LEDGE, T.TAB]; assert min(b[4] for b in stand) == 872 and all(not all(b[i] < f[i + 1] and f[i] < b[i + 1] for i in (0, 2, 4)) for b in stand for f in T.FREE.values())


def test_both_holes_have_room_for_their_collars_and_pass_the_pressure_tank():
    x0, x1, y0, y1, *_ = T.TANK["box"]; w = T.TANK["wall"]
    for x, y in T.HOLES: assert x0 + w + T.COLLAR <= x <= x1 - w - T.COLLAR and y0 + w + T.COLLAR <= y <= y1 - w - T.COLLAR and hypot(x - 4547, y - 113) > 103 + 11 and all(not a - 8 < x < b + 8 for a, b, *_ in T.CROSS)
    assert T.OVER[0][:2] == T.DOWN[0][:2] == T.HOLES[0] and T.TAILS[0][0][:2] == T.HOLES[1] and T.overflow()["basket_times_the_pipe"] > 4


def test_one_stop_empties_everything():
    feed = [p for n in ("feed", "link", "last piece") for p in T.LINES[n]]; assert all(a[2] >= b[2] for a, b in zip(feed, feed[1:])) and all(a[2] >= b[2] for w in T.TAILS for a, b in zip(w, w[1:]))
    assert 0 < T.TAILS[2][0][2] - feed[-1][2] < 20 and T.TAILS[2][0][2] < T.FEED["lamp UV-501"][4] and T.prime()["primes_s"] < 4 and T.FEED["lamp UV-501"][5] < T.FEED["filter F-501"][4]


def test_down_pipe_ends_in_the_hole_clear_of_the_frost_valves():
    x, y, z = T.DOWN[-1]; assert z < 0 and hypot(x - 4560, y - 110) + 11 <= 30 and all(hypot(x - a, y - b) > 23 for a, b in T.FROST) and all(a[2] >= b[2] for a, b in zip(T.DOWN, T.DOWN[1:]))


def test_leaf_tank_keeps_its_limits(): assert O.STOP["leaf"][0] == 38.9 and "18.9 to 38.9 L" in PAGE and T.STOP == 25


def test_floor_tray_holds_what_is_asked():
    t = T.tray(); assert t["one_degree"] >= T.NEED > t["rim_35"] and t["three_percent"] >= T.NEED and f"{t['level']:.0f} L on a level floor, {t['one_degree']:.0f} L at 1°, {t['one_and_a_half']:.0f} L at 1.5° and {t['three_percent']:.0f} L at 3%" in PAGE; x, y, z = T.HOSE["way"][-1]; assert x + 9.5 < T.TRAY["x"][1] - 1 and z == T.ENDS
    assert T.TRAY["front"][2] > T.LIP["y"][1] + 9 and T.ENDS > T.TRAY["rim"]; one = lambda s: T.litres(85, 1, s); assert one(5) == pytest.approx(one(10), abs=.6)


def test_lip_catch_tray_and_room():
    assert 800 < T.LIP["y"][0] and T.LIP["y"][1] < 804 and T.LIP["z"][0] < 545 and T.room() == (4.4, 4.4); c = T.catch(); assert min(c["past_the_bag"]) >= 10 and c["to_the_hose"] >= 10


def test_weight_ends_even_on_certain_lines_alone():
    i, o, likely, _ = T.weight(); a, b, c = (sum(q.values()) for q in (i, o, likely)); assert a < b and f"**{a:.2f}**" in PAGE and f"**{b:.2f}**" in PAGE and f"**Difference {a - b:+.2f} kg" in PAGE and f"{c:.2f} kg:**" in PAGE
    for v in [*i.values(), *o.values()]: assert f"| {v:.2f} |" in PAGE


def test_floor_uses_the_thinner_plates():
    import yaml
    drawn = yaml.safe_load((ROOT / "cad/route/shell_points.yaml").read_text(encoding="utf-8"))["floor"]["thick"]; assert drawn in (F.THICK, {**F.THICK, "3": 4})          # CAD still has to follow with plate 3 of 6 mm (DEC-083, 2026-12-29)
    assert F.misses() == ([], [], []) and max(g[1] + sum(h[1] for h in F.near(g)) for g in F.G) == pytest.approx(6.82)          # 6.55 before the dosing machine's feet of 3.1 kN
    assert re.search(r"6\.55 \| 7\.3", PAGE)


def test_the_high_float_sees_an_open_valve_and_ignores_a_drip():
    over = T.HIGH[2] - T.tank()["z_edge"]; assert 5 * T.weir(.025) < over <= T.weir(6.7) / 2 and "z 1,552" in PAGE and hypot(T.HIGH[0] - T.OVER[0][0], T.HIGH[1] - T.OVER[0][1]) <= 40
