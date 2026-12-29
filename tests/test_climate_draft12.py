# SPDX-License-Identifier: GPL-3.0-or-later
"""Climate after house draft 12: joints away from the boxes, a foot that holds, a boot and a sump free of ice longer than the trays, bends that fit, no weight added."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sim/moisture"))
import climate_draft12 as C  # noqa: E402


def test_joints_stand_away_from_the_boxes_and_over_their_trays():
    b = C.boxes(); assert b["joint_to_box"] >= 395 and b["garden_joint_to_box"] >= 395 and b["garden_joint_to_door"] >= 500 and b["box_behind_the_units_front"] > 0
    j, t = C.CHANGE["joint"], C.BOX["house"]["trays_y"]; assert t["rooms"][0] < j["rooms_y_at_most"] < t["rooms"][1] and t["garden"][0] < j["garden_y"][0] < j["garden_y"][1] < t["garden"][1]
    g = C.gap_loss(); assert g["cables_and_box"] > 125 and C.BOX["cables"]["power"]["d"] <= 11


def test_foot():
    f, s = C.foot(), C.stack(); assert f["nut_factor"] > 1.3 and f["stud"] < 450 / 1.5 and f["sleeve"] < C.CHANGE["foot"]["sleeve_mpa"] / 1.5 and f["opens_at"] > f["moment"]
    assert s["spare_over_the_nut"] >= 1.5


def test_boot_lasts_longer_than_the_trays():
    for h, tray in ((12., -8.4), (25., -3.0)): assert C.boot_limit("new", h, "lower") < tray - 2.5 and C.boot_limit("new", h, "upper") < tray - 1 and C.boot_limit("draft 12", h, "lower") > -.5
    assert C.boot_limit("first", 12., "upper") > -4      # the cold top a second reader found
    assert C.chimney(15) < 1
    b, d = C.CHANGE["boot"], C.OUTDOOR["boot"]; y = d["side"] / 2; T = C.OUTDOOR["tray"]; low = C.OUTDOOR["levels"][0]; rim = lambda q: low + T["rim"][0] + (T["rim"][1] - T["rim"][0]) * (T["y"][1] - q) / (T["y"][1] - T["y"][0])
    assert b["z"][0] - rim(T["spout"]["upper"][1] - y) >= 4 and b["z"][1] + d["slide"] < C.OUTDOOR["levels"][1] and b["sleeve"]["from"] + d["slide"] >= low + T["rim"][1]


def test_cord_round_the_sump():
    way = [tuple(p) for p in C.OUTDOOR["cord"]["lower"]]; old = [C.DRAFT12["cord_start"]] + way[3:]; x0, x1, y0, y1 = C.OUTDOOR["tray"]["sump"]["box"]; r = C.OUTDOOR["cord"]["d"] / 2
    assert way[:4] == [tuple(p) for p in C.CHANGE["cord_lower_start"]]      # house draft 13 draws climate's start
    assert 1 <= way[0][0] - r - x1 <= 2 and 1 <= way[2][1] - r - y1 <= 2      # beside the metal, taped to it
    for out, air in ((-5., 12.), (-3., 25.)): assert C.sump(way, out, air)["floor"] > 0 and C.sump(way, out, air)["edge"] > 1
    assert C.sump(old, -3., 25.)["floor"] < 0      # why draft 12's start had to go


def test_bends():
    q = C.pipes()
    for w in ("rooms", "garden to coil", "garden from coil"): assert max(q[w]["bends"]) <= 90 and min(q[w]["gas"] + q[w]["liquid"]) >= 45
    assert sum(q[w]["length"] for w in q if "garden" in w or w == "coil") + .4 > 3 and q["coil"]["to_door"] > 50
    assert all(abs(C.CHANGE["bend"][k] - v) < 1 for k, v in C.BENDER.items()) and q["with bends of 100, rooms as in draft 12"] < 0


def test_no_heavier(): assert C.weight()[1] <= -.6


def test_garden_tank_under_a_leak_fan():
    q = C.lid(); assert q["high_mm"] >= 250 and max(q["loss_pa"]) < .1 * q["fan_pa"] and q["middle_one_dead"] < 75
    from yaml import safe_load; assert C.CHANGE["floor_gap"]["z"][1] == safe_load((C.ROOT / "cad/route/garden_front.yaml").read_text())["floor_cover"]["z"][1]
