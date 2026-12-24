# SPDX-License-Identifier: GPL-3.0-or-later
"""The shell solver must match hand answers, the whole-house model must balance, and the bolted back-up must hold the body when the glue is gone (DEC-018, DEC-020)."""
import sys
from pathlib import Path
import numpy as np
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/deck-shell"))
import house as H  # noqa: E402
import shell as S  # noqa: E402
SIDE = ("0.5 g sideways",)


def test_solver_matches_hand_answers():
    for name, (got, want) in S.checks().items(): assert abs(got / want - 1) < .01, name


def test_every_kilogram_and_newton_is_accounted_for():
    m = H.build(150, **H.lean(), slots=True); f, lift = H.cases(m)[0]["1 g"]
    held = sum(q[2] for q in m.reactions(m.solve(f, lift), lift)); assert abs(held[2] / f[2::6].sum() + 1) < 1e-3
    assert -f[2::6].sum() / 9.81 == pytest.approx(H.C["mass"]["total"] - H.C["mass"]["running"], rel=.02)


def test_back_up_bolts_hold_the_body_when_all_glue_is_gone():
    out, info = H.study(150, "", which=SIDE, say=lambda *a: None, fail=H.ALL_GLUE, slots=True, **H.lean())
    assert abs(info["side"]["shift"]) < 25 and min(v[0] for (a, b), v in out.items() if b == "kN each") > 1
    _, info = H.study(150, "", which=SIDE, say=lambda *a: None, fail=H.ALL_GLUE, **H.lean())
    assert abs(info["side"]["shift"]) > 50        # eight bolts at one place are not enough


def test_the_parked_house_needs_ground_anchors_in_a_storm():
    assert all(q["tips_kNm"] > q["holds_kNm"] and q["gust_m_s"] < 45 for q in H.tip())
