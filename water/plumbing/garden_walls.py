# SPDX-License-Identifier: GPL-3.0-or-later
"""One wall in each garden tank, so that the water swings faster than the house on the road.  python water/plumbing/garden_walls.py   writes garden_walls.json
The wall stands across the tank's long side (y), in the middle, with notches at the floor. CALCULATED from linear waves and a lossy opening; trial with water still to come."""
import json, math
from pathlib import Path
import numpy as np, yaml
HERE = Path(__file__).parent; ROOT = HERE.parent.parent; G = 9.81
BOXES = {k: v["box"] for k, v in yaml.safe_load((ROOT / "cad/route/garden_pipes.yaml").read_text(encoding="utf-8"))["tanks"].items()}
T = 5                                              # mm, the tanks' own wall
WALL = dict(t=5, top=330, gap=1, kg_m3=950)         # mm: thick, z of its top edge, play at each side; polyethylene like the tanks
NOTCH = dict(leaf=2, sun=1, root=1); NOTCH_MM = (30, 15)       # notches at the floor, wide and high
ROAD = dict(leaf=12.0, sun=8.0, root=5.0)          # litres on the road, garden/moving-day.md
FULL = dict(leaf=38.9, sun=40.0, root=30.5)        # litres at the filling stop, garden/open_points.py
PUMP = dict(leaf=12.0, sun=3.0, root=3.0)          # L/min while a pulse runs, garden/moving-day.md
BAND = (.8, 1.75)                                  # Hz, where the sway study found the water harmless (reports/gate-2/sway-88.md)
BOUNCE = (2.0, 2.5)                                # Hz, the trailer on its springs, sim/towing/ride.py, ASSUMED there


def inside(n): b = BOXES[n]; return (b[3] - b[0] - 2 * T) / 1000, (b[4] - b[1] - 2 * T) / 1000, b[2] + T, (b[1] + b[4]) / 2      # along x, along y, z of the floor, y of the wall
def deep(n, l): x, y, *_ = inside(n); return l / 1000 / x / y                                                                   # m
def hz(h, w): k = math.pi / w; return math.sqrt(G * k * math.tanh(k * h)) / 2 / math.pi                                          # first wave between two walls w apart
def cell(n): return (inside(n)[1] - WALL["t"] / 1000) / 2


def litres_for(n, f):
    """Fewest litres with which the walled tank still swings at f or faster."""
    lo, hi = .01, 60
    for _ in range(60): m = (lo + hi) / 2; lo, hi = (lo, m) if hz(deep(n, m), cell(n)) >= f else (m, hi)
    return hi


def through(n, g=.15, f=.5, seconds=40):
    """Most litres that pass the notches to one side while the house swings at f with g: both cells as one lossy U-tube. Loss 0.6 as a sharp hole; the water in the notch weighs next to nothing."""
    x, y, *_ = inside(n); a = x * cell(n); hole = NOTCH[n] * NOTCH_MM[0] * NOTCH_MM[1] / 1e6; q = most = 0.0; dt = .001
    for i in range(int(seconds / dt)): head = g * math.sin(2 * math.pi * f * i * dt) * (cell(n) + WALL["t"] / 1000) - 2 * q / a; q += .6 * hole * math.copysign(math.sqrt(2 * G * abs(head)), head) * dt; most = max(most, abs(q)) if i * dt > 10 else most
    return most * 1000


def shift(l, w, h, g=.15): return l * g * w * w / 12 / h      # kg m, how far the leaning water moves its middle, small angles


def drains(n):
    """While the pump draws from one cell: how much lower it stands, mm, and seconds until a pulse has come level again."""
    hole = NOTCH[n] * NOTCH_MM[0] * NOTCH_MM[1] / 1e6; q = PUMP[n] / 60000 / 2; return (q / .6 / hole) ** 2 / 2 / G * 1000


def bend(n, l, g=.5, f=1.5):
    """MPa and mm in the wall, held along its two upright edges, one cell full of l litres pushing at g sideways, the other cell taken as empty, twice for the slap (ASSUMED)."""
    x, *_ = inside(n); h = min(deep(n, l), (WALL["top"] - inside(n)[2]) / 1000); side = 1000 * g * G * cell(n) + 1000 * G * h; p = side * f * 2; t = WALL["t"] / 1000; return p * x * x / 8 / (t * t / 6) / 1e6, 5 * p * x ** 4 / 384 / (8e8 * t ** 3 / 12) * 1000      # 800 MPa, polyethylene for a short push, from memory


def pegs(n, l, g=.5, f=1.5):
    """N on the worst of three pegs at one edge, twice the even share, and MPa of bending in a peg 10 x 10 that is loaded 3 mm from its weld."""
    x, *_ = inside(n); h = min(deep(n, l), (WALL["top"] - inside(n)[2]) / 1000); p = (1000 * g * G * cell(n) + 1000 * G * h / 2) * f * 2; q = p * x * h / 2 / 3 * 2; return q, q * 3 / (10 ** 3 / 6)


def kg(n):
    x, _, z, _ = inside(n); w = x - 2 * WALL["gap"] / 1000; h = (WALL["top"] - z) / 1000; return (w * h - NOTCH[n] * NOTCH_MM[0] * NOTCH_MM[1] / 1e6) * WALL["t"] / 1000 * WALL["kg_m3"] + .04 * .11 * 2 * .005 * 950 + .03      # plate, two ears up to the lid, twelve pegs


def main():
    r = {}
    for n in BOXES:
        x, y, z, mid = inside(n); l = ROAD[n]; h = deep(n, l); u = through(n)
        s, mm = bend(n, FULL[n]); s1, mm1 = bend(n, l)
        r[n] = dict(wall_y=round(mid, 1), x=[BOXES[n][0] + T + WALL["gap"], BOXES[n][3] - T - WALL["gap"]], z=[z, WALL["top"]], litres=l, deep_mm=round(h * 1000), hz_without=round(hz(h, y), 2), hz_with=round(hz(h, cell(n)), 2), hz_with_full=round(hz(deep(n, FULL[n]), cell(n)), 2), litres_for_0_8_hz=round(litres_for(n, BAND[0]), 1),
                    moved_kg_m=dict(without=round(shift(l, y, h), 2), with_wall=round(shift(l, cell(n), h) + u * (cell(n)), 2)), through_the_notches_l=round(u, 2), pump_cell_lower_mm=round(drains(n), 1), pushed_on_the_road=dict(mpa=round(s1, 1), mm=round(mm1, 1)), full_on_one_side=dict(mpa=round(s, 1), mm=round(mm, 1)), pegs_full_on_one_side=dict(n=round(pegs(n, FULL[n])[0]), mpa=round(pegs(n, FULL[n])[1], 1)), climbs_to_z=round(z + h * 1000 + 2 * 95), kg=round(kg(n), 2), shake_that_feeds_the_wave_hz=round(2 * hz(h, cell(n)), 2), wave_along_the_house_hz=round(hz(h, x), 2))
    a = [v["hz_with"] for v in r.values()]; o = dict(tanks=r, kg=round(sum(v["kg"] for v in r.values()), 2), inside_the_band=BAND[0] <= min(a) and max(a) <= BAND[1], moved_without=round(sum(v["moved_kg_m"]["without"] for v in r.values()), 2), moved_with=round(sum(v["moved_kg_m"]["with_wall"] for v in r.values()), 2))
    (HERE / "garden_walls.json").write_text(json.dumps(o, indent=1) + "\n", encoding="utf-8"); return o


if __name__ == "__main__": o = main(); [print(k, v) for k, v in o["tanks"].items()]; print({k: v for k, v in o.items() if k != "tanks"})
