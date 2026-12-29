# SPDX-License-Identifier: GPL-3.0-or-later
"""Sun wall round the garden's own way out (gate3/plumbing-draft13 3223b6e9): a hole of 40 at x 1,586, z 392 with a pocket of 110 x 110 in the outer skin, 23 under the plate of the garden rail's first bolt (x 1,640, z 530). Here the pocket is cut through the whole wall, which is harder than the truth. SIMULATED.
Run: python sim/fixings/garden_outlet.py [mesh]"""
import sys
import garden_floor as G
RAILBOLT, PULL, HAND = (1640, 530), .73, .3          # kN with 1.5 in it (shell-open-points.md, 4c); kN of a person at the hose, ASSUMED by plumbing
POCKET = (1531, 1641, 337, 447); PLATE = (1580, 1700, 470, 590)


def wall(h, pocket=True): return G.run([(RAILBOLT, PULL)], box=(1190, 2000, 0, 780), plates=[PLATE], h=h, hole=[POCKET] if pocket else None, cover=None, rail=None, clamp=True, top=.8, tp=5.)[0]


def person(pan=110, flange=20):
    """By hand: a pan of glass fibre lines the pocket, its back glued to the foam, its flange to the outer skin. MPa in the foam behind the back for a straight pull, and under one side of the flange for a pull along the wall 60 off the skin; allowed 0.15, half of the foam's strength."""
    f = 1.5 * HAND * 1000; return f / pan ** 2, f * 60 / (pan + flange) / (flange * (pan + 2 * flange))


if __name__ == "__main__":
    h = float(next((a for a in sys.argv[1:] if a.isdigit()), 20)); print("person at the hose, foam behind the pan and under its flange, MPa:", *[round(v, 3) for v in person()], "of 0.15")
    for n, k in (("rail's bolt with the pocket", True), ("without it", False)): print(f"{n}, mesh {h:.0f}: " + "; ".join(f"{a.lower()} {v[0]:.2f} at x {v[1][0]:.0f} z {v[1][1]:.0f}, {v[1][2]:.0f} deep" for a, v in wall(h, k).items()), flush=True)
