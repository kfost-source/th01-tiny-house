# SPDX-License-Identifier: GPL-3.0-or-later
"""The proposal for the battery mark on frost nights on a post: numbers as post-night-alarm.md prints them, and the rule itself."""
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
