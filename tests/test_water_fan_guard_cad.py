# SPDX-License-Identifier: GPL-3.0-or-later
"""The house drawing keeps to water/plumbing/plumbing.yaml, to the fan box of reports/gate-3/drying-duct.md and to guard version 5. No CAD program needed."""
import math, sys
from pathlib import Path
import pytest, yaml
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "cad/route")]
pytest.importorskip("build123d")
import spec  # noqa: E402
from build123d import Edge, Vector  # noqa: E402
from models import ceiling_water as C, fixtures, floor_battery as B, garden_front  # noqa: E402
P = spec.load(); Y = yaml.safe_load((ROOT / "water/plumbing/plumbing.yaml").read_text(encoding="utf-8")); M = {q.number[9:17]: q for q in C.model(P).parts}
def box(q, a=None): b = (q.shape.moved(a or q.at[0])).bounding_box(); return [b.min.X, b.max.X, b.min.Y, b.max.Y, b.min.Z, b.max.Z]


def test_pipes_run_where_plumbing_puts_them():
    r = {k: v / 2 for k, v in Y["ceiling_way"]["outside_mm"].items()}
    for n, k, d in (("FRS-3601", "cold", "h"), ("FRS-3602", "cold_kitchen", "t"), ("FRS-3603", "hot", "t")):
        way = [Vector(*q) for q in Y["ceiling_way"][k]]
        for a, b in zip(way, way[1:]): m = (a + b) * .5; assert M[n].shape.distance_to(m) == pytest.approx(r[d] - C.D["pipe"]["wall"][d], abs=.3), (k, tuple(m))      # the middle of each piece is hollow, with the wall round it


def test_channel_and_covers_hold_the_pipes_and_their_foam():
    """Every piece over the aisle has the channel or a cover on all its open sides: a ray from the pipe outward meets sheet, wall side left out."""
    sheet = [q.shape for n, q in M.items() if n[:6] == "FRS-36" and (n[4:7] == "363" or n in ("FRS-3641", "FRS-3642", "FRS-3643"))]
    for k in ("cold", "cold_kitchen", "hot"):
        w = Y["ceiling_way"][k]
        for a, b in zip(w, w[1:]):
            if min(a[2], b[2]) < 2200: continue
            m = (Vector(*a) + Vector(*b)) * .5; assert min(s.distance_to(m) for s in sheet) < 38, (k, tuple(m))
            for u in (Vector(0, 0, -45), Vector(0, 0, 90)):
                if u.Z < 0 and any(max(p[2], q[2]) > 2200 > min(p[2], q[2]) and math.dist(p[:2], tuple(m)[:2]) < 60 for p, q in zip(w, w[1:])): continue      # over its own drop it is open to the cover below
                assert any(s.distance_to(Edge.make_line(m, m + u)) < 1e-6 for s in sheet), (k, tuple(m), tuple(u))


def test_channel_is_closed_all_round():
    """Rays sideways, slanting, up and down from the pipes over the aisle: each meets sheet, wall or roof side left out. Holes of the separate reader's list stay shut."""
    sheet = [q.shape for n, q in M.items() if n in ("FRS-3631", "FRS-3632", "FRS-3633", "FRS-3634", "FRS-3635", "FRS-3636", "FRS-3637", "FRS-3638", "FRS-3641", "FRS-3642", "FRS-3643")]; hit = lambda a, b: any(s.distance_to(Edge.make_line(Vector(*a), Vector(*b))) < 1e-6 for s in sheet)
    spots = [(4250, y, 2322) for y in (15, 30)] + [(4250, y, 2332) for y in (2090, 2100, 2120)]      # low ends
    for x, y, z in spots:
        for dx in (0, 8, 14, 18, 19, 20.2, 21, 22.4, 22.8, 23.5): assert hit((x + dx, y, z - 8), (x + dx, y, z - 60)), (x + dx, y)
    for y in (1380, 1392, 1399, 1401, 1403, 1406, 1415):      # crest: floor, and all round under the lid
        for x in (4215, 4240, 4260, 4270): assert hit((x, y, 2338), (x, y, 2300)), (x, y)
    for x in (4125, 4180, 4240, 4265):
        for y in (1370, 1400, 1430):
            for dy, dz in ((90, 0), (-90, 0), (90, -40), (-90, -40), (90, 40), (-90, 40)):
                for z in (2350, 2356, 2362):
                    if x < 4197: assert hit((x, y, z), (x, y + dy, z + dz)), (x, y, z, dy, dz)
    for p in ((4240, 1370, 2350), (4240, 1430, 2356)): assert hit(p, (p[0] + 90, *p[1:]))


def test_frost_lines_fall():
    for k, n in (("basin", "WST-3601"), ("kitchen", "WST-3602")):
        b = box(M[n]); q = Y["indoor_funnels"][k]; assert b[4] < q["rim_z"] - 40 - 32 - .025 * 370
    assert C.D["funnel"]["fall"] >= .025


def test_can_cup_and_tray_have_the_pages_boxes():
    q = Y["caught_water"]; assert box(M["HPM-3667"]) == pytest.approx(q["can"]["box"], abs=.01) and box(M["HPM-3665"]) == pytest.approx(q["cup"]["box"], abs=.01); b = box(M["HPM-4061"]); assert b[:4] + b[5:] == pytest.approx(q["exchanger_tray"]["box"][:4] + q["exchanger_tray"]["box"][5:], abs=.01) and b[4] == q["exchanger_tray"]["drips_at"][2]
    assert (C.WALLS["sun"]["wall_y"], C.WALLS["leaf"]["wall_y"], C.WALLS["root"]["wall_y"]) == (378, 378, 506.5)


def test_walls_lift_out_over_their_pegs():
    """Lifted 30 mm, each wall passes its pegs sideways; let down, they hold it."""
    for i in range(3):
        w, p = M[f"FRS-368{i + 1}"], M[f"FRS-368{i + 5}"]; pegs = [p.shape.moved(a) for a in p.at]; assert len(pegs) == 12
        def hit(dy, dz): s = w.shape.moved(w.at[0]).translate((0, dy, dz)); return sum(sum(v.volume for v in c.solids()) for q in pegs if (c := s & q))
        assert hit(0, 0) == pytest.approx(0, abs=1e-6) and hit(5, 0) > 10 and hit(-5, 0) > 10 and max(hit(d, 30) for d in (-12, -6, 6, 12)) == pytest.approx(0, abs=1e-6)


def test_fan_box_and_flap_are_the_pages():
    F = {q.number[9:17]: q for q in fixtures.model(P).parts}; assert box(F["HPM-2017"]) == pytest.approx([1605, 2105, 835, 955, 2190, 2350], abs=.01) and not [n for n in F if n.startswith("HPM-404")]
    for n in ("HPM-4051", "HPM-4052"): assert [round(a.position.X) for a in F[n].at] == [1680, 1825, 1970]
    b = F["HPM-4053"]; shut, free = [[box(b, a) for a in v] for v in (b.at, b.states["home"])]; assert all(q[3] - q[2] < 6 for q in shut) and all(q[2] >= 866 and q[3] <= 944 for q in free)
    s = next(q for q in garden_front.model(P).parts if q.number[13:17] == "3194"); assert s.shape.volume / 1e6 * 2.7 < .7


def test_guard_version_5():
    g, q = B.guard(), B.G2; k, t = q["top_sheet"]["slots"], q["top_sheet"]; assert (t["thick"], q["runners"]["sheet"], k["along_x"], k["across_y"], k["corner_radius"]) == (3, 2.5, 14, 16.5, 2)
    f = [v for v in g.faces() if abs(v.center().Z - t["z"][1]) < 1e-4 and abs(v.normal_at().Z) > .99]; e = [w for v in f for w in v.inner_wires()]; slots = [w for w in e if len(w.edges()) == 8]; assert len(slots) == 11 * k["count"] and min(w.bounding_box().min.X for w in slots) == pytest.approx(k["x_from"])
    assert len(slots) * (14 * 16.5 - (4 - math.pi) * 4) * 1e-6 == pytest.approx(k["open_m2"], abs=1e-4)
