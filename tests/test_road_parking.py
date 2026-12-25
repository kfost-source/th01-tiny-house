# SPDX-License-Identifier: GPL-3.0-or-later
"""IT-45 to IT-50: sums done another way, planted faults that must be seen, and results that are up to date. A green test here does not mean that the house passes."""
import importlib.util
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "sim/road-and-parking"
spec = importlib.util.spec_from_file_location("road_parking", HERE / "road_parking.py")
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)


def test_chock():
    assert abs(rp.chock_holds(5, 0, 45) - 1) < 1e-6                         # no rubbing on the tyre: push = load x tan(angle), when nothing slides
    assert rp.chock_holds(0.05, 0.3, 40) == 0 < rp.chock_holds(0.5, 0.3, 40) <= rp.chock_holds(0.7, 0.3, 40)
    assert all(v[4] <= mu / 0.0995 * 1.01 for v in rp.roll_away() for mu in [rp.D["slope"]["ground"][v[1]]])      # never more than the grip of the whole weight


def test_legs_take_the_wheels_load():
    w, h = rp.on_legs(); assert w < 0.1 and h < 1


def test_chain_energy():
    m, a, s, k = 5670 * 3700 / 9370, 0.8 * 9.81, 0.1, 3e6; f = rp.chain_pull(s, k); x = f / k
    assert abs(m * a * (s + x) - k * x * x / 2) < 1                          # work over slack and stretch = work stored
    assert abs(rp.chain_pull(0, k) - 2 * m * a) < 1                          # no slack: twice the steady pull, the known answer for a sudden load
    assert abs(rp.chain_pull(rp.chains()[1][0.0]["free"][k], k) - 2 * rp.D["chains"]["strength"]) < 1
    assert rp.chains()[2] > 0.8                                              # room to the cab on the road, not in a right-angle turn


def test_lean_against_the_sway_study():
    rigid = rp.lean()["rigid"][1.57]; assert 0.57 < rigid < 0.66              # the trailer study has 0.62 g rigid, the 3D model 0.57 on springs
    x, z, zh, t, X = 4.545, 1.57, 1.05, 1.01, 5.67; assert abs(rigid - t * x / X / (z - zh * (1 - x / X))) < 0.02      # flat picture: line from ball to tyre at the balance point
    u = rp.lean()["use"]; assert u["lightest", "middle"] > u["full", "middle"] > u["full", "mild"] and abs(rp.lean(0.0)["use"]["full", "middle"]) < 1e-9
    assert abs(rp.lean(rp.wind_limit(24.44), 24.44)["use"]["lightest", "middle"] - 1) < 0.08


def test_legs_balance_and_tip():
    f, inside = rp.supports([(6000, 4.545, 0)]); assert abs(sum(f.values()) - 6000 * 9.81) < 1 and inside > 0.8 and abs(f["front leg left"] - f["front leg right"]) < 1
    assert 14000 < f["front leg left"] < 22000                                # the trailer study has 16 to 20 kN
    assert rp.supports([(6000, 2.0, 0)])[1] < 0 and rp.supports([(6000, 2.6, 0.7)], "front leg left")[0] is None      # planted: these tip


def test_roof_by_hand():
    r = rp.D["roof"]; snow = rp.roof()["snow"]; V = 0.0019 * 2283 / 2
    assert abs(snow["glue"] - 0.8 / (V / 121)) < 0.01 and abs(snow["skin"] - 150 / (0.0019 * 2283 ** 2 / 8 / (121 * 0.8))) < 0.05
    near = [v["sag"] for k, v in rp.roof().items() if "400 mm" in k or "800 mm" in k]; assert near[0] < near[1] < snow["sag"]


def test_turning_by_hand():
    t, r = rp.D["turn"], rp.H["raised"]; assert abs(min(rp.gaps(y, 0, 0)[0] for y in range(0, 91, 5)) - 1000 * (t["cab"] - math.hypot(r["half"], r["from"]))) < 2
    assert abs(rp.gaps(0, 0, 0)[1] - 150) < 1 and rp.gaps(0, 12, 0)[1] < 0 < rp.gaps(0, 2, 0)[1]


def test_results_are_up_to_date_and_limits_are_the_rules():
    assert (HERE / "results.txt").read_text(encoding="utf-8") == rp.report()
    L = rp.LIM; assert L["IT-46"]["factor"] == 1 and L["IT-47"]["side_g"] == 0.5 and L["IT-48"]["jack_factor"] == 2 and (L["IT-49"]["factor"], L["IT-49"]["sag"]) == (2, 180) and (L["IT-50"]["gap_mm"], L["IT-50"]["yaw"], L["IT-50"]["tilt"]) == (75, 90, 6)


def test_wind_steps_take_the_worst_direction():
    square = max(rp.lean(12, 20)["use"][n, "middle"] for n in ("full", "lightest"))
    assert rp.step(12, 20)[0] >= square and rp.step(12, 20)[1] > rp.step(12, 20)[0]
    assert rp.step(20, 24.44)[1] > 1 > rp.step(5, 24.44)[1]                  # planted: the rule's gust lifts a wheel, a light one does not
