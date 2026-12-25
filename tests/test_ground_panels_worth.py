# SPDX-License-Identifier: GPL-3.0-or-later
"""The report's tables must match the twin's days, the bill and worth.md; one board must stay inside its converter's limits and must not drop out on a hot day."""
import csv, importlib.util, pathlib, re
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]; G = ROOT / "electronics/ground-panels"
s = importlib.util.spec_from_file_location("worth", G / "worth.py"); W = importlib.util.module_from_spec(s); s.loader.exec_module(W)
OUT = (G / "worth.md").read_text(encoding="utf-8"); REP = (ROOT / "reports/gate-2/ground-panels-worth.md").read_text(encoding="utf-8"); ROWS = list(csv.DictReader(open(G / "twin_boards.csv")))


def twin(n, k="hookup_days"): d = {r["city"]: int(r[k]) for r in ROWS if r["boards"] == str(n) and r["case"] == "every day"}; return np.array([d[c] for c in W.CITY])
def saved(name): return int(re.search(rf"^\| {re.escape(name)} \|.* (\d+) \|$", OUT.split("each case saves")[1], re.M)[1])


def test_report_matches_the_twin_and_the_bill():
    for word, n in (("two", 2), ("four", 4), ("six", 6), ("eight", 8)):
        row = re.search(rf"^\| \**{word}\** \| (.*) \|$", REP, re.M)[1].replace("*", "").split(" | "); kg, lo, hi = W.bill(n)
        assert [int(x) for x in row[:5]] == list(twin(n)) and int(row[5]) == round((twin(0) - twin(n)).mean())
        assert int(row[6]) == round(kg) and row[7] == f"{round(lo, -2):,.0f} to {round(hi, -2):,.0f}"
    normal = [round(twin(n, "normal_days").mean()) for n in (0, 2, 4, 8)]; assert "none {}, two {}, four {}, eight {}.".format(*normal) in REP


def test_what_could_change_it_matches_results():
    for text, name in (("as the small balance below has it", "wet grass way, 4 boards"), ("propped at 50 degrees instead of 30", "4 boards, propped at 50 degrees"), ("off whenever the air is under 0 °C", "4 boards, off under 0 C"),
                       ("a fifth less sun: wind, late set-out, dirt", "4 boards, a fifth less sun"), ("the last two together", "4 boards, a fifth less sun and off under 0 C")):
        assert abs(int(re.search(rf"^\| {re.escape(text)} \| (\d+) \|$", REP, re.M)[1]) - saved(name)) <= 1, name      # Windows rounds one of them the other way


def test_one_board_stays_inside_the_converter():
    g = np.linspace(0, 1.2, 25)
    for k in (W.SOLD, W.LIGHT):
        for t in (-20, 25, 40): p = W.board_ac(k, g, t); assert p[0] == 0 and p.max() <= W.M["w"] and p[20] < W.P[k]["w"]
    assert W.board_ac(W.SOLD, np.array([1.0]), 43)[0] > 200
