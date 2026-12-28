# SPDX-License-Identifier: GPL-3.0-or-later
"""Sun wall round the two rear wall bolts of the garden rack (garden-draft12.md, section 6), with the solid model of sim/fixings/garden_floor.py. SIMULATED, straight-line material, all glued.
The wall is seen as a floor: x along the house, second number the height z. Needs CalculiX (ccx on the path), about 4 GB.   python garden/rack_wall_check.py [mesh in mm]"""
import os, sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent / "sim/fixings")]
import rack as R                                                               # noqa: E402
import fixing as F                                                             # noqa: E402
import garden_floor as G                                                       # noqa: E402
if os.name != "nt": F.ENV = dict(os.environ, OMP_NUM_THREADS="4")
F.FOAM.setdefault("pvc80", (90., .35, 1.0, .9))                                 # block of stronger foam over the window, as on shell's page, ASSUMED
X, (LOW, TOP) = round(R.REAR_X), R.BOLTS; HOLD = dict(cover=None, rail=None, clamp=True, top=.8, tp=5.)
UPPER_PLATES, LOWER_PLATE, BLOCK = [(2860, 3040, 2305, 2395), (3085, 3235, 2305, 2425)], (3000, 3235, 590, 790), (2850, 3300, 2300, 2440)
PULL, PRY, ARM = .85, 1.84, 51                                                  # kN: the frame's pull with the vines' rail; what 1.78 kN up or down on a stand-off of 53 mm adds at the lower bolt; mm from bolt to the end of its block


def upper(kn=1.4, h=20.): return G.run([((2900, 2345), .4), ((3000, 2345), .4), ((X, TOP), kn), ((3129, 2394), .11), ((3209, 2394), .11)], box=(2600, 3600, 1900, 2440), hole=(2600, 3100, 1900, 2300), plates=UPPER_PLATES, firm=BLOCK, core="pvc80", h=h, **HOLD)
def lower(side, h=20.): return G.run([((3050, 705), .16), ((X, LOW), PULL + PRY), ((X, LOW + side * ARM), -PRY)], box=(2600, 3600, 300, 1100), hole=(2600, 3100, 800, 1100), plates=[LOWER_PLATE], h=h, **HOLD)


if __name__ == "__main__":
    h = float(sys.argv[1]) if sys.argv[1:] else 20.
    for n, f in {"upper bolt, 1.4 kN straight": lambda: upper(h=h), "lower bolt, load down": lambda: lower(-1, h), "lower bolt, load up": lambda: lower(1, h)}.items(): print(n, "| share of what is allowed:", "; ".join(f"{k.lower()} {v[0]:.2f}" for k, v in f()[0].items()), flush=True)
