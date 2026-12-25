# SPDX-License-Identifier: GPL-3.0-or-later
"""Garden front with all road loads at the same moment: a small space frame of two posts and two beams.   python interior/front/combined.py
Straight elastic members on their centre lines, masses in points. Not a CAD stress model, nothing built. Writes combined.json and combined.txt."""
import itertools
import json
from pathlib import Path

import numpy as np

import front as F

HERE = Path(__file__).resolve().parent
C, K = F.C, F.C["combined"]
G, E = F.G, F.E
SHEAR = E / 2.66
PARTS = 8      # pieces per beam and per stretch of post


def section(q, hole):
    """Area, I, torsion constant, Z less two bolt holes, enclosed area of a square tube."""
    a, t = q["a"], q["t"]
    i = F.box(a, a, t)[0]
    net = i - 2 * hole * t * ((a - t) / 2) ** 2
    return dict(A=a * a - (a - 2 * t) ** 2, I=i, J=(a - t) ** 3 * t, Z=2 * net / a, enclosed=(a - t) ** 2, t=t)


def stiffness(p, q, s):
    """12 x 12 of one member in house axes, and the turn from house to member axes."""
    d = q - p; L = np.linalg.norm(d); x = d / L
    y = np.array([0., 1, 0]); z = np.cross(x, y); R = np.array([x, y, z]); T = np.kron(np.eye(4), R)
    k = np.zeros((12, 12)); ea, gj, ei = E * s["A"] / L, SHEAR * s["J"] / L, E * s["I"]
    for i, v in ((0, ea), (3, gj)):
        k[i, i] = k[i + 6, i + 6] = v; k[i, i + 6] = k[i + 6, i] = -v
    for u, r, g in ((1, 5, 1), (2, 4, -1)):
        n = [u, r, u + 6, r + 6]
        k[np.ix_(n, n)] += ei / L ** 3 * np.array([[12, 6 * L * g, -12, 6 * L * g], [6 * L * g, 4 * L * L, -6 * L * g, 2 * L * L], [-12, -6 * L * g, 12, -6 * L * g], [6 * L * g, 2 * L * L, -6 * L * g, 4 * L * L]])
    return k, T


class Front:
    """The frame. joint: turning stiffness of the corners in Nmm per rad; ends: posts' ends 'hinged' or 'held'; foot: middle foot in place. lost: number of a post's end that no longer holds sideways."""

    def __init__(self, post, joint, ends, foot, lost=None):
        p, hole = C["place"], K["hole"]
        self.post, self.beam = section(post, hole), section(C["beam"], hole)
        half = C["tube"]["a"] / 2
        xs, y = [p["x"][0] + half, p["x"][1] - half], (p["y"][0] + p["y"][1]) / 2
        zs = [0, p["beams_z"][0] + half, p["beams_z"][1] + half, p["ceiling"]]
        self.at, self.members, self.corners = [], [], []
        new = lambda *c: (self.at.append(np.array(c, float)), len(self.at) - 1)[1]
        def line(a, b, s, first=None, last=None):
            pts = [np.array(a) + (np.array(b) - np.array(a)) * i / PARTS for i in range(PARTS + 1)]
            n = [first if i == 0 and first is not None else new(*c) for i, c in enumerate(pts)]
            self.members += [(i, j, s) for i, j in zip(n, n[1:])]
            return n
        self.posts, self.beams = [], []
        for x in xs:
            n = [new(x, y, 0)]
            for a, b in zip(zs, zs[1:]):
                n += line((x, y, a), (x, y, b), self.post, first=n[-1])[1:]
            self.posts.append(n)
        for i, z in enumerate(zs[1:3], 1):
            n = line((xs[0], y, z), (xs[1], y, z), self.beam); self.beams.append(n)
            self.corners += [(self.posts[0][i * PARTS], n[0]), (self.posts[1][i * PARTS], n[-1])]
        N = 6 * len(self.at); self.k = np.zeros((N, N)); self.el = []
        for i, j, s in self.members:
            k, T = stiffness(self.at[i], self.at[j], s); d = [*range(6 * i, 6 * i + 6), *range(6 * j, 6 * j + 6)]
            self.k[np.ix_(d, d)] += T.T @ k @ T; self.el.append((d, k, T, s))
        self.spring = np.array([1e6] * 3 + [1e10, joint, joint])      # turning about the beam's own axis is always held by the plates on both faces
        for a, b in self.corners:
            for i, v in enumerate(self.spring):
                m, n = 6 * a + i, 6 * b + i
                self.k[m, m] += v; self.k[n, n] += v; self.k[m, n] -= v; self.k[n, m] -= v
        self.fixed, self.top = [], []
        for n in self.posts:
            self.fixed += [6 * n[0] + i for i in (0, 1, 2, 5)] + [6 * n[-1] + i for i in (0, 1)]
            self.top += [6 * n[-1] + i for i in (0, 1)]
            if ends == "held": self.fixed += [6 * m + i for m in (n[0], n[-1]) for i in (3, 4)]
        if foot: self.fixed.append(6 * self.beams[0][PARTS // 2] + 2)
        if lost is not None:
            n = [n[i] for n in self.posts for i in (0, -1)][lost]; self.fixed = [i for i in self.fixed if i not in (6 * n, 6 * n + 1)]; self.top = [i for i in self.top if i not in (6 * n, 6 * n + 1)]
        self.free = [i for i in range(N) if i not in set(self.fixed)]
        self.inv = np.linalg.inv(self.k[np.ix_(self.free, self.free)])
        self.masses(post)

    def masses(self, post):
        """List of (node, kg, how far its middle lies from the node in x, y, z)."""
        r = {q[0]: q[1] * q[2] for q in F.parts(C["chosen"])}; more = 1 + C["spare"]; m = self.m = []
        def spread(nodes, kg, off=(0, 0, 0), extra=more):
            w = np.ones(len(nodes)); w[0] = w[-1] = .5
            m.extend((n, kg * extra * v / w.sum(), np.array(off, float)) for n, v in zip(nodes, w))
        low, high = self.beams; leaf = r["sliding leaf before the trays"]; up = C["leaves"]; o = r
        rise = F.sizes()["leaf"][1] / 2 + C["tube"]["a"] / 2
        self.leaf = (low, high, leaf * more, rise)
        spread(low, F.sizes()["span"] / 1000 * C["beam"]["kg_m"]); spread(high, F.sizes()["span"] / 1000 * C["beam"]["kg_m"])
        spread(low, o["covers before the tanks"] + o["turn catches of the covers"], (0, 0, -C["skirt"]["z"][1] / 2)); spread(low, o["double track, lower, 1.9 m"] + 6 * .08)
        spread(high, o["double track, upper, 32 mm deep"] + o["trough brackets"])
        for name, kg in C["hangs_on_upper_beam"].items(): spread(high, kg, K["offset"][name])
        for n, end in zip(self.posts, ("sheet at the entry end", "fixed pane at the rear end")):
            spread(n, C["place"]["ceiling"] / 1000 * post["kg_m"])
            wide = C["place"]["ends"]["entry" if "entry" in end else "rear"]
            spread(n[PARTS:], o[end], (0, sum(wide) / 2 - sum(C["place"]["y"]) / 2, 0))
        for a, _ in self.corners: m.append((a, 2 * .16 * more, np.zeros(3)))

    def loads(self, g):
        f = np.zeros(6 * len(self.at)); g = np.array(g, float) * G
        def put(n, kg, off, a=g):
            f[6 * n:6 * n + 3] += kg * a; f[6 * n + 3:6 * n + 6] += np.cross(off, kg * a)
        for n, kg, off in self.m: put(n, kg, off)
        low, high, kg, rise = self.leaf; w = np.ones(PARTS + 1); w[0] = w[-1] = .5; w /= w.sum()
        for a, b, v in zip(low, high, w):      # a leaf stands on the lower beam; sideways both tracks share it
            put(a, kg * v, np.array([0, 0, rise]), g * [1, 0, 1]); put(a, kg * v / 2, np.zeros(3), g * [0, 1, 0]); put(b, kg * v / 2, np.zeros(3), g * [0, 1, 0])
        return f

    def solve(self, g, lean=(0, 0)):
        f, u = self.loads(g), np.zeros(6 * len(self.at))
        for d in self.top: u[d] = lean[d % 6]
        u[self.free] = self.inv @ (f[self.free] - self.k[np.ix_(self.free, self.fixed)] @ u[self.fixed])
        out = {"post": 0., "beam": 0.}
        for (d, k, T, s), (i, j, _) in zip(self.el, self.members):
            q = np.abs(k @ T @ u[d]).reshape(2, 6)
            for n in q:
                bend = n[0] / s["A"] + (n[4] + n[5]) / s["Z"]; twist = n[3] / (2 * s["enclosed"] * s["t"]) + 2 * np.hypot(n[1], n[2]) / s["A"]
                name = "post" if s is self.post else "beam"; out[name] = max(out[name], float(np.hypot(bend, 3 ** .5 * twist)))
        bolt = 0.
        for a, b in self.corners:
            fx, fy, fz, mx, my, mz = np.abs(self.spring * (u[6 * b:6 * b + 6] - u[6 * a:6 * a + 6]))
            wide = C["tube"]["a"]      # two plates, two bolts in each member; the plates take the other turns as a pair
            bolt = max(bolt, np.hypot(fx / 4 + mz / wide / 2, fz / 4 + my / K["bolts_apart"] / 2 + mx / wide / 2) + fy / 4)
        r = self.k @ u - f; ends = [n[i] for n in self.posts for i in (0, -1)]
        out.update(bolt_n=float(bolt), sideways_floor_n=float(max(np.hypot(r[6 * n], r[6 * n + 1]) for n in ends[::2])), sideways_ceiling_n=float(max(np.hypot(r[6 * n], r[6 * n + 1]) for n in ends[1::2])), up_n=float(max(abs(r[6 * n + 2]) for n in ends[::2])), turn_nm=float(max(np.hypot(r[6 * n + 3], r[6 * n + 4]) for n in ends) / 1000))
        near, far = K["floor_bolts"]      # the post stands beside both bolts of its plate, so pulling up pries at the nearer one
        out["floor_bolt_n"] = max(max(0., -float(r[6 * n + 2])) * far / (far - near) + abs(float(r[6 * n + 4])) / (far - near) + abs(float(r[6 * n + 3])) / K["plate_half"] / 2 for n in ends[::2])
        out["moves_mm"] = float(np.abs(u.reshape(-1, 6)[:, :3]).max()); self.u, self.r, self.f = u, r, f
        return out

    def swings(self):
        """Slowest own frequencies in Hz."""
        m = np.zeros((len(self.k),) * 2)
        def add(n, kg, off, use=(1, 1, 1)):
            o = np.array([[0, off[2], -off[1]], [-off[2], 0, off[0]], [off[1], -off[0], 0]]); b = np.diag(use) @ np.hstack([np.eye(3), o]); d = slice(6 * n, 6 * n + 6); m[d, d] += kg * b.T @ b / 1000      # N, mm, tonnes
        for n, kg, off in self.m: add(n, kg, off)
        low, high, kg, rise = self.leaf
        for a, b in zip(low, high): v = kg / len(low); add(a, v, (0, 0, rise), (1, 0, 1)); add(a, v / 2, (0, 0, 0), (0, 1, 0)); add(b, v / 2, (0, 0, 0), (0, 1, 0))
        w = np.linalg.eigvals(self.inv @ m[np.ix_(self.free, self.free)]).real
        return [round(float(1 / (2 * np.pi * v ** .5)), 1) for v in sorted(w)[::-1][:3]]


def worst(post, damaged=False):
    """Highest value of every kind over all directions, corners, ends, the foot and the leaning house, each with its case.
    damaged: one end of one post has lost its sideways hold. Loose corners would then let the frame fall over, so only firm ones are run."""
    g, best, slow = C["load"], {}, 1e9
    signs = list(itertools.product((1, -1), repeat=3)); d = K["house_leans"]
    corners = [j for j in K["corner_stiffness"] if float(j) >= 1e8] if damaged else K["corner_stiffness"]
    for joint, ends, foot, lost in itertools.product(corners, ("hinged", "held"), (True, False), range(4) if damaged else (None,)):
        frame = Front(post, float(joint), ends, foot, lost); slow = min(slow, frame.swings()[0])
        for (a, b, c), lean in itertools.product(signs, itertools.product((d, -d), repeat=2)):
            case = f"corner {float(joint):.0e}, ends {ends}, foot {'in' if foot else 'out'}{'' if lost is None else f', end {lost} lost'}, x {a * g['forward']} y {b * g['sideways']} z {c * g['up_down']} g, house leans {lean}"
            for n, v in frame.solve((a * g["forward"], b * g["sideways"], c * g["up_down"]), lean).items():
                if v > best.get(n, (0,))[0]: best[n] = (v, case)
    t = min(post["t"], C["beam"]["t"]); y = post["yield"]
    res = {n: dict(value=round(v, 1), case=c) for n, (v, c) in best.items()}
    res["reserve"] = {"post": round(y / best["post"][0], 2), "beam": round(y / best["beam"][0], 2), "tube wall at a bolt": round(K["bearing_yield"] / (best["bolt_n"][0] / K["bolt"] / t), 2)}
    res["slowest_swing_hz"] = slow
    return res


def main():
    res = {n: worst(C["tube"] | q) for n, q in K["posts"].items()}
    res["as chosen, one end of a post without hold"] = worst(C["tube"], damaged=True)
    lines = []
    for n, r in res.items():
        lines += [n, f"   times to yield: {r['reserve']}, slowest swing {r['slowest_swing_hz']} Hz"] + [f"   {k}: {v['value']}   ({v['case']})" for k, v in r.items() if isinstance(v, dict) and "case" in v]
    (HERE / "combined.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
    (HERE / "combined.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return res


if __name__ == "__main__":
    main()
