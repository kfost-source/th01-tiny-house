# SPDX-License-Identifier: GPL-3.0-or-later
"""After a fire under the parked house the floor stays up without glue, foam and lower skin over the rails, and the page's limits are the model's (reports/gate-3/floor-after-fire.md)."""
import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/deck-shell"))
import floor_burned as B  # noqa: E402


def test_the_floor_stays_up_calm_and_every_newton_lands_beside_the_burned_strip():
    for b in ("short", "plan5", "frame1"): B.H.use(b)
    legs = [f"{a} {b}" for a in ("front", "rear") for b in ("sun", "far")]; m = B.build(dict(B.JOBS["soft foam, rails burned 200 wide, middle open"], h=150), legs=legs); f = B.H.parked(m)[0]["parked"][0]; u = m.solve(f)
    feet = sum(q[2] for n, _, q in m.reactions(u) if n in legs); assert abs(feet / -f[2::6].sum() - 1) < .01
    over = [q[2] for n, i, q in m.slips(u) if n.startswith("rail to floor") and m.span[0] + 1 < m.xyz[i][0] < m.span[1] - 1]; assert over and not np.any(over)
    floor = {i for e in m.el if e[0] == "floor" for i in e[2]}; assert 5 < max(-u[6 * i + 2] for i in floor) < 20          # mm
