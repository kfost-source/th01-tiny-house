# SPDX-License-Identifier: GPL-3.0-or-later
"""Six questions about fitting the floor battery, answered with the drawn parts (DEC-055): python cad/route/battery_way.py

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
CLAMP = 5                                  # tolerance of the axle tube all round it, frame-v1.yaml; no clamps since the hangers are welded
OUTLET = 15                                # longest thing fitted to the gas outlet on the bench with the axles 20 forward; 35 only with the axles where they are or behind (reports/gate-3/fire-floor-at-the-knees.md)
MOVES = (-20, 0, 15)                       # mm the axles may still move by DEC-055, + is to the rear
NUT, HEAD, WASHER, THREADS = 10.8, 7.5, 2.5, 5      # M12: ISO 4032, 4017, 7089; free threads ASSUMED


def box(s): b = s.bounding_box(); return [(b.min.X, b.max.X), (b.min.Y, b.max.Y), (b.min.Z, b.max.Z)]
def placed(m, *n): return [(q.description, q.shape.moved(at)) for q in m.parts if q.number[13:17] in n for at in q.at]


def frame(*n):
    """Parts of the trailer frame in the plan's x and y."""
    return [(d, Pos(-2437, 1073, 0) * t) for d, t in placed(trailer.model(), *n)]


def tubes(move=0, grow=0):
    """Axle tubes as boxes, grown by the clamps when asked."""
    return [(f"{d} {i + 1}", F.box(*[(a + (move if k == 0 else 0) - (0 if k == 1 else grow), b + (move if k == 0 else 0) + (0 if k == 1 else grow)) for k, (a, b) in enumerate(box(t))])) for i, (d, t) in enumerate(frame("1001")) if "Axle" in d]


def knees(move=0):
    """Knees of the hangers with brackets, bolts and jackets, moved with the axles."""
    return [(d, Pos(move, 0, 0) * t) for d, t in frame(*(str(n) for i in (0, 20) for n in range(1021 + i, 1033 + i)), "1061", "1062", "1071", "1072") if "nee" in d]


def ring(high=360):
    """The welded frame of the battery from above into its shoes: smallest distance to rails, hangers, angles and shoes, and where. Everything else of the house is not there yet."""
    m = F.model(); go = placed(m, "1002", "1003", "1004", "1005", "1006", "1014", "1016", "1031", "1032"); stay = placed(m, "1009", "1010", "1018") + [x for x in frame("1001", "1003", "1004", "1011", "1012", "1013", "1014") if x[0].startswith(("Frame rail", "Plate on", "Axle hanger", "Cross-member"))]; out = {}; size = [box(t) for _, t in stay]
    for z in [*range(high, 0, -STEP), 0]:
        for a, s in go:
            p = Pos(0, 0, z) * s; b = box(p)
            for (n, t), c in zip(stay, size):
                if all(u[0] - NEAR < v[1] and v[0] - NEAR < u[1] for u, v in zip(b, c)):
                    d = p.distance_to(t); k = f"{a} / {n}"
                    if d < out.get(k, (NEAR,))[0]: out[k] = (d, z)
    return sorted((v, z, k) for k, (v, z) in out.items())


def drop(move=0, fitted=0, grow=0):
    """Smallest distance to each part that stays, on the way straight down; 0 is a touch."""
    m = F.model(); stay = [x for x in placed(m, "1002", "1003", "1004", "1005", "1006", "1009", "1010", "1014", "1016", "1031", "1032")] + knees(move) + tubes(move, grow) + [x for x in frame("1011", "1012", "1013") if x[0].startswith(("Axle hanger", "Cross-member"))]; out = {}; size = {id(t): box(t) for _, t in stay}
    for i in (0, 1):
        go = [placed(m, n)[i][1] for n in ("1001", "1013")]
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
    for name, k in [("nothing on the gas outlet", {}), (f"{OUTLET} mm fitted to the gas outlet", dict(fitted=OUTLET)), (f"{OUTLET} mm fitted, axle tube 5 out of place", dict(fitted=OUTLET, grow=CLAMP))]:
        for move in MOVES:
            d = drop(move, **k); a = sorted(d.items(), key=lambda x: x[1])[:4]; rows.append((name, move, a)); print(f"1 {name}, axles moved {move:+d}: " + ("PASSES" if a[0][1] > .01 else "TOUCHES") + "; " + ", ".join(f"{n} {v:.1f}" for n, v in a), flush=True)
    y, h = F.B["fire_floor"]["y"], F.S["axle_hangers"]["inner_faces_y"]; print(f"2 fire floor's main board {y[1] - y[0]} wide between hangers {h[1] - h[0]} apart: {y[0] - h[0]} and {h[1] - y[1]} free")
    for v, z, k in ring()[:9]: print(f"5 ring lowered from above, {v:.1f} at {z} over its seat: {k}")
    rails = [x for x in frame("1001", "1004", "1013", "1014") if x[0].startswith(("Frame rail", "Plate on", "Cross-member"))]
    for n, s in placed(F.model(), "1011", "1012"): v, d = min((s.distance_to(t), d) for d, t in rails); print(f"6 {n}: nearest part of the frame {d}, {v:.1f}")
    for i in (0, 1): n, a = F.bends(F.pipe_points(i)); print(f"4 gas pipe {i + 1}, under the floor from x {F.pipe_points(i)[0][0]:.0f}: {n:.0f} long, {len(a)} bends of " + ", ".join(f"{x:.0f}" for x in a) + " degrees")
    need = max(NUT, HEAD) + WASHER + THREADS; free = 43
    print(f"3 behind the rear cross tube {free} free, the bolt's end needs {need:.1f}, so {free - need:.1f} are left")


if __name__ == "__main__": main()
