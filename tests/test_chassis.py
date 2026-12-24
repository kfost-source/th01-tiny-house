# SPDX-License-Identifier: GPL-3.0-or-later
import copy, json, sys
from pathlib import Path
import numpy as np, pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "chassis"))
import frame3d as T, frame_loads as L, frame_mass as M  # noqa: E402


def test_budget_holds_the_sized_chassis():
    _, f, g = M.weigh("aluminium, bolted"); assert round(f[1]) + g[1] == pytest.approx(L.K.v("mass_budget", "chassis"), abs=1)


def test_loads_reach_the_cap_and_balance():
    b, run = L.blocks(); assert sum(x[0] for x in b) + run == pytest.approx(4536)
    ax = L.axle_place(b, run, 494); m = sum(x[0] for x in b); V, Mo, r = L.lines(b, [(0, 494), (ax, m - 494)]); assert abs(r) < 1e-6 and abs(Mo[-1]) < 0.01 * abs(Mo).max()


def test_beam_model_gives_the_textbook_cantilever():
    f = T.Frame(100); p = T.props(T.F["sections"]["C10"]); ids = f.member("rail", (0, 0, 0), (2000, 0, 0), p)
    for a in range(6): f.k[ids[0], a] = 1e14
    f.f[ids[-1], 2] = -1000.0; f.solve(); assert f.u[6 * ids[-1] + 2] == pytest.approx(-1000 * 2000 ** 3 / 3 / T.E / p["Iy"], rel=1e-3); assert f.stress()["rail"][1] == pytest.approx(2.0, rel=1e-3)


def test_balance_in_three_directions():
    for c in ("shock 3 g", "braking 0.8 g"):
        f, st, R, ball, P = T.report(c); assert abs(sum(R) + ball + P) < 1


def test_weak_rail_is_caught(monkeypatch):
    F = copy.deepcopy(T.F); F["sections"]["C10"].update(tf=5, tw=3); monkeypatch.setattr(T, "F", F); f, st, *_ = T.report("shock 3 g"); assert T.MAT["fy"] / st["rail"][0] < 1.5


def test_clash_is_caught(monkeypatch):
    import chassis_model as D
    ho = D.house(); fr = {"beam": D.blk(5250, 5310, -750, 750, 573, 700)}; assert any("greywater" in c[1] for c in D.clashes(fr, ho))        # a cross-member in the middle of the tank


def test_checks_use_the_shared_tongue_load_and_reach_both_ends_of_the_mount():
    b, run = L.blocks(); p = L.places(L.axle_place(b, run, L.TONGUE)); a, (lo, hi) = L.K.v("layout", "axle_x"), L.K.C["under_floor"]["adjust"]
    assert L.TONGUE == L.K.v("layout", "tongue_load") and p[1:] == [a - lo, a + hi] and p[1] <= p[0] <= p[2]
    s = L.C["frame"]["slide"]["x"]; g = L.K.C["under_floor"]["gap"] / 2; arm = L.C["wheel"]["arm"]; assert s[0] <= p[1] - g - arm - 75 and p[2] + g - arm + 75 <= s[1]        # both brackets stay on the slide plate
