# SPDX-License-Identifier: GPL-3.0-or-later
"""One night coupled to the truck, wheels chocked, no anchors: gust at which the empty shorter gooseneck starts to move or tip. CALCULATED, stiff bodies, best sharing between wheels and pin, so an upper bound; tyres and springs that lean make it worse.
The pin holds sideways by the grip of the truck's rear axle and carries up or down. kN, m.
Run: python sim/ground-anchors/coupled.py"""
import math
import numpy as np
from scipy.optimize import linprog
import stretch as S
REAR = 1500 * 9.81e-3; PIN = (0., 0., 1.05); WHEELS = [(x, 1.01 * s, 0.) for x in (5.22, 6.12) for s in (-1, 1)]; LEGS = [(6.90, .75 * s, 0.) for s in (-1, 1)]      # weight on the truck's rear axle, unloaded, ASSUMED


def gust(mu, slope, feet, light=True, part=1.):
    """Gust at which 'part' times its force is just held, over all wind directions."""
    low = 99.
    for deg in range(0, 360, 15):
        for off in (-1, 1):
            P, O = S.wind(22, deg, off), S.own(slope, deg, off, 0, light) + S.w6(PIN, (0, 0, -REAR)); col = [S.w6(p, (mu * .92 * math.cos(a), mu * .92 * math.sin(a), 1.)) for p in [*feet, PIN] for a in np.arange(8) * math.pi / 4]
            r = linprog([0.] * len(col) + [-1.], A_eq=np.column_stack([*col, P]), b_eq=-O, bounds=[(0, None)] * (len(col) + 1), method="highs"); low = min(low, 22 * math.sqrt(-r.fun / part) if r.status == 0 else 0.)
    return low


if __name__ == "__main__":
    for n, f in (("on its wheels", WHEELS), ("on its wheels and the two rear legs", WHEELS + LEGS)):
        for g, (mu, sl) in {"dry road, tyres 0.6": (.6, 0), **S.GROUND}.items(): print(f"coupled, {n}, {g}: moves from {gust(mu, sl, f):.1f} m/s, 1.5 kept up to {gust(mu, sl, f, part=1.5):.1f}; full house {gust(mu, sl, f, False):.1f}, {gust(mu, sl, f, False, 1.5):.1f}", flush=True)
