# SPDX-License-Identifier: GPL-3.0-or-later
"""The four panels on the sun wall: inside the wall, clear of everything, far enough from the ways out; volts and weight by hand."""
import csv, importlib.util, itertools, pathlib

ROOT = pathlib.Path(__file__).parents[1]; F = ROOT / "electronics/ground-panels/wall_fit.py"
s = importlib.util.spec_from_file_location("wall_fit", F); W = importlib.util.module_from_spec(s); s.loader.exec_module(W)
B = {k: W.box(p) for k, p in W.FOUR.items()}


def test_four_fit():
    x0, x1, z0, z1 = W.WALLS["lower room"]
    for b in B.values():
        assert b[0] >= x0 + W.EDGE - 1e-9 and b[1] <= x1 - W.EDGE + 1e-9 and b[2] >= z0 + W.EDGE - 1e-9 and b[3] <= z1 - W.EDGE + 1e-9
        for o in [*W.OPENINGS.values(), W.CANS]: assert W.distance(b, o) >= W.EDGE - 1e-9
        for w in W.WAYS_OUT: assert W.distance(b, W.OPENINGS[w]) >= W.CLEAR
    for a, b in itertools.combinations(B.values(), 2): assert W.distance(a, b) >= .019


def test_hand_sums():
    assert abs(W.volts()[0] - 100.8 * 1.165) < .5 and W.volts()[0] < 122 and W.volts()[1] > 65
    assert abs(W.weigh() - (4 * 3.09 + 10)) < .01 and 31 < W.weigh(True) < 33


def test_year_run_makes_sense():
    r = list(csv.DictReader(open(ROOT / "electronics/ground-panels/wall_year.csv", encoding="utf-8"))); none = r[0]
    for c in ("Denver", "Minneapolis", "Seattle", "Phoenix", "Atlanta"):
        got = {(x["wall faces"], x["kW"]): float(x[c]) for x in r if x["battery half"] == "shared"}
        assert got["south", "1.5"] < got["south", "1.0"] < got["south", "0.4"] < float(none[c])
        year = 365 * float(next(x[c] for x in r if x["wall faces"] == "south" and x["battery half"].endswith("year")))
        assert 0 < float(none[c]) - got["south", "0.4"] <= year * 1.02      # never saves more than it makes
