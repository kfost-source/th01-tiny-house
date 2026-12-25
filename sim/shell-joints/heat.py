# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Steady heat flow on a box grid, 2D or 3D, made of overlapping boxes (later ones win). Finite volumes, mm and W/mK.

Used by joints.py. Check with:  python sim/shell-joints/heat.py   (ISO 10211 test case 2 and an exact 1D wall)
Cells marked IN or OUT are air. A face between solid and air gets that air's surface resistance; the outer edges of the picture are adiabatic.
"""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla

IN, OUT, BAY = -1, -2, -3        # air: room, outdoors, a third space at its own temperature


def lines(marks, h, grow=1.35, fine=None):
    """Grid lines through all marks. Cells start at 'fine' beside each mark and grow to h."""
    marks = sorted(set(np.round(marks, 4))); out = [marks[0]]; fine = fine or h
    for a, b in zip(marks, marks[1:]):
        w = b - a; left, right, s = [], [], min(fine, w)
        while sum(left) + sum(right) + 2 * s < w and s < h: left.append(s); right.append(s); s = min(s * grow, h)
        rest = w - sum(left) - sum(right); n = max(1, int(np.ceil(rest / s - 1e-9))) if rest > 1e-6 * w else 0; c = left + [rest / max(n, 1)] * n + right[::-1]      # no cells of zero width
        out += list(a + np.cumsum(c)[:-1]) + [b]
    return np.array(out)


def solve(boxes, k, rs, t, h=8, fine=1.0, marks=((), (), ()), dim=2):
    """boxes: (x0, x1, y0, y1[, z0, z1], material). k: conductivity by name. rs, t: resistance and temperature by air code."""
    if dim == 2: boxes = [(*b[:4], 0, 1000, b[4]) for b in boxes]
    ax = [lines([b[2 * a + s] for b in boxes for s in (0, 1)] + list(marks[a]), h, fine=fine) if not (dim == 2 and a == 2) else np.array([0., 1000.]) for a in range(3)]
    c = [(a[1:] + a[:-1]) / 2 for a in ax]; d = [np.diff(a) / 1e3 for a in ax]; shape = tuple(map(len, c)); mat = np.full(shape, np.nan)
    for b in boxes:
        s = tuple(slice(*np.searchsorted(c[a], (b[2 * a], b[2 * a + 1]))) for a in range(3)); mat[s] = b[6] if isinstance(b[6], int) else k[b[6]]
    assert not np.isnan(mat).any(), "a gap in the drawing"
    solid = mat > 0; num = np.full(shape, -1); num[solid] = np.arange(solid.sum()); n = solid.sum(); diag, rhs = np.zeros(n), np.zeros(n); I, J, V = [], [], []; faces = []
    D = np.meshgrid(*d, indexing="ij")
    for a in range(3):
        lo = tuple(slice(None, -1) if q == a else slice(None) for q in range(3)); hi = tuple(slice(1, None) if q == a else slice(None) for q in range(3))
        area = np.prod([D[q] for q in range(3) if q != a], axis=0)[lo]; m0, m1 = mat[lo], mat[hi]; both = (m0 > 0) & (m1 > 0)
        g = area[both] / (D[a][lo][both] / 2 / m0[both] + D[a][hi][both] / 2 / m1[both]); i, j = num[lo][both], num[hi][both]
        I += [i, j]; J += [j, i]; V += [-g, -g]; np.add.at(diag, i, g); np.add.at(diag, j, g)
        for s, o, sgn in ((lo, hi, 1), (hi, lo, -1)):
            for air in rs:
                w = (mat[s] > 0) & (mat[o] == air)
                if not w.any(): continue
                r = D[a][s][w] / 2 / mat[s][w]; g = area[w] / (r + rs[air]); i = num[s][w]; np.add.at(diag, i, g); np.add.at(rhs, i, g * t[air]); x = np.argwhere(w).astype(float)
                pos = np.array([[c[q][int(p[q] + (q == a and s is hi))] if q != a else ax[a][int(p[a]) + 1] for q in range(3)] for p in x]); faces.append((air, i, g, area[w], pos, a, sgn, r))
    A = sp.csr_matrix((np.concatenate([*V, diag]), (np.concatenate([*I, np.arange(n)]), np.concatenate([*J, np.arange(n)]))), (n, n))
    if n < 120000 and dim == 2: T = sla.spsolve(A, rhs)
    else:
        P = sp.diags(1 / A.diagonal()); T, bad = sla.cg(A, rhs, x0=np.full(n, 5.), rtol=1e-9, maxiter=20000, M=P); assert not bad, "not converged"
    assert np.isfinite(T).all(), "no solution"
    out = {}
    for air, i, g, ar, pos, a, sgn, r in faces:
        q = g * (t[air] - T[i]); ts = t[air] - q / ar * rs[air]; o = out.setdefault(air, dict(q=0., ts=[], pos=[], area=[])); o["q"] += q.sum(); o["ts"].append(ts); o["pos"].append(pos); o["area"].append(ar)
    for o in out.values(): o["ts"] = np.concatenate(o["ts"]); o["pos"] = np.concatenate(o["pos"]); o["area"] = np.concatenate(o["area"])
    field = np.full(shape, np.nan); field[solid] = T
    return dict(air=out, ax=ax, T=field, mat=mat, n=n, balance=sum(o["q"] for o in out.values()))


def corner_value(r, x, y):
    """Temperature at a grid corner of a 2D result, from a weighted mean of the solid cells around it."""
    i, j = np.argmin(abs(r["ax"][0] - x)), np.argmin(abs(r["ax"][1] - y)); v = [(r["T"][a, b, 0], r["mat"][a, b, 0]) for a in (i - 1, i) for b in (j - 1, j) if 0 <= a < r["T"].shape[0] and 0 <= b < r["T"].shape[1] and r["mat"][a, b, 0] > 0]
    return sum(t * k for t, k in v) / sum(k for _, k in v)


def iso_case_2(h=4, fine=.25):
    """Sizes, conductivities and expected values as printed in COMSOL's write-up of ISO 10211 test case 2; the standard itself was not read."""
    k = dict(conc=1.15, wood=.12, ins=.029, al=230.); b = [(0, 500, 0, 41.5, "ins"), (0, 500, 41.5, 47.5, "conc"), (0, 500, 0, 1.5, "al"), (0, 1.5, 0, 36.5, "al"), (0, 15, 35, 36.5, "al"), (0, 15, 36.5, 41.5, "wood"), (0, 500, 47.5, 52, OUT), (0, 500, -5, 0, IN)]
    r = solve(b, k, {IN: .11, OUT: .06}, {IN: 20., OUT: 0.}, h, fine); want = {(0, 47.5): 7.1, (0, 41.5): 7.9, (0, 36.5): 16.4, (0, 0): 16.8, (15, 41.5): 6.3, (15, 36.5): 16.3, (500, 47.5): .8, (500, 41.5): .8, (500, 0): 18.3}
    return {p: (round(float(corner_value(r, *p)), 2), w) for p, w in want.items()}, r["air"][IN]["q"]


if __name__ == "__main__":
    got, q = iso_case_2(); print("ISO 10211 case 2, found / expected:", got, f"heat {q:.2f} W/m, expected 9.5")
    r = solve([(0, 135, 0, 100, "f"), (-20, 0, 0, 100, OUT), (135, 160, 0, 100, IN)], dict(f=.034), {IN: .13, OUT: .04}, {IN: 21., OUT: -10.}); print("plain wall W/m2", r["air"][IN]["q"] / .1, "exact", 31 / (.17 + .135 / .034))
