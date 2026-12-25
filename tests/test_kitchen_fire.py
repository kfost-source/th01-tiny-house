# SPDX-License-Identifier: GPL-3.0-or-later
"""The sum for a kitchen fire must behave the right way round and stay near the first study. Says nothing about whether the inputs are right."""
import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/fire"))
import kitchen_fire as K  # noqa: E402

D = K.draw(400); s = lambda **k: K.simulate(D, **k)


def test_near_the_first_study():      # it had 34 s left and 46 needed at the rear window for a medium fire
    r = s(); assert 28 < np.median(r["left"]) < 48 and 40 < np.median(r["need"]) < 52


def test_right_way_round():
    m = lambda **k: s(**k)["safe"].mean()
    assert m() <= m(ladder=True) <= m(ladder=True, second=True) and m(way="door") <= m(way="door", seen=True) and m(way="door", past=.2) < m(way="door") and m(ladder=True, bed_open=True) > m(ladder=True) and m(way="door", slow=3) < m(way="door", stuck=10) < m(way="door")


def test_fire_put_out_late_changes_nothing_early():
    a, b = s(put_out=1.), s(); early = b["left"] + b["alarm"] < D["acts"] - 1; assert early.mean() > .5 and np.array_equal(a["left"][early], b["left"][early])


def test_path(): x, y = K.where([(0, 0), (3, 4)], np.array([1.]), np.array([1.]), np.array([[0.], [1.], [3.5], [99.]])); assert np.allclose(x[:, 0], [0, 0, 1.5, 3]) and np.allclose(y[:, 0], [0, 0, 2, 4])


def test_report_matches_output():      # the rows about the glass door and the other fixes
    txt = (ROOT / "sim/fire/kitchen_fire.txt").read_text(encoding="utf-8"); rows = {}; rep = (ROOT / "reports/gate-3/kitchen-fire.md").read_text(encoding="utf-8"); n = 0
    for q in txt.splitlines():
        c = [x.strip() for x in q.split(" | ")]
        if len(c) >= 6 and c[1].count("/") == 2: f = lambda v: "{1} ({0} to {2})".format(*v.split("/")); rows.setdefault((f(c[1]), f(c[2]), *c[3:6]), c[0])
    for q in rep.splitlines():
        c = [x.strip().strip("*") for x in q.strip("|").split("|")]
        if len(c) == 6 and " to " in c[1] and "%" in c[3]: assert tuple(c[1:]) in rows, q; n += 1
    assert n >= 17
