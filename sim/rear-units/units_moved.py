# SPDX-License-Identifier: GPL-3.0-or-later
"""Both outdoor units moved toward the sun side (road width), uprights left where they are or moved along: hardest pull on a wall bolt and stresses, by unit_arms.py. CALCULATED.
With the word "wall" also the two upper bolts of each upright in their piece of wall, wall.py's model, uprights 11 over, SIMULATED.
Run: python sim/rear-units/units_moved.py [wall near | wall far] [mesh]          under a minute, the wall about 3"""
import sys
import unit_arms as A
import wall as W

FEET, MID = A.FEET_Y, A.CG[1]


def build(shift, y): A.FEET_Y = tuple(f - shift for f in FEET); A.CG = (A.CG[0], MID - shift, A.CG[2]); return A.build(y=y, **A.CHOSEN)


WAYS = {"as drawn": (0, (1671., 2125.)), "units 55 over, uprights where they are": (55, (1671., 2125.)), "units 55 over, near upright 1,625, far one where it is": (55, (1625., 2125.)), "units 55 over, uprights 11 over: far post straight through its arm, near post in a stub": (55, (1660., 2114.)), "units and uprights 55 over": (55, (1616., 2070.)), "units 55 over, uprights under the feet": (55, (1625., 2105.))}
NEAR, FAR = [(1620., 1700., 420., 540.), (1600., 1720., 680., 840.)], [(2053., 2144., 420., 540.), (2013., 2144., 660., 860.)]          # plates; those at the corner still end at the inner angle


def wall(side, h):
    """Share of what is allowed for the upper two bolts of one upright, one bolt open on the road; without the 1.12."""
    y, plates, W.Y0, W.Y1, firm = (1660., NEAR, 1460., 1960., ()) if side == "near" else (2114., FAR, 1800., 2281., (W.BLOCK,)); W.Z0, W.Z1 = 240., 1130.; s = build(55, (1660., 2114.)); i = [s.bolt_at.index((y, z)) for z in (480., 760.)]
    S, kind, _ = W.solve([(y, 480.), (y, 760.)], plates, h, 5., firm=firm); best = {}
    for _, w, o, f in A.cases(s):
        use = W.shares(S, kind, [f[k] / 1000 for k in i]); w = "road" if w == "road" else "storm" if o is None else "storm, one bolt open"
        for k in ("FOAM", "FIRM", "OUT"):
            if (kind == k).any(): best[w, k] = max(best.get((w, k), 0), use[kind == k].max())
    print(f"{side} upright, mesh {h:g}: " + "; ".join(f"{w}, {k.lower()} {v:.2f}" for (w, k), v in best.items()), flush=True)


if __name__ == "__main__":
    if "wall" in sys.argv: wall("near" if "near" in sys.argv else "far", float(next((a for a in sys.argv if a.isdigit()), 30))); sys.exit()
    for n, (s, y) in WAYS.items(): A.worst(build(s, y), n)
