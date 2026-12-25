# SPDX-License-Identifier: GPL-3.0-or-later
"""Two questions beside the big runs, floor plan 5 (bodies.yaml, plan5). First: may four 32 mm holes for the battery leads go through the floor? The skins' stress at their places without holes, then by hand the highest at the edge of a round hole, |3 s1 - s2|. Second: how much are the holes of windows and doors pushed out of square, and does the glass keep its play? SIMULATED, hole edge CALCULATED.
Run: python sim/deck-shell/small_things.py ["glue gone"]"""
import sys
import numpy as np
import shell_house as H

if __name__ == "__main__":
    gone = "glue gone" in sys.argv; H.use("short"); H.use("plan5"); H.use("frame1"); X, Y = (4650, 4970), (600, 740); worst = {}; bent = {}; O = H.openings()
    for m, cs in H.situations(100, slots=True, fail=H.ALL_GLUE if gone else (), **H.lean()):
        c = np.array([np.mean([m.xyz[i] for i in e[2]], 0) for e in m.el]); q = np.array([e[0] == "floor" for e in m.el]) & (c[:, 0] > X[0]) & (c[:, 0] < X[1]) & (c[:, 1] > Y[0]) & (c[:, 1] < Y[1]); xyz = np.array(m.xyz[:m.nshell])
        for n, (f, lift) in cs.items():
            u = H.touch(m, f, lift) if m.contact else m.solve(f, lift); S = m.forces(u)[q]; U = u.reshape(-1, 6)
            for o, face in ((0, "one face"), (3, "other face")):
                a, b, t = S[:, o], S[:, o + 1], S[:, o + 2]; r = np.hypot((a - b) / 2, t); s1, s2 = (a + b) / 2 + r, (a + b) / 2 - r; e = np.maximum(abs(3 * s1 - s2), abs(3 * s2 - s1)); i = e.argmax()
                if e[i] > worst.get(face, (0,))[0]: worst[face] = (e[i], n, c[q][i].round().tolist(), round(s1[i], 1), round(s2[i], 1))
            for name, (w, a, b, z0, z1) in O.items():
                side = H.P["side"]; P = lambda s, t: (s, t, H.P["roof"]) if w == "roof" else (H.P["rear"], s, t) if w == "rear" else (s, -side if w == "sun" else side, t)
                Q = [P(s, t) for s, t in ((a, z0), (b, z0), (b, z1), (a, z1))]; I = [int(np.abs(xyz - p).sum(1).argmin()) for p in Q]; D = U[I, :3]; g = np.array(Q, float)
                dia = [np.dot(D[k] - D[j], (g[k] - g[j]) / np.linalg.norm(g[k] - g[j])) for j, k in ((0, 2), (1, 3))]; v = max(map(abs, dia))
                if v > bent.get(name, (0,))[0]: bent[name] = (v, n)
    print("all glue gone" if gone else "glue whole"); [print(f"  floor where the lead holes go, {k}: {v[3]} and {v[4]} MPa without holes, {v[0]:.0f} MPa at a hole's edge ({v[1]}, at {v[2]}); allowed 75") for k, v in worst.items()]
    [print(f"  {k}: a diagonal changes by {v[0]:.1f} mm ({v[1]})") for k, v in sorted(bent.items(), key=lambda q: -q[1][0])]
