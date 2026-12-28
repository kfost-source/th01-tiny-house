# SPDX-License-Identifier: GPL-3.0-or-later
"""Small parts of the outdoor units' mount and of the garden's 25 L tank, by hand: stud and low nut at a unit's foot, half pad under the lowest wall bolt, straps that keep a unit on its arms with all four feet torn, plates in the walls for the tank, sleeves in the pipe holes of floor and roof, bolts of the rinse bag's bar over the garden window, rings for the folded entry steps. CALCULATED; strengths from memory of the standards where marked, sheets still to be read.
Report: reports/gate-3/shell-open-points.md. Run: python sim/rear-units/small_parts.py (3 seconds)"""
import numpy as np
import unit_arms as A
import unit_feet as U

ring = lambda D, d: (np.pi / 4 * (D ** 2 - d ** 2), np.pi / 32 * (D ** 4 - d ** 4) / D)          # area, section modulus
M8 = dict(area=36.6, core=6.47)          # mm2 of the thread, mm at its root
STUD_YIELD, LOW_NUT = 450., 350. * 36.6          # stainless class 70; low nut 4 high, class 035: proof load as 350 MPa on the thread's area (ISO 3506, from memory)
CLAMP, SLEEVE, LEVER = 5000., (11., 8.4), 14.          # N in the stud, sleeve that sets the squeeze, mm from the post's plate to the middle of the unit's foot


def foot(pull, side):
    """One foot: N up, N sideways. The sleeve stands squeezed between plate and washer; while the squeeze lasts it bends, afterwards the stud alone."""
    a, w = ring(*SLEEVE); m = side * LEVER; root = np.pi * M8["core"] ** 3 / 32
    return dict(nut_share=(CLAMP + pull) / LOW_NUT, stud_pull_mpa=(CLAMP + pull) / M8["area"], opens_at_nmm=(CLAMP - pull) * w / a, bending_nmm=m, stud_alone_mpa=pull / M8["area"] + m / root, stud_share=(pull / M8["area"] + m / root) / STUD_YIELD)


def half_pad(bolt=905., clamp=10000.):
    """Upright 40 wide from z 35, bolt at z 60: half a pad 40 x 30 above, the edge angle's leg 40 x 25 below, hole of 9."""
    hole = np.pi / 8 * 81; up, low = 40 * 30 - hole, 40 * 25 - hole; p = clamp / (up + low)
    return dict(pressure_mpa=p, one_half_alone_mpa=clamp / low, lost_height_mm=p / 8000 * 2, pull_left_n=clamp - bolt)          # 8,000: pad and angle of glass fibre, pressed through their thickness, ASSUMED


def strap():
    """Two straps over each unit's lid, front to back, 1,671 and 2,125: pull in one leg with every foot torn off its stud; the studs still stop it from sliding. Road 1.5 on SAF-08, storm once."""
    best = (0, "")
    for kind, L in (("road", A.CASES.items()), ("wind", [(w, w) for w in A.WINDS])):
        for n, v in L:
            s = A.build(**A.CHOSEN); A.push(s, kind, v, 1); c = s.cg[1]; F = sum(f for i, f in s.f if i == c); H = A.CG[2]
            for sx in (1, -1):
                for sy in (1, -1):          # tips over one corner of the feet, both ways added; legs 270 apart in x, straps 454 in y
                    leg = F[2] / 4 + max(sx * F[0] * H, 0) / 270 / 2 + max(sy * F[1] * H, 0) / 454 / 2
                    if leg > best[0]: best = (leg, f"{kind} {n}")
    return best


def garden():
    """Plates behind the inner skins for the tank full, 3 g with 1.5: pull on the worst bolt, one bolt open, N. Allowed 1,200 for a plate of 80 x 80 x 4 (sim/fixings/results.txt)."""
    return {"ledge, 4 bolts": 700 * 13 / 11 / 3, "front rail, 2 bolts": 350 * 10 / 36 * 2, "front rail with the tie gone, parked": 143 * 128 / 50, "tie, 2 bolts": 230 + 350 * 5 / 25, "strap, 6 bolts": 31 * 9.81 * .8 * 1.5 / 5}


HOLES = {"heater's drain": (50, 13.2, .0416, .10, 3.8), "overflow up": (42, 14.1, .033, .10, 3.8), "overflow down": (42, 21.1, .0257, .10, 3.8), "frost drains": (60, 14.7, .0203, .10, 3.8), "tank's vent, roof": (42, 5.7, .0107, .23, 17.)}          # hole mm; highest skin stress within 200 and core shear beside it, MPa, glue whole or gone: sim/deck-shell/results-floor-holes.txt; the foam's allowed shear and its shear stiffness, floor XPS, roof PVC


def sleeve(hole, skin, shear, allowed, soft, t=3.):
    """At a bare hole the skin's stress is three times as high and the foam's shear twice; a glass-fibre tube glued to foam and both skins is far stiffer than the foam it replaces."""
    a = np.pi / 4 * (hole ** 2 - (hole - 2 * t) ** 2); return dict(skin_share=3 * skin / 75, foam_share_bare=2 * shear / allowed, stiffness_against_foam=a / 2 * 3500 / (np.pi / 4 * hole ** 2 * soft))


def bag(n):
    """Bar of the rinse bag on two bolts side by side, z 2,345: n N down, 50 off the wall at most, wall plate 50 high, so 20 from bolt to its lower edge counts; one bolt open. Allowed 1,550 N a bolt for a plate 180 x 90 x 4 that begins 5 over the window's hole (edge.run(45, 95, 180, 4, x0=5))."""
    return n * 50 / 20


def rings(kg=100., x=(2440, 3884), y=(1090, 1420), middle=(3162, 1202, 200)):
    """Four floor rings for two straps along the packet of folded steps: as one stiff body on its four rings with one open (a high figure, straps give way), then a strap lost: 2 g up with 1.5 on the two rings of the other, legs 198 high and 50 long."""
    from importlib.util import module_from_spec, spec_from_file_location as f
    from pathlib import Path
    m = f("fixing_points", Path(__file__).resolve().parents[1] / "interfaces/fixing_points.py"); F = module_from_spec(m); m.loader.exec_module(F)
    return dict(stiff_body_n=1000 * F.solve([(a, b, 0) for a in x for b in y], middle, kg), strap_lost_n=2 * 1.5 * 9.81 * kg / 2 / np.sin(np.arctan2(198, 50)), stop_ahead_n=.8 * 1.5 * 9.81 * kg)


if __name__ == "__main__":
    fmt = lambda d: ", ".join(f"{k} {v:.2f}" for k, v in d.items()); f = U.feet(A.build(**A.CHOSEN)); g = {}
    for l in ((1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1)): U.feet(A.build(**A.CHOSEN, lost=l), g)
    for name, q in (("all posts", f), ("one post open", g)):
        for k in ("road", "storm"): print(f"foot, {name}, {k}: up {q[k, 'pull'][0]:.0f} N, side {q[k, 'side'][0]:.0f} N: " + fmt(foot(q[k, "pull"][0], q[k, "side"][0])))
    print("foot as asked, 1.1 kN up and 0.7 sideways:", fmt(foot(1100, 700))); print("half pad:", fmt(half_pad())); b = strap(); print(f"strap leg, all feet torn: {b[0]:.0f} N in {b[1]}")
    print("garden tank, N on one bolt:", fmt(garden())); [print(f"hole, {k}: {fmt(sleeve(*v))}") for k, v in HOLES.items()]
    print(f"rinse bag's bar, N on one bolt: full {bag(159):.0f}, trial with 100 kg {bag(495):.0f}, on the road {bag(170):.0f}"); print("rings for the folded steps:", fmt(rings()))
