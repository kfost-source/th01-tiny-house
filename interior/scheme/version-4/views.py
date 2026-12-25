# SPDX-License-Identifier: GPL-3.0-or-later
"""What does each camera of draft.yaml see? One ray for every small square of the picture, against the plan's boxes and the walls.
python interior/scheme/version-4/views.py cad/route/plans/gooseneck-7400.yaml     prints the share of the picture for every part. From indoors only what stands indoors counts, from outside only what stands outside. Curtains, doors, the garden's thin posts and anything undrawn are not tried."""
import sys
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent; V = yaml.safe_load((HERE / "draft.yaml").read_text(encoding="utf-8")); CLEAR = ("garden glass front",)     # film between thin posts


def boxes(plan, moved=None):
    moved = V["moved"] if moved is None else moved
    B = [(b["name"], [q[i] + b.get("home", [0, 0, 0])[i // 2] for i in range(6)]) for b in plan["blocks"] if b["name"] not in (*CLEAR, *moved) for q in b.get("boxes", [])]
    return B + [(n, q) for n, qs in moved.items() for q in qs]


def indoors(q): return q[4] >= 0 and q[5] <= 2440 and q[1] <= 4676


def view(plan, shot, across=120):
    """Share of the picture in percent by part, the nearest distance the camera has to any box, and the parts it stands in."""
    F = V["frame"]; e, t = np.array(shot["eye"], float), np.array(shot["target"], float); f = t - e; f /= np.linalg.norm(f); r = np.cross(f, [0, 0, 1]); r /= np.linalg.norm(r); u = np.cross(r, f)
    h = round(across * F["height"] / F["width"]); w = F["sensor"] / 2 / shot["lens"]; a = (np.arange(across) + .5) / across * 2 - 1; b = 1 - (np.arange(h) + .5) / h * 2
    d = (f + np.multiply.outer(np.ones(h), np.multiply.outer(a * w, r)) + np.multiply.outer(b * w * F["height"] / F["width"], np.multiply.outer(np.ones(across), u))).reshape(-1, 3); d[np.abs(d) < 1e-9] = 1e-9
    best, who = np.full(len(d), np.inf), np.zeros(len(d), int); B = [b for b in boxes(plan) if indoors(b[1]) == (0 < e[1] < 2146)]
    for i, (_, q) in enumerate(B, 1):
        lo, hi = (np.array(q[::2]) - e) / d, (np.array(q[1::2]) - e) / d; n, x = np.minimum(lo, hi).max(1), np.maximum(lo, hi).min(1); hit = (n <= x) & (x > 0) & (np.maximum(n, 0) < best); best[hit] = np.maximum(n, 0)[hit]; who[hit] = i
    gap = {n: float(np.linalg.norm(np.maximum(0, np.maximum(np.array(q[::2]) - e, e - np.array(q[1::2]))))) for n, q in B}; share = {}
    for i, k in zip(*np.unique(who, return_counts=True)): n = B[i - 1][0] if i else "walls, floor, sky"; share[n] = share.get(n, 0) + 100 * k / len(d)
    return dict(share={n: round(float(s), 1) for n, s in sorted(share.items(), key=lambda z: -z[1]) if s >= .3}, near=min(gap.items(), key=lambda z: z[1]))


if __name__ == "__main__":
    P = yaml.safe_load(open(sys.argv[1], encoding="utf-8"))
    for n, s in V["shots"].items(): v = view(P, s); print(n, "| nearest", v["near"][0], round(v["near"][1]), "|", v["share"])
