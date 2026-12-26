# SPDX-License-Identifier: GPL-3.0-or-later
"""Floor battery on the road: sums agree with a sum by hand and the report shows the newest results. Says nothing about a real guard, crash or fire."""
import re
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; D = ROOT / "sim/floor-pack-road"; sys.path.insert(0, str(D))
import hand as H  # noqa: E402
import tyre_fire as F  # noqa: E402
TEXT = (ROOT / "reports/gate-3/floor-pack-road.md").read_text(encoding="utf-8")


def test_by_hand():
    assert H.brl_steel(150, 30) == pytest.approx(0.72, abs=.05)
    assert H.both(2000, 36) == pytest.approx(.5 * 2000 * 5530 / 7530 * 100, rel=.001)
    assert H.crest(2500, 300, 0, 5000) == pytest.approx(13.75, abs=.05)      # 0.3 * 5 / 2.5^2 rad
    assert (D / "hand.txt").read_text(encoding="utf-8") == "\n".join(H.rows()) + "\n"


def test_fire_figures_in_report():
    for board, mm, n in (("microporous board, sealed in", 25, "| **74** |"), ("mineral fibre board", 25, "| 196 |")):
        r = F.run(board, mm); assert n in TEXT and re.sub(r"\D", "", n) == f"{r['top']:.0f}"
    # without a board the cells pass 130 C in minutes; a bare rail is lost faster still
    assert F.run("mineral fibre board", 0)["runaway"] <= 6 and F.rail() < 5 and round(F.rail(25, fail=200, inner=500, inner_mm=10)) == 26


def test_guard_table():
    row = next(q for q in TEXT.splitlines() if q.startswith("| **Steel 700, 2 mm**")); got = [float(x) for x in re.findall(r"\*\*([\d.]+)\*\*", row)]
    lines = [q for q in (D / "guard.txt").read_text(encoding="utf-8").splitlines() if q.startswith("550 span 25 deep  steel 700, 2 mm") and "slide" not in q]
    assert got[1:] == [float(re.search(r"moves up\s+([\d.]+)", q)[1]) for q in lines]


def test_weight_table():
    rows = "\n".join(H.rows()); assert "together 176.7" in rows and "507 becomes 504" in rows and "527 becomes 524" in rows and "car at 19 km/h, pickup 16" in rows
    assert "| **176.7** |" in TEXT and "**504 / 524;**" in TEXT


def test_new_guard_is_one_piece():
    """The guard drawn now, never simulated: every part of the mesh hangs together and weighs what the hand sum says."""
    import guard as g
    t = g.deck("steel 700, 2 mm", "jack at the free side edge", 14.0, 565.0, 25.0, False, True)[0].splitlines()
    i, j = t.index("*NODE, NSET=ALL"), t.index("*ELEMENT, TYPE=C3D8I, ELSET=E"); k = next(q for q in range(j + 1, len(t)) if t[q][0] == "*")
    at = {int(a): (float(x), float(y), float(z)) for a, x, y, z in (q.split(",") for q in t[i + 1:j])}; up = {n: n for n in at}; vol = 0
    def root(n):
        while up[n] != n: n = up[n]
        return n
    for q in t[j + 1:k]:
        e = [int(v) for v in q.split(",")][1:]; a, b = at[e[0]], at[e[6]]; vol += (b[0] - a[0]) * (b[1] - a[1]) * (b[2] - a[2]); r = root(e[0])
        for n in e: up[root(n)] = r
    assert len({root(n) for n in at}) == 1
    assert vol * 7.85e-6 == pytest.approx(.5 * .565 * 28.3 / 1.0875 + .565 * .05 * .006 * 7850, rel=.03)


def test_side_push_input():
    """The side push was never run here: each mesh is one piece, the loads add up to 250 kN, every stop has nodes, and the reader of results understands a made-up answer."""
    import side_push as S
    import numpy as np
    for layout in S.LAYOUT:
        for push in S.PUSH:
            text, m = S.deck(layout, push); at = m["nodes"]; up = {n: n for n in at}
            def root(n):
                while up[n] != n: up[n] = up[up[n]]; n = up[n]
                return n
            for _, e in m["elements"]:
                a, b = at[e[0]], at[e[6]]; assert all(b[i] > a[i] for i in range(3))
                for n in e[1:]: up[root(n)] = root(e[0])
            assert len({root(n) for n in at}) == 1 and all(len(v) >= 6 for v in m["hold"].values()), (layout, push)
            area = dict(q for side in m["load"].values() for q in side); push_kN = sum(float(p) * area[int(n)] for n, p in re.findall(r"(\d+), P5, ([\d.]+)", text)) / 1000
            assert push_kN == pytest.approx(250, rel=1e-3)
            assert sum(area.values()) == pytest.approx(2 * 600 * S.TF, rel=.01)
    fake = "".join(f"\n displacements (vx,vy,vz) for set TIP and time  {t:.7E}\n\n   1  0.0E+00 -{20 * t:.6E}  0.0E+00\n   2  0.0E+00 -{40 * t:.6E}  0.0E+00\n\n total force (fx,fy,fz) for set TUBEA and time  {t:.7E}\n\n   0.0E+00  {1e5 * t:.6E}  0.0E+00\n\n equivalent plastic strain (elem, integ.pnt.,pe)for set ALU and time  {t:.7E}\n\n   1   1  {.05 * t:.6E}\n" for t in (.2, .4, .6, 1.0))
    path, stops = S.read(fake); assert len(path) == 4 and path[-1] == pytest.approx((250, 40, .05)) and stops == {"TUBEA": pytest.approx(100)}
    assert "PASS" in S.verdict("low tubes", "between, half height", path, stops) and "FAIL" in S.verdict("low tubes", "between, half height", path[:1], stops)


def test_guard_under_the_mg_batteries():
    """The chosen guard by hand, and the input for its runs, which were never made here: one piece, whole load, every sleeve or its block has nodes, and a made-up answer is read rightly."""
    import guard_mg as M
    import guard_mg_run as R
    w = M.CHOSEN; assert M.weight(w)[0] < 38.5 and max(max(q) for q in M.stone(w).values()) < 1
    assert M.grid(w, 352, 463, (), 80) > 45 and M.grid(w, 352, 463, (5, 6), 80) > 45 and M.grid(w, 390, 463 - 4.5 * 76) > 45 and M.sag(w, 352, 463, 45, (), 80)[0] < M.BEARER
    b = dict(n=2, pitch=100, foot=40, t=2., slot=(20, 50, 50), ends=(1, 4)); Z, I, A = M.section([(10, 0, 40)]); assert Z == pytest.approx(4000) and I == pytest.approx(10 * 40 ** 3 / 12) and A == 400 and M.weight(b)[0] > 0
    for sheet, g in R.GUARD.items():
        for case in R.cases(g):
            text, m = R.deck(g, case); up = {}
            def root(q):
                up.setdefault(q, q)
                while up[q] != q: up[q] = up[up[q]]; q = up[q]
                return q
            for e in m["elements"]:
                for q in e[1:]: up[root(q)] = root(e[0])
            assert len({root(q) for q in up}) == 1 and min(map(len, m["hold"])) >= 4, (sheet, case)
            assert sum(a for _, a in m["push"]) * m["pressure"] == pytest.approx(R.cases(g)[case][3] * 1000)
    g, case = R.GUARD["2.5"], "jack, painted middle"; at = {1: (352., 463., 37.), 2: (352., 360., 37.), 3: (690., 463., 37.)}
    hold = [[10 + i] for i in range(8)]; at |= {10 + i: (690., 14., 37.) for i in range(8)}; u = [.02] * 4 + [.1, .5, -.1, .1]
    fake = "".join(f"\n displacements (vx,vy,vz) for set TOPF and time  {t:.7E}\n\n   1  0.0E+00  0.0E+00  {9 * t:.6E}\n   2  0.0E+00  0.0E+00  {8 * t:.6E}\n   3  0.0E+00  0.0E+00  {1 * t:.6E}\n" + "".join(f"   {10 + i}  0.0E+00  0.0E+00  {u[i] * t:.6E}\n" for i in range(8)) + "".join(f"\n total force (fx,fy,fz) for set P{i} and time  {t:.7E}\n\n   {3000 * t:.6E}  {4000 * t:.6E}  0.0E+00\n" for i in range(8)) + f"\n equivalent plastic strain (elem, integ.pnt.,pe)for set E and time  {t:.7E}\n\n   1   1  {.05 * t:.6E}\n" for t in (.5, 1.))
    H = R.read(fake, at, hold); assert H[1.0]["bearer"] == 8 and H[1.0]["up"] == 9 and H[1.0]["P0"] == pytest.approx(6) and H[1.0]["across P0"] == pytest.approx(5); v = R.verdict("2.5", g, case, H); assert "PASS" in v and "TOO MUCH" in v
    assert "block 6 would have to pull" in R.verdict("2.5", g, "jack, painted middle, both inner rear sleeves lost", H)
    H[1.0]["bearer"] = 15.; assert "FAIL" in R.verdict("2.5", g, case, H)


def test_guard_version_3():
    """Fewer, shorter slots and shoes under the rear strips: hand sums meet 40 and 45 kN over the whole range of doubt in the stone's rule, and the input for the next runs is whole."""
    import numpy as np
    import guard_mg3 as M
    import guard_mg3_run as R
    from guard_mg import CHOSEN
    tore, stood = M.seen(); assert max(tore.values()) < 1.25 * min(tore.values()) and M.tears(CHOSEN)[0] < 40 and all(M.tears(M.V3, q)[0] > 40 for q in (6, 8, 10, 12, 13, 15, 17)) and M.tears(M.LIGHT)[0] > 45 and M.tears(M.WIDER, 15)[0] < 40
    assert M.strip(45000, 0) == pytest.approx(1.53, abs=.01) and M.strip(0, 45000) < .4 and M.foot_weld() == pytest.approx(18, abs=1)
    old, new = M.rear(M.V3, 600., 349., shoes=False), M.rear(M.V3, 684., 62.); assert max(old["feet"]) > 1000 * M.foot_weld() and max(new["feet"]) < 1 and new["strip"] < .4 and new["bar"] < 1 and new["drop"] < M.TRAVEL
    n = 0
    for sheet, w in R.GUARD.items():
        for case, (c, need, _, _) in R.cases(sheet).items():
            n += 1; shoes, feet, _ = R.start(sheet, case); text, m, sup, _ = R.build(sheet, case, shoes, feet); on = int((shoes > .05).sum()); assert sum(a for _, a in m["push"]) * m["pressure"] == pytest.approx(c[3] * 1000) and min(map(len, m["hold"])) >= 4
            assert all(702.9 < m["at"][q][0] < 709.1 for v in m["hold"][4:8] for q in v) and text.count("TYPE=SPRING1") == 4 + on and (",.04\n" in text) == (c[2] == 30)
    assert n == 27; text = R.build("2.5", "jack at the rear corner", np.full(4, 9.), np.array([-3., 0., 0., 0.]))[0]; assert text.count("*CLOAD") == 1
    H = {t: {"up": 3., "bearer": 2., "rear": 2., "strain": e, **{f"P{i}": 5. for i in range(12)}} for t, e in ((.5, .02), (.6, .1), (.7, .14), (1., .3))}; none = np.zeros(4); stone, corner = "stone 30 mm between two slots", "jack at the rear corner"
    assert R.tear(H, 60.) == (pytest.approx(39.), pytest.approx(36.)) and "FAIL, torn at 39" in R.verdict("2.5", stone, H, none + 5, none, none, none, 0.); H[.6]["strain"] = .03; assert "PASS" in R.verdict("2.5", stone, H, none + 5, none, none, none, 0.) and "passes 12% at 40.9" in R.verdict("2.5", stone, H, none + 5, none, none, none, 0.)
    ok = {1.: H[.5]}; assert "PASS" in R.verdict("2.5", corner, ok, none + 5, none, none, none, 0.) and "rear foot's weld" in R.verdict("2.5", corner, ok, none + 5, none + 20, none, none, 0.) and "unsettled" in R.verdict("2.5", corner, ok, none + 5, none, none, none, 2.) and "crossbar at" in R.verdict("2.5", corner, ok, none + 30, none, none, none, 0.)


def test_guard_version_3_finds_the_rear_loads(monkeypatch):
    """A made-up guard 0.6 and 1.6 times as stiff as the grid at the rear, in place of the solver: the repeats find its true loads, also from a bad start."""
    import numpy as np
    import guard_mg3 as M
    import guard_mg3_run as R
    for case in ("jack at the rear corner", "jack right before an inner strip, its shoe 0.5 mm short", "jack, painted middle"):
        c, _, _, short = R.cases("2.5")[case]; S, f = M.guard_at_rear(M.V3, c[0], c[1], c[3]); m = {}
        for scale in (.6, 1.6):
            true = M.links(S * scale, f, short); T = np.r_[true[0], true[1]] / 1000; last = {}
            def build(sheet, case, shoes, feet): last["in"] = shoes, feet; return "", {"at": 0, "hold": 0}, [(0,) * 5] * 12, M.give() * 1000 @ (shoes + feet)
            def moved(text, m):
                shoes, feet = last["in"]; up = M.give() * 1000 @ (shoes + feet); k = np.array([1000 * a / max(a / R.K + q + g, 1e-3) if a > .05 else 0. for a, q, g in zip(shoes, up, short)]); return np.linalg.solve(S * scale + np.diag(np.r_[k, np.zeros(4)]), f - 1000 * np.r_[np.zeros(4), feet])
            monkeypatch.setattr(R, "build", build); monkeypatch.setattr(R, "moved", moved); monkeypatch.setattr(R, "read", lambda *a: {1.: {"up": 3., "bearer": 2., "rear": 2., "strain": .05, **{f"P{i}": 5. for i in range(12)}}})
            for first in ((M.links(S, f, short)[0] / 1000, np.zeros(4), S), (np.full(4, 10.), np.zeros(4), S)):
                monkeypatch.setattr(R, "start", lambda *a: first); r = R.run("2.5", case, solve=lambda t: ""); got = [float(q) for q in (r.split("; shoes ")[1].split(";")[0] + " " + r.split("; rear feet ")[1].split(" kN")[0]).split()]; assert "PASS" in r and got == pytest.approx(T, abs=2.), r


def test_frame_hangs_clear_of_the_fire_floor():
    """A jack of 45 kN anywhere under the guard: as drawn the crossbar, the straps and the battery reach the fire floor; with the lower frame all keep 3 mm. The lowered boxes stay clear of each other and of rails and tank, the battery still comes down."""
    import itertools, yaml
    import frame_rise as F
    f = F.frame(); w, hard = F.worst(f); a, b = F.free(), F.free(F.DROP, F.BAR_DROP); assert {k for k in w if a[k] <= w[k][0]} == {"straps over the legs", "crossbar", "rear strips", "battery, front lifting ears", "battery, rear lifting ears"} and all(b[k] - w[k][0] > F.MARGIN for k in w)
    assert hard["front tube"][0] < .8 and hard["crossbar"][0] < .8 and hard["hang"][0] < M3().TRAVEL and max(q[0] for q in F.worst(F.frame(**F.WAYS["ties and bar led on, all walls 6, bar 8"]))[0].values()) > 6
    j = F.joints(f); assert j.pop("cradle plate alone over the hollow, as drawn") > 1.5 and max(j.values()) < .7 and max(F.sags().values()) < 9 - 3
    g = F.Grid(); n = [g.node(0., y) for y in (0., 500., 1000.)]; g.beam([(0., y) for y in (0., 500., 1000.)], 1e11, 1e10); g.fix = [(n[0], 0), (n[2], 0), (n[0], 2)]; load = [0.] * 9; load[3] = 1000.; assert g.solve(load)[3] == pytest.approx(1000 * 1000 ** 3 / 48 / 1e11, rel=1e-3)
    d, old = F.merged(), yaml.safe_load((ROOT / "sim/floor-pack/dec-055.yaml").read_text(encoding="utf-8")); assert F.lowered() == yaml.safe_load((ROOT / "sim/floor-pack-road/lower_frame.yaml").read_text(encoding="utf-8")); own = yaml.safe_load((ROOT / "sim/floor-pack-road/guard_mg.yaml").read_text(encoding="utf-8"))["battery_guard"]; c = d["boxes"]
    assert own["box"]["z"] == c["guard"]["z"] and own["shoes"]["z"][1] == c["rear_strip_1"]["z"][0] - .5 and own["top_sheet"]["slots"]["x_from"] == 2722 + 65 and own["box"]["z"][0] >= 280 and own["rear_sleeves"]["z"] == c["hanger_rear_1"]["z"] and own["front_sleeves"]["z"] == c["hanger_front_1"]["z"] and c["crossbar_rear"]["z"] == [584, 634]
    meet = lambda p, q: all(p[k][0] < q[k][1] - .01 and q[k][0] < p[k][1] - .01 for k in "xyz"); solid = {n: {k: v[k] for k in "xyz"} for n, v in c.items() if not n.startswith(("battery", "keep_free", "fire_floor_edge"))}; r = d["rail_angles"]
    for part in ("web_leg", "tube_leg", "shoe"):
        for i, x in enumerate(r[part]["x"]):
            for side, y in (("sun", r[part]["y"]), ("door", [2146 - v for v in r[part]["y"][::-1]])): solid[f"rail {part} {i} {side}"] = {"x": x, "y": y, "z": r[part]["z"]}
    for i, x in enumerate(d["axle_tubes"]["x"]): solid[f"axle {i}"] = {"x": [x[0] - 20, x[1] + 20], "y": [283, 1863], "z": d["axle_tubes"]["z"]}
    solid["dirty tank"] = {"x": [3775, 4435], "y": [390, 1756], "z": [547, 697]}; assert not [(p, q) for (p, u), (q, v) in itertools.combinations(solid.items(), 2) if meet(u, v) and not (p.startswith("rail") and q.startswith("rail")) and (p, q) not in [(f"front_leg_{i}", f"front_foot_{i}") for i in range(1, 5)]]          # each foot sits inside its hollow leg
    x, z = d["gas_outlets"]["pipe_middle_x_z"][0]; x2, z2 = d["gas_outlets"]["pipe_middle_x_z"][1]; mid = lambda q: z + (z2 - z) * (q - x) / (x2 - x); assert z > z2 and c["crossbar_rear"]["z"][0] - mid(3427) - 41 > 20 and min(mid(q) for q in (3468, 3570)) - 41 - d["axle_tubes"]["z"][1] >= 77


def M3():
    import guard_mg3
    return guard_mg3


def test_runs_of_the_frame_are_whole():
    """Input for the frame's runs: one piece, the whole jack on it, parts at the heights of the lower frame; and what it makes of a made-up result."""
    import guard_mg4_run as Q
    p, up = Q.loads("jack at the rear end, middle"); assert p.sum() == pytest.approx(45, abs=.1); text, m = Q.deck(p); root = {}
    def top(q):
        root.setdefault(q, q)
        while root[q] != q: root[q] = root[root[q]]; q = root[q]
        return q
    for e in m["elements"]:
        for q in e[1:]: root[top(q)] = top(e[0])
    assert len({top(q) for q in root}) == 1 and len(m["elements"]) < 40000 and min(map(len, m["under"])) >= 4 and len(m["hold"]) >= 12 and {(round(m["at"](q)[0]), round(m["at"](q)[1])) for q in m["hold"]} == {(x, y) for x in (2624, 3692) for y in (367, 1779)} and "PIN,1,1" in text          # one upright line at each end: free to turn
    assert text.count("*END STEP") == 2; part = text.split("*CLOAD\n")[1].split("\n*")[0].splitlines(); assert sum(float(l.split(",")[2]) for l in part) == pytest.approx(45000, abs=100)
    room = Q.air(); assert room["crossbar"] == 14.5 and room["battery, front lifting ears"] == 14 and all(abs(max(m["at"](q)[2] for q in v) - (Q.FLOOR - room[n])) < .01 for n, v in m["sets"].items())
    out = "".join(f"\n displacements (vx,vy,vz) for set {n} and time  0.1000000E+01\n\n   7  0.0E+00  0.0E+00  {z:.4E}\n" for n, z in [(k, 5.) for k in m["keys"]] + [(f"L{i}", 6.) for i in range(8)]) + "\n total force (fx,fy,fz) for set HOLD and time  0.1000000E+01\n\n   0.0E+00  0.0E+00  -4.5E+04\n\n equivalent plastic strain (elem, integ.pnt.,pe)for set E and time  0.1000000E+01\n\n   1   1  1.0E-03\n"
    assert Q.read(out)[1]["stays"] is None; out += "".join(f"\n displacements (vx,vy,vz) for set {k} and time  0.2000000E+01\n\n   7  0.0E+00  0.0E+00  1.0E-01\n" for k in m["keys"])
    t, q = Q.read(out, m["names"]); assert q["stays"] == .1 and t == 1 and q["held"] == 45 and q["L3"] == 6; r = Q.verdict("jack at the rear end, middle", t, q, m["keys"], up); assert "PASS" in r
    bad = {"stays": 2.}, {"held": 44.}, {"strain": .2}; assert all(w in Q.verdict("jack at the rear end, middle", t, q | b, m["keys"], up) for b, w in zip(bad, ("bent for good", "ends hold", "torn"))); assert "touches the fire floor" in Q.verdict("jack at the rear end, middle", t, q | {"T3": 15.}, m["keys"], up) and "under the 3 asked" in Q.verdict("jack at the rear end, middle", t, q | {"T3": 12.}, m["keys"], up)


def test_guard_version_5():
    """The 3 mm sheet: sizes in the file for CAD, the hand sums, whole meshes, a strain that is the same for every mesh, and a made-up result judged from end to end."""
    import numpy as np, yaml
    import guard_mg5 as G
    import guard_mg5_run as Q
    assert (D / "guard_mg5.txt").read_text(encoding="utf-8") == G.table(); g = yaml.safe_load((D / "guard_mg.yaml").read_text(encoding="utf-8"))["battery_guard"]; s = g["top_sheet"]; w = G.V5
    assert (s["slots"]["along_x"], s["slots"]["across_y"], s["slots"]["every"]) == w["slot"] and s["thick"] == w["top"] == s["z"][1] - s["z"][0] and g["runners"]["sheet"] == w["t"] and g["runners"]["z"][1] == s["z"][0] == g["side_flats"]["z"][1] and G.slots(w) >= .03 > G.slots(G.V3, 0) and g["steel"].count("top sheet 3 thick") == 1
    kg = G.weight(w)[0] - G.weight(G.V3)[0]; assert g["kg"]["in_the_battery_list"] == round(36.9 + kg) and all(max(v) < 1.05 * min(v) for v in map(G.slips, G.SEEN)) and G.tears("at a slot's edge") < 40 < G.cures()["1. top sheet 3 mm, runners stay 2.5"][1][0] and [round(np.log(a / b) / np.log(1.25), 2) for a, b in ((52.4, 42.5), (59.5, 50.1), (55.6, 43.9))] == [.94, .77, 1.06]
    for n, r in ((3.5, .102), (7 / 3, .159)): assert f"strain {100 * r:.1f}%" in next(l for l in (D / "rerun/guard_mg4.txt").read_text(encoding="utf-8").splitlines() if "slot's edge" in l and ("finer" in l) == (n < 3))
    assert {n: len(Q.R.cases(n)) for n in Q.R.MORE} == {"top 3 mm": 14, "top 2.5 mm": 3, "top 4 mm": 9, "runners 2 mm": 6, "top 3 mm, proof": 7}; got = []
    for mesh in Q.MESH:
        case = f"stone 30 mm at a slot's edge, {mesh}"; text, m, _, _ = Q.build("top 3 mm", case, *Q.R.start("top 3 mm", case)[:2]); x, y = Q.R.cases("top 3 mm")[case][0][:2]; assert sum(a for _, a in m["push"]) * m["pressure"] == pytest.approx(50000)
        root = {}
        def top(q):
            root.setdefault(q, q)
            while root[q] != q: root[q] = root[root[q]]; q = root[q]
            return q
        for e in m["elements"]:
            for q in e[1:]: root[top(q)] = top(e[0])
        for q, share in m["ties"].items():
            for n in share: root[top(q)] = top(n)
        assert len({top(q) for q in root}) == 1; zs = sorted({p[2] for p in m["at"].values()}); assert 34 in zs and 37 in zs and 2.5 in zs; ys = sorted({p[1] for p in m["at"].values() if m["box"][0][0] < p[0] < m["box"][0][1]}); assert sum(y - 17.01 < q < y - 14.99 for q in ys) == len(got) + 2          # the strip between stone and runner: 1, 2, 3 cells
        # a slip of 0.3 mm in one row of cells across the sheet, whatever the cell: 12% over 2.5 mm
        band = {n: .3 / (b[3] - b[2]) if b[2] <= y - 13 < b[3] and m["box"][0][0] < (b[0] + b[1]) / 2 < m["box"][0][1] else 0. for n, b in m["near"].items()}; mean = Q.averager(m["near"], w); got.append(mean(band)[0]); assert mean({n: .07 for n in m["near"]})[0] == pytest.approx(.07) and len({v for v in band.values() if v}) == 1
    assert got == pytest.approx([.12] * 3, rel=.01)

    def solved(text):
        """Everything rises 1 mm, the strain grows to 24% all over."""
        nodes = re.findall(r"\n(\d+),", text.split("*NODE,NSET=ALL")[1].split("*ELEMENT")[0]); el = [q.strip(",") for q in text.split("*ELSET,ELSET=NEAR\n")[1].split("\n*")[0].split()]; out = ""
        for t in (.5, 1.):
            out += f"\n displacements (vx,vy,vz) for set TOPF and time  {t:.7E}\n\n" + "".join(f" {n} 0.0 0.0 {t:.4E}\n" for n in nodes) + "".join(f"\n total force (fx,fy,fz) for set P{i} and time  {t:.7E}\n\n 0.0 0.0 1.0\n" for i in range(8)) + f"\n equivalent plastic strain (elem, integ.pnt.,pe)for set NEAR and time  {t:.7E}\n\n" + "".join(f" {n} {i} {.24 * t:.4E}\n" for n in el for i in (1, 2))
        return out
    Q.R.TURNS, old = 1, Q.R.TURNS; line, r = Q.run("top 3 mm", "stone 30 mm at a slot's edge, box 2.4", solve=solved); Q.R.TURNS = old; assert r["kN"] == pytest.approx(25) and not r["held"] and not r["good"] and "torn at 25 kN" in line and "passes 8% at 16.7 kN" in line and "peak at the end 24.0%" in line
    q = lambda kN, held=False, good=True: dict(kN=kN, held=held, good=good); J = lambda *v: Q.judge("a", 40, list(v)); over = q(50, True)
    assert ": PASS" in J(q(50), q(46), q(45)) and ": PASS" in J(over, over, over) and "FAIL" in J(q(50), q(41), q(39, good=False)) and "FAIL" in J(over, over, q(50, True, False)) and "OPEN" in J(over, over, q(42)) and "NO RESULT" in J(over, None, over) and "NO RESULT" in J(over, over, q(38, True))


def test_the_guards_verdict_sees_a_trend_and_a_broken_off_run():
    """Version 4's own symptom, an answer that falls with every finer mesh, may not read PASS; nor may a run that broke off untorn."""
    q = lambda kN, held=False, good=True, whole=True: dict(kN=kN, held=held, good=good, whole=whole); J = lambda *v: __import__("guard_mg5_run").judge("a", 40, list(v))
    assert "OPEN, it still falls" in J(q(50), q(44.6), q(40.2)) and "OPEN, only one" in J(q(50, True), q(50, True), q(45.1)) and "OPEN, only one" in J(q(50, True), q(46.), q(50, True))
    broke = q(42, True, True, False); assert "NO RESULT" in J(broke, broke, broke) and "NO RESULT" in J(q(50, True), q(50, True), broke) and "FAIL" in J(q(35, good=False), None, None) and ": PASS" in J(q(46), q(45), q(44))


def test_small_cells_only_round_the_stone():
    """Meshes of the second turn: small enough for the solver, same steel and load as without the box, and tied so that no gap can open at its border."""
    import numpy as np
    import guard_mg5_run as Q
    for sheet, names in (("top 3 mm", list(Q.P)), ("top 2.5 mm", Q.P[:1])):
        for name in names:
            steel = []
            for mesh in Q.MESH:
                case = f"{name}, {mesh}"; text, m, _, _ = Q.build(sheet, case, *Q.R.start(sheet, case)[:2]); at, ties, box = m["at"], m["ties"], m["box"]; assert len(at) <= Q.MOST and ties; el = np.array([[at[q] for q in (e[0], e[6])] for e in m["elements"]]); steel.append((el[:, 1] - el[:, 0]).prod(1).sum())
                assert sum(a for _, a in m["push"]) * m["pressure"] == pytest.approx(50000) and Q.R.guard_of(sheet)["t"] == 2.5
                # a tied corner sits where its share of the coarse corners puts it: any shift, turn or even stretch passes the border unchanged
                for q, share in ties.items(): assert sum(share.values()) == pytest.approx(1) and np.allclose(sum(v * np.array(at[n]) for n, v in share.items()), at[q], atol=1e-6) and not share.keys() & ties.keys() and min(abs(at[q][a] - b) for a in (0, 1) for b in box[a]) < 1e-6
                assert not ties.keys() & {q for v in m["hold"] for q in v}
                part = text.split("*EQUATION\n")[1:]; assert len(part) == 3 * len(ties); seen = set()
                for t in part:
                    t = t.split("\n*")[0].strip(); v = ",".join(t.split("\n")[1:]).split(","); n, d, c = v[::3], v[1::3], [float(x) for x in v[2::3]]; assert int(t.split("\n")[0]) == len(n) == len(c) and len(set(d)) == 1 and c[0] == -1 and abs(sum(c)) < 1e-9 and all(len(l.split(",")) <= 12 and len(l) < 132 for l in t.split("\n")); seen.add((int(n[0]), d[0]))
                assert seen == {(q, d) for q in ties for d in "123"}
                # both sides of the border carry the same steel, and every small corner on a coarse face is tied or shared
                mid = el.mean(1); inside = (mid[:, 0] > box[0][0]) & (mid[:, 0] < box[0][1]) & (mid[:, 1] > box[1][0]) & (mid[:, 1] < box[1][1]); big = {q for e, i in zip(m["elements"], inside) if not i for q in e}
                for a in (0, 1):
                    o = 1 - a
                    for side, b in enumerate(box[a]):
                        area = []
                        for i in (inside, ~inside):
                            f = el[i & (abs(el[:, 1 - side if i is inside else side, a] - b) < 1e-6) | (i & (abs(el[:, side if i is inside else 1 - side, a] - b) < 1e-6))]; f = f[(f[:, 0, o] > box[o][0] - 1e-6) & (f[:, 1, o] < box[o][1] + 1e-6)]; area.append(((f[:, 1, o] - f[:, 0, o]) * (f[:, 1, 2] - f[:, 0, 2])).sum())
                        assert area[0] == pytest.approx(area[1]) and area[0] > 0
                        face = el[~inside]; face = face[(abs(face[:, :, a] - b) < 1e-6).any(1)]
                        for e, i in zip(m["elements"], inside):
                            if i:
                                for q in e:
                                    if q not in big and q not in ties and abs(at[q][a] - b) < 1e-6: assert not ((face[:, 0] <= np.array(at[q]) + 1e-6) & (face[:, 1] >= np.array(at[q]) - 1e-6)).all(1).any()
            assert steel == pytest.approx([steel[0]] * 3)


def test_no_pass_without_a_finished_run(monkeypatch):
    """Too large a model never reaches the solver, and a run that broke off never reads PASS."""
    import guard_mg5_run as Q
    case = "stone 30 mm at a slot's edge, box 2.4"

    def answer(text, till, strain):
        nodes = re.findall(r"\n(\d+),", text.split("*NODE,NSET=ALL")[1].split("*ELEMENT")[0]); el = [q.strip(",") for q in text.split("*ELSET,ELSET=NEAR\n")[1].split("\n*")[0].split()]; out = ""
        for t in (till / 2, till):
            out += f"\n displacements (vx,vy,vz) for set TOPF and time  {t:.7E}\n\n" + "".join(f" {n} 0.0 0.0 {.05 * t:.4E}\n" for n in nodes) + "".join(f"\n total force (fx,fy,fz) for set P{i} and time  {t:.7E}\n\n 0.0 0.0 1.0\n" for i in range(8)) + f"\n equivalent plastic strain (elem, integ.pnt.,pe)for set NEAR and time  {t:.7E}\n\n" + "".join(f" {n} {i} {strain * t:.4E}\n" for n in el for i in (1, 2))
        return out

    def go(till, strain, code):
        monkeypatch.setattr(Q.R, "solve", lambda text, threads=1, ends=None: (ends.append(code), answer(text, till, strain))[1]); return Q.run("top 3 mm", case)
    monkeypatch.setattr(Q.R, "TURNS", 1); monkeypatch.setattr(Q.R, "NEAR", 1e9); good = go(1., .05, 0); assert ": PASS" in good[0] and good[1]["whole"] and "nodes, solver's exit code 0x0" in good[0]
    crash, short, torn, late = go(1., .05, 0xC0000005), go(.9, .05, 201), go(.7, .3, 201), go(.98, .14, 201)
    assert all("PASS" not in q[0] and "NO RESULT" in q[0] for q in (crash, short, late)) and "0xc0000005" in crash[0] and "FAIL" in torn[0] and "PASS" not in torn[0]
    J = lambda *v: Q.judge("a", 40, [q[1] if q else None for q in v]); assert ": PASS" in J(good, good, good) and all("NO RESULT" in J(*v) for v in ((good, good, crash), (good, short, good), (crash, good, good), (good, good, late), (good, None, good))) and "FAIL" in J(torn, None, None)
    lines = (D / "rerun/guard_mg5.txt").read_text(encoding="utf-8").splitlines()
    for (s, p), v in Q.WHOLE.items(): assert f"strain {100 * v:.1f}% of 12;" in next(l for l in lines if l.startswith(f"{s}, {p}, cells 2.4"))
    s, p = "top 3 mm", Q.P[0]; assert Q.same(s, p, good[1])[1] is False and Q.same(s, p, good[1] | {"end": .06})[1] and not Q.same(s, p, crash[1])[1] and not Q.same(s, p, None)[1]
    monkeypatch.setattr(Q, "MOST", 40000)
    with pytest.raises(RuntimeError, match="nodes refused"): Q.run("top 3 mm", case, solve=lambda text: pytest.fail("the solver was started"))


def test_the_proof_of_the_box_compares_like_with_like(monkeypatch):
    """The mesh without ties holds every corner of the box mesh and the very same cells round the stone; the wide box fits the solver; and the place reads PASS only if both agree within 10%."""
    import guard_mg5_run as Q
    s = "top 3 mm, proof"; make = lambda sheet, c: Q.build(sheet, c, *Q.R.start(sheet, c)[:2])
    for name in Q.P:
        a, b = make("top 3 mm", f"{name}, box 2.4")[1], make(s, f"{name}, strips 2.4")[1]; assert a["ties"] and not b["ties"] and len(b["at"]) <= Q.MOST and set(a["at"].values()) < set(b["at"].values())
        inside = lambda m: {tuple(m["at"][q] for q in e) for e in m["elements"] if all(a["box"][k][0] - 1e-6 <= m["at"][q][k] <= a["box"][k][1] + 1e-6 for q in e for k in (0, 1))}; assert inside(a) == inside(b)
        load = lambda m: {(*m["at"][m["elements"][n - 1][0]], round(v * m["pressure"], 3)) for n, v in m["push"]}; assert load(a) == load(b)
        assert Q.R.cases(s)[f"{name}, strips 2.4"][:2] == Q.R.cases("top 3 mm")[f"{name}, box 2.4"][:2]
    wide, box = make(s, f"{Q.P[0]}, wide box 1.7")[1], make("top 3 mm", f"{Q.P[0]}, box 1.7")[1]; size = lambda m: [b - a for a, b in m["box"]]; assert size(wide) == pytest.approx([90, 80], abs=1.5) and size(box) == pytest.approx([60, 54], abs=1.5) and len(wide["at"]) <= Q.MOST
    for name in (Q.P[0], Q.P[2]):
        a, b = make("top 3 mm", f"{name}, box 1.7")[1], make(s, f"{name}, even layers 1.7")[1]; z = lambda m, ks: {round(m["at"][q][2], 6) for q in ks}; big = lambda m: {n for v in m["ties"].values() for n in v}
        assert len(b["at"]) <= Q.MOST and z(b, b["ties"]) <= z(b, big(b)) and not z(a, a["ties"]) <= z(a, big(a))          # here every tied corner lies on a level the coarse side has too
    r = lambda end: dict(kN=50., held=True, whole=True, good=True, end=end); assert ": PASS" in Q.judge("a", 40, [r(.072), r(.092), r(.101)]) and ": OPEN" in Q.judge("a", 40, [r(.03), r(.05), r(.115)])
    text = (D / "rerun/guard_mg5-box.txt").read_text(encoding="utf-8"); ran = lambda end, whole=True, good=True: dict(end=end, whole=whole, good=good); J = lambda name, a, b=None: Q.proof(name, {"strips 2.4": a} | ({"wide box 1.7": b} if b else {}), text)
    edge, over = Q.P[:2]; assert "agree" in J(edge, ran(.072))[0] and ": HOLDS, JUST AT THE EDGE" in J(edge, ran(.072), ran(.092))[-1] and ": OPEN" in J(edge, ran(.072), ran(.12))[-1] and "DIFFER" in J(edge, ran(.058))[0] and ": OPEN" in J(edge, ran(.058), ran(.092))[-1] and ": OPEN" in J(over, ran(.06))[-1] and ": PASS;" in J(over, ran(.044))[-1]
    assert ": FAIL" in J(edge, ran(.3, False, False) | dict(held=False, kN=35.))[-1] and ": FAIL" in J(edge, ran(.072, True, False))[-1] and all("PASS" not in q for r in (ran(.072, False), None) for q in J(edge, r)) and "no full run" in J(edge, None)[0]
    # the seven real runs, read again with the rule for the two finest meshes
    lines = (D / "rerun/guard_mg5-proof.txt").read_text(encoding="utf-8").splitlines(); last = {}
    for name in Q.P:
        got = {c.rsplit(", ", 1)[1]: ran(float(re.search(r"strain ([\d.]+)% of 12;", next(l for l in lines if l.startswith(f"{s}, {c}, 40 kN: PASS")))[1]) / 100) for c in Q.R.cases(s) if c.startswith(name + ", ")}; out = Q.proof(name, got, text); last[name] = out[-1]; assert all("agree" in q for q in out[:-1]) and len(out) == len(got) + 1
    assert "differs by 9.8%, with rounding 8.6 to 10.9, 10 allowed" in last[edge] and all(": PASS;" in v for k, v in last.items() if k != edge)
    assert Q.settled(edge, text.replace("strain 10.1% of 12", "strain 10.4% of 12")).startswith("OPEN") and not Q.settled(edge, text.replace("strain 10.1% of 12", "strain 9.8% of 12"))
    monkeypatch.setattr(Q, "solver", lambda: "false")
    with pytest.raises(SystemExit, match="does not start"): Q.ready()
