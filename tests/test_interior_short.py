# SPDX-License-Identifier: GPL-3.0-or-later
"""The shorter gooseneck: sketches without clashes, and the better variant through the same checks as plan A."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CODE = """
import sys; sys.path.insert(0, 'interior/short')
import plan, sketch
r = plan.run(); w = r['weight']; b = plan.b
assert all(m.startswith(('stair headroom', 'sun glass')) or 'over the 10% margin' in m for m in r['misses']), r['misses']
assert r['machine_can_leave']['as_it_stands']
assert 5100 < w['kg'] < 5160 and abs(w['share_at_planned_axle'] - .19) < .002, w
p, m = b['power bay']['box'], b['dosing machine']['box']; assert p[2] > m[3] + 800, 'power bay and dosing machine stacked'
assert b['kitchen']['box'][2] - b['table']['box'][3] >= 346
assert not [x for v in sketch.V.values() for x in sketch.check(v)['misses']]
"""


def test_short_plan():                      # own process: plan.py changes the numbers of interior/check.py
    r = subprocess.run([sys.executable, "-c", CODE], cwd=ROOT, capture_output=True, text=True); assert r.returncode == 0, r.stderr[-1500:]


def test_bumper_parts():
    code = """
import sys; sys.path.insert(0, 'interior/short')
import bumper as B
o = B.rows(); s = B.balance(o, .13); door = B.V['door']
assert abs(sum(r[2] for r in o) - 5074) < 5 and len(o) == len({(r[0], r[1]) for r in o})
assert all(r[3] == 'axle' or -1100 <= r[3] <= B.L + 150 for r in o)
assert B.BATTERY[0] >= door[1], 'battery under the door'
assert sum(r[2] for r in o if r[1].startswith('roof panel')) == 84 and sum(r[2] for r in o if r[1].startswith('screens')) == 36
"""
    r = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True); assert r.returncode == 0, r.stderr[-1500:]
