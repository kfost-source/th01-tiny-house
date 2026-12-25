# SPDX-License-Identifier: GPL-3.0-or-later
"""Steps, plate and holder at the rear glass door: hand sums, mm, N. CALCULATED from ASSUMED sections, nothing tested. Run: python interior/short/rear_steps.py"""
from math import hypot
FLOOR, BAR = 845, dict(x=(4935, 5007), z=(535, 635))      # over the road; bar: chassis/frame-v1.yaml, d4b363aa
WALL, PLATE = 4813, dict(x=(4816, 5063), y=(750, 1410), top=-60, t=25)
P1, PEOPLE = 1334, 2 * 1334                               # one person on one spot (300 lb), two people on the steps
TREADS, GO, SADDLES = 4, 255, (800, 1360)                 # treads, depth from edge to edge, middle of each saddle in y


def sums():
    r = {}; top = FLOOR + PLATE["top"]; r["rise"] = top / (TREADS + 1); r["treads_over_road"] = [round(top - (i + 1) * r["rise"]) for i in range(TREADS)]
    r["steps_x"] = (5035, 5035 + TREADS * GO); r["folded_length"] = round(TREADS * hypot(GO, r["rise"]))
    r["post_height"] = top - PLATE["t"] - BAR["z"][1]
    arm = BAR["x"][0] - PLATE["x"][0]; r["arm_MPa"] = P1 * arm / (8 * 40 ** 2 / 6)                                      # one steel arm 8 x 40 under the plate takes a whole person at the wall's edge
    mid = sum(BAR["x"]) / 2 - PLATE["x"][0]; r["saddle_Nm"] = P1 * mid / 1000; r["post_MPa"] = P1 * mid / (8 * 72 ** 2 / 6); r["lift_N_at_pin"] = P1 * (mid - 36) / 72      # tips about the bar's front edge
    r["bar_kNm"] = (PEOPLE / 2 + P1) * 1430 / 4 / 1e6                                                                 # half of the people on the steps and one on the plate, in the bar's middle between its arms
    S = (20 * 40 ** 3 - 14 * 34 ** 3) / 12 / 20; r["side_MPa"] = P1 * TREADS * GO / 4 / (2 * S)                        # glass-fibre tube 40 x 20 x 3, two a side; a person in the middle of one side
    out = r["steps_x"][0] + (TREADS - .5) * GO - sum(BAR["x"]) / 2; r["hanging_kNm"] = P1 * out / 1e6; r["hanging_test_2kN_kNm"] = 2000 * out / 1e6      # rear risen, lower end in the air, flight locked: a person on the lowest tread
    r["hanging_pin_kN"] = P1 * (out - 36) / 72 / 1000; r["hanging_post_MPa_one_holder"] = P1 * out / (8 * 72 ** 2 / 6); r["hanging_hook_kN"] = P1 * out / r["post_height"] / 1000      # hook pulls at the plate, the flight presses on the holder's foot
    r["rail_side_kNm"] = 890 * 900 / 1e6; r["rail_pull_in_treads_kN"] = 890 * 900 / 660 / 1000                         # 200 lb sideways on the rail, taken by the treads as a pair of forces 660 apart
    r["leaf_edge_y"] = {x: round(700 + (760 ** 2 - (x - WALL) ** 2) ** .5) for x in (4950, 5035, 5110)}                # how far the open leaf reaches at each x
    r["free_behind_wall"] = r["steps_x"][1] + 600 + 400 + 600 - WALL                                                  # tail piece folded in half on the ground 600, slide 400, 600 to step off
    return r


if __name__ == "__main__":
    for k, v in sums().items(): print(k, v if isinstance(v, dict) else [round(q, 1) for q in v] if isinstance(v, (list, tuple)) else round(v, 2))
