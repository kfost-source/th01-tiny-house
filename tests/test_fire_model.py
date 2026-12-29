# SPDX-License-Identifier: GPL-3.0-or-later
"""The fire model's input files fit the grid and the hand sum, and the reader finds the right moments. No fire is calculated here."""
import re, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "sim/fire-model")]
import fire_input as make, read  # noqa: E402
C = make.C


@pytest.mark.parametrize("name", C["cases"])
def test_everything_lies_on_the_grid_and_in_the_room(name):
    t = make.text(name); dx = make.grid(name); X = C["space"]
    for m in re.findall(r"XB=([-\d.,e]+)", t):
        q = list(map(float, m.strip(",").split(","))); assert len(q) == 6 and all(abs(v / dx - round(v / dx)) < 1e-6 for v in q) and all(q[i] <= q[i + 1] for i in (0, 2, 4)) and all(X[i] <= q[i] and q[i + 1] <= X[i + 1] for i in (0, 2, 4)), m
    for p in re.findall(r"XYZ=([-\d.]+),([-\d.]+),([-\d.]+)", t):
        p = list(map(float, p)); assert not any(all(s[2 * i] < p[i] < s[2 * i + 1] for i in range(3)) for s in C["solids"].values()), p
    assert t.count("&") == t.count(" /") and "TYPE_ID='LEAK'" in t and ("ID='bed door'" in t) == bool(C["cracks"][C["cases"][name][1]]) and "QUANTITY='PRESSURE'" not in t


def test_fires_are_those_of_the_hand_sum():
    import yaml; I = yaml.safe_load((ROOT / "sim/fire/inputs.yaml").read_text(encoding="utf-8")); O = yaml.safe_load((ROOT / "sim/fire/options.yaml").read_text(encoding="utf-8")); M = I["model"]; F = C["fuel"]; L = O["levels"]["middle"]
    for n, f in C["fires"].items():
        s = sorted(f["xb"][i + 1] - f["xb"][i] for i in (0, 2, 4)); assert s[0] == 0 and s[1] * s[2] == pytest.approx(.04 if "small" in n else .36)
        if "hand" in f: h = I["fires"][f["hand"]]; assert f["growth"] == I["growth"][h["growth"]] and abs(f["xb"][4] - h["height"]) <= .06
        else: assert n.startswith("bed") and f["growth"] == pytest.approx(I["growth"]["medium" if "hard" in n else "slow"], rel=.01) and f["xb"][4] == C["solids"]["bed"][5]
        t = make.text(next(k for k, v in C["cases"].items() if v[0] == n)); q, hold = map(float, re.search(r"HRRPUA=([\d.]+), TAU_Q=-(\d+)", t).groups()); assert q * s[1] * s[2] / hold ** 2 == pytest.approx(f["growth"], rel=.001)
    assert [F[k] for k in ("heat_of_combustion", "soot_yield", "co_yield", "extinction")] == [M[k]["v"] for k in ("heat_of_combustion", "soot_yield", "co_yield", "extinction")]
    assert C["alarm"]["limit"] == I["escape"]["alarm_extinction"]["v"] and C["alarm"]["lag"] == L["lag_new"] and C["alarm"]["shuts_in"] == L["door_shuts"] and C["crack_flow"] == O["flow"] and C["limits"] == dict(temperature=I["limits"]["temperature_c"], sight=I["limits"]["sight_m"], co=I["limits"]["co_ppm"] / 1e6)
    n = F["formula"]; g = 12.011 * n["C"] + 1.008 * n["H"] + 15.999 * n["O"] + 14.007 * n["N"]; oxygen = (n["C"] + n["H"] / 4 - n["O"] / 2 - F["soot_yield"] * g / 12.011 - F["co_yield"] * g / 28.01 / 2) * 31.999 / g      # carbon in soot and CO is not burnt; FDS counts so too
    assert F["heat_of_combustion"] / oxygen == pytest.approx(M["o2_heat"]["v"], rel=.01)


def test_the_cracks_are_in_the_files():
    for d, a in ((d, a) for d, a in C["cracks"].items() if a != 0): assert sum(map(float, re.findall(r"LEAK door.*AREA=([\d.]+)", make.text(f"kitchen {d}")))) == pytest.approx((a or 0) * C["crack_flow"], abs=2e-6)
    for n in C["cases"]: assert sum(map(float, re.findall(r"ID='LEAK (?:front|far|sun).*AREA=([\d.]+)", make.text(n)))) == pytest.approx(C["leak_total"] * C["crack_flow"], abs=2e-6)
    assert {.003, .01} <= set(C["cracks"].values())


def test_hand_sum_with_the_same_height_and_times():
    import options as H; before = dict(H.LV["middle"]); got = [round(read.hand("kitchen", d, 1.945)) for d in ("open", "shut 10", "shut 30", "shut 100")]; assert got == pytest.approx([40, 202, 117, 93], abs=2) and H.LV["middle"] == before      # worked out by a separate reader too


def test_the_open_and_the_shut_door_differ_only_in_the_door():
    a, b = (set(make.text(n).replace(make.slug(n), "").replace(n, "").splitlines()) for n in ("bed open fine", "bed shut fine")); assert not a - b and all(any(w in x for w in ("CTRL", "crack", "LEAK door", "bed door")) for x in b - a), b - a
    t = make.text("bed reopened, body in the way"); assert "1.6,2.1,1,1.7, ID='door, then a body', CTRL_ID='FIRST SHUT'" in t and "1.6,2.1,1.7,2.4, ID='bed door', CTRL_ID='DOOR SHUT'" in t


def test_burn_time(): r = [{"Time": float(t), "q": 2.5} for t in range(200)]; assert read.burnt(r, "q") == pytest.approx(69, abs=1) and read.burnt([x | {"q": 0.5} for x in r], "q") == float("inf")      # 69 s: sim/fire/bed_fire.txt


def test_a_fire_short_of_air_is_noticed():
    ok = [{"Time": float(t), "HRR": make.planned("kitchen", t)} for t in range(200)]; assert read.starves("kitchen", ok) == float("inf") and 95 <= read.starves("kitchen", [r | {"HRR": r["HRR"] * (.5 if r["Time"] >= 100 else 1)} for r in ok]) <= 100


def test_reader_finds_the_limits_and_the_push_on_the_door():
    rows = []
    for t in range(0, 101):
        r = {"Time": float(t), "smoke room": .1 if t >= 20 else 0, "smoke over the bed": 0.0, "door shut": 1.0 if t >= 40 else -1.0}
        for n, q in C["places"].items():
            for z in q["heads"]: r |= {f"{n} {z} T": 20 + t, f"{n} {z} sight": 30.0 if t < 35 or "bed" in n else 1.0, f"{n} {z} CO": 0.0}
        for z in make.HEIGHTS: r |= {f"pressure room {z}": 101325 + (50.0 if t == 60 else 900.0 if t == 90 else 0.0), f"pressure bed {z}": 101325.0}
        rows.append(r)
    j = read.judge(rows, 80); assert j["alarm"] == 30 and j["places"]["front door", 0.55][:2] == (35, "sight") and j["places"]["far bed window", 1.95][:2] == (41, "heat") and j["door"]["shut"] == 40 and j["door"]["force"] == pytest.approx(50 * .508 * 1.377)
