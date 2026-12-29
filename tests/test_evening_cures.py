# SPDX-License-Identifier: GPL-3.0-or-later
"""Holds reports/gate-3/cold-evenings.md to sim/controls/evening_cures.py. The count itself needs the weather files and is run by hand."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; R = json.loads((ROOT / "sim/controls/evening_cures.json").read_text(encoding="utf-8")); PAGE = (ROOT / "reports/gate-3/cold-evenings.md").read_text(encoding="utf-8"); CITIES = ("Denver", "Minneapolis", "Seattle", "Phoenix", "Atlanta")


def row(way, post): return [R[way][post][s]["both"] for s in CITIES]
def cells(start): return [c.strip(" *") for c in next(z for z in PAGE.splitlines() if z.startswith(start)).strip("|").split("|")[1:]]


def test_first_table():
    for start, way, post in (("| **As planned today", "as planned", "120 V"), ("| **Steps 1 and 2, good", "8+1", "120 V"), ("| **All three, good", "8+1+7", "120 V"), ("| As planned, weak", "as planned", "108 V"), ("| Steps 1 and 2, weak", "8+1", "108 V"), ("| All three, weak", "8+1+7", "108 V")): assert [int(c) for c in cells(start)] == row(way, post), start


def test_cures_one_by_one():
    for start, way in (("| As planned |", "as planned"), ("| **2. Showers", "1 showers over by 16:00"), ("| **1. Post", "8 post shared 14 and 10 A"), ("| **3. Charged", "7 charged to 100%"), ("| **1 and 2** ", "8+1"), ("| **1, 2 and 3** ", "8+1+7"), ("| Lamps burn", "3 lamps burn 2:00 to 18:00"), ("| 1, 2 and those", "8+1+3"), ("| Lamps rest", "4 lamps rest 17:00 to 22:00, light lost"), ("| Garden unit", "2 garden unit helps from 2 points"), ("| Sockets on", "5 sockets on half B"), ("| 2 and sockets", "1+5"), ("| Heater rests", "8r"), ("| Water heater on", "6 water heater on half B")):
        assert cells(start)[:3] == [f"{R[way]['120 V'][s]['at_20']} / {R[way]['120 V'][s]['both']}" for s in CITIES[:3]], start


def test_trials():
    T = R["trials"]
    for start, k in (("| As counted", "as counted"), ("| Dinner at", "dinner at 19:00"), ("| One of two", "one shower at 19:00 after all"), ("| **House loses", "half as much heat lost again"), ("| **A tool", "a tool of 0.6 kW every evening")): assert [int(c.strip("*")) for c in cells(start)] == [T["8+1+7, 120 V, " + k][s]["both"] for s in CITIES], start
    assert all(v["night"]["at_80"] == 0 and v["night"]["lowest"] >= .895 for q in T.values() for v in q.values() if v["night"])
    assert R["hob_late"]["120 V, hob from 19:15, charged to 95%"]["Minneapolis"] == 149 and R["hob_late"]["120 V, hob from 19:36, charged to 95%"]["Minneapolis"] == 54 and R["hob_late"]["120 V, hob from 19:36, charged to 100%"]["Minneapolis"] == 152
    a = R["8+1"]["120 V"]; assert a["Minneapolis"]["sent_away_at_22"] == 33 and a["Seattle"]["sent_away_at_22"] == 48
