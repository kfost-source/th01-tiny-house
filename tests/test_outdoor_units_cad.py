# SPDX-License-Identifier: GPL-3.0-or-later
"""Outdoor units, warm trays, drain, pipes, hard points in the shell and wiring's places as drawn: held against their pages. Design stage; no CAD program is started."""
import math, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "cad/route"), str(ROOT / "sim/moisture")]
pytest.importorskip("build123d")
import spec  # noqa: E402
from build123d import Vector, Vertex  # noqa: E402
from models import electric_places as E, kitchen, outdoor_units as U, shell_points as S  # noqa: E402
from models.ceiling_water import cube, straight  # noqa: E402
P = spec.load(); D = U.D; M = {q.number[9:17]: q for q in U.model(P).parts}; H = {q.number[9:17]: q for q in S.model(P).parts}; L = {q.number[9:17]: q for q in E.model(P).parts}


def box(q, a=None): b = q.shape.moved(a or q.at[0]).bounding_box(); return b.min.X, b.max.X, b.min.Y, b.max.Y, b.min.Z, b.max.Z
def solids(*names): return [M[n].shape.moved(a) for n in names for a in M[n].at]
def shared(a, b): c = a & b; return sum(v.volume for v in c.solids()) if c else 0


def test_mount_is_shells_list():
    """reports/gate-2/shell-rear-units.md, section 6, items 1 to 5, mirrored and moved by reports/gate-3/units-inside-width.md."""
    a, b = box(M["HPM-4201"]), box(M["HPM-4202"]); assert a == pytest.approx([4815.2, 5190, 1590, 1675, 35, 905], abs=.01) and b == pytest.approx([4815.2, 5190, 2089, 2129, 35, 905], abs=.01)
    assert sorted((round(q.position.Y), round(q.position.Z)) for q in M["HPM-4203"].at) == [(y, z) for y in (1655, 2109) for z in (60, 480, 760)]
    posts = [box(M[n], q) for n in ("HPM-4211", "HPM-4212") for q in M[n].at]; assert len(posts) == 8 and {(round((p[0] + p[1]) / 2), round((p[2] + p[3]) / 2), round(p[4]), round(p[5])) for p in posts} == {(x, y, z, z + 130) for x in (4949, 5159) for y in (1611, 2109) for z in (200, 865)}
    want = {"4201": (1615, 1695, 0, 120), "4202": (1615, 1695, 420, 540), "4203": (1595, 1715, 680, 840), "4211": (2008, 2144, 0, 120), "4212": (2048, 2144, 420, 540), "4213": (2008, 2144, 660, 860)}
    for n, w in want.items(): assert box(H[f"WLL-{n}"])[2:] == pytest.approx(w, abs=.01) and box(H[f"WLL-{n}"])[:2] == pytest.approx([4806.8, 4811.8], abs=.03)
    for u, side in (("HPM-4201", 1655), ("HPM-4202", 2109)):      # the strut is there: metal on its middle line's face, half way
        s = M[u].shape; assert all(s.distance_to(Vertex(4872.5, side, z + dz)) < 11 for z, dz in ((240, -67.5), (905, -67.5)))


def test_all_of_it_stays_inside_the_road_width():
    """DEC-004: 2,438, half to each side of the house's middle, y 1,073; at least 5 to spare for everything of the outdoor units."""
    import yaml
    half = yaml.safe_load((ROOT / "params/th01.yaml").read_text(encoding="utf-8"))["limits"]["travel_width"]["value"] / 2; wide = {(n, i): box(q, a) for n, q in M.items() for i, a in enumerate(q.at)}
    over = {k: v[3] for k, v in wide.items() if v[3] > 1073 + half - 5 or v[2] < 1073 - half}; assert over == {}
    assert max(v[3] for v in wide.values()) == pytest.approx(D["pipes"]["valves"]["y"][1], abs=.1)


def test_every_wall_bolt_reaches_its_thread_and_a_tool_reaches_the_bolt():
    """46 mm straight out from each head are free of trays, boot, pipes and gutter once the units are off."""
    tips = [a.position.X - D["wall_bolt"]["long"] for a in M["HPM-4203"].at]; f = D["wall_bolt"]["long"] - 40 - 1.5 - 3.4; assert all(t < 4802 for t in tips) and f >= 10      # the whole 10 of the bush
    rest = [q.shape.moved(a) for n, q in M.items() if n not in ("HPM-4101", "HPM-4102", "HPM-4103", "HPM-4104") for a in q.at]
    for y, z in U.wall_bolts(): t = straight((4862.2, y, z), (4908, y, z), 9); assert max(shared(t, s) for s in rest) < 1, (y, z)


def test_trays_and_boot_keep_five_from_the_uprights():
    up = solids("HPM-4201", "HPM-4202"); near = min(a.distance_to(b) for a in solids("HPM-4241", "HPM-4251", "HPM-4262", "HPM-4261", "HPM-4264", "HPM-4271") for b in [u & cube([4800, 4856, 0, 3000, 0, 1000]) for u in up]); assert near >= 5, near


def test_trays_are_climates():
    T = pytest.importorskip("tray_fit"); t = D["tray"]; assert (tuple(t["x"]), tuple(t["y"])) == (T.OUT["x"], T.OUT["y"]) and (t["side"], t["fall"], t["sheet"]) == (T.SIDE, T.FALL, T.SHEET) and tuple(D["levels"][0] + v for v in t["rim"]) == T.RIM and tuple(t["notch"]["x"]) == T.NOTCH["x"] and 240 + t["notch"]["z"] == T.NOTCH["z"] and D["levels"][0] + t["under"] == T.FLOOR and D["levels"][1] - D["levels"][0] == T.UP
    for k in U.NAMES: assert (t["tongue_x"], t["x"][0], *t["tongue"][k]) == T.TONGUE[k] and tuple(t["spout"][k]) == T.SPOUT[k] and [tuple(v) for v in D["cord"][k][4:]] == T.CABLE[k][-len(D["cord"][k][4:]):]; assert D["cord"]["lower"][:4] == U.C12["cord_lower_start"]
    assert (t["collar"]["d"], 240 + t["collar"]["z"]) == (T.COLLAR["d"], T.COLLAR["z"]) and {(x, y) for x, y in U.posts()} == set(T.COLLAR["at"])
    W = U.C12["ways"]; assert tuple(W["rooms"]["points"][0]) == T.ROUTES["rooms"][0] and tuple(W["garden to coil"]["points"][0]) == T.ROUTES["garden"][0]      # wall holes; the ways themselves are climate's newer list
    for k in U.NAMES: assert min(T.levels(.03, k)[v] for v in ("rim", "collar")) > 0


@pytest.mark.parametrize("k,n", [("lower", "HPM-4240"), ("upper", "HPM-4250")])
def test_water_in_the_drawn_tray_runs_to_the_spout_and_over_the_notch_first(k, n):
    """Measured in the solid itself: floor heights by a probe from above; rim against a tilted water face through the notch, at a lean of 3% in every direction."""
    s = M[n].shape; t = D["tray"]; L0 = D["levels"][k == "upper"]; sx, sy = t["spout"][k]; z = {}
    for x in range(4890, 5181, 30):
        for y in range(1520, 2206, 45):
            if min(math.hypot(x - a, y - b) for a, b in U.posts()) < 20 or math.hypot(x - sx, y - sy) < 60: continue
            r = straight((x, y, L0 + 95), (x, y, L0 + 5), .5) & s; z[x, y] = r.bounding_box().max.Z
    for (x, y), h in z.items(): assert h - U.floor_z(k, x, y) == pytest.approx(0, abs=.15), (x, y)
    for x, y in z:
        d = math.hypot(x - sx, y - sy); u, v = x - (x - sx) / d * 45, y - (y - sy) / d * 45; assert U.floor_z(k, u, v) < z[x, y] - .7
    nx, ny, nz = 4930, 2210, L0 + t["notch"]["z"]; assert (s & cube([4905, 4955, 2205, 2215, nz + .1, nz + 60])) in (None, []) or shared(s, cube([4905, 4955, 2205, 2215, nz + .1, nz + 60])) < 1e-6
    rim = [(x, 1510.3) for x in range(4880, 5181, 50)] + [(x, 2209.7) for x in range(4970, 5181, 30)] + [(x, 2209.7) for x in (4880, 4890)] + [(5182.7, y) for y in range(1520, 2210, 40)] + [(4877.3, y) for y in (*range(1520, 1810, 40), *range(2094, 2210, 40))] + [(4833.3, y) for y in range(*(1890, 2069, 30) if k == "lower" else (2029, 2072, 20))]; top = {}
    for x, y in rim: r = cube([x - .25, x + .25, y - .25, y + .25, L0 + 25, L0 + 99]) & s; assert r, (x, y); top[x, y] = r.bounding_box().max.Z
    for i in range(24):
        a = 2 * math.pi * i / 24; g = .03 * math.cos(a), .03 * math.sin(a); assert min(h - nz - g[0] * (x - nx) - g[1] * (y - ny) for (x, y), h in top.items()) > .5, i


def test_cord_lies_right_under_the_sheet():
    for k, tray, cord in (("lower", "HPM-4240", "HPM-4242"), ("upper", "HPM-4250", "HPM-4252")):
        s = M[tray].shape
        for x, y, z in U.cord_way(k): assert s.distance_to(Vertex(x, y, z)) - 2.5 < 1.2 and shared(s, M[cord].shape) < spec.CLASH, (k, x, y)


def test_drain_falls_all_the_way_and_meets_the_sink_as_the_kitchen_draws_it():
    w = D["wall_pipe"]["way"]; assert all(a[2] > b[2] and (a[2] - b[2]) / math.dist(a[:2], b[:2]) >= .02 for a, b in zip(w, w[1:])); spout = D["levels"][0] + D["tray"]["under"]; assert box(M["HPM-4240"])[4] <= w[0][2] - 12.5 < spout
    q = next(p for p in kitchen.model(P).parts if p.number[9:17] == "KIT-4013"); a = q.at[0].position; d = kitchen.D["drain"]; mx, my, z0, z1, _ = D["tee"]["sink"]; assert (round(a.X, 3), round(a.Y, 3)) == (mx, my) and [z0, z1] == d["bend_z"] and D["tee"]["at"] == [d["x"], d["y"]] and D["tee"]["drain"] == d["pipe"]
    e = box(M["HPM-4264"]); rim = D["levels"][0] + D["tray"]["rim"][0]; assert e[4] < rim and e[4] > U.floor_z("lower", 4857, 2054) + 25      # the upper tray's water ends inside the lower tray, in open air


def test_refrigerant_pipes_fall_to_the_outside_and_stay_in_one_piece():
    for k in ("rooms", "garden to coil"): q = U.C12["ways"][k]["points"]; assert q[1][2] < q[0][2]
    for n in ("HPM-4281", "HPM-4283", "HPM-4285", "HPM-4287"): assert len(M[n].shape.solids()) == 1
    g = box(M["HPM-4295"]); assert g[2] <= 696 and g[3] >= 1460      # over the whole door's hole
    foam = solids("HPM-4286", "HPM-4288"); assert min(s.distance_to(M["HPM-4295"].shape) for s in foam) >= 1


def test_foot_joint_holds_when_the_rubber_is_gone():
    slot = D["unit"]["foot"]["wide"] - 2 * D["unit"]["foot"]["side"]; assert slot > 40 and box(M["HPM-4222"])[1] - box(M["HPM-4222"])[0] == pytest.approx(40, abs=.01); h = D["levels"][0] + D["tray"]["collar"]["z"]; assert all(box(M["HPM-4225"], a)[4] - h - (a.position.Z > 900) * 665 > 1 for a in M["HPM-4225"].at)


def test_every_foot_of_both_units_stands_on_its_post():
    """Foot, rubber, plate: gaps of 0.1 at most, and each bolt goes through its foot."""
    feet = solids("HPM-4104"); rubber = solids("HPM-4221"); posts = solids("HPM-4211", "HPM-4212"); assert len(rubber) == 16
    for z in (10, 675):
        for x, y in U.posts(): at = Vertex(x + 15, y, z + 320); r = min((q for q in rubber if q.bounding_box().min.Z < z + 325), key=lambda q: q.distance_to(at)); assert min(q.distance_to(r) for q in feet) <= .1 and min(q.distance_to(r) for q in posts) <= .1, (x, y, z)
    assert min(a.distance_to(b) for a in solids("HPM-4223") for b in feet) >= .1


def test_floor_plates_are_the_gardens():
    """Plates, foam strip and one bush at every bolt of garden/floor_points.py."""
    F = S.FP; t = S.D["floor"]["thick"]
    for n, R in F.PLATES.items():
        b = box(H[f"FLR-420{n}"]); assert b[:4] == pytest.approx([min(r[0] for r in R), max(r[1] for r in R), min(r[2] for r in R), max(r[3] for r in R)], abs=.01) and b[5] - b[4] == pytest.approx(t[n], abs=.01) and -3.05 < b[5] < -3
    assert [t[k] for k in "123"] == [6, 6, 6]; bolts = {(x, y) for g in F.G for x, y in g[2]}; at = {(round(a.position.X, 3), round(a.position.Y, 3)) for n in H if n.startswith("FLR-421") for a in H[n].at}; assert at == {(round(x, 3), round(y, 3)) for x, y in bolts}
    assert box(H["FLR-4205"]) == pytest.approx([1430, 3400, 252, 420, -138, -3], abs=.03) and S.D["floor"]["strip"]["kg_m3"] == 80


def test_roof_leads_bend_softly_and_the_gland_sheds_water():
    q = S.D["leads"]; r = q["bend"] + q["lead"]["d"] / 2; assert r >= 4 * q["lead"]["d"]; b = box(H["ROF-4202"]); g = q["gland"]; assert g["z"] <= 2370 and g["rise_deg"] > 0
    s = box(H["ROF-4201"]); assert q["x"] - q["wide"][0] / 2 > 3181 and s[4] <= 2324 and s[5] >= 2564; t = H["ROF-4202"].shape; low = lambda y: (t & cube([3100, 3300, y, y + 1, 2300, 2450])).bounding_box().min.Z; assert low(b[2] + 8) > low(b[3] - 9) + 5      # inner end higher than the outer


def test_wiring_places():
    """Boxes over the rear door as rear_boxes.yaml has them, every device inside its own box; the thermostats at their places of bay.yaml; the power bay's inside in its room and with its weight."""
    from models import power_bay
    R = {q.number[9:17]: q for q in power_bay.model(P).parts}; q = power_bay.R["boxes"]
    for body, half, devices in (("DST-4211", "rooms", range(4221, 4225)), ("DST-4212", "garden", range(4225, 4231))):
        h = box(R[body]); assert h[2:4] == pytest.approx(q["y"][half], abs=.01) and h[4:] == pytest.approx(q["z"], abs=.01)
        for n in devices: v = box(R[f"DST-{n}"]); assert all(v[k] > h[k] for k in (0, 2, 4)) and all(v[k] < h[k] for k in (1, 3, 5)), n
    assert len(L["SEN-4201"].at) == 2 and all("INSIDE THESE BOXES THE FEEDS STAY LIVE" in R[n].description for n in ("DST-4213", "DST-4214")); a = power_bay.B["devices"]["outdoor_thermostat_2"]["box"]; assert tuple(L["SEN-4201"].at[1].position) == pytest.approx((a[0], a[2], a[4]))
    bay = power_bay.B["bay"]; total = 0
    for n, v in R.items():
        if not n.startswith("INV") or v.description.startswith(("Bar that carries", "Bracket between")): continue      # carriers come on top of the 85 and reach to the housing
        total += (v.mass if v.mass is not None else v.shape.volume * 2.7e-6) * len(v.at)
        if v.description.startswith(("Hinge", "Foot")): continue
        for a in v.at: h = box(v, a); assert all(h[k] >= bay[k] - .2 for k in (0, 2, 4)) and all(h[k] <= bay[k] + .2 for k in (1, 3, 5)), n
    assert total == pytest.approx(85, abs=.5)
    for n, k in (("WST-4211", "rear"), ("WST-4212", "front")): q = E.D["tank_mats"][k]["box"]; assert len(L[n].at) == 2 and all(box(L[n], v)[4] == pytest.approx(q[4] + 30, abs=.01) for v in L[n].at)


def test_leak_fans_blow_down_freely_and_boxes_stand_off_the_bowl():
    """reports/gate-3/gas-leak-fix.md: the fans under the garden unit blow straight down. Nothing electric of these groups stands under them or over the sink's bowl."""
    from models import fixtures
    fans = [box(q, a) for q in fixtures.model(P).parts if q.number[9:17] == "HPM-4031" for a in q.at]; assert len(fans) == 7; bowl = next(box(q) for q in kitchen.model(P).parts if q.number[9:17] == "KIT-4011")
    for n, q in L.items():
        if not n.startswith("DST"): continue
        for a in [*q.at, *q.states.get("home", [])]:
            if a is None: continue      # plug and cord hang only at the parked house
            v = box(q, a); assert not any(v[0] < f[1] and v[1] > f[0] and v[2] < f[3] and v[3] > f[2] for f in fans), n; assert v[0] >= bowl[1] or v[1] <= bowl[0] or v[2] >= bowl[3] or v[3] <= bowl[2], n


def test_units_lift_off_their_studs():
    """Nut off over the stud with room under the housing; then a lift of 25 frees the foot, before the lower unit meets the upper arms."""
    s, n = M["HPM-4224"], M["HPM-4226"]; hous = {round(box(M["HPM-4101"], a)[4]) for a in M["HPM-4101"].at}; assert hous == {369, 1034}
    for a, b in zip(s.at, n.at): top = box(s, a)[5]; nut = box(n, b); h = min(z for z in hous if z > top - 1); assert top + nut[5] - nut[4] <= h - .3 and top - (h - D["unit"]["foot"]["high"]) <= 25      # the nut turns clear of the stud
    assert D["levels"][1] - 40 - D["unit"]["z"][0][1] >= 25 + 4


@pytest.mark.parametrize("k,t,f", [("lower", "HPM-4240", "HPM-4241"), ("upper", "HPM-4250", "HPM-4251")])
def test_trays_slide_out_to_the_rear(k, t, f):
    """Units and posts off, sleeve, boot and cable up by 20 (upper tray: boot pipe off as well): the tray moves out by 60 past uprights, boot and wall pipe."""
    up = D["boot"]["slide"]; still = solids("HPM-4201", "HPM-4202", "HPM-4271", "HPM-4298", "HPM-4295", "HPM-4296") + (solids("HPM-4261") + [M[n].shape.translate((0, 0, up)) for n in ("HPM-4262", "HPM-4264", "HPM-4263")] if k == "lower" else [])
    for d in (3, 10, 20, 40, 60):
        for q in (t, f):
            s = M[q].shape.translate((d, 0, 0))
            for v in still: assert shared(s, v) < 1, (d, q)


def test_boot_pipe_hangs_on_the_trays_collar_and_the_sleeve_slides():
    p, c, s = box(M["HPM-4261"]), box(M["HPM-4250"]), box(M["HPM-4264"]); assert p[5] - c[4] > -1 and M["HPM-4250"].shape.distance_to(M["HPM-4261"].shape) < .3; low = (M["HPM-4250"].shape & straight((4857, 2054, 900), (4857, 2054, 924), 14)).bounding_box().min.Z; assert p[5] - low >= 10
    assert s[4] == 298 and s[5] - p[4] - D["boot"]["slide"] >= 8; b = box(M["HPM-4262"]); assert b[5] + D["boot"]["slide"] < D["levels"][1] and M["HPM-4264"].shape.distance_to(M["HPM-4262"].shape) < .1      # boot and sleeve go up together, the soft ring over them comes out first


def test_wall_holes_are_filled():
    """Both refrigerant holes: nine tenths of the section filled in the middle of the wall, each cable alone in the foam with a bush in the plate."""
    from models import power_bay
    C = {q.number[9:17]: q.shape for q in power_bay.model(P).parts}
    for w, names, cab in (("garden", ("4281", "4282", "4283", "4284", "4301"), range(4255, 4259)), ("rooms", ("4285", "4286", "4287", "4288", "4304"), range(4251, 4255))):
        a, b, c, d = power_bay.R["holes"][w]["hole"]; slab = cube([4740, 4742, a, b, c, d]); full = sum(shared(M[f"HPM-{n}"].shape, slab) for n in names) + sum(shared(C[f"DST-{n}"], slab) for n in cab); assert full / slab.volume > .9, (w, full / slab.volume)
        for n in cab: assert all(shared(C[f"DST-{n}"], M[f"HPM-{m}"].shape) < 1 for m in (*names, "4302" if w == "garden" else "4305"))
    assert len([n for n in M if n.startswith("HPM-433")]) == 8


def test_gutter_coil_and_boot_are_held():
    assert box(M["HPM-4295"])[0] - D["skin_x"] <= .15 and {"HPM-4294", "HPM-4297", "HPM-4298", "HPM-4311", "HPM-4312", "HPM-4313"} <= set(M) and len(M["HPM-4311"].at) == 4
    loop = solids("HPM-4282", "HPM-4284"); assert all(min(a.distance_to(b) for b in loop) < .8 for n in ("HPM-4297", "HPM-4290", "HPM-4292") for a in solids(n)) and all(a.distance_to(M["HPM-4262"].shape) < .5 for a in solids("HPM-4298"))


@pytest.mark.parametrize("m", [S, E], ids=["hard points", "wiring"])
def test_parts_are_described_and_apart(m):
    q = m.model(P); assert spec.problems(q, P) == []; s = [(f"{v.number}#{i}", v.shape.moved(a)) for v in q.parts for i, a in enumerate(v.at) if a is not None]; b = [v.bounding_box() for _, v in s]
    for i, (n, v) in enumerate(s):
        for j in range(i + 1, len(s)):
            if all(getattr(b[i].min, k) < getattr(b[j].max, k) - .01 and getattr(b[j].min, k) < getattr(b[i].max, k) - .01 for k in "XYZ"): assert shared(v, s[j][1]) < spec.CLASH, (n, s[j][0])
