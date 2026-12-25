# SPDX-License-Identifier: GPL-3.0-or-later
"""Garden front with all road loads at the same moment: a small space frame of two posts, two beams and the rail over them.   python interior/front/combined.py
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
CASES = ("x", "y", "z", "lean x", "lean y", "heat", "foot")      # three road loads, then forced movements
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
    """The frame. joint: turning stiffness of the corners in Nmm per rad; angle: N per mm of a foot angle at its bolt; foot: middle foot in place.
    lost: ("bolt", post, side) a floor bolt that is gone, ("ceiling", post) a post's head that no longer holds sideways."""

    def __init__(self, post, joint, angle, foot, lost=None):
        p, hole = C["place"], K["hole"]
        self.post, self.beam = section(post, hole), section(C["beam"], hole)
        half = C["tube"]["a"] / 2
        xs, y = [p["x"][0] + half, p["x"][1] - half], (p["y"][0] + p["y"][1]) / 2
        rail = C["head_rail"]; zs = [0, p["beams_z"][0] + half, p["beams_z"][1] + half, rail["z"] + rail["a"] / 2, p["ceiling"]]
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
            for a, b in zip(zs, zs[1:] if x == xs[0] else zs[1:-1]):      # the rear post ends under the rail
                n += line((x, y, a), (x, y, b), self.post, first=n[-1])[1:]
            self.posts.append(n)
        for i, z in enumerate(zs[1:3], 1):
            n = line((xs[0], y, z), (xs[1], y, z), self.beam); self.beams.append(n)
            self.corners += [(self.posts[0][i * PARTS], n[0]), (self.posts[1][i * PARTS], n[-1])]
        over = line((xs[0], y, zs[3]), (xs[1], y, zs[3]), section(rail, hole)); over += line((xs[1], y, zs[3]), (rail["to"], y, zs[3]), self.members[-1][2], first=over[-1])[1:]      # one piece over the rear post
        self.corners += [(self.posts[0][3 * PARTS], over[0]), (self.posts[1][3 * PARTS], over[PARTS])]
        self.rail, self.heads = over, [self.posts[0][-1], over[-1]]      # what the ceiling holds
        self.middle = self.beams[0][round((p["middle_foot"] - xs[0]) / (xs[1] - xs[0]) * PARTS)]
        N = 6 * len(self.at); self.k = np.zeros((N, N)); self.el = []
        for i, j, s in self.members:
            k, T = stiffness(self.at[i], self.at[j], s); d = [*range(6 * i, 6 * i + 6), *range(6 * j, 6 * j + 6)]
            self.k[np.ix_(d, d)] += T.T @ k @ T; self.el.append((d, k, T, s))
        self.spring = np.array([1e6] * 3 + [1e10, joint, joint])      # turning about the beam's own axis is always held by the plates on both faces
        for a, b in self.corners:
            for i, v in enumerate(self.spring):
                m, n = 6 * a + i, 6 * b + i
                self.k[m, m] += v; self.k[n, n] += v; self.k[m, n] -= v; self.k[n, m] -= v
        self.fixed, self.moves = [], np.zeros((len(CASES), N)); self.bolts, self.bolt_post = [], []
        for i, n in enumerate(self.posts):
            self.fixed += [6 * n[0] + d for d in (0, 1, 5)]
            top = self.heads[i]; holds = (0, 1) if i == 0 or lost == ("ceiling", 0) else (1,)      # the rail's far end may slide 4 mm along the house, else heat would push 30 kN; at the end of that play it holds, if the front head is gone
            if lost != ("ceiling", i): self.fixed += [6 * top + d for d in holds]
            for d, case in ((0, "lean x"), (1, "lean y")):
                if d in holds: self.moves[CASES.index(case), 6 * top + d] = K["house_leans"] + (K["end_play"] if i and d == 0 else 0)
            if i: self.moves[CASES.index("heat"), [6 * n[0]] + [6 * top] * (0 in holds)] = K["heat_moves"]
            for side in (-1, 1):      # an angle on each side of the post holds it down; its bolt line lies along the house, so the foot can tilt across it
                if lost == ("bolt", i, side): continue
                arm = np.zeros(N); arm[6 * n[0] + 2], arm[6 * n[0] + 4] = 1, -side * K["floor_bolt"]      # how far the post's foot rises at the bolt
                self.k += angle * np.outer(arm, arm); self.bolts.append(angle * arm); self.bolt_post.append(i)
        if foot: self.fixed.append(6 * self.middle + 2); self.moves[CASES.index("foot"), self.fixed[-1]] = K["foot_moves"]
        self.free = [i for i in range(N) if i not in set(self.fixed)]
        self.inv = np.linalg.inv(self.k[np.ix_(self.free, self.free)])
        self.masses(post); self.foot = foot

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
        spread(low, o["covers before the tanks"] + o["turn catches of the covers"], (0, 0, -C["skirt"]["z"][1] / 2)); spread(low, o["double track, lower, 1.6 m"] + 6 * .08)
        spread(high, o["double track, upper, 37 mm deep"])
        for name, kg in C["hangs_on_upper_beam"].items(): spread(high, kg, K["offset"][name])
        for n, end in zip(self.posts, ("sheet at the entry end", "sheet at the rear end")):
            spread(n, C["place"]["ceiling"] / 1000 * post["kg_m"])
            wide = C["place"]["ends"]["entry" if "entry" in end else "rear"]
            spread(n[PARTS:], o[end], (0, sum(wide) / 2 - sum(C["place"]["y"]) / 2, 0))
        spread(self.rail, o["rail over the leaves, on to the ceiling behind the skylight"])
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

    def answers(self):
        """Movement and support force for each single case, one row a case."""
        f = np.array([self.loads(np.eye(3)[c] * C["load"][n]) if c < 3 else np.zeros(len(self.k)) for c, n in enumerate(("forward", "sideways", "up_down", *CASES[3:]))])
        u = np.zeros_like(f); u[:, self.fixed] = self.moves[:, self.fixed]
        u[:, self.free] = (f[:, self.free] - u[:, self.fixed] @ self.k[np.ix_(self.fixed, self.free)]) @ self.inv
        return u, u @ self.k - f, f

    def solve(self, mix):
        """Peaks for rows of signs, one column a case. Everything is linear, so single answers are added."""
        mix = np.atleast_2d(mix); u, r, _ = self.answers(); u, r = mix @ u, mix @ r
        out = {"post": 0, "beam": 0}
        for d, k, T, s in self.el:
            q = np.abs(u[:, d] @ (k @ T).T).reshape(len(u), 2, 6)
            bend = q[..., 0] / s["A"] + (q[..., 4] + q[..., 5]) / s["Z"]; twist = q[..., 3] / (2 * s["enclosed"] * s["t"]) + 2 * np.hypot(q[..., 1], q[..., 2]) / s["A"]
            name = "post" if s is self.post else "beam"; out[name] = np.maximum(out[name], np.hypot(bend, 3 ** .5 * twist).max(axis=1))
        q = np.abs(np.array([(u[:, 6 * b:6 * b + 6] - u[:, 6 * a:6 * a + 6]) * self.spring for a, b in self.corners])); wide = C["tube"]["a"]
        fx, fy, fz, mx, my, mz = np.moveaxis(q, 2, 0)      # two plates, two bolts in each member; the plates take the other turns as a pair
        out["bolt_n"] = (np.hypot(fx / 4 + mz / wide / 2, fz / 4 + my / K["bolts_apart"] / 2 + mx / wide / 2) + fy / 4).max(axis=0)
        out["floor_bolt_pull_n"] = np.max([u @ b for b in self.bolts], axis=0)
        for i, n in enumerate(("front", "rear")): out[f"{n}_post_pull_n"] = sum(u @ b for b, a in zip(self.bolts, self.bolt_post) if a == i)      # both bolts of a post at the same moment, up less down
        side = lambda n: np.hypot(r[:, 6 * n], r[:, 6 * n + 1])
        out["floor_sideways_n"], out["ceiling_sideways_n"] = (np.max([side(n) for n in m], axis=0) for m in ([q[0] for q in self.posts], self.heads))
        if self.foot: out["middle_foot_n"] = np.abs(r[:, 6 * self.middle + 2])
        v = u.reshape(len(u), -1, 6)
        out["moves_mm"] = np.abs(v[:, :, :3]).max(axis=(1, 2))
        out["gap_closes_mm"] = (v[:, self.beams[0], 2] - v[:, self.beams[1], 2]).max(axis=1)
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


def worst(post, lost=(None,)):
    """Highest value of every kind over all signs, corners, foot angles and the middle foot, each with its case."""
    best, slow = {}, 1e9; signs = np.array(list(itertools.product((1, -1), repeat=len(CASES))))
    for joint, angle, foot, gone in itertools.product(K["corner_stiffness"], K["angle_stiffness"], (True, False), lost):
        frame = Front(post, float(joint), float(angle), foot, gone); slow = min(slow, frame.swings()[0])
        got = frame.solve(signs); got["angle_leg_n"] = got["floor_bolt_pull_n"] * (.5 if angle > 3e4 else 1)      # a leg clamped at both ends bends half as much as one that can tilt at the bolt
        for n, v in got.items():
            i = int(np.argmax(v))
            if v[i] > best.get(n, (0,))[0]:
                best[n] = (float(v[i]), f"corner {float(joint):.0e}, angle {float(angle):.0e}, foot {'in' if foot else 'out'}, gone {gone}, " + " ".join(("+" if x > 0 else "-") + c for x, c in zip(signs[i], CASES)))
    t = min(post["t"], C["beam"]["t"]); y = post["yield"]; b = K["foot_angle"]
    res = {n: dict(value=round(v, 1), case=c) for n, (v, c) in best.items()}
    leg = best["angle_leg_n"][0] * (K["floor_bolt"] - C["tube"]["a"] / 2 - b["t"]) / (b["wide"] * b["t"] ** 2 / 6)
    res["reserve"] = {"post": round(y / best["post"][0], 2), "beam": round(y / best["beam"][0], 2), "tube wall at a bolt": round(K["bearing_yield"] / (best["bolt_n"][0] / K["bolt"] / t), 2), "foot angle": round(b["yield"] / leg, 2)}
    res["slowest_swing_hz"] = slow
    return res


def main():
    res = {n: worst(C["tube"] | q) for n, q in K["posts"].items()}
    res["as chosen, one floor bolt gone"] = worst(C["tube"], [("bolt", p, side) for p in (0, 1) for side in (-1, 1)])
    res["as chosen, one post head without hold"] = worst(C["tube"], [("ceiling", 0), ("ceiling", 1)])
    lines = []
    for n, r in res.items():
        lines += [n, f"   times to yield: {r['reserve']}, slowest swing {r['slowest_swing_hz']} Hz"] + [f"   {k}: {v['value']}   ({v['case']})" for k, v in r.items() if isinstance(v, dict) and "case" in v]
    (HERE / "combined.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
    (HERE / "combined.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return res


if __name__ == "__main__":
    main()
