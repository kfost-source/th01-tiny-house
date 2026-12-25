# SPDX-License-Identifier: GPL-3.0-or-later
import importlib.util, copy, json, sys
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
    h, w, r = (L.C["frame"][k] for k in ("hanger", "web_plate", "rail")); g = L.K.C["under_floor"]["gap"] / 2; arm = L.C["wheel"]["arm"]
    assert w["half"] >= h["half"] and r["x"][0] <= p[1] - g - arm - w["half"] and p[2] + g - arm + w["half"] <= r["x"][1]        # hangers and web plates stay on the rail


def test_vertical_member_bends_like_the_textbook():
    f = T.Frame(50); p = dict(T.props(T.F["sections"]["C10"])); ids = f.member("post", (0, 0, 1000), (0, 0, 0), p)
    for a in range(6): f.k[ids[0], a] = 1e14
    f.f[ids[-1], 1] = 1000.0; f.solve(); assert f.u[6 * ids[-1] + 1] == pytest.approx(1000 * 1000 ** 3 / 3 / T.E / p["Iy"], rel=1e-3)


def test_joints_hold_and_a_weak_bolt_group_is_caught(monkeypatch):
    spec = importlib.util.spec_from_file_location("chassis_joints", ROOT / "chassis/joints.py"); N = importlib.util.module_from_spec(spec); spec.loader.exec_module(N)        # its own name: sim/shell-joints has a joints.py too
    R, push, legs, info = N.rows(); assert min(r["safety"] for r in R) >= 1.5 and not any(r["slips"] for r in R) and N.tray()["safety"] >= 1.5
    assert max(s for _, s in legs.values()) <= 160 and all(v["safety"] >= 1.5 for v in N.axle_tube().values() if isinstance(v, dict)) and N.axle_tube()["smaller 76 x 5 mm tube, 60%"] < 1
    monkeypatch.setattr(N, "columns", lambda b: ([-20, 20], True)); R, *_ = N.rows(); assert R[0]["safety"] < 1.5
    assert N.group([(0, 0), (100, 0)], 0, 1000, 0) == pytest.approx(500) and N.group([(-50, 0), (50, 0)], 0, 0, 1e5) == pytest.approx(1000)


def test_stored_rail_results_pass():
    q = (ROOT / "chassis/rail_shell.txt").read_text(encoding="utf-8").splitlines(); steel = L.C["frame"]["hanger"]["fy"]
    for n, r in zip(q[::2], q[1::2]):
        if n.startswith("first") or "no plates" in n or "no full" in n: continue        # shown for comparison
        r = json.loads(r); assert steel / r["HANG"][2] >= 1.5, n
        weak = "half as stiff, 13 mm" in n and "rear end" in n or "give way" in n        # these fail on the web plate and are reported so
        assert not weak or 240 / r["WEBC"][0] < 1.5
        for k in ("TOP", "WEB", "BOT") + (() if weak else ("WEBC",)): assert 240 / r[k][2 if "no sideways hold, 13 mm" in n else 0] >= 1.5, (n, k)        # joint edges included, but for one corner that needs the floor
