# SPDX-License-Identifier: GPL-3.0-or-later
"""The same pane as plate.py by a second method: von Karman's plate on a grid of points (finite differences), Newton steps.
Written by the separate reviewer of 2026-12-25 (second review of the garden pane), taken over here. Edges as in plate.py: free to turn and to slide in."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
E_GLASS, NU = 70e9, .22


class Grid:
    def __init__(self, a, b, n=60, m=48):
        """a, b in m; n, m steps along them."""
        self.a, self.b, self.nx, self.ny, self.hx, self.hy = a, b, n - 1, m - 1, a / n, b / m
        second = lambda n, h: sp.diags([1., -2., 1.], [-1, 0, 1], shape=(n, n)) / h ** 2; first = lambda n, h: sp.diags([-1., 1.], [-1, 1], shape=(n, n)) / (2 * h)
        i, j = sp.eye(self.nx), sp.eye(self.ny); x, y = second(self.nx, self.hx), second(self.ny, self.hy); self.xx, self.yy = sp.kron(x, j).tocsr(), sp.kron(i, y).tocsr(); self.xy = sp.kron(first(self.nx, self.hx), first(self.ny, self.hy)).tocsr()
        def fourth(n, h): d = sp.diags([1., -4., 6., -4., 1.], [-2, -1, 0, 1, 2], shape=(n, n)).tolil(); d[0, 0] = d[-1, -1] = 7; return d.tocsr() / h ** 4
        lap = self.xx + self.yy; self.bend = (lap @ lap).tocsr(); self.sheet = (sp.kron(fourth(self.nx, self.hx), j) + sp.kron(i, fourth(self.ny, self.hy)) + 2 * sp.kron(x, y)).tocsr()

    def curve(self, t, pressures):
        """Rows: pressure, mean bulge in m, top bulge in m, largest pull in MPa."""
        d, n, et, dg = E_GLASS * t ** 3 / 12 / (1 - NU ** 2), self.nx * self.ny, E_GLASS * t, sp.diags; w, f = np.zeros(n), np.zeros(n); out = [(0, 0, 0, 0)]
        for q in pressures:
            for _ in range(80):
                kx, ky, kk, px, py, pk = self.xx @ w, self.yy @ w, self.xy @ w, self.xx @ f, self.yy @ f, self.xy @ f
                r = np.r_[d * (self.bend @ w) - et * (py * kx + px * ky - 2 * pk * kk) - q, self.sheet @ f - (kk ** 2 - kx * ky)]
                m = sp.bmat([[d * self.bend - et * (dg(py) @ self.xx + dg(px) @ self.yy - 2 * dg(pk) @ self.xy), -et * (dg(kx) @ self.yy + dg(ky) @ self.xx - 2 * dg(kk) @ self.xy)], [-(2 * dg(kk) @ self.xy - dg(kx) @ self.yy - dg(ky) @ self.xx), self.sheet]]).tocsc()
                step = sl.spsolve(m, -r); w, f = w + step[:n], f + step[n:]
                if np.abs(step[:n]).max() < 1e-6 * np.abs(w).max(): break
            else: raise RuntimeError(f"grid did not settle: {t * 1e3} mm, {q:.0f} Pa")
            out.append((q, w.sum() * self.hx * self.hy / (self.a * self.b), w.max(), self.stress(w, et * f, t, d)))
        return np.array(out).T

    def stress(self, w, f, t, d):
        def slopes(v, sign):
            g = np.pad(np.pad(v.reshape(self.nx, self.ny), 1), 1); g[0], g[-1] = sign * g[2], sign * g[-3]; g[:, 0], g[:, -1] = sign * g[:, 2], sign * g[:, -3]; c = g[1:-1, 1:-1]
            return (g[2:, 1:-1] - 2 * c + g[:-2, 1:-1]) / self.hx ** 2, (g[1:-1, 2:] - 2 * c + g[1:-1, :-2]) / self.hy ** 2, (g[2:, 2:] - g[2:, :-2] - g[:-2, 2:] + g[:-2, :-2]) / (4 * self.hx * self.hy)
        wx, wy, wk = slopes(w, -1); fx, fy, fk = slopes(f, 1); z = 6 * d / t ** 2; top = 0
        for s in (1, -1): x, y, k = fy / t - s * z * (wx + NU * wy), fx / t - s * z * (wy + NU * wx), -fk / t - s * z * (1 - NU) * wk; top = max(top, ((x + y) / 2 + np.hypot((x - y) / 2, k)).max())
        return top / 1e6
