# SPDX-License-Identifier: GPL-3.0-or-later
"""The dosing machine's light model and the garden plumbing: rules of the CAD route, place, weight, falls. No CAD program needed."""
import math, sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cad/route"))
import spec  # noqa: E402
from models import dosing_machine as DM, garden_pipes as G  # noqa: E402
P = spec.load()


@pytest.fixture(scope="module")
def pipes(): return G.model(P)


def test_machine_is_accepted_and_weighs_what_its_own_data_say():
    m = DM.model(P); assert spec.problems(m, P) == []
    assert sum(q.mass * len(q.at) for q in m.parts) == pytest.approx(DM.D["machine"]["empty_kg"], abs=.01)


@pytest.mark.parametrize("turn", (0, 90, 180, 270))
def test_machine_fills_its_block_from_the_low_corner_and_is_never_mirrored(turn, monkeypatch):
    monkeypatch.setitem(DM.D["place"], "turn", turn); x0, y0, x1, y1 = DM.D["place"]["corner"]; L = DM.origin([1000, 0, 2000, 0, 175, 0]); at = lambda *v: (L * DM.Location(v)).position
    c = [at(x, y, 0) for x in (x0, x1) for y in (y0, y1)]; assert min(q.X for q in c) == pytest.approx(1000) and min(q.Y for q in c) == pytest.approx(2000) and c[0].Z == pytest.approx(175)
    o, a, b = at(0, 0, 0), at(1, 0, 0) - at(0, 0, 0), at(0, 1, 0) - at(0, 0, 0); assert a.cross(b).Z == pytest.approx(1)


def test_pipes_are_accepted(pipes): assert spec.problems(pipes, P) == []


def test_returns_and_the_drain_never_rise():
    for n, v in G.lines().items():
        if not n.startswith(("return", "drain", "overflow", "funnel")): continue
        pts = v[4] or [q for _, s in v[3] for q in s]; assert all(b[2] <= a[2] + 1e-9 for a, b in zip(pts, pts[1:])), n
    for n in ("return near", "return far"):
        for a, b in zip(G.lines()[n][4], G.lines()[n][4][1:]):
            flat = math.dist(a[:2], b[:2]); assert flat < 1 or (a[2] - b[2]) / flat >= .1499, n


def test_feeds_end_above_the_highest_water():
    for n in G.D["tanks"]: assert G.lines()[f"feed {n}"][3][-1][1][-1][2] - 5 > G.level(n) + 3 and G.level(n) < G.D["tanks"][n]["box"][5]


def test_a_full_tank_takes_back_what_the_pump_kept_in_the_pipes():
    for n, q in G.D["tanks"].items(): edge = G.lines()[f"overflow {n}"][4][0][2] - G.D["tubes"]["overflow"][1] / 2; assert edge == pytest.approx(G.level(n)) and q["litres"] - q["steady"] > 25


def test_pipes_leave_the_tanks_walls_whole_beside_them():
    b = G.D["tanks"]["root"]["box"]; assert all(x + 14 <= b[3] - G.D["wall"] for x, _, z in G.lines()["return root"][4] if z < b[5])


def test_every_pipe_part_is_one_closed_solid():
    for n, name, s, *_ in G.shapes(): assert len(s.solids()) == 1 and s.is_valid, (n, name, [round(q.volume) for q in s.solids()])


def test_a_side_branch_ends_on_the_middle_line_of_its_pipe():
    """An end beside the line would stand open and drip: found in a picture, not by the clash check."""
    for n, v in G.lines().items():
        for _, pts, *_ in (v[5] if len(v) > 5 else ()):
            x, y, z = pts[-1]; d = []
            for a, b in zip(v[4], v[4][1:]):
                L = [q - p for p, q in zip(a, b)]; k = max(0, min(1, sum((e - p) * l for e, p, l in zip((x, y, z), a, L)) / sum(l * l for l in L))); d.append(math.dist((x, y, z), [p + k * l for p, l in zip(a, L)]))
            assert min(d) < .5, n
