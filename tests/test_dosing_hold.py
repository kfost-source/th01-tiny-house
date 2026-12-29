# SPDX-License-Identifier: GPL-3.0-or-later
"""Holder of the dosing machine: complete chain to floor and wall, nothing hit, strength file belongs to the drawing. No CAD program needed."""
import csv, importlib.util, sys
from pathlib import Path
import numpy as np
import pytest
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "cad/route"))
import spec, dosing_hold_fit as F  # noqa: E402, E401
from models import dosing_hold as H, dosing_machine as M  # noqa: E402
P = spec.load(); _s = importlib.util.spec_from_file_location("hold_frame", ROOT / "sim/dosing-hold/frame.py"); X = importlib.util.module_from_spec(_s); _s.loader.exec_module(X)


@pytest.fixture(scope="module")
def hold(): return H.model(P)


def test_accepted_by_the_cad_route(hold): assert spec.problems(hold, P) == []


def test_held_and_hits_nothing(capsys): assert F.run(P) == 0, capsys.readouterr().out


def test_the_check_sees_a_machine_in_the_air(hold):
    """Without the feet's screws or without the shoes the chain must break: the check that was missing in draft 12."""
    A = [q for q in F.put(M.model(P).parts) if q[0].startswith(("GRW-DOS-3001",))] + F.put(hold.parts)
    got = lambda B: {B[i][0] for i in F.chain(B, "GRW-DOS-3001")}
    assert "GRW-DOS-2147" in got(A) and "GRW-DOS-2146" in got(A)
    cut = [q for q in A if q[0][:-1] not in ("GRW-DOS-210",)]; assert got(cut) == {"GRW-DOS-3001"}
    got = {A[i][0] for i in F.chain(A, "GRW-DOS-3001")}; assert {"GRW-DOS-2151", "GRW-DOS-2161"} <= got


def test_same_on_the_road_and_parked(hold):
    assert H.D["raised"] == 0 and not any(q.states for q in hold.parts)


def test_front_and_rear_are_mirror_images(hold):
    k = {q.number[5:-2]: q.shape.volume for q in hold.parts}
    for a, b in (("GRW-DOS-2101", "GRW-DOS-2106"), ("GRW-DOS-2121", "GRW-DOS-2122"), ("SHL-WLL-4231", "SHL-WLL-4232")): assert k[a] == pytest.approx(k[b], rel=1e-6)


def test_floor_screws_sit_where_the_floor_has_its_bushes(hold):
    import importlib
    s = importlib.util.spec_from_file_location("fp", ROOT / "garden/floor_points.py"); f = importlib.util.module_from_spec(s); s.loader.exec_module(f)
    want = {b for n, _, B in f.G if n == "dosing machine, foot" for b in B}; q = next(q for q in hold.parts if q.number[13:17] == "2147"); assert {(round(a.position.X), round(a.position.Y)) for a in q.at} == want


def test_frame_carries_what_is_put_on_it():
    m = X.Frame(); L = X.KG_ALL * X.G * X.SF
    for g in ((0, 0, -4), (0, 0, 2), (-.8, 0, -1), (0, .5, -1), (.24, -.3, 1.2)):
        _, S = m.solve(L * np.array(g)); out = [sum(v for k, v in S.items() if k[0] in names) for names in (("shoe x", "foot x"), ("bar end", "rod", "foot y"), ("shoe z", "foot z"))]; assert np.allclose(out, L * np.array(g), atol=L * .003)
    _, S = m.solve(L * np.array((0, 0, -4))); h = X.hand(); assert max(S["shoe z", e] for e in (0, 1)) == pytest.approx(-h["its shoe"], rel=.2) or max(-S["shoe z", e] for e in (0, 1)) == pytest.approx(h["its shoe"], rel=.2)


def test_stored_results_are_under_their_limits_and_belong_to_the_drawing():
    R = {r["what"]: r for r in csv.DictReader(open(ROOT / "sim/dosing-hold/frame.csv", encoding="utf-8"))}
    for n, v in X.LIMIT.items(): assert float(R[n]["most, factor 1.5 in it"]) <= v and float(R[n]["limit"]) == pytest.approx(v), n
    T = list(csv.DictReader(open(ROOT / "sim/dosing-hold/tube_pair.csv", encoding="utf-8"))); V = {(r["caster sleeves"], float(r["element mm"])): float(r["stress N/mm2"]) for r in T if r["case"] == "worst"}; k = sorted(v for n, v in V if n == "welded in"); assert len(k) >= 3 and max(V.values()) <= X.YIELD["machine's tube, stainless"] and V["welded in", k[0]] < 1.04 * V["welded in", k[1]]
    r = R["a wheel moves down, mm"]; m = X.Frame(("knee hinge", 1), "pinned", 1 / 3); u, _ = m.solve(X.KG_ALL * X.G * X.SF * np.array((0, 0, -4))); assert r["load"] == "bump down" and max(-(u[:3] + np.cross(u[3:6], np.array([X.B[0] + X.M["reach"]["x"] - x, X.Y(y), X.B[4]]) - X.CG))[2] / X.SF for x in X.M["wheels"]["x"] for y in X.M["wheels"]["y"]) == pytest.approx(float(r["most, factor 1.5 in it"]), abs=.02)


def test_floor_under_the_feet_with_the_plate_pressing():
    """The floor drawing's rule with the pull of this foot in place of its own 2.51 kN."""
    s = importlib.util.spec_from_file_location("fp2", ROOT / "garden/floor_points.py"); f = importlib.util.module_from_spec(s); s.loader.exec_module(f); R = {r["what"]: float(r["most, factor 1.5 in it"]) for r in csv.DictReader(open(ROOT / "sim/dosing-hold/frame.csv", encoding="utf-8"))}
    pull = max(v for n, v in R.items() if n.startswith("foot, sum")) / 1000; f.G = [(n, pull if n == "dosing machine, foot" else k, b) for n, k, b in f.G]; assert f.misses()[1:] == ([], [])


def test_every_weld_has_room_between_the_screws(hold):
    q = next(q for q in hold.parts if q.number[13:17] == "2114"); assert H.D["knee"]["at"][0][0] + H.D["screw"]["M8"]["nut"][0] / 2 < H.D["leg"]["web"][0] - 3 and len(q.at) == 2


def test_small_parts():
    s = importlib.util.spec_from_file_location("small", ROOT / "sim/dosing-hold/small_parts.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); r = m.results()
    assert r["tray holds with the house 1 degree off along its length, l"] > m.ACID and all(v < m.YIELD for n, v in r.items() if n.endswith("N/mm2")); room = H.D["tray"]["z"][0] - 130; assert r["floor sags between the rails with one bottle, mm"] < room and r["a rail sags, tray full, mm"] < 2 and r["bracket's end moves on the road, mm"] < H.D["valve"]["z"] - H.D["tray"]["z"][1]; assert r["trough, 1 degree off both ways, l"] > 1.3 * r["the same in 15 s, l"]
