#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""What holds the head of the garden front's rear post under the skylight's hole (floor plan 5)?   python garden/front_head.py
Uses the space frame of interior/front/combined.py as it was before its own rail (garden/front-before-rail), with plan 5's places and one or two rails in place of the ceiling at the rear post.
"A" runs along the house to the ceiling behind the hole, "B" across to the sun wall. Hand model, nothing built. See reports/gate-3/garden-front-head.md. About a minute."""
import itertools
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "garden/front-before-rail"))
import combined_before_rail as M                                                       # noqa: E402

C, K = M.C, M.K
PLAN5 = ((C["place"], "x", [1562, 3188]),                                       # outer faces of the two posts, floor plan 5 fffbbb7e
         (C["hangs_on_upper_beam"], "spill trough", 6.4), (K["offset"], "spill trough", [0, 0, 270]))      # the trough went with the garden's climate unit; the garden's top (6.4 kg in plan 5) stands on the beam instead
BEHIND = 3630                                                                   # x of the middle of A's ceiling plate; the hole ends at 3,538
SLEEVE = 1e5                                                                    # N/mm, post's head to rail, ASSUMED
SIGNS = np.array(list(itertools.product((1, -1), repeat=len(M.CASES))))
BOLTS = tuple(("bolt", p, s) for p in (0, 1) for s in (-1, 1))
_along = M.stiffness


def _any_way(p, q, s):                                                          # combined.py cannot turn a member that lies across the house
    if abs((q - p)[1]) < .9 * np.linalg.norm(q - p): return _along(p, q, s)
    turn = np.array([[0., -1, 0], [1, 0, 0], [0, 0, 1]]); k, T = _along(turn @ p, turn @ q, s); return k, T @ np.kron(np.eye(4), turn)


def frame(joint, angle, foot, lost, rails, held):
    """The front with the rear post's head on rails ("A", "B", "AB") or, with "ceiling", as if a ceiling were there. held: the rail's far end cannot turn in plan."""
    f = M.Front(C["tube"], joint, angle, foot, lost); f.rails = []
    if rails == "ceiling": return f
    head = f.posts[1][-1]; n0 = len(f.k); p = f.at[head]; bar = M.section(C["beam"], K["hole"]); ends = []
    for w in rails:
        a = len(f.at); f.at += [p.copy(), np.array([BEHIND, p[1], p[2]]) if w == "A" else np.array([p[0], 0., p[2]])]; ends.append((a, a + 1))
    n = 6 * len(f.at); k = np.zeros((n, n)); k[:n0, :n0] = f.k; f.k = k; mv = np.zeros((len(M.CASES), n)); mv[:, :n0] = f.moves; f.moves = mv
    f.bolts = [np.concatenate([b, np.zeros(n - n0)]) for b in f.bolts]
    for d in (0, 1): f.fixed.remove(6 * head + d); f.moves[:, 6 * head + d] = 0
    for a, b in ends:
        e, T = _any_way(f.at[a], f.at[b], bar); d = [*range(6 * a, 6 * a + 6), *range(6 * b, 6 * b + 6)]; f.k[np.ix_(d, d)] += T.T @ e @ T; f.el.append((d, e, T, bar))
        for i in (0, 1): u, v = 6 * head + i, 6 * a + i; f.k[u, u] += SLEEVE; f.k[v, v] += SLEEVE; f.k[u, v] -= SLEEVE; f.k[v, u] -= SLEEVE
        f.fixed += [6 * b + i for i in range(6 if held else 5)]; f.rails.append(b)
        for case, i, mm in (("lean x", 0, K["house_leans"]), ("lean y", 1, K["house_leans"]), ("heat", 0, K["heat_moves"])): f.moves[M.CASES.index(case), 6 * b + i] = mm
    f.free = [i for i in range(n) if i not in set(f.fixed)]; f.inv = np.linalg.inv(f.k[np.ix_(f.free, f.free)]); return f


def worst(rails, held=False, lost=(None,)):
    """Lowest reserves and largest forces, with plan 5's places put in and taken out again: other scripts read the same settings."""
    before = [d[k] for d, k, _ in PLAN5]
    for d, k, v in PLAN5: d[k] = v
    try: return _worst(rails, held, lost)
    finally:
        for (d, k, _), v in zip(PLAN5, before): d[k] = v


def _worst(rails, held, lost):
    best = {}
    for j, a, foot, gone in itertools.product(K["corner_stiffness"], K["angle_stiffness"], (True, False), lost):
        f = frame(float(j), float(a), foot, gone, rails, held); r = f.solve(SIGNS); u, R, _ = f.answers(); u, R = SIGNS @ u, SIGNS @ R; h = 6 * f.posts[1][-1]
        r["rear head moves mm"] = np.hypot(u[:, h], u[:, h + 1])
        for w, b in zip(rails, f.rails): r[f"rail {w} pulls N"] = np.hypot(R[:, 6 * b], R[:, 6 * b + 1]); r[f"rail {w} turns Nm"] = np.abs(R[:, 6 * b + 5]) / 1000
        for n, v in r.items(): best[n] = max(best.get(n, 0), float(v.max()))
    y = C["tube"]["yield"]; b = K["foot_angle"]; leg = best["floor_bolt_pull_n"] * (K["floor_bolt"] - C["tube"]["a"] / 2 - b["t"]) / (b["wide"] * b["t"] ** 2 / 6)
    reserve = {"posts": y / best["post"], "beams and rails": y / best["beam"], "tube wall at a bolt": K["bearing_yield"] / (best["bolt_n"] / K["bolt"] / C["beam"]["t"]), "foot angle": b["yield"] / leg}
    return {"reserve": {k: round(v, 2) for k, v in reserve.items()}, "lowest": round(min(reserve.values()), 2), "moves": round(best["moves_mm"]), "floor bolt kN with 1.5": round(1.5 * best["floor_bolt_pull_n"] / 1000, 2),
            "ceiling kN with 1.5": round(1.5 * best["ceiling_sideways_n"] / 1000, 2), **{k: round(v) for k, v in best.items() if k.startswith("rail")}}


if __name__ == "__main__":
    for name, a in {"as if a ceiling were there": ("ceiling",), "no hold at the rear head": ("ceiling", False, (("ceiling", 1),)), "A, its plate holds against turning": ("A", True), "A, its plate turns": ("A",), "B": ("B",), "B, front post's head gone": ("B", False, (("ceiling", 0),)),
                    "A and B": ("AB",), "A and B, one floor bolt gone": ("AB", False, BOLTS), "A and B, front post's head gone": ("AB", False, (("ceiling", 0),))}.items(): print(name, worst(*a), sep="\n   ")
