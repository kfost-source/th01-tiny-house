# SPDX-License-Identifier: GPL-3.0-or-later
"""Standing loads: nothing that protects people may rest, sums follow loads.yaml, the report's days match standing.csv."""
import csv, pathlib, re

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]; HERE = ROOT / "electronics/standing-loads"
C = yaml.safe_load((HERE / "loads.yaml").read_text(encoding="utf-8")); ON = C["on_all_day"]; ROWS = {r["change"]: r for r in csv.DictReader(open(HERE / "standing.csv", encoding="utf-8"))}
REP = (ROOT / "reports/gate-2/standing-loads.md").read_text(encoding="utf-8"); EFF = {"24 V": .89, "48 V": 1., "120 V": .93}


def test_nothing_that_protects_people_rests():
    for n, x in C["rest"].items(): assert ON[x["load"]]["people"] is not True, n
    for n, x in ON.items(): assert x["src"] in "SCA" and x["owner"] and x["why"] and x["people"] in (True, False, "partly"), n


def test_conditions_that_keep_people_safe_are_written_down():
    N = {n: x["needs"] for n, x in C["rest"].items()}; say = lambda start: next(v for k, v in N.items() if k.startswith(start))
    for w in ("main valve not switched", "only shuts", "never overrides a trip, leak, frost or germ guard"): assert w in say("taps")
    for w in ("panel, water, climate and power controllers never sleep", "asleep from dead", "road contact wakes"): assert w in say("travel")
    assert "fall to the safe side" in say("relay") and "watchdogs stay" in say("other four")
    for n, x in C["rest"].items(): assert not x.get("worth", True) or x["needs"] in REP, n


def test_kwh_follow_the_watts():
    for g in ("better_figure", "if_chosen", "rest"):
        for n, x in C[g].items():
            if x["w"] is None: continue
            o = ON[x["load"]]; assert abs(float(ROWS[n]["kwh_day"]) - (o["w"] - x["w"]) * .024 / EFF[o["bus"]] / .98) < .006, n


def test_less_use_never_costs_normal_days():
    for n, r in ROWS.items():
        k = float(r["kwh_day"])
        if r["group"] != "sum" and k: assert float(r["normal_won"]) * k > 0 and float(r["hookup_saved"]) * k > 0, n


def test_report_gives_the_means_of_the_table():
    for name, start in (("five habits, as counted", "Five habits, as counted"), ("with the forgotten loads and the better figures", "With forgotten loads"), ("the same with two MG battery boxes", "The same with two MG"), ("and what is decided, provisional", "Decided, provisional,"), ("and the taps shut at night", "Taps shut at night too"), ("and frugal boards for the safety controllers", "Frugal boards for the safety")):
        l = next(x for x in REP.splitlines() if x.replace("*", "").startswith("| " + start)); a = [int(x) for x in re.findall(r"\| \**(\d+)\** (?=\|)", l)]; assert a[:2] == [int(ROWS[name]["normal_mean"]), int(ROWS[name]["hookup_mean"])], l
