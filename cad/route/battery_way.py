# SPDX-License-Identifier: GPL-3.0-or-later
"""Five questions about fitting the floor battery, answered with the drawn parts (DEC-055): python cad/route/battery_way.py

1 Does each battery on its cradle drop out between the axle tubes? 2 Does the fire floor go in from above past the rails? 3 Is there room for the bolts behind the rear cross tube? 4 How long are the gas pipes, and how many bends have they? 5 Does the welded frame go in from above between both standing rails?
Geometry of the drawing only: no play of the lift, no dirt, no welds."""
import sys
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from build123d import Pos  # noqa: E402
from models import floor_battery as F, trailer  # noqa: E402
STEP, DOWN = 6, 420                        # mm, looks every 6 mm on the way down until the battery is under the guard's and the axles' height
NEAR = 60                                  # mm, what is further away is not measured
CLAMP = 25                                 # clamps stand this far over the axle tube , taken all round it, ASSUMED
OUTLET = 35                                # longest thing fitted to the gas outlet on the bench, DEC-055
MOVES = (-20, 0, 20)                       # mm the axles may still move by DEC-055, + is to the rear
NUT, HEAD, WASHER, THREADS = 10.8, 7.5, 2.5, 5      # M12: ISO 4032, 4017, 7089; free threads ASSUMED


def box(s): b = s.bounding_box(); return [(b.min.X, b.max.X), (b.min.Y, b.max.Y), (b.min.Z, b.max.Z)]
def placed(m, *n): return [(q.description, q.shape.moved(at)) for q in m.parts if q.number[13:17] in n for at in q.at]


def tubes(move=0, grow=0):
    """Axle tubes in the plan's x and y, as boxes, grown by the clamps when asked."""
    a = F.S["axle_tubes"]; y = trailer.D["axle"]["half"]; return [(f"axle tube {i + 1}", F.box((x[0] + move - grow, x[1] + move + grow), (1073 - y, 1073 + y), (a["z"][0] - grow, a["z"][1] + grow))) for i, x in enumerate(a["x"])]


def drop(move=0, fitted=0, grow=0):
    """Smallest distance to each part that stays, on the way straight down; 0 is a touch."""
    m = F.model(); stay = [x for x in placed(m, "1002", "1003", "1004", "1005", "1006", "1009", "1010", "1014", "1016")] + tubes(move, grow); out = {}; size = {id(t): box(t) for _, t in stay}
    for i in (0, 1):
        go = [placed(m, n)[i][1] for n in ("1001", "1013", "1017")]
        if fitted: g = F.S["gas_outlets"]; r = g["pipe_outside"] / 2; go.append(F.box((g["x"], g["x"] + fitted), (g["y"][i] - r, g["y"][i] + r), (g["z"] - r, g["z"] + r)))
        for z in range(STEP, DOWN + 1, STEP):
            for s in go:
                p = Pos(0, 0, -z) * s
                a = box(p)
                for n, t in stay:
                    if all(u[0] - NEAR < v[1] and v[0] - NEAR < u[1] for u, v in zip(a, size[id(t)])): out[n] = min(out.get(n, NEAR), p.distance_to(t))
    return out


def main():
    rows = []
    for name, k in [("nothing on the gas outlet", {}), (f"{OUTLET} mm fitted to the gas outlet", dict(fitted=OUTLET)), (f"{OUTLET} mm fitted, axle clamps in the way", dict(fitted=OUTLET, grow=CLAMP))]:
        for move in MOVES:
            d = drop(move, **k); a = sorted(d.items(), key=lambda x: x[1])[:4]; rows.append((name, move, a)); print(f"1 {name}, axles moved {move:+d}: " + ("PASSES" if a[0][1] > .01 else "TOUCHES") + "; " + ", ".join(f"{n} {v:.1f}" for n, v in a), flush=True)
    y = F.B["fire_floor"]["y"]; r = trailer.D["rail"]; web = 2 * r["y"]; lip = web - 2 * (r["b"] - r["tw"]); wide = y[1] - y[0]
    print(f"2 fire floor {wide} wide: flanges outward {web} free, {(web - wide) / 2:.0f} each side; flanges inward {lip:.0f} free, {(lip - wide) / 2:.0f} each side. Drawn: outward")
    c = F.B["cross_tube_front"]["y"]; t = F.S["rail_angles"]["size"][2]; side = (web - (c[1] - c[0])) / 2
    print(f"5 welded frame straight down between standing rails: flanges outward {side:.0f} to each web, {side - t:.0f} to an angle already on the web; flanges inward {(lip - (c[1] - c[0])) / 2:.0f}, it does not pass level")
    for i in (0, 1): n, a = F.bends(F.pipe_points(i)); print(f"4 gas pipe {i + 1}, under the floor from x {F.D['pipe']['start']}: {n:.0f} long, {len(a)} bends of " + ", ".join(f"{x:.0f}" for x in a) + " degrees")
    need = max(NUT, HEAD) + WASHER + THREADS; free = 43
    print(f"3 behind the rear cross tube {free} free, the bolt's end needs {need:.1f}, so {free - need:.1f} are left")


if __name__ == "__main__": main()
