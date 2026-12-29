# SPDX-License-Identifier: GPL-3.0-or-later
"""The battery mark on cold nights on a post: numbers as post-night-alarm.md prints them, and the rule itself."""
import json, sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "sim/controls"))
import post_night_mark as M  # noqa: E402

RUN = json.loads((ROOT / "sim/controls/post_night_mark.json").read_text())


def test_false_calls_agree_with_wirings_count():
    q = RUN["false_calls"]
    for post, today, new in (("120 V, rooms unit alone", 106, [60, 24, 10]), ("120 V, garden unit helps", 83, [12, 1, 0]), ("108 V, garden unit helps", 116, [69, 32, 16])):
        r = q[f"Minneapolis, {post}"]
        assert r["80%"]["all_frost"] == today and list(r["70%"].values()) == new


def test_hours_left_as_the_page_prints_them():
    least = {k: {n: q["least"] for n, q in v["hours_of_heat_left_at_the_call"].items()} for k, v in RUN["failures"].items()}
    three = "tenth lost to cold, leaky house, program dead, meter 10 points high, half A"
    assert least[three]["70%"] == 1.8 and least[three]["80%"] == 2.3
    assert min(v["70%"] for k, v in least.items() if "program dead, meter" not in k) == 2.0
    assert min(v["60%"] for k, v in least.items() if "program dead, meter" not in k) == 1.3
    assert max(v["latest_after_todays_call_h"]["70%"] for k, v in RUN["failures"].items() if "post sinks" not in k and k.endswith("A")) == 3.2


def test_a_meter_set_to_a_new_battery_reads_too_high():
    assert abs(M.meter(.5, .9, .9) - .5) < 1e-9 and abs(M.meter(.5, .9, 1.25) - .64) < 1e-9 and M.meter(.95, .9, .9, .1) == 1


def test_a_dead_charger_flat_out_is_called_by_the_mark():
    need = np.full(60, 1.31)
    x = M.after_failure(need, [np.zeros(60)] * 5, 0, .95)
    j = M.first_call(x, M.RULES["70%"])
    assert x[j] <= .7 < x[j - 1] and M.first_call(x, M.RULES["70% or fall"]) == 3


def test_the_false_calls_come_at_22_and_end_by_23():
    q = RUN["round_8"]
    good = [v["minus_5_to_10"] for k, v in q.items() if "120 V" in k]
    assert len(good) == 20 and all(v["round_8_from_23"] == 0 for v in good)
    every = [w for v in q.values() for w in v.values()]
    assert all(w["after_90_percent_was_reached"] == 0 and w["least_level_after_90"] >= .84 for w in every)
    m = q["Minneapolis, 120 V, garden unit helps"]["minus_5_to_10"]
    assert [m[k] for k in ("round_8_from_22", "full_90_by_22", "by_23", "by_24")] == [66.7, 4.3, 78.7, 145.7]


def test_the_first_entry_of_a_night_is_the_clock_at_22():
    import pandas as pd
    h = np.arange(72) % 24
    level = np.where(h == 21, .75, .95)      # low only at the end of hour 21, so at 22:00
    n = M.nights(pd.DataFrame(dict(hour=h, temp_air=5.)), dict(A=level, B=level), -5, 10)
    assert n["round_8_from_22"] > 0 and n["round_8_from_23"] == 0 and n["full_90_by_22"] == 0 and n["by_23"] > 0
