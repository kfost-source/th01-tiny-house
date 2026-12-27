# SPDX-License-Identifier: GPL-3.0-or-later
"""Posts that pass through both walls of the arm, or of the stub beside it: what every post hands over (unit_arms.py), then the thin walls round the holes as shell elements. A bolt M8 across, through both side walls and the post, 10 under the arm's middle, carries pull and push; the post bends the arm by pushing the two holes' edges opposite ways, 37 apart. For comparison: a ring of 25 on top and a washer of 30 below in place of the cross bolt (tray-fit.md's proposal). SIMULATED with CalculiX, straight-line material; the bolt's own help against the bending is left out, its two small holes are summed by hand.
Two pieces: the arm from the strut on, clamped at x 100, with both holes; the stub of 45, clamped at its weld, with one hole. Both are held at one end only, so the clamp changes no force.
Run: python sim/rear-units/unit_posts.py [cells across a wall, 10]     about 2 minutes; walls of 2 mm: add 2"""
import subprocess
import sys
import tempfile
from pathlib import Path
import numpy as np
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1] / "fixings")]
import unit_arms as A                    # noqa: E402
import fixing as F                       # noqa: E402

HOLE, RING, WASHER, B, T, PIN = 20.5, 25., 30., 37., 3., -10.          # mm; PIN: cross bolt, from the arm's middle; B: middle of wall to middle of wall
PIECES = {"arm": (275., (34., 244.)), "stub": (45., (24.,))}          # length from the clamp, holes' places along it


def mesh(L, holes, n):
    """Middle surface of the tube, axis x, top at z = B / 2: quads with eight nodes, the holes in top and bottom."""
    at, el = {}, []; node = lambda p: at.setdefault(tuple(np.round(p, 4) + 0.), len(at) + 1); v = np.linspace(-B / 2, B / 2, n + 1); r = HOLE / 2; cuts = [0.]
    for c in holes: cuts += [c - B / 2, c + B / 2]
    cuts.append(L); u = [np.linspace(a, b, max(1, round((b - a) / (B / n))) + 1) for a, b in zip(cuts, cuts[1:]) if b - a > .1]
    def add(P, f, tag):
        M = [(P[i] + P[(i + 1) % 4]) / 2 for i in range(4)]
        if tag: M = [m * (r / np.hypot(*(m - tag[0]))) + tag[0] * (1 - r / np.hypot(*(m - tag[0]))) if abs(np.hypot(*(P[i] - tag[0])) - r) < 1e-6 and abs(np.hypot(*(P[(i + 1) % 4] - tag[0])) - r) < 1e-6 else m for i, m in enumerate(M)]
        el.append([node(f(*p)) for p in [*P, *M]])
    walls = {"top": lambda a, b: (a, b, B / 2), "bottom": lambda a, b: (a, b, -B / 2), "left": lambda a, b: (a, -B / 2, b), "right": lambda a, b: (a, B / 2, b)}
    for w, f in walls.items():
        for q in u:
            c = next((c for c in holes if abs(q.mean() - c) < 1e-6 and abs(q[-1] - q[0] - B) < 1e-6), None) if w in ("top", "bottom") else None
            if c is None: [add([np.array(p) for p in ((a, d), (b, d), (b, e), (a, e))], f, None) for a, b in zip(q, q[1:]) for d, e in zip(v, v[1:])]; continue
            mid = np.array([c, 0.]); edge = [np.array(p) for p in [(c + t, -B / 2) for t in v[:-1]] + [(c + B / 2, t) for t in v[:-1]] + [(c - t, B / 2) for t in v[:-1]] + [(c - B / 2, -t) for t in v[:-1]]]
            for p, o in zip(edge, edge[1:] + edge[:1]):
                line = lambda e: [mid + (e - mid) * r / np.hypot(*(e - mid)) * (1 - s) + (e - mid) * s for s in np.linspace(0, 1, max(3, n // 2) + 1) ** 1.3]; g, h = line(p), line(o)
                for k in range(len(g) - 1): add([g[k], g[k + 1], h[k + 1], h[k]], f, (mid,))
    return at, el


def solve(piece, n=10):
    """Unit steps for every hole: 1 kN up at the cross bolt, 1 kN down on the ring, 1 kN up on the washer, 1 kN along x, along y shared by both walls, a pair of 1 kN along x (top +, bottom -), along y. Returns the stress at both faces of every element's four points."""
    L, holes = PIECES[piece]; at, el = mesh(L, holes, n); P = np.array(list(at)); out = ["*NODE,NSET=ALL"] + [f"{i + 1},{p[0]:.4f},{p[1]:.4f},{p[2]:.4f}" for i, p in enumerate(P)] + ["*ELEMENT,TYPE=S8R,ELSET=E"] + [f"{i + 1}," + ",".join(map(str, e)) for i, e in enumerate(el)]
    out += ["*MATERIAL,NAME=M", "*ELASTIC", "69000,.33", "*SHELL SECTION,ELSET=E,MATERIAL=M", f"{T}", "*BOUNDARY"] + [f"{i + 1},1,6" for i, p in enumerate(P) if p[0] < 1e-6]
    for c in holes:
        R = np.hypot(P[:, 0] - c, P[:, 1]); top, bot = P[:, 2] > B / 2 - 1e-6, P[:, 2] < -B / 2 + 1e-6; rim = abs(R - HOLE / 2) < 1e-3; ca, sa = (P[:, 0] - c) / np.maximum(R, 1), P[:, 1] / np.maximum(R, 1)
        def step(parts):
            out.extend(["*STEP", "*STATIC", "*CLOAD,OP=NEW"])
            for w, d, kn in parts: s = w / w.sum(); out.extend(f"{i + 1},{d},{1000 * kn * s[i]:.5f}" for i in np.where(s > 0)[0])
            out.extend(["*EL PRINT,ELSET=E", "S", "*END STEP"])
        near = lambda D: ((R <= D / 2 + .01) & (R > HOLE / 2 - .01)) * 1.
        side = (abs(P[:, 1]) > B / 2 - 1e-6) & (np.hypot(P[:, 0] - c, P[:, 2] - PIN) < 4.5); step([(side * 1., 3, 1)])
        step([(top * near(RING), 3, -1)]); step([(bot * near(WASHER), 3, 1)])
        for pair in (False, True):
            for d, q in ((1, ca), (2, sa)): step([(top * rim * np.maximum(q, 0), d, 1 if pair else .5), (bot * rim * np.maximum(-q if pair else q, 0), d, -1 if pair else .5)])
    with tempfile.TemporaryDirectory() as d: (Path(d) / "a.inp").write_text("\n".join(out)); p = subprocess.run([F.CCX, "a"], cwd=d, env=dict(F.ENV, OMP_NUM_THREADS="2"), capture_output=True, text=True); assert (Path(d) / "a.dat").exists(), p.stdout[-800:]; rows = np.array([w[:8] for w in (l.split() for l in (Path(d) / "a.dat").read_text().splitlines()) if len(w) == 9 and w[0].isdigit()], float)
    S = rows[:, 2:].reshape(7 * len(holes), len(el), 8, 6); lo, hi = S[:, :, :4], S[:, :, 4:]; m, h = (lo + hi) / 2, (hi - lo) / 2 * 3 ** .5
    return np.concatenate([m - h, m + h], 2), np.array([P[np.array(e[:4]) - 1].mean(0) for e in el])          # the solver prints inside the wall; carried on to its two faces


mises = lambda s: np.sqrt(.5 * ((s[..., 0] - s[..., 1]) ** 2 + (s[..., 1] - s[..., 2]) ** 2 + (s[..., 2] - s[..., 0]) ** 2) + 3 * (s[..., 3:] ** 2).sum(-1))


TURN = np.kron(np.eye(2), np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 1]]))          # the stub's own axis runs along the house's y


def share(f, ring=False):
    """A post's force and moment (N, Nmm) as amounts of the seven unit steps. Moment about y pushes the top wall along +x, about x along -y."""
    return np.array([0 if ring else f[2], max(-f[2], 0) if ring else 0, max(f[2], 0) if ring else 0, f[0], f[1], f[4] / B, -f[3] / B]) / 1000


def loads(s, kinds=("road", "wind"), wall_bolts=True):
    for kind in kinds:
        for n, v in (A.CASES.items() if kind == "road" else [(w, w) for w in A.WINDS]):
            for side in (1, -1) if kind == "road" else (1,):
                A.push(s, kind, v, side)
                for o in (None, *range(len(s.k))) if kind == "road" and wall_bolts else (None,): s.solve(o); yield kind, n, o, list(s.foot)


def feet(s):
    """Which post is which, in the order of s.foot: (unit, arm, near or outside)."""
    out = []
    for name, i, j, _ in s.bars:
        if name == "post": p = s.at[i]; out.append((int(p[2] > 500), int(p[1] > 1900), int(p[0] > 200)))
    return out


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    if "2" in sys.argv[2:]: T, B = 2., 38.; A.CHOSEN = dict(A.CHOSEN, arm=A.tube(40, 40, 2), upright=A.tube(40, 40, 2))
    R = {k: solve(k, n) for k in PIECES}
    for ring, label, lost, bolts in ((True, "Ring and washer in place of the cross bolt: all posts in place, any wall bolt open on the road", [None], True), (False, "All posts in place, any wall bolt open on the road", [None], True), (False, "Any one post of either unit open, all wall bolts in place", [(u, i, k) for u in (0, 1) for i in (0, 1) for k in (0, 1)], False)):
        best = {}; top = {}
        for l, soft in [(l, soft) for l in lost for soft in (False, True)]:          # unit's rubber on the post's top: stiff as metal, or free to turn; both ends of what is possible
            s = A.build(**A.CHOSEN, lost=l, hinged=soft); who = feet(s)
            for kind, case, o, f in loads(s, wall_bolts=bolts):
                for q in f:
                    for k, v in (("pull up", q[2]), ("push down", -q[2]), ("sideways", np.hypot(q[0], q[1])), ("bending, Nm", np.hypot(q[3], q[4]) / 1000), ("pair at the walls", np.hypot(q[3], q[4]) / B)): top[kind, k] = max(top.get((kind, k), 0), v)
                for u in (0, 1):
                    a = [next((q for q, w in zip(f, who) if w == (u, 0, k)), np.zeros(6)) for k in (0, 1)]
                    for piece, c in [("arm", np.concatenate([share(a[0], ring), share(a[1], ring)]))] + [("stub", share(TURN @ q, ring)) for q, w in zip(f, who) if w[:2] == (u, 1)]:
                        S, P = R[piece]; m = mises(np.tensordot(np.asarray(c), S, 1)).max(1); far = P[:, 0] > (5 if piece == "arm" else 2); i = np.where(far)[0][m[far].argmax()]
                        if m[i] > best.get((kind, piece), (0,))[0]: best[kind, piece] = (m[i], P[i].round(), case, o, l, soft)
        print(f"\n{label}")
        for kind in ("road", "wind"):
            print(f"  {kind}, hardest on one post, N: " + ", ".join(f"{k} {v:.0f}" for (w, k), v in top.items() if w == kind))
            for piece in PIECES: b = best[kind, piece]; print(f"  {kind}, {piece}: {b[0]:.0f} MPa at {b[1]} from the clamp; {b[2]}, wall bolt open {b[3]}, post open {b[4]}, top free to turn {b[5]}")
