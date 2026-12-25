# SPDX-License-Identifier: GPL-3.0-or-later
"""Small finite-element solver for sandwich panels that lie square to x, y and z, with steel beams and glue lines. N, mm, MPa.

Panels: 4-node rectangles with stretch (incompatible modes), bending and core shear (MITC4), 6 movements per node.
Beams: straight two-node beams without shear bending. Glue and bolts: springs between two points held by rigid arms.
Check with:  python sim/deck-shell/shell.py    (four cases with exact or handbook answers)
"""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla

AXES = {"xy": ((1, 0, 0), (0, 1, 0), (0, 0, 1)), "xz": ((1, 0, 0), (0, 0, 1), (0, -1, 0)), "yz": ((0, 1, 0), (0, 0, 1), (1, 0, 0))}      # local s, t and normal
GP = 1 / 3 ** .5
HOLD = .1          # how firmly neighbouring nodes' turning in the panel's own plane is held together, as a share of the skins' shear stiffness. It was 0.001 until 2026-12-25: the turnings swung to and fro from node to node, and strips of cells a few mm wide showed shear that was not there (up to 115 MPa)


class Panel:
    """Sandwich: skins t1 (at minus normal) and t2, core of depth c with shear modulus Gc. Skins are taken as one mean thickness for stretch-bending coupling (left out)."""
    def __init__(self, t1, t2, c, Gc, E=18000., nu=.13, G=3500.):
        q = E / (1 - nu * nu); self.Q = np.array([[q, nu * q, 0], [nu * q, q, 0], [0, 0, G]]); self.t1, self.t2, self.c, self.Gc = t1, t2, c, Gc; self.d = c + (t1 + t2) / 2
        self.A = self.Q * (t1 + t2); self.D = self.Q * (t1 * t2 / (t1 + t2)) * self.d ** 2; self.S = Gc * self.d ** 2 / c; self.key = (t1, t2, c, Gc, E, G)


def shape(s, t):
    S, T = np.array([-1, 1, 1, -1]), np.array([-1, -1, 1, 1]); return (1 + S * s) * (1 + T * t) / 4, S * (1 + T * t) / 4, T * (1 + S * s) / 4


def rect(a, b, p):
    """24 x 24 stiffness of an a by b rectangle in its own axes; and the matrices that give strains at the middle."""
    K = np.zeros((24, 24)); u, v, w, rs, rt, rn = (np.arange(4) * 6 + i for i in range(6)); J = a * b / 4; Kc = np.zeros((8, 4)); Kaa = np.zeros((4, 4)); m = np.r_[u, v]
    def Bm(s, t):
        _, ds, dt = shape(s, t); ds, dt = ds * 2 / a, dt * 2 / b; z = np.zeros(4); return np.array([np.r_[ds, z], np.r_[z, dt], np.r_[dt, ds]])
    def Bi(s, t): x, y = -2 * s * 2 / a, -2 * t * 2 / b; return np.array([[x, 0, 0, 0], [0, 0, 0, y], [0, y, x, 0]])          # bubbles 1-s2 and 1-t2 in u and v
    def Bb(s, t):
        _, ds, dt = shape(s, t); B = np.zeros((3, 24)); B[0, rt] = ds * 2 / a; B[1, rs] = -dt * 2 / b; B[2, rt] = dt * 2 / b; B[2, rs] = -ds * 2 / a; return B
    def gs(s, t):
        n, ds, _ = shape(s, t); B = np.zeros(24); B[w] = ds * 2 / a; B[rt] = n; return B
    def gt(s, t):
        n, _, dt = shape(s, t); B = np.zeros(24); B[w] = dt * 2 / b; B[rs] = -n; return B
    Bs = lambda s, t: np.array([(1 - t) / 2 * gs(0, -1) + (1 + t) / 2 * gs(0, 1), (1 - s) / 2 * gt(-1, 0) + (1 + s) / 2 * gt(1, 0)])
    Kmm = np.zeros((8, 8))
    for s in (-GP, GP):
        for t in (-GP, GP):
            B, I, C, S = Bm(s, t), Bi(s, t), Bb(s, t), Bs(s, t); Kmm += B.T @ p.A @ B * J; Kc += B.T @ p.A @ I * J; Kaa += I.T @ p.A @ I * J; K += C.T @ p.D @ C * J + S.T @ S * p.S * J
    back = -np.linalg.solve(Kaa, Kc.T); K[np.ix_(m, m)] += Kmm + Kc @ back
    _, ds, dt = shape(0, 0); g = np.zeros(24); g[v] = ds * 2 / a / 2; g[u] = -dt * 2 / b / 2; g[rn] = -.25; al = p.A[2, 2]; K += np.outer(g, g) * al * a * b          # in-plane turning of the nodes follows the panel
    h = np.zeros(24); h[rn] = [1, -1, 1, -1]; K += np.outer(h, h) * al * a * b * HOLD
    B0 = np.zeros((3, 24)); B0[:, m] = Bm(0, 0); return K, B0, Bb(0, 0), Bs(0, 0)


def turn(R, n): return np.kron(np.eye(n), np.asarray(R, float))


def beam(L, EA, EIy, EIz, GJ):
    """x along the beam. EIy bends it in its own z direction, EIz in y."""
    K = np.zeros((12, 12)); K[np.ix_([0, 6], [0, 6])] = EA / L * np.array([[1, -1], [-1, 1]]); K[np.ix_([3, 9], [3, 9])] = GJ / L * np.array([[1, -1], [-1, 1]])
    for EI, i, sg in ((EIz, [1, 5, 7, 11], 1), (EIy, [2, 4, 8, 10], -1)): K[np.ix_(i, i)] = EI / L ** 3 * np.array([[12, sg * 6 * L, -12, sg * 6 * L], [sg * 6 * L, 4 * L * L, -sg * 6 * L, 2 * L * L], [-12, -sg * 6 * L, 12, -sg * 6 * L], [sg * 6 * L, 2 * L * L, -sg * 6 * L, 4 * L * L]])
    return K


def arm(r):
    """Movement of a point at r from a node: u + turn x r."""
    x, y, z = r; return np.hstack([np.eye(3), np.array([[0, z, -y], [-z, 0, x], [y, -x, 0]])])


class Model:
    def __init__(self): self.xyz, self.index, self.el, self.bm, self.sp, self.ground, self.f = [], {}, [], [], [], [], {}
    def node(self, p, tag="shell"):
        k = (tag, *np.round(p, 2)); n = self.index.get(k)
        if n is None: n = self.index[k] = len(self.xyz); self.xyz.append(np.array(p, float))
        return n
    def panel(self, plane, at, S, T, prop, name):
        """S, T: grid lines along the two local directions. prop(s, t) gives the Panel at a point, or None for a hole."""
        ax = {"xy": (0, 1, 2), "xz": (0, 2, 1), "yz": (1, 2, 0)}[plane]
        def pt(s, t): p = [0, 0, 0]; p[ax[0]], p[ax[1]], p[ax[2]] = s, t, at; return p
        for i in range(len(S) - 1):
            for j in range(len(T) - 1):
                q = prop((S[i] + S[i + 1]) / 2, (T[j] + T[j + 1]) / 2)
                if q is not None: self.el.append((name, plane, [self.node(pt(*c)) for c in ((S[i], T[j]), (S[i + 1], T[j]), (S[i + 1], T[j + 1]), (S[i], T[j + 1]))], S[i + 1] - S[i], T[j + 1] - T[j], q))
    def beam(self, n1, n2, sec, up, name): self.bm.append((n1, n2, sec, up, name))          # sec: EA, EIstrong, EIweak, GJ, Wstrong, Wweak, area; up: direction of the section's depth
    def spring(self, n1, r1, n2, r2, k, name): self.sp.append((n1, r1, n2, r2, np.asarray(k, float), name))
    def hold(self, n, r, k, move=(0, 0, 0), name="ground"): self.ground.append((n, r, np.asarray(k, float), np.asarray(move, float), name))
    def push(self, f, n, F, r=(0, 0, 0)): f[6 * n:6 * n + 6] += arm(r).T @ np.asarray(F, float)
    def frame(self, n1, n2, up):
        x = self.xyz[n2] - self.xyz[n1]; L = np.linalg.norm(x); x = x / L; y = np.cross(up, x); y /= np.linalg.norm(y); return L, np.array([x, y, np.cross(x, y)])
    def assemble(self):
        N = 6 * len(self.xyz); I, J, V = [], [], []; cache = {}; self.rec = []
        def add(d, K): d = np.asarray(d); I.append(np.repeat(d, len(d))); J.append(np.tile(d, len(d))); V.append(K.ravel())
        dof = lambda ns: np.concatenate([np.arange(6 * n, 6 * n + 6) for n in ns])
        for name, plane, n, a, b, q in self.el:
            k = (plane, round(a, 4), round(b, 4), q.key)
            if k not in cache: K, *B = rect(a, b, q); T = turn(AXES[plane], 8); cache[k] = (T.T @ K @ T, [x @ T for x in B])
            add(dof(n), cache[k][0]); self.rec.append(cache[k][1])
        for n1, n2, s, up, _ in self.bm: L, R = self.frame(n1, n2, up); T = turn(R, 4); add(dof([n1, n2]), T.T @ beam(L, s["EA"], s["EIs"], s["EIw"], s["GJ"]) @ T)
        for n1, r1, n2, r2, k, _ in self.sp: B = np.hstack([arm(r1), -arm(r2)]); add(dof([n1, n2]), B.T * k @ B)
        for n, r, k, _, _ in self.ground: B = arm(r); add(dof([n]), B.T * k @ B)
        self.K = sp.csc_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))), (N, N)); return self.factor()
    def factor(self): self.lu = sla.splu(self.K, permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.0, options=dict(SymmetricMode=True)); return self
    def change(self, new):
        """new: {number of a spring: its new stiffness in x, y, z}. The same matrix as a full assembly, without building all panels again."""
        N = 6 * len(self.xyz); I, J, V = [np.zeros(0, int)], [np.zeros(0, int)], [np.zeros(0)]
        for i, k in new.items():
            n1, r1, n2, r2, old, _ = self.sp[i]; B = np.hstack([arm(r1), -arm(r2)]); d = np.r_[np.arange(6 * n1, 6 * n1 + 6), np.arange(6 * n2, 6 * n2 + 6)]; I.append(np.repeat(d, 12)); J.append(np.tile(d, 12)); V.append((B.T * (np.asarray(k, float) - old) @ B).ravel()); old[:] = k
        self.K = (self.K + sp.csc_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))), (N, N))).tocsc(); return self.factor()
    def solve(self, f, lift=None):
        """lift: {name of a ground spring: movement of the ground}."""
        f = f.copy()
        for n, r, k, m, name in self.ground:
            if lift and name in lift: f[6 * n:6 * n + 6] += arm(r).T @ (k * np.asarray(lift[name], float))
        u = self.lu.solve(f); u += self.lu.solve(f - self.K @ u); return u
    def forces(self, u):
        """Per panel element: skin stresses (2 x s, t, shear), core shear, membrane force and moment per mm."""
        U = u.reshape(-1, 6); out = np.zeros((len(self.el), 14))
        for e, ((_, _, n, _, _, q), (Bm, Bb, Bs)) in enumerate(zip(self.el, self.rec)):
            x = U[n].ravel(); em, kb, g = Bm @ x, Bb @ x, Bs @ x; z2 = q.d * q.t1 / (q.t1 + q.t2); z1 = z2 - q.d; out[e] = np.r_[q.Q @ (em + z1 * kb), q.Q @ (em + z2 * kb), q.S * g / q.d, q.A @ em, q.D @ kb]
        return out
    def beams(self, u):
        U = u.reshape(-1, 6); out = []
        for n1, n2, s, up, name in self.bm: L, R = self.frame(n1, n2, up); T = turn(R, 4); out.append((name, n1, n2, beam(L, s["EA"], s["EIs"], s["EIw"], s["GJ"]) @ T @ np.r_[U[n1], U[n2]]))
        return out
    def slips(self, u):
        U = u.reshape(-1, 6); return [(name, n1, k * (arm(r1) @ U[n1] - arm(r2) @ U[n2])) for n1, r1, n2, r2, k, name in self.sp]
    def reactions(self, u, lift=None):
        U = u.reshape(-1, 6); return [(name, self.xyz[n] + r, k * (np.asarray((lift or {}).get(name, m), float) - arm(r) @ U[n])) for n, r, k, m, name in self.ground]


def checks():
    out = {}; q = Panel(1., 1., 135., 6.4); G = np.linspace(0, 1000, 21)
    # 1 square plate on four edges under even pressure: sandwich series
    m = Model(); m.panel("xy", 0, G, G, lambda s, t: q, "p"); f = np.zeros(6 * len(m.xyz))
    for i, x in enumerate(m.xyz):
        e = (x[0] in (0, 1000)) + (x[1] in (0, 1000)); f[6 * i + 2] += 1e-3 * 2500 / 2 ** e
        if e: m.hold(i, (0, 0, 0), (0, 0, 1e7))
        for z in (-100, 100): m.hold(i, (0, 0, z), (1e6 * (x[1] in (0, 1000)), 1e6 * (x[0] in (0, 1000)), 0))      # edges do not turn along themselves, as the series assumes
    m.assemble(); u = m.solve(f); mid = [i for i, x in enumerate(m.xyz) if tuple(x) == (500, 500, 0)][0]
    D11, D12, D66 = q.D[0, 0], q.D[0, 1], q.D[2, 2]; w = 0
    for a in range(1, 40, 2):
        for b in range(1, 40, 2):
            al, be = a * np.pi / 1000, b * np.pi / 1000; Kq = np.array([[q.S * (al ** 2 + be ** 2), q.S * al, q.S * be], [q.S * al, D11 * al ** 2 + D66 * be ** 2 + q.S, (D12 + D66) * al * be], [q.S * be, (D12 + D66) * al * be, D11 * be ** 2 + D66 * al ** 2 + q.S]])
            w += np.linalg.solve(Kq, [16e-3 / np.pi ** 2 / a / b, 0, 0])[0] * np.sin(a * np.pi / 2) * np.sin(b * np.pi / 2)
    out["plate under pressure, mm"] = (u[6 * mid + 2], w)
    # 2 wall as a deep cantilever loaded at its end, in its own plane
    m = Model(); X, Z = np.linspace(0, 2400, 41), np.linspace(0, 600, 11); m.panel("xz", 0, X, Z, lambda s, t: q, "w"); f = np.zeros(6 * len(m.xyz))
    for i, x in enumerate(m.xyz):
        if x[0] == 0: m.hold(i, (0, 0, 0), (1e8, 1e8, 1e8 if x[2] == 300 else 0))
        if x[0] == 2400: f[6 * i + 2] = 1000 / 10 / (2 if x[2] in (0, 600) else 1)
    m.assemble(); u = m.solve(f); e = [i for i, x in enumerate(m.xyz) if tuple(x) == (2400, 0, 300)][0]; I = 2 * 600 ** 3 / 12; out["deep wall bent in its plane, mm"] = (u[6 * e + 2], 1000 * 2400 ** 3 / 3 / 18000 / I + 1.2 * 1000 * 2400 / 3500 / 1200)
    # 3 closed square tube of four panels in torsion: Bredt
    m = Model(); q = Panel(1., 1., 10., 6.4); s = np.linspace(0, 1000, 11); X = np.linspace(0, 4000, 41)
    for z in (0, 1000): m.panel("xy", z, X, s, lambda a, b: q, "t")
    for y in (0, 1000): m.panel("xz", y, X, s, lambda a, b: q, "t")
    for x in (0, 4000): m.panel("yz", x, s, s, lambda a, b: q, "end")
    f = np.zeros(6 * len(m.xyz)); T = 1e6; c = {tuple(p): i for i, p in enumerate(m.xyz)}
    for i, x in enumerate(m.xyz):
        if x[0] == 0: m.hold(i, (0, 0, 0), (0, 1e7, 1e7))
    m.hold(c[0, 0, 0], (0, 0, 0), (1e7, 0, 0)); P = T / 2000
    for y, z, Fy, Fz in ((0, 0, P / 1, -P / 1), (1000, 0, P, P), (1000, 1000, -P, P), (0, 1000, -P, -P)): f[6 * c[4000, y, z] + 1] += Fy / 2; f[6 * c[4000, y, z] + 2] += Fz / 2
    m.assemble(); u = m.solve(f); tw = lambda x: (u[6 * c[x, 1000, 500] + 2] - u[6 * c[x, 0, 500] + 2]) / 1000; T_ = 4 * P / 2 * 500 * 2; J = 4 * 1e12 / (4000 / 2.0); out["twist of a closed tube, mrad"] = ((tw(3000) - tw(1000)) * 1e3, T_ * 2000 / 3500 / J * 1e3)
    # 4 steel beam cantilever, both ways, through a glue spring at its foot
    m = Model(); ns = [m.node((0, 0, 100. * i), "b") for i in range(11)]; sec = dict(EA=1e9, EIs=2e12, EIw=1e12, GJ=1e12)
    for a, b in zip(ns, ns[1:]): m.beam(a, b, sec, (1, 0, 0), "b")
    for r in ((100, 0, 0), (-100, 0, 0), (0, 100, 0)): m.hold(ns[0], r, (1e9, 1e9, 1e9))
    m.assemble(); f = np.zeros(6 * 11); f[60] = f[61] = 1000; u = m.solve(f); out["steel beam, strong way, mm"] = (u[60], 1e12 / 3 / 2e12); out["steel beam, weak way, mm"] = (u[61], 1e12 / 3 / 1e12)
    return out


if __name__ == "__main__":
    for k, (a, b) in checks().items(): print(f"{k}: model {a:.4f}, hand {b:.4f}, {100 * (a / b - 1):+.1f}%")
