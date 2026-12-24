# SPDX-License-Identifier: GPL-3.0-or-later
"""Three days without cooling: the safety messages the report rests on."""
from pathlib import Path
import pandas as pd
D = Path(__file__).resolve().parents[1] / "sim/moisture"; T = pd.read_csv(D / "three_days.csv"); L = pd.read_csv(D / "three_days_leave.csv")


def test_hard_case_is_never_milder():
    k = ["site", "case", "stretch"]; a, b = (T[(T.inputs == x) & T.site.isin(["Phoenix", "Atlanta"]) & (T.stretch == "worst")].set_index(k).room_high.sort_index() for x in ("automatic", "hard")); assert (b >= a).all()


def test_little_time_at_noon():
    q = L[(L.inputs == "hard") & (L.start_c == 28) & (L.cooling_lost_at == 12)]; assert (q.shortest_h_to_32C < 1).all()


def test_diesel_on_board_covers_the_worst_stretch_only_with_the_can():
    q = T[(T.site == "Minneapolis") & (T.stretch == "worst")]; assert 5 < q.diesel_l.max() < 15
