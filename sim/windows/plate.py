# SPDX-License-Identifier: GPL-3.0-or-later
"""Glass panes under even pressure, bending and stretch together (von Karman): bulge and the largest stress anywhere, both faces, corners and edges too.
Held along all four edges against the pressure only: edges free to turn and to slide in. Ritz sums of Legendre polynomials for bulge and stress function, a quarter of the pane.
Written by the separate reviewer of 2026-12-25, who tried it on a published case; taken over here.
python sim/windows/plate.py          writes plate.csv, about 20 s"""
import csv
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial, legendre
E_GLASS, NU = 70e9, .22
PRESSURES = np.geomspace(20, 40000, 40); STOP_MPA = 300


def shapes(n, power, x):
    """(1 - x^2)^power times even Legendre polynomials: value, first and second slope."""
    out = []
    for k in range(n):
        p = Polynomial([1, 0, -1]) ** power * Polynomial(legendre.leg2poly([0] * (2 * k) + [1])); out.append([p(x), p.deriv(1)(x), p.deriv(2)(x)])
    return np.array(out).transpose(1, 0, 2)


class Plate:
    def __init__(self, a, b, t, e=E_GLASS, nu=NU, n=9, points=40):
        """a, b, t in m."""
        self.a, self.b, self.t, self.e, self.nu, self.n = a, b, t, e, nu, n; x, w = legendre.leggauss(points); x, w = x[x > 0], 2 * w[x > 0]; w = np.outer(w, w).ravel() * a * b / 4
        bulge, force = self.fields(n, 1, x), self.fields(n + 1, 2, x); lap = lambda f: f["xx"] + f["yy"]; self.d = e * t ** 3 / 12 / (1 - nu ** 2)
        self.bend = (lap(bulge) * w) @ lap(bulge).T; self.give = np.linalg.inv((lap(force) * w) @ lap(force).T); self.push = bulge["0"] @ w; self.c = np.zeros(n * n)
        self.mix = np.array([(bulge["xy"] * g) @ bulge["xy"].T - .5 * ((bulge["xx"] * g) @ bulge["yy"].T + (bulge["yy"] * g) @ bulge["xx"].T) for g in force["0"] * w])

    def fields(self, n, power, x):
        s = shapes(n, power, x); f = lambda i, j, c: c * np.einsum("kx,ly->klxy", s[i], s[j]).reshape(n * n, -1); a, b = 2 / self.a, 2 / self.b
        return {"0": f(0, 0, 1), "xx": f(2, 0, a * a), "yy": f(0, 2, b * b), "xy": f(1, 1, a * b)}

    def solve(self, q):
        """Newton steps on the energy from the last state; raise the pressure in small steps."""
        def energy(c): y = (self.mix @ c) @ c; return .5 * self.d * c @ self.bend @ c + self.t * self.e / 2 * y @ self.give @ y - q * self.push @ c
        c = self.c
        for _ in range(200):
            m = self.mix @ c; f = self.e * self.give @ (m @ c); slope = self.d * self.bend @ c + 2 * self.t * (m.T @ f) - q * self.push
            safe = self.d * self.bend + 4 * self.t * self.e * m.T @ self.give @ m; full = safe + 2 * self.t * np.einsum("f,fij->ij", f, self.mix)
            try: np.linalg.cholesky(full)
            except np.linalg.LinAlgError: full = safe
            step = np.linalg.solve(full, -slope); k, before = 1.0, energy(c)
            while energy(c + k * step) > before + 1e-4 * k * (slope @ step) + 1e-12 * abs(before) and k > 1e-6: k /= 2
            c = c + k * step
            if np.linalg.norm(k * step) < 1e-7 * np.linalg.norm(c): break
        else: raise RuntimeError("plate did not settle")
        self.c, self.f = c, self.e * self.give @ ((self.mix @ c) @ c); return self

    def mean_bulge(self): return self.push @ self.c / (self.a * self.b)      # m
    def top_bulge(self): return float(self.c @ self.fields(self.n, 1, np.array([0.]))["0"][:, 0])

    def stress(self, points=61):
        """Largest pull anywhere on either face, MPa, and where it is in mm from the middle."""
        x = np.linspace(0, 1, points); w, f = self.fields(self.n, 1, x), self.fields(self.n + 1, 2, x); k = {i: self.c @ w[i] for i in ("xx", "yy", "xy")}; s = {i: self.f @ f[i] for i in ("xx", "yy", "xy")}
        z = self.e * self.t / 2 / (1 - self.nu ** 2); bx, by, bt = -z * (k["xx"] + self.nu * k["yy"]), -z * (k["yy"] + self.nu * k["xx"]), -z * (1 - self.nu) * k["xy"]; top = []
        for side in (1, -1): sx, sy, sh = s["yy"] + side * bx, s["xx"] + side * by, -s["xy"] + side * bt; top.append((sx + sy) / 2 + np.hypot((sx - sy) / 2, sh))
        top = np.maximum(*top).reshape(points, points); i, j = np.unravel_index(top.argmax(), top.shape); return top[i, j] / 1e6, x[i] * self.a / 2e-3, x[j] * self.b / 2e-3


def table():
    import windows as W
    want = sorted({(*W.pane(p), t) for p in (*W.PICK.values(), ("garden", *W.C["others"]["garden, thinner outer pane, 3.2 mm"][1:])) for _, t in W.builds(p, 0) + W.builds(p, 1)})
    for a, b, t in want:
        p = Plate(a / 1e3, b / 1e3, t / 1e3)
        for q in PRESSURES:
            s, x, y = p.solve(q).stress(); yield dict(wide=a, high=b, thick=t, pa=f"{q:.1f}", mean_bulge_mm=f"{p.mean_bulge() * 1e3:.4f}", top_bulge_mm=f"{p.top_bulge() * 1e3:.3f}", mpa=f"{s:.3f}", x_mm=f"{x:.0f}", y_mm=f"{y:.0f}")
            if s > STOP_MPA: break


if __name__ == "__main__":
    rows = list(table())
    with open(Path(__file__).with_name("plate.csv"), "w", encoding="utf-8", newline="") as f: w = csv.DictWriter(f, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)
