# SPDX-License-Identifier: GPL-3.0-or-later
"""Are the camera places free in a floor plan, and does something stand in front of the lens?   python interior/scheme/version-4/shots.py cad/route/plans/gooseneck-7400.yaml
Only the plan's boxes are tried: no walls, no curtains, nothing undrawn."""
import sys
from math import atan, atan2, cos, degrees, dist, sin
from pathlib import Path

import yaml

S = yaml.safe_load((Path(__file__).resolve().parent / "shots.yaml").read_text(encoding="utf-8")); NEAR = 80


def boxes(plan):
    """Name and box of every block where it is used, not where it rides."""
    return [(b["name"], [q[i] + b.get("home", [0, 0, 0])[i // 2] for i in range(6)]) for b in plan["blocks"] for q in b.get("boxes", [])]


def enters(eye, target, q):
    """Share of the way from eye to target at which the line goes into the box; None if it misses it."""
    a, b = 0.0, 1.0
    for i in range(3):
        d = target[i] - eye[i]; lo, hi = q[2 * i] - eye[i], q[2 * i + 1] - eye[i]
        if abs(d) < 1e-9:
            if lo > 0 or hi < 0: return None
            continue
        a, b = max(a, min(lo / d, hi / d)), min(b, max(lo / d, hi / d))
    return a if a <= b else None


def check(plan):
    """For each picture: what the camera stands in or touches, what the middle of the picture meets first and how far off, and the width of view in degrees."""
    out = {}
    for name, s in S["shots"].items():
        e, t = s["eye"], s["target"]; B = boxes(plan)
        inside = [n for n, q in B if all(q[2 * i] - NEAR < e[i] < q[2 * i + 1] + NEAR for i in range(3))]
        hits = sorted((k * dist(e, t), n) for n, q in B if (k := enters(e, t, q)) is not None)
        out[name] = dict(stands_in=inside, meets=(hits[0][1], round(hits[0][0])) if hits else None, sees_deg=round(2 * degrees(atan(S["frame"]["sensor"] / 2 / s["lens"]))))
    return out


def draw(plan, to):
    """The floor plan from above with a wedge for every camera; cameras farther out stand at the edge of the sheet."""
    k, W = .16, 2146; X, Y = lambda x: 40 + (max(-3000, min(6100, x)) + 3000) * k, lambda y: 90 + (max(-900, min(3000, y)) * -1 + 3000) * k; o = []
    text = lambda x, y, t, s=12, c="#26302b": o.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{s}" fill="{c}">{t}</text>')
    text(40, 30, "Camera places for the pictures of version 4", 18); text(40, 50, "Drawn over floor plan 3. Truck at the left, sun side below. Red: rendered first. Cameras outside the sheet stand at its edge.")
    o.append(f'<rect x="{X(-2587):.0f}" y="{Y(W + 137):.0f}" width="{(4823 + 2587) * k:.0f}" height="{(W + 274) * k:.0f}" fill="#fff" stroke="#26302b" stroke-width="2"/>')
    for n, q in boxes(plan):
        if q[5] > 0 and q[4] < 2000 and "panel" not in n[:10]: o.append(f'<rect x="{X(q[0]):.0f}" y="{Y(q[3]):.0f}" width="{(q[1] - q[0]) * k:.0f}" height="{(q[3] - q[2]) * k:.0f}" fill="#ddd8cb" stroke="#a9a592" stroke-width=".6"/>')
    for n, s in S["shots"].items():
        (x, y, _), (tx, ty, _) = s["eye"], s["target"]; c = "#b3372c" if s["first"] else "#3c6d8c"; a = atan2(ty - y, tx - x); h = atan(S["frame"]["sensor"] / 2 / s["lens"]); px, py = X(x), Y(y); r = 95
        p = " ".join(f"{px + r * cos(a + u):.0f},{py - r * sin(a + u):.0f}" for u in (-h, -h / 2, 0, h / 2, h)); o.append(f'<polygon points="{px:.0f},{py:.0f} {p}" fill="{c}" fill-opacity=".13" stroke="{c}" stroke-width=".7"/><circle cx="{px:.0f}" cy="{py:.0f}" r="10" fill="{c}"/>'); o.append(f'<text x="{px:.0f}" y="{py + 4:.0f}" font-size="11" fill="#fff" text-anchor="middle">{n.split()[0]}</text>')
    Path(to).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1540 760" font-family="Helvetica, Arial, sans-serif"><rect width="1540" height="760" fill="#fbfaf6"/>' + "".join(o) + "</svg>\n", encoding="utf-8")


if __name__ == "__main__":
    plan = yaml.safe_load(open(sys.argv[1], encoding="utf-8")); draw(plan, Path(__file__).resolve().parent / "cameras.svg")
    for n, r in check(plan).items(): print(n, r)
