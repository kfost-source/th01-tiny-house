# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Helpers for the concept truck. Points are given as (f, y, z): f forward of the rear axle, y from the middle line, z over the road; they are drawn in the house's axes: X to the rear from the hitch ball."""
import math
from build123d import *
import numpy as np
from scipy.interpolate import PchipInterpolator
BALL = 50.0                                 # f of the ball on the road, r1t.yaml
P = lambda f, y, z: Vector(BALL - f, y, z)
curve = lambda pts: PchipInterpolator(*zip(*sorted(pts)))
step = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))


def one(s):
    """The largest solid of a result, clean."""
    v = s.solids(); assert v, "nothing left"; return max(v, key=lambda q: q.volume)


def sheet(fn, us, vs):
    """Smooth face through a grid of points: one cubic spline each way, the same knots for X, Y and Z."""
    from scipy.interpolate import RectBivariateSpline
    from nanocct.Geom import Geom_BSplineSurface
    from nanocct.NCollection import NCollection_Array2, NCollection_Array1
    from nanocct.BRepBuilderAPI import BRepBuilderAPI_MakeFace
    from nanocct.gp import gp_Pnt
    G = np.array([[tuple(fn(float(u), float(v))) for v in vs] for u in us]); S = [RectBivariateSpline(us, vs, G[..., k], s=0) for k in range(3)]; n, m = len(us), len(vs); C = np.stack([q.get_coeffs().reshape(n, m) for q in S], -1)
    pole = NCollection_Array2[gp_Pnt](1, n, 1, m); [pole.SetValue(i + 1, j + 1, gp_Pnt(*map(float, C[i, j]))) for i in range(n) for j in range(m)]
    def knots(t):
        k, c = np.unique(t, return_counts=True); K = NCollection_Array1[float](1, len(k)); M = NCollection_Array1[int](1, len(k)); [(K.SetValue(i + 1, float(a)), M.SetValue(i + 1, int(b))) for i, (a, b) in enumerate(zip(k, c))]; return K, M
    (ku, mu), (kv, mv) = (knots(t) for t in S[0].get_knots()); return Face(BRepBuilderAPI_MakeFace(Geom_BSplineSurface(pole, ku, kv, mu, mv, 3, 3), 1e-6).Face())


def push(face, d):
    q = Solid.extrude(face, Vector(*d)); return Solid(q.wrapped.Reversed()) if q.volume < 0 else q


def common(*s):
    r = s[0]
    for q in s[1:]: r = r & q
    return one(r)


def box(f, y, z, r=0, axis=None):
    b = Pos(BALL - (f[0] + f[1]) / 2, (y[0] + y[1]) / 2, (z[0] + z[1]) / 2) * Box(abs(f[1] - f[0]), abs(y[1] - y[0]), abs(z[1] - z[0]))
    if r: b = fillet(b.edges() if axis is None else b.edges().filter_by(axis), r)
    return b


def closed(pts, r=0):
    """Closed outline in 2D as a face on a plane; r rounds the corners (one number or one per corner)."""
    f = make_face(Polyline(*pts, close=True))
    if np.ndim(r) or r:
        rs = r if np.ndim(r) else [r] * len(pts)
        for p, q in zip(pts, rs):
            if q: f = fillet(min(f.vertices(), key=lambda v: (v.X - p[0]) ** 2 + (v.Y - p[1]) ** 2), q)
    return f


def side(face, y0, y1):
    """Outline drawn as (f, z), pulled from y0 to y1."""
    pl = Plane(origin=(BALL, y0, 0), x_dir=(-1, 0, 0), z_dir=(0, 1, 0)); return extrude(pl * face, y1 - y0)


def front(face, f0, f1):
    """Outline drawn as (y, z), pulled along f."""
    pl = Plane(origin=(BALL - f1, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)); return extrude(pl * face, f1 - f0)


def above(face, z0, z1):
    """Outline drawn as (f, y), pulled upward."""
    pl = Plane(origin=(BALL, 0, z0), x_dir=(-1, 0, 0), z_dir=(0, 0, -1)); return extrude(pl * face, -(z1 - z0))


def rod(a, b, r):
    a, b = P(*a), P(*b); d = b - a; return Plane(origin=a, z_dir=d) * Cylinder(r, d.length, align=(Align.CENTER, Align.CENTER, Align.MIN))


def flip(s): return s.mirror(Plane.XZ)
def soft(s, edges, *radii):
    """Round what can be rounded, with the first radius that works."""
    for r in radii:
        try:
            q = fillet(edges, r)
            if q.is_valid and len(q.solids()) == 1: return q
        except Exception: pass
    return s
