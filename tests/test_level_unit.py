# SPDX-License-Identifier: GPL-3.0-or-later
"""The level unit between our loops and the dosing machine (M-04). Reads the stored simulator results; with NDM=/path/to/nutrient-dosing-machine/v3/controls it runs the simulator again (about 2 minutes)."""
import os, shutil, sys
from pathlib import Path
import pandas as pd
import pytest
HERE = Path(__file__).resolve().parent.parent / "garden/level_unit"; NDM = os.environ.get("NDM", ""); sys.path.insert(0, str(HERE))
TWO_FAULTS = ["valve of loop 1 stuck open and its sensor stuck at 10 L, loop really at 30", "float of loop 1 stuck and its sensor stuck at 10 L, loop really at 30"]; HIDDEN = ["loop 1 leaks a fifth of a litre an hour", "valve of loop 1 stuck open"]     # a fault that the unit cannot see; the report says so
FINE = ["normal, loops nearly empty at the start", "normal, loops at different levels", "thirsty July garden, 30 L a day", "arrival meters 0.02 L wrong", "permit ends as a delivery starts", "permit ends while mixing", "the unit restarts while the machine is idle, 3 s", "permit opens for 2 of every 7 minutes, also in batches",
        "feed water gets harder in one step, machine told to measure it", "feed water gets much softer in one step, measured twice", "feed water swings between 0.8 and 1.2 every day, measured once each time", "July, 30 L a day, and one measurement of new water", "drinking with the sun, loop 1 drinks 12 L a day", "drinking with the sun, loop 1 drinks 15 L a day", "winter, 6 L a day in all", "lamps on through one night, loop 1 drinks 10 L in it", "loop 1 drained for travel and switched out of use"]


@pytest.fixture(scope="module")
def T(tmp_path_factory):
    if NDM and shutil.which("g++"):
        import run_cases; t = run_cases.run(NDM, tmp_path_factory.mktemp("unit") / "unit_cases.exe"); num = [c for c in t if c != "machine alarm names"]; t[num] = t[num].astype(float); return t
    return pd.read_csv(HERE / "unit_cases.csv").set_index("case")


def test_never_too_much_in_any_case(T): one = T.drop(index=TWO_FAULTS); assert (T["largest delivery"] <= 20.5).all() and (one["over the edge of a loop"] == 0).all() and (T["over the edge of a loop"] <= 7).all() and (T["most drawn in one day"] <= 105).all() and (T["started at night"] == 0).all() and (T["two loops open at once"] == 0).all() and (T["on the floor"] == 0).all()


def test_normal_days_need_nobody(T):
    q = T.loc[FINE]; assert (q["machine alarms"] == 0).all() and (q["hours with the alarm contact open"] == 0).all() and (q.drop(index="loop 1 drained for travel and switched out of use")[[f"loop {i} at the end" for i in (1, 2, 3)]].min(axis=1) > 10).all() and (q["busy at most"] < 35).all()


def test_every_fault_opens_the_alarm_contact(T): q = T.drop(index=FINE + HIDDEN); assert len(q) == 28 and (q["alarm contact closed at the end"] == 0).all()


def test_no_loop_dries_out_in_silence(T): assert (T["hours a loop was dry without an alarm"] == 0).all()


def test_the_two_hidden_faults_are_still_hidden(T): assert (T.loc[HIDDEN, "alarm contact closed at the end"] == 1).all()
