# SPDX-License-Identifier: GPL-3.0-or-later
"""The ring plates in the aisle's floor on the road: folded steps (60 kg) with their stop bars, crates (50 kg) behind them, gate2/plan-5-places 3a2c6977. Plates 160 x 160 x 8 under the floor's 3.0 skin, foam XPS. The stop's foot pulls at its two bolts and presses at its far edge, the straps pull at the ring in the middle. Share of what is allowed (half of the foam's strength), as in garden_floor.py. SIMULATED.
Run: python sim/fixings/aisle_rings.py [mesh in mm]          about 2 minutes"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "interfaces"))
import fixing_points as P
import garden_floor as G
Y = (1090, 1420); FAR, PLATE = 4575, 4550          # new rings for the crates: cup 60 wide, clear of the crates (x 4,544); plates x 4,470 to 4,630, clear of the inside angle at x 4,636, so the ring stands 25 off the plate's middle
PACK = [(a, b, 0) for a in (2440, 3884) for b in Y], (3162, 1202, 99), 60; BOX = [(a, b, 0) for a in (3884, FAR) for b in Y], (4247, 1200, 330), 50
STEPS, CRATES = P.solve(*PACK), P.solve(*BOX)          # each as one stiff body on its rings, one of them open


def forces(points, at, kg, gone, case):
    """fixing_points.solve, but the pull on every ring for one case of SAF-08, with 1.5 in it."""
    keep = [k for k in range(len(points)) if k != gone]; A = np.zeros((6, 3 * len(keep))); r = np.zeros((len(points), 3))
    for j, k in enumerate(keep): x, y, z = np.array(points[k], float) - np.array(at, float); A[:3, 3 * j:3 * j + 3] = np.eye(3); A[3:, 3 * j:3 * j + 3] = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]]) / 1000
    r[keep] = (np.linalg.pinv(A) @ np.array([*(-g for g in case), 0, 0, 0]) * P.SF * P.G * kg / 1000).reshape(-1, 3); return r


def lift():
    """What the straps themselves have to pull: the same, but only the upward part and only the cases in which the load leaves the floor or slides; 4 g down is carried by the floor. kN on (front, shared, new) rings."""
    top = np.zeros(3)
    for g in range(6):
        for c in P.CASES:
            if c[2] < -1.01: continue
            a, b = forces(*PACK, g if g < 4 else None, c), forces(*BOX, g - 2 if g > 1 else None, c); up = np.maximum(-np.array([a[0:2, 2], a[2:4, 2] + b[0:2, 2], b[2:4, 2]]), 0).max(1); top = np.maximum(top, up)
    return top


def shared():
    """The two rings at x 3,884 hold steps and crates: the hardest sum in one and the same case, with any one of the six rings open."""
    return max(np.linalg.norm(forces(*PACK, g if g < 4 else None, c)[2 + k] + forces(*BOX, g - 2 if g > 1 else None, c)[k]) for g in range(6) for c in P.CASES for k in (0, 1))


BOTH = float(shared())
STOP = {"front": (.74, -60), "rear": (.76, 60)}          # kN of pull at the bolts, and where the foot presses, mm from the ring; the bolts are 20 to the other side


def plates(*xs): return [(x - 80, x + 80, y - 80, y + 80) for x in (PLATE if q == FAR else q for q in xs) for y in Y]


def aisle(xs, loads, h): return G.run(loads, box=(min(xs) - 700, min(max(xs) + 700, 4676), 700, 1810), plates=plates(*xs), h=h, cover=None, rail=None, clamp=True)


def stop(x, end): kn, way = STOP[end]; return [((x - way / 3, Y[0] - 45), kn / 2), ((x - way / 3, Y[0] + 45), kn / 2), ((x + way, Y[0] - 30), -kn / 2), ((x + way, Y[0] + 30), -kn / 2)]


def jobs(h):
    r = lambda x, a, b: [((x, Y[0]), a), ((x, Y[1]), b)]
    return {"check: one ring, 5.3 kN, table says 1.00": lambda: aisle((2440,), [((2440, Y[0]), 5.3)], h),
            "front ring: straps of the steps and the stop": lambda: aisle((2440,), r(2440, STEPS, STEPS / 2) + stop(2440, "front"), h),
            "rear ring: straps of steps and crates in one case, and the stop": lambda: aisle((3884, FAR), r(3884, BOTH, BOTH / 2) + stop(3884, "rear") + r(FAR, CRATES, CRATES / 2), h),
            f"new rings, {CRATES:.2f} kN each, 25 off the plate's middle": lambda: aisle((3884, FAR), r(FAR, CRATES, CRATES), h), "new ring, 4.0 kN": lambda: aisle((3884, FAR), [((FAR, Y[0]), 4.)], h)}


def shear(kn=.8 * 1.5 * 9.81 * 60 / 1000, arm=217.5, apart=90, a=160):
    """The push of 0.71 kN on one foot, 217 mm off its middle: on the harder bolt (kN), on the glue between plate and skin (MPa), on the skin beside the bolt's hole if it bore alone (MPa)."""
    bolt = kn * arm / apart + kn / 2; return dict(bolt=bolt, glue=1000 * kn / a**2 + 1000 * kn * arm * a / 2**.5 / (a**4 / 6), skin_alone=1000 * bolt / (8 * 3))


if __name__ == "__main__":
    h = float(next((a for a in sys.argv[1:] if a.isdigit()), 30)); J = jobs(h); print("upward pull of the straps alone, front, shared, new ring:", lift().round(2)); print(f"strap pull on the hardest ring: steps {STEPS:.2f}, crates {CRATES:.2f}, both in one case {BOTH:.2f}, with the stop {BOTH + STOP['rear'][0]:.2f} kN"); print("push along the floor:", {k: round(v, 2) for k, v in shear().items()})
    with ThreadPoolExecutor(2) as ex:
        for n, r in zip(J, ex.map(lambda f: f(), J.values())): print(f"{n}: " + "; ".join(f"{k.lower()} {v[0]:.2f} at x {v[1][0]:.0f} y {v[1][1]:.0f}" for k, v in r[0].items()), flush=True)
