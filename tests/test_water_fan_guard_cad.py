# SPDX-License-Identifier: GPL-3.0-or-later
"""The house drawing keeps to water/plumbing/plumbing.yaml, to the fan box of reports/gate-3/garden-flap.md and to guard version 5. No CAD program needed."""
import math, sys
from pathlib import Path
import pytest, yaml
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "cad/route")]
pytest.importorskip("build123d")
import spec  # noqa: E402
from build123d import Box, Edge, Pos, Vector  # noqa: E402
from models import bath, ceiling_water as C, fixtures, floor_battery as B, garden_front  # noqa: E402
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


def falls(way, least=.02):
    """Every piece goes down toward its end by at least that share of its level length."""
    for a, b in zip(way, way[1:]): run = math.dist(a[:2], b[:2]); assert a[2] - b[2] >= least * run - 1e-6 and a[2] > b[2] - 1e-6, (a, b)


def test_water_falls_to_every_drain():
    W, q = Y["ceiling_way"], Y["indoor_funnels"]["kitchen"]; top = max(range(len(W["cold"])), key=lambda k: W["cold"][k][2]); falls(W["cold"][top:]); falls(W["cold"][:top + 1][::-1])
    top = max(range(len(W["hot"])), key=lambda k: W["hot"][k][2]); falls(W["hot"][top:]); falls(W["hot"][:top + 1][::-1]); falls(W["cold_kitchen"])
    for k in ("ways", "outlets"):
        for w in C.D["corner_box"][k].values(): falls(w)
    for w in Y["caught_water"]["hoses"].values(): falls(w)
    assert C.D["funnel"]["fall"] >= .025 and box(M["FRS-3654"])[:4] == pytest.approx(q["box"], abs=.01) and q["outlet_z"] - q["rim_z"] >= 32      # the valves drop through open air
    line = M["WST-3602"].shape; at = [min(v.bounding_box().min.Z for v in (line & Pos(4350, y, 250) * Box(400, 2, 400)).solids()) for y in (2030, 1980, 1930, 1880, 1830, 1780)]; assert at == sorted(at, reverse=True) and at[0] - at[-1] > .025 * 250


def test_leak_tapes_lie_under_the_feet():
    """Water that runs down each drop lands in the dish with the tape."""
    W = Y["ceiling_way"]
    for n, feet in (("FRS-3661", [W["cold"][0]]), ("FRS-3662", [W["hot"][-1], W["cold_kitchen"][-1]]), ("FRS-3663", [W["cold"][7], W["hot"][-10]])):
        b, tape = box(M[n]), box(M[n.replace("366", "364")[:-1] + str(int(n[-1]) + 5)]); assert all(b[0] < x < b[1] and b[2] < y < b[3] for x, y, _ in feet), n; assert all(b[k] < tape[k] and tape[k + 1] < b[k + 1] for k in (0, 2)) and tape[5] < b[5]


def test_front_knobs_leave_room_for_fingers():
    """30 mm between each knob and the shower's sheets (3 thick, face at 41.8). 30 is ASSUMED for a gloved finger."""
    for n in ("FRS-3671", "FRS-3672"): b = box(M[n]); assert b[0] >= 71.8 and b[2] >= 71.8, (n, b)


def test_exchanger_tray_passes_its_hatch():
    t, h = box(M["HPM-4061"]), box(next(q for q in M.values() if q.number[9:17] == "STR-4018")); assert h[0] < t[0] and h[1] >= t[1] and h[2] < t[2] and h[3] > t[3] and len(next(q for q in M.values() if q.number[9:17] == "STR-4020").at) == 4


def test_front_corner_drains_over_the_tray():
    """Box, valves and outlets where plumbing.yaml has them; both outlets end 50 over the tray's rim, inside its well; both sheets of the shower are open only inside the box's outline."""
    q = Y["corner_drain"]; b = box(M["FRS-3673"]); assert b == pytest.approx(q["box"], abs=.01)
    tray = next(p for p in bath.model(P).parts if p.number[9:17] == "SHW-4001"); s = tray.shape.moved(tray.at[0])
    for n in ("FRS-3659", "FRS-3660"):
        o = box(M[n]); assert o[4] == pytest.approx(q["outlet_z"], abs=.01) and q["outlet_z"] - q["rim_z"] >= 50; low = [v.bounding_box() for v in M[n].shape.faces() if abs(v.center().Z - o[4]) < .01]; assert low, n
        for x, y in [((b_.min.X + b_.max.X) / 2 + 8 * math.cos(w), (b_.min.Y + b_.max.Y) / 2 + 8 * math.sin(w)) for b_ in low for w in (i * math.pi / 6 for i in range(12))]: assert s.distance_to(Edge.make_line((x, y, o[4]), (x, y, 45))) > .5, (n, x, y)      # straight down into the well
    for c in C.sheet_cuts().values(): assert c[1] < b[1] and c[3] < b[3] and c[4] > b[4] and c[5] < b[5]
    for n in ("FRS-3651", "FRS-3652"): v = box(M[n]); assert all(v[k] > b[k] and v[k + 1] < b[k + 1] for k in (0, 2, 4)), n


def test_waters_of_the_two_climate_units_stay_apart():
    """The rooms unit's hose ends over its own funnel with its own hole, the garden unit's over the kitchen's funnel, each in open air; can and cup are gone."""
    H = Y["caught_water"]; assert "HPM-3667" not in M and "can" not in H; own = box(M["HPM-3665"]); r = H["own_hole"]; assert own[5] == r["rim_z"] and box(M["HPM-3666"])[4] == pytest.approx(r["stub_end_z"], abs=.01) and C.D["rooms_funnel"]["stub"] < r["pipe_mm"]
    for k, f in (("rooms unit", own), ("garden unit", box(M["FRS-3654"]))): x, y, z = H["hoses"][k][-1]; assert f[0] < x < f[1] and f[2] < y < f[3] and z > f[5] + 20, k


def test_exchanger_tray_hangs_and_drips_where_the_page_says():
    q = Y["caught_water"]["exchanger_tray"]; b = box(M["HPM-4061"]); assert b[:4] + b[5:] == pytest.approx(q["box"][:4] + q["box"][5:], abs=.01) and b[4] == q["drips_at"][2]
    a = [box(M[n]) for n in ("HPM-4065", "HPM-4066")]; assert [v[:2] for v in a] == [pytest.approx([595, 625]), pytest.approx([1075, 1105])] and len(M["HPM-4071"].at) == 4
    assert (C.WALLS["sun"]["wall_y"], C.WALLS["leaf"]["wall_y"], C.WALLS["root"]["wall_y"]) == (378, 378, 506.5)


def test_walls_lift_out_over_their_pegs():
    """Lifted 30 mm, each wall passes its pegs sideways; let down, they hold it."""
    for i in range(3):
        w, p = M[f"FRS-368{i + 1}"], M[f"FRS-368{i + 5}"]; pegs = [p.shape.moved(a) for a in p.at]; assert len(pegs) == 12
        def hit(dy, dz): s = w.shape.moved(w.at[0]).translate((0, dy, dz)); return sum(sum(v.volume for v in c.solids()) for q in pegs if (c := s & q))
        assert hit(0, 0) == pytest.approx(0, abs=1e-6) and hit(5, 0) > 10 and hit(-5, 0) > 10 and max(hit(d, 30) for d in (-12, -6, 6, 12)) == pytest.approx(0, abs=1e-6)


def test_fan_box_and_flap_are_the_pages():
    F = {q.number[9:17]: q for q in fixtures.model(P).parts}; assert box(F["HPM-2117"]) == pytest.approx([1605, 2125, 835, 970, 2190, 2350], abs=.01) and not [n for n in F if n.startswith("HPM-404")]
    for n in ("HPM-4051", "HPM-4052"): assert [round(a.position.X) for a in F[n].at] == [1680, 1825, 1970]
    b = F["HPM-4053"]; shut, free = [[box(b, a) for a in v] for v in (b.at, b.states["home"])]; lip = [box(F["HPM-4057"], a) for a in F["HPM-4057"].at]
    for s, l in zip(shut, lip): assert s[2] == pytest.approx(l[3], abs=.01) and s[0] <= l[0] + .01 and s[1] >= l[1] - .01 and s[4] <= l[4] + .01 and s[5] >= l[5] - .01      # each leaf covers its whole rubber lip
    assert all(q[2] >= 885 and q[3] <= 965 for q in free)      # open, they stay before the grille
    s = {q.number[13:17]: q for q in garden_front.model(P).parts}; assert s["3194"].shape.volume / 1e6 * 2.7 < .7 and box(s["3193"])[5] == pytest.approx(2166, abs=.01) and box(s["3196"], s["3196"].at[0])[4:] == pytest.approx([2151, 2182], abs=.01)
    assert box(s["3193"])[5] + 14 < 2182 - 1.2 + .01 and box(s["3193"])[4] + 14 > box(s["3197"])[5]      # lifted by 14 the film panel clears the lower channel


def test_flap_moves_freely_between_shut_and_open():
    """Leaves, axles, arms and rod in steps of 4 degrees: nothing moving meets the box, the drive, a switch, the seat or another moving part."""
    from build123d import Location
    F = {q.number[13:17]: q for q in fixtures.model(P).parts if q.number[5:12] == "CLI-HPM"}; k = fixtures.D["garden_fan"]; G = k["leaf"]["open_deg"]; r0, R = math.radians(k["link"]["arm_deg"]), k["link"]["arm"]
    still = [(n, F[n].shape.moved(a)) for n in ("2117", "4054", "4055", "4056", "4063", "4064") for a in F[n].at]; way = lambda d: (R * (math.sin(r0 + math.radians(d)) - math.sin(r0)), -R * (math.cos(r0 + math.radians(d)) - math.cos(r0)))
    for d in range(0, G + 1, 4):
        go = [(n, F[n].shape.moved(Location(tuple(a.position), (a.orientation.X + d, 0, 0)))) for n in ("4053", "4058", "4059", "4060") for a in F[n].at] + [("4062", F["4062"].shape.moved(Location((F["4062"].at[0].position.X, F["4062"].at[0].position.Y + way(d)[0], F["4062"].at[0].position.Z + way(d)[1]))))]
        for i, (n, s) in enumerate(go):
            for o, u in still + go[i + 1:]:
                c = s & u; v = sum(x.volume for x in c.solids()) if c else 0; assert v < 1, (d, n, o, v)
    end = [box(F[n], a) for n in ("4053", "4062") for a in F[n].states["home"]]; assert end[-1][2] == pytest.approx(box(F["4062"])[2] + way(G)[0], abs=.01)      # the sweep ends where the drawing's open state is


def test_guard_version_5():
    g, q = B.guard(), B.G2; k, t = q["top_sheet"]["slots"], q["top_sheet"]; assert (t["thick"], q["runners"]["sheet"], k["along_x"], k["across_y"], k["corner_radius"]) == (3, 2.5, 14, 16.5, 2)
    f = [v for v in g.faces() if abs(v.center().Z - t["z"][1]) < 1e-4 and abs(v.normal_at().Z) > .99]; e = [w for v in f for w in v.inner_wires()]; slots = [w for w in e if len(w.edges()) == 8]; assert len(slots) == 11 * k["count"] and min(w.bounding_box().min.X for w in slots) == pytest.approx(k["x_from"])
    assert len(slots) * (14 * 16.5 - (4 - math.pi) * 4) * 1e-6 == pytest.approx(k["open_m2"], abs=1e-4)


def test_hatch_catches_turn_clear_of_the_hatch():
    """Each catch turns on a screw in the shelf, 15 or more outside the hatch: shut it carries the hatch by 20 or more, turned by a right angle it lets it down."""
    from build123d import Location
    h, c = M["STR-4018"], M["STR-4020"]; b = box(h); assert len(c.at) == 4
    for a in c.at:
        y = a.position.Y; assert min(abs(y - b[2]), abs(y - b[3])) >= 15 and not b[2] < y < b[3]; s = box(c, a); assert min(s[3], b[3]) - max(s[2], b[2]) >= 20 and 0 < b[4] - s[5] <= .5
        t = box(c, Location(tuple(a.position), (0, 0, a.orientation.Z + 90))); assert t[3] < b[2] - 1 or t[2] > b[3] + 1


def test_flap_link_keeps_a_millimetre():
    """Rod against both axles' ends and the arms it only passes, over the whole way."""
    F = {q.number[13:17]: q for q in fixtures.model(P).parts if q.number[5:12] == "CLI-HPM"}; k = fixtures.D["garden_fan"]; ends = max(box(F["4058"], a)[1] for a in F["4058"].at); g, r = k["link"], F["4062"]; x = r.at[0].position.X
    assert x - ends >= 1 and x - max(box(F["4059"], a)[1] for a in F["4059"].at) >= 1 and box(F["4060"])[0] - x - g["rod"] >= 1


def test_garden_front_is_closed_beside_and_over_the_closing_sheets():
    """Rays from the garden to the rooms through both gaps beside the posts, and up through the slot over them, meet a sheet or strip; foam strips and feet are there and bear."""
    from build123d import Edge
    s = {q.number[13:17]: q for q in garden_front.model(P).parts}; assert {"3184", "3185", "3186", "3187", "3188"} <= set(s)
    all_ = [q.shape.moved(a) for q in s.values() for a in q.at]; hit = lambda a, b: any(v.distance_to(Edge.make_line(a, b)) < 1e-6 for v in all_)
    for z in (5, 30, 51, 60, 500, 1000, 1500, 1985): assert hit((1540, 770, z), (1600, 770, z)) and hit((1575, 780, z), (1575, 830, z)), z
    for z in (5, 25, 45): assert hit((1561, 790, z), (1561, 840, z)), z      # the strip at the cut-back foot
    for z in (5, 500, 1000, 1245): assert hit((3150, 770, z), (3200, 770, z)) and hit((3165, 780, z), (3165, 830, z)), z
    for y in (20, 60, 400, 750, 790, 803):
        for x in (1561.5, 1564, 1567.5): assert hit((x, y, 1980), (x, y, 2000)), (x, y)
        for x in (3163.5, 3167, 3172.5): assert hit((x, y, 1240), (x, y, 1260)), (x, y)
    e, r = box(s["3183"]), box(s["3181"]); assert e[4] == 1990 and e[0] <= 1550 and r[4] == 1250 and r[1] >= 3180 and e[4] - box(s["3184"])[5] <= .2 and r[4] - box(s["3185"])[5] <= .2      # feet lie on cupboard and side wall 1, no more than 0.2 over the closing sheets
    F = {q.number[13:17]: q for q in fixtures.model(P).parts}; f = box(F["4073"]); b = box(F["2117"]); assert f[:2] == b[:2] and f[4:] == b[4:] and 0 < b[2] - f[3] <= .1      # foam strip all round the fan's box


def test_garden_slot_stays_open_past_the_tray():
    """Free height straight through the leaves' slot, 612 to 674, cut every 20 mm from leaves and root and leaf trays as drawn; reports/gate-3/slot-and-meltwater.md asks for 700 cm2."""
    from models import garden_fittings
    from models.ceiling_water import cube
    s = [q.shape.moved(a) for q in garden_front.model(P).parts for a in q.at if q.number[13:16] == "311"] + [q.shape.moved(a) for q in garden_fittings.model(P).parts for a in q.at if q.number[9:12] == "SHV"]; s = [(v, v.bounding_box()) for v in s]; s = [(v, b) for v, b in s if b.max.Z > 600 and b.min.Z < 680 and b.max.Y > 770 and b.min.Y < 850]; free = 0
    for x in range(1610, 3150, 20):
        cut = []
        for v, b in s:
            if b.min.X < x + .1 and b.max.X > x:
                c = v & cube([x, x + .1, 770, 850, 600, 680]); cut += [(w.bounding_box().min.Z, w.bounding_box().max.Z) for w in c.solids()] if c else []
        free += 2 * sum(not any(a <= z <= b for a, b in cut) for z in (612.5 + i for i in range(62))) / 10
    assert 700 <= free <= 900, free
