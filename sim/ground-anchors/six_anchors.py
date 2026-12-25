# SPDX-License-Identifier: GPL-3.0-or-later
"""Six straps at the bracket places that exist on the shorter gooseneck (branch gate4/strap-bracket, d32d3f3), 40 degrees to the ground: gust up to which 1.5 is kept, house empty. Anchors give: 0.4 and 0.19 kN/mm, the last is 75 mm at 14 kN; every anchor good for 14 kN only, where its shaft bends. CALCULATED.
Run: python sim/ground-anchors/six_anchors.py"""
import math
import stretch as S
A = math.radians(40)


def strap(x, side, turn=0.):
    """turn: degrees from straight out, toward the front below zero, toward the rear above."""
    t = math.radians(turn); return ((x, .75 * side, S.RAIL_Z), (math.cos(A) * math.sin(t), side * math.cos(A) * math.cos(t), -math.sin(A)))


def six(turn): return [strap(2.345, s, -turn) for s in (-1, 1)] + [strap(3.89, -1), strap(3.265, 1)] + [strap(7.10, s, turn) for s in (-1, 1)]


GROUND = dict(list(S.GROUND.items())[:5], **{"wet, 2 degree slope": (.2, 2)})
if __name__ == "__main__":
    for t in (0, 30, 45):
        for ks in (400, 190):
            for g, (mu, sl) in GROUND.items():
                v = lambda S6, one=False: 22 * math.sqrt((S.lost if one else S.factor)(S6, 22, mu, sl, cap=S.WORK, ks=ks)[0] / 1.5); a = S.factor(six(t), 22, mu, sl, cap=S.WORK, ks=ks); print(f"ends turned {t}, {ks} kN/m, {g}: {a[0]:.2f} at 22 m/s ({a[2]}, wind from {a[1]}); 1.5 kept up to {v(six(t)):.1f} m/s, one strap lost {v(six(t), True):.1f}", flush=True)
