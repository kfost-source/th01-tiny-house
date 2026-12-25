# SPDX-License-Identifier: GPL-3.0-or-later
"""The gas pipe behind the settled battery place (DEC-055), and a flattened piece as reserve: room, friction and strength. Mechanics only, hand sums."""
import math, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]
import floor_vent as F  # noqa: E402

INNER, WALL = 80., 1.             # mm: size asked by MG's manual, 6.3.5; wall ASSUMED
HIGH = 50.                        # mm inside, height of the flat piece. ASSUMED
UNDER = 558.                      # mm above the road, underside of the cross tube, floor-pack-road.md, branch gate3/floor-pack-road
TOPS = (436., 386.)               # mm, top of the axle tube, planning height and the lower one of floor-battery-duct.md
AIR = (13., 15.)                  # mm to the cross tube and to the axle tube. ASSUMED
BUILD = 5.                        # mm, building tolerance of the axle tube, trailer study, ASSUMED
OUTLET = (507., 527.)             # mm, middle of MG's outlet, measured in a picture, 10 mm of error either way
AH, LENGTHS = 230, (8.4, 8.2)     # one cell; the longest pipe of the two-place way and the shorter of the one-place way (8.3 and 8.2 by ways.py), m
FALL, REACH = .02, 150.           # slope; mm from the battery's end to beyond the axle tube, x 3,397 to 3,544
PIECE = .6                        # m, length of the flat piece. ASSUMED
SPOIL = .2                        # loss of each change of shape, in dynamic pressures. ASSUMED

PATH = ((3397., 527.), (3544., 500.), (3775., 431.), (4450., 427.), (4890., 505.))      # x, middle z, mm: outlet, axle tube's far edge, front of the dirty tank, low point with the drain cap, rear guard bar. DEC-055, branch gate2/floor-pack 9c322a56
TUBE_X, TANK, JACKET = 3652., 547., 25.      # mm: rear cross tube, tank's underside (branch gate2/quick-drain), mineral wool round the pipe under the tank


def flat():
    """Straight part of the width, whole inner width, perimeter; mm. Same area as the round pipe."""
    a = math.pi * INNER ** 2 / 4; s = (a - math.pi * HIGH ** 2 / 4) / HIGH
    return s, s + HIGH, 2 * s + math.pi * HIGH


def window(high, top):
    """Lowest and highest place for the pipe's middle, mm above the road."""
    half = high / 2 + WALL; return top + BUILD + AIR[1] + half, UNDER - AIR[0] - half


def play(outlet, top):
    """mm of play if the flat piece's floor also lies no higher than the outlet's, so that water runs away from the battery."""
    lo, hi = window(HIGH, top); return min(hi, outlet - (INNER - HIGH) / 2 - FALL * REACH) - lo


def settled(outlet_z=PATH[0][1]):
    """mm of air over the axle tube's far edge, under the rear cross tube, under the tank with the jacket on; then the slope of each stretch, mm a metre, minus is falling."""
    way = ((PATH[0][0], outlet_z), *PATH[1:]); half = INNER / 2 + WALL; slope = [(b[1] - a[1]) / (b[0] - a[0]) * 1000 for a, b in zip(way, way[1:])]
    return way[1][1] - half - TOPS[0] - BUILD, UNDER - way[1][1] - slope[1] / 1000 * (TUBE_X - way[1][0]) - half, TANK - way[2][1] - half - JACKET, slope


def friction(cells, length, bends=5):
    """kPa in the pipe: round all the way, and with the flat piece."""
    q, v, p = F.duct(AH, cells, INNER / 1000, length, bends, bed=False); dyn = .5 * F.RHO * v * v / 1000
    across = math.pi * INNER ** 2 / flat()[2]
    return p, p + dyn * (2 * SPOIL + .03 * PIECE * 1000 * (1 / across - 1 / INNER))


def bending(kpa):
    """N/mm2, the worst of flat side and round end; the whole ring, ends free to turn."""
    p = kpa / 1000; a = flat()[0] / 2; r_ = HIGH / 2
    mid = p * (a ** 3 / 6 + math.pi / 4 * r_ * a * a + a * r_ * r_) / (a + math.pi / 2 * r_); end = mid - p * (a * a / 2 + a * r_)
    return 6 * max(abs(mid), abs(end)) / WALL ** 2


def report():
    s, w, _ = flat()
    o = ["Flat piece of gas pipe over the axle tube. HAND SUM, CALCULATED from ASSUMED sizes; nothing drawn, built or tested. Says nothing about people. Written by sim/fire/pipe_flat.py."]
    o.append(f"Same area as {INNER:.0f} mm round: {HIGH:.0f} mm high and {w:.0f} wide inside, {HIGH + 2 * WALL:.0f} x {w + 2 * WALL:.0f} outside")
    for z in (527., 517.): a, u, t, f = settled(z); o.append(f"SETTLED PLACE, round pipe, outlet at {z:.0f}: {a:.0f} mm of air over the axle tube after {BUILD:.0f} of tolerance, {u:.0f} under the rear cross tube, {t:.0f} between jacket and dirty tank | slopes, mm a metre: " + ", ".join(f"{x:.0f}" for x in f))
    o.append("RESERVE, earlier place with the cross tube right behind the battery:")
    o.append(f"Middle of MG's outlet: {OUTLET[0]:.0f} to {OUTLET[1]:.0f} mm above the road")
    for top in TOPS:
        for n, h in (("round", INNER), ("flat", HIGH)):
            lo, hi = window(h, top); o.append(f"  axle tube top {top:.0f}, {n}: middle between {lo:.0f} and {hi:.0f}, {hi - lo:.0f} mm of play; drop from the outlet to the middle of that {OUTLET[0] - (lo + hi) / 2:.0f} to {OUTLET[1] - (lo + hi) / 2:.0f} mm")
        o.append(f"    flat, floor no higher than the outlet's: play {play(OUTLET[0], top):.0f} to {play(OUTLET[1], top):.0f} mm for the outlet's lowest and highest place")
    for c in (1, 2):
        for l in LENGTHS: a, b = friction(c, l); o.append(f"  {c} cell(s) of {AH} Ah at the peak, {l} m, five bends: {a:.1f} kPa round, {b:.1f} with the flat piece")
    o.append(f"Bending of the flat side at 10 kPa: {bending(10):.0f} N/mm2; stainless 316 yields at about 205 cold, less when hot")
    return "\n".join(o) + "\n"


if __name__ == "__main__": (HERE / "pipe_flat.txt").write_text(report(), encoding="utf-8"); print(report())
