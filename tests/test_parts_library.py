# SPDX-License-Identifier: GPL-3.0-or-later
"""The realistic part groups: described correctly, inside the places the plan reserves for them, and not through each other. No CAD program is started; build.py repeats the clash check in FreeCAD."""
import importlib, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "cad/route"))
pytest.importorskip("build123d")
import spec  # noqa: E402
from models import shapes  # noqa: E402
P = spec.load()
# how far a group may reach past the outer limits of its blocks, mm (x-, x+, y-, y+, z-, z+), and why
PAST = {"kitchen": (0, 0, 3, 0, 20, 700), "garden_fittings": (0, 0, 0, 0, 0, 0), "living": (0, 0, 0, 0, 0, 710), "bed": (30, 0, 60, 60, 0, 800), "bath": (0, 0, 0, 0, 0, 0), "stairs": (0, 0, 0, 0, 0, 0), "fixtures": (0, 0, 0, 26, 0, 0), "outside": (70, 2, 80, 60, 560, 5), "outdoor_units": (515, 10, 1012, 65, 0, 1012), "door_steps": (1430, 3060, 160, 2450, 850, 749), "ceiling_water": (4140, 125, 2040, 0, 0, 2640)}      # fixtures: garden leak tray, wider than its unit; outside: front lamps, window, hatch, wheels; outdoor_units: uprights down to the floor plates, drain through the wall into the sink's drain, pipes along the wall over the rear door; door_steps: steps at home down to the ground and those of the front door; kitchen: tabs of the fire blanket, tap; living: table raised at home; bed: headboard, lamps


@pytest.mark.parametrize("name", list(PAST))
def test_group(name):
    m = importlib.import_module(f"models.{name}").model(P); assert spec.problems(m, P) == []
    B, _ = shapes.places(shapes.group(name)); lim = [(min if i % 2 == 0 else max)(b[i] for b in B.values()) for i in range(6)]
    for state in m.states:
        L = []
        for q in m.parts:
            for i, a in enumerate(q.states.get(state, q.at) if state != m.states[0] else q.at):
                if a is None: continue
                s = q.shape.moved(a); b = s.bounding_box(); b = (b.min.X, b.max.X, b.min.Y, b.max.Y, b.min.Z, b.max.Z); L.append((f"{q.number}#{i + 1}", s, b))
                if state != "open": out = [k for k in range(6) if (lim[k] - PAST[name][k] - b[k] if k % 2 == 0 else b[k] - lim[k] - PAST[name][k]) > .5]; assert not out, f"{state} {q.number}#{i + 1} leaves its place: sides {out}, {[round(c) for c in b]}, allowed {lim}"
        bad = []
        for i, (n, s, a) in enumerate(L):
            for o, t, b in L[i + 1:]:
                if all(a[k] < b[k + 1] - .01 and b[k] < a[k + 1] - .01 for k in (0, 2, 4)):
                    c = s & t; v = sum(x.volume for x in c.solids()) if c else 0
                    if v > spec.CLASH: bad.append((n, o, round(v)))
        assert not bad, (state, bad)


def test_catches_a_clash():
    a, b = shapes.box(10, 10, 10), shapes.box(10, 10, 10, (9, 0, 0)); assert abs(sum(x.volume for x in (a & b).solids()) - 100) < 1e-6
