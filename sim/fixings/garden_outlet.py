# SPDX-License-Identifier: GPL-3.0-or-later
"""Sun wall round the garden's own way out (gate3/plumbing-draft13 3223b6e9): a hole of 40 at x 1,586, z 392 with a pocket of 110 x 110 in the outer skin, 23 under the plate of the garden rail's first bolt (x 1,640, z 530). Here the pocket is cut through the whole wall, which is harder than the truth. SIMULATED.
strips: the two indoor units' wall strips, 100 high and 3 thick, two screws of 0.6 kN 200 apart. house: what the sun wall carries round the hole in the whole house, every road and storm case.
Run: python sim/fixings/garden_outlet.py [mesh] [strips | house]"""
import sys
import garden_floor as G
RAILBOLT, PULL, HAND = (1640, 530), .73, .3          # kN with 1.5 in it (shell-open-points.md, 4c); kN of a person at the hose, ASSUMED by plumbing
POCKET = (1531, 1641, 337, 447); PLATE = (1580, 1700, 470, 590)


def wall(h, pocket=True): return G.run([(RAILBOLT, PULL)], box=(1190, 2000, 0, 780), plates=[PLATE], h=h, hole=[POCKET] if pocket else None, cover=None, rail=None, clamp=True, top=.8, tp=5.)[0]


def person(pan=110, flange=20):
    """By hand: a pan of glass fibre lines the pocket, its back glued to the foam, its flange to the outer skin. MPa in the foam behind the back for a straight pull, and under one side of the flange for a pull along the wall 60 off the skin; allowed 0.15, half of the foam's strength."""
    f = 1.5 * HAND * 1000; return f / pan ** 2, f * 60 / (pan + flange) / (flange * (pan + 2 * flange))


def strips(h): return G.run([((460, 500), .6), ((660, 500), .6)], box=(0, 1120, 0, 1000), plates=[(100, 1020, 450, 550)], h=h, cover=None, rail=None, clamp=True, top=.8, tp=3.)[0]


def house():
    import numpy as np
    sys.path.insert(0, str(G.Path(__file__).resolve().parent.parent / "deck-shell")); import shell_house as H
    for b in ("short", "plan5", "frame1"): H.use(b)
    for gone in (False, True):
        best = {}
        for m, cs in H.situations(100, slots=True, fail=H.ALL_GLUE if gone else (), **H.lean()):
            c = np.array([np.mean([m.xyz[i] for i in e[2]], 0) for e in m.el]); q = (np.array([e[0] for e in m.el]) == "sun") & (np.hypot(c[:, 0] - 1586 - H.C["house_zero"], c[:, 2] - 392 - H.C["house_floor"]) < 160)
            for n, (f, lift) in cs.items():
                S = m.forces(H.touch(m, f, lift) if m.contact else m.solve(f, lift))
                for o, face in ((0, "outer skin"), (3, "inner skin")):
                    s = S[q][:, o:o + 3]; k = (np.hypot((s[:, 0] - s[:, 1]) / 2, s[:, 2]) + abs(s[:, 0] + s[:, 1]) / 2).max(); best[face] = max(best.get(face, (0, "")), (round(float(k), 1), n))
        print("sun wall round the hole,", "all glue gone" if gone else "glue whole", "MPa:", best, flush=True)


if __name__ == "__main__":
    if "strips" in sys.argv: print("indoor units' strips: " + "; ".join(f"{k.lower()} {v[0]:.2f}" for k, v in strips(20).items())); sys.exit()
    if "house" in sys.argv: house(); sys.exit()
    h = float(next((a for a in sys.argv[1:] if a.isdigit()), 20)); print("person at the hose, foam behind the pan and under its flange, MPa:", *[round(v, 3) for v in person()], "of 0.15")
    for n, k in (("rail's bolt with the pocket", True), ("without it", False)): print(f"{n}, mesh {h:.0f}: " + "; ".join(f"{a.lower()} {v[0]:.2f} at x {v[1][0]:.0f} z {v[1][1]:.0f}, {v[1][2]:.0f} deep" for a, v in wall(h, k).items()), flush=True)
