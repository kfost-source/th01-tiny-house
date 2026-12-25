# SPDX-License-Identifier: GPL-3.0-or-later
import importlib.util, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/covers"))
spec = importlib.util.spec_from_file_location("windows", ROOT / "sim/windows/windows.py"); W = importlib.util.module_from_spec(spec); spec.loader.exec_module(W)


def test_plate_against_the_book():      # square pane, simply supported: moment 0.0479 q a2 at a Poisson's ratio of 0.3 (Timoshenko), 0.0447 at 0.22; bulge in the middle 0.00406 q a4 / D
    bulge, m = W.plate((1000, 1000), 4); assert abs(m - .0479 * (1 + W.NU) / 1.3) < 2e-4
    d = W.E_GLASS * .004 ** 3 / 12 / (1 - W.NU ** 2); assert .38 < bulge / (.00406 / d) < .45      # mean of the bulge over its top


def test_gas_between_panes_by_hand():
    p = W.PICK["kitchen"]; x = W.inside_push(p, 2000); s = .0252; c = W.soft(p, 0) + W.soft(p, 1)
    assert abs(W.air(0) * s / (s + c * x) - W.air(2000) - x) < 1 and abs(W.air(2000) - 79495) < 50


def test_every_way_out_passes_the_oval(): assert all(W.passes(W.way(W.PICK[k])) for k in W.C["escapes"]) and not W.passes((600, 420))


def test_coming_down_pushes_the_panes_in():
    p = W.PICK["kitchen"]; assert W.inside_push(p, -1600, h=1600) < 0 < W.inside_push(p, 1600) and max(W.valley(p)) < W.C["stress_mpa"]


def test_glass_holds_the_wind_and_a_climb():
    assert all(W.big_bulge(p, 0, W.wind_pa(p) / 2) * W.C["factor"] <= W.C["stress_mpa"] and W.climb(p, 20) >= (2000 if k in W.C["tube"]["rooms"] else 3600) for k, p in W.PICK.items())


def test_large_bulge_meets_the_small_one():
    p = W.PICK["garden"]; assert .85 < W.big_bulge(p, 0, 1) / W.stress(p, 0, 1) < 1.15 and W.big_bulge(p, 0, 800) < .5 * W.stress(p, 0, 800)


def test_sun_cover():
    x = {k: v[0] for k, v in W.travel().items()}; assert x["rollers down and mats inside"] < .1 * x["nothing"] < .4 * x["nothing"] < x["reflecting mats inside"] < .6 * x["nothing"]


def test_weight_by_hand():
    p = W.PICK["bed, sun"]; g, f, h = W.kg(p); assert abs(g - .846 * .696 * 26.75) < .05 and 8 < f < 11 and abs(W.old("bed, sun") - (.76 * 24.5 + 3.5 * 1.5 + .7)) < .01
    assert all(sum(W.kg(q)) - W.old(k) < 5 for k, q in W.PICK.items())      # the coordinator's line for a lighter alternative


def test_heat():
    assert .9 < W.mean_u() < .96 and W.u_air(W.PICK["garden"]) > .85 and W.FRAME_U["opens"] > W.FRAME_U["fixed"]
