# SPDX-License-Identifier: GPL-3.0-or-later
"""May the three garden floor plates be thinner than 8 mm, and does firmer foam beside the rail help? All pulls of garden_floor.py at once, with the garden front's posts at interior's 2.7 kN on the bolt nearer to a neighbour, the other bolt gone. Shares of what is allowed; foam near the plates times the mesh correction 1.22. SIMULATED with CalculiX.
Run: python sim/fixings/garden_thin.py [mesh in mm] [runs at once] [firm]"""
import sys
from concurrent.futures import ThreadPoolExecutor
import garden_floor as Q

FRONT = [((1630, 825), 2.7), ((3120, 825), 2.7)]; FORE = [q for q in Q.FORE if q not in Q.FRONT] + FRONT
AREA = [sum((b - a) * (d - c) for a, b, c, d in p) / 1e6 for p in (Q.PLATES[:3], Q.PLATES[3:])]
FIRM = (1430, 3400, 252, 420)                  # strip of PVC foam of 80 kg/m3 under the plates' sun-side edge, over the rail and beside it: 0.33 m2, 2.1 kg more than XPS
Q.F.FOAM["pvc80"] = (90., .35, 1.0, .9)         # E, Poisson, pull or crush, shear, MPa: ASSUMED, a little under what such foam is sold with; sheet and sample still to come


def one(tp, h, firm=None):
    best, use, P, kind, s = Q.run(FORE, h=h, tp=float(tp), firm=firm, core="pvc80", **Q.A); f = (kind == "FOAM") | (kind == "FIRM"); near = f & (P[:, 2] > 60) & (P[:, 1] > 430); low = f & ~near; q = use[near].argmax(); w = use[low].argmax()
    b2 = Q.run(Q.REAR, h=h, tp=float(tp), **Q.B)[0]
    return f"mesh {h}, {tp} mm{', firm foam beside the rail' if firm else ''}: plates 1 and 2, {AREA[0] * tp * 2.7:.1f} kg: foam near the plates {1.22 * use[near].max():.2f} at x {P[near][q][0]:.0f} y {P[near][q][1]:.0f}, beside the rail {use[low].max():.2f} at x {P[low][w][0]:.0f} y {P[low][w][1]:.0f} z {P[low][w][2]:.0f}, skins {max(best[k][0] for k in ('TOP', 'BOT')):.2f}, plate {best['PLATE'][0]:.2f}; plate 3, {AREA[1] * tp * 2.7:.1f} kg: foam {1.22 * b2['FOAM'][0]:.2f}, plate {b2['PLATE'][0]:.2f}"


if __name__ == "__main__":
    a = [int(q) for q in sys.argv[1:] if q.isdigit()]; h = a[0] if a else 45; jobs = [(t, FIRM) for t in (8, 6)] if "firm" in sys.argv else [(t, None) for t in (8, 6, 5, 4, 3)]
    with ThreadPoolExecutor(a[1] if len(a) > 1 else 2) as ex:
        for r in ex.map(lambda j: one(j[0], h, j[1]), jobs): print(r, flush=True)
