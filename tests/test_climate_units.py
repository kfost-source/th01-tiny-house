# SPDX-License-Identifier: GPL-3.0-or-later
"""DEC-029: what the lost-unit runs must keep saying."""
from pathlib import Path
import pandas as pd
T = pd.read_csv(Path(__file__).resolve().parents[1] / "sim/moisture/unit_lost.csv"); row = lambda site, case, plan, backup=False: T[(T.site == site) & (T.case == case) & (T.plan == plan) & (T.backup_heater == backup)].iloc[0]


def test_one_unit_left_beats_none_in_july():
    for site in ("Phoenix", "Atlanta"):
        assert row(site, "room unit lost, doors open and a fan", "full").room_high < row(site, "both lost, doors open", "full").room_high - 10


def test_deep_cold_needs_the_backup_heater_even_with_both_units():
    assert row("Minneapolis", "both work", "winter").room_low < 5 and row("Minneapolis", "both work", "winter", True).room_low > 16
