# SPDX-License-Identifier: GPL-3.0-or-later
"""The shell solver must match hand answers, the whole-house model must balance, and the bolted back-up must hold the body when the glue is gone (DEC-018, DEC-020)."""
import subprocess
import sys
from pathlib import Path
import numpy as np
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/deck-shell"))
import shell_house as H  # noqa: E402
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


def test_anchors_give_one_and_a_half_at_22_metres_a_second():
    sys.path.insert(0, str(ROOT / "sim/ground-anchors")); import stretch as A
    six, ten = A.SETS["6, corners and middles"], A.SETS["10, three a side, two at each end"]
    for ground, S in (("dry, level", six), ("dry, 4 degree slope", six), ("wet, level", ten), ("wet, 4 degree slope", ten)): assert A.factor(S, 22, *A.GROUND[ground], cap=A.WORK, step=45)[0] >= 1.5
    assert A.factor([], 26, .4, 0, step=45)[0] < 1            # why nobody sleeps in it without anchors


def test_house_stays_on_its_frame_without_glue():
    code = """
import sys; sys.path.insert(0, 'sim/deck-shell')
import shell_house as H
H.use('short'); out, info = H.study(150, '', which=('0.5 g sideways', '3 g on the road'), say=lambda *a: None, fail=H.ALL_GLUE, slots=True, **H.lean())
m = H.build(150, **H.lean(), slots=True); f, l = H.cases(m)[0]['1 g']; held = m.reactions(m.solve(f, l), l); pin = sum(q[2][2] for q in held if q[0] == 'pin') / 9.81 / H.C['mass']['total']
print(abs(info['side']['shift']), min(v[0] for (a, b), v in out.items() if b == 'kN each'), pin, H.C['road']['hitch_share'][1])"""
    shift, bolt, pin, share = map(float, subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split())
    assert shift < 25 and bolt > 1.5 and pin == pytest.approx(share, abs=.015)


def test_no_thin_strips_of_cells():
    """Strips 3 to 10 mm wide gave false stress, 2026-12-25. Edges close together join, and what is still too thin is refused."""
    code = """
import sys; sys.path.insert(0, 'sim/deck-shell')
import numpy as np, shell_house as H
H.Model.assemble = lambda s: s; H.use('short'); H.use('plan5'); H.use('frame1')
for h in (150, 100, 80, 60):
    m = H.build(h, slots=True, **H.lean()); assert min(np.diff(q).min() for q in (m.X, m.Y, m.Z)) > 20
H.no_strips = lambda O, wb: O; H.C['openings']['hood'][2] = 903
try: H.build(100, slots=True, **H.lean())
except ValueError as e: print(e)"""
    assert "false stress" in subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True, check=True).stdout
