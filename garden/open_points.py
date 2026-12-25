# SPDX-License-Identifier: GPL-3.0-or-later
"""The garden's last open points for the house drawing on floor plan 5: places in mm and the sums behind them (reports/gate-3/garden-open-points.md).   python garden/open_points.py
x from the front wall, y from the sun wall, z from the lower floor. CALCULATED from the CAD route's sizes and ASSUMED loads; design stage, trial still to come. garden/open_points_fit.py tries the same places in the 3D model."""
from math import cos, atan, pi

# ---- 1. pipes in the strip between sun wall and machine: middle of each line at x 3,161, and how it falls
X0, X1, X2 = 3161, 3250, 4132                                                  # wall side end; where the steeper piece starts; the far return's drop
FALL, STEEP = .15, .50
Z = {"far": 377.5, "near": 420.5, "supply": 455.5, "feed root": 476.5, "feed leaf": 493, "feed sun": 509.5}
OUT = {"far": 36, "near": 36, "supply": 22, "feed root": 12.7, "feed leaf": 12.7, "feed sun": 12.7}
SHOE = dict(x=(3248.5, 3265.1), top=394.3, plate_top=421, plate_y=4)           # wall shoe GRW-DOS-2121 of the machine's road holder; the bar's top is 391
BACK_RAIL, WHEEL = 517.7, dict(top=172, x=2110)                                # underside of the rack's back rail, y 0 to 25, x 1,600 to 3,130; wheel cover


def z(line, x):
    """Middle of a line. Returns and the shelf's supply are steeper from x 3,161 to 3,250, so that they clear the shoe and still pass under the rack's back rail."""
    if x <= X0 or line.startswith("feed"): return Z[line] - FALL * (X0 - x)
    return Z[line] + STEEP * (min(x, X1) - X0) + FALL * max(0, x - X1)


def half(line, x): s = STEEP if x > X0 and not line.startswith("feed") else FALL; return OUT[line] / 2 / cos(atan(s))      # half its height, cut upright


def gaps():
    g = {"far return over the shoe": z("far", SHOE["x"][0]) - half("far", SHOE["x"][0]) - SHOE["top"], "highest feed under the back rail": BACK_RAIL - z("feed sun", 3130) - half("feed sun", 3130), "far return over the wheel cover": z("far", WHEEL["x"]) - half("far", WHEEL["x"]) - WHEEL["top"]}
    n = list(Z)
    for a, b in zip(n, n[1:]): g[f"{a} to {b}"] = min(z(b, x) - half(b, x) - z(a, x) - half(a, x) for x in (2300, 3000, X0) + ((3200, 3240) if b in ("near", "supply") else ()))
    return g


# ---- 2. leaf tank: levels, and what a torn seal lets out
FLOOR, AREA, OVER = 13.0, .160 * .730, 42.5                                    # inside floor, m2, litres at the overflow's edge
IN_FLIGHT = dict(leaf=(4.0, 8.0), sun=(1.5, 1.5), root=(1.5, 1.5))             # litres that come back: after a pulse, after a long run (garden/moving_day.py)
REST = 5                                                                       # minutes a loop's pump has to rest before its feed valve may open: one change-over contact gives current to the pump or to the valve, by wire
STOP = dict(sun=(40.0, 41.0), leaf=(38.9, 39.9), root=(30.5, 31.5))            # litres, read with the pump at rest: the level unit stops filling; a second float shuts the valve by wire
BATCH = 20.0                                                                   # litres the dosing machine sends at a time
BRIM = dict(sun=(42.5, 49.9), leaf=(41.3, 48.3), root=(33.0, 35.9))            # overflow's edge, brim; the leaf tank without the 1 L that the inner box takes
WELL = dict(x=(1893, 1961), y=(13, 95), z=(165, 385), t=3)                     # inner box round the ends of both returns, welded to the tank's rear and sun walls and closed below


BOX_AREA = .068 * .082                                                         # m2 that the inner box takes from the leaf tank above z 165
def height(litres, box=False): h = FLOOR + litres / AREA; return h if not box or h < WELL["z"][0] else WELL["z"][0] + (litres - held(WELL["z"][0])) / (AREA - BOX_AREA)      # mm from the floor, sun tank; box: leaf tank
def held(z_mm): return (z_mm - FLOOR) * AREA


def lost():
    """Litres a torn seal at the lower return lets out of the full tank by itself; the pump's own flow comes on top until a leak sensor stops it."""
    full = STOP["leaf"][0]; hole = lambda zc: held(height(full, True)) - held(zc - 18); w = WELL; inside = (w["x"][1] - w["x"][0] - w["t"]) * (w["y"][1] - w["y"][0] - w["t"]) / 1e6
    pipe = pi * .016 ** 2 * 1000                                               # litres a metre
    run = lambda line: max(0, (WELL["z"][1] - z(line, 1966)) / FALL) / 1000
    old = 367 - FALL * (X0 - 1966); return {"as drawn before": held(height(OVER)) - held(old - 18), "only the higher route": hole(z("far", 1966)), "with the inner box": inside * (WELL["z"][1] - z("far", 1966) + 18) + pipe * (run("far") + run("near"))}


# ---- 3. root tray in one piece, tilted to its front corner on the walkway side
PAN = dict(x=(2123, 3098), y=(0, 780), low=546.1, rim=60, tilt=.04)             # low: underside at the corner x 2,123, y 780; a flat bar 80 x 3 mm lies between it and the front rail
OUTLETS = ((2140, 720, 0), (2140, 600, 12))                                    # x, y, height of the outlet's lip above the pan's inside
GUTTER, TANK_TOP = 700, 515                                                    # underside of the vines' gutter, y 0 to 150; top of the drinking tank
under = lambda x, y: PAN["low"] + PAN["tilt"] * ((x - PAN["x"][0]) + (PAN["y"][1] - y))


def standing(off, tilt=PAN["tilt"], corners=((0, 780),)):
    """Litres left in a smooth tray of 975 x 780 mm when the house leans by `off` in the worst way along and across; outlets at the given corners (x, y from the tray's low corner). Tilt acts toward the corner x 0, y 780."""
    n, best = 60, 0
    for sx in (-1, 1):
        for sy in (-1, 1):
            f = lambda x, y: (tilt + sx * off) * x + (tilt + sy * off) * (780 - y)
            lip = min(f(*c) for c in corners); best = max(best, sum(max(0, lip - f((i + .5) * 975 / n, (j + .5) * 780 / n)) for i in range(n) for j in range(n)) * 975 * 780 / n / n / 1e6)
    return best


def blocked(notch=52, clay=.45):
    """Litres in the tilted tray when both outlets are blocked, up to a notch in the rim at the low corner; clay leaves 45% of its place to water (ASSUMED)."""
    n = 80; return clay * sum(max(0, notch - PAN["tilt"] * ((i + .5) * 975 / n + (j + .5) * 780 / n)) for i in range(n) for j in range(n)) * 975 * 780 / n / n / 1e6


# ---- 4. lamps over the trays
BAG = (2790, 3110, 250, 550, 1700, 2100)                                       # eye and skin rinse, 22.5 L, floor plan 5
UPPER = dict(x=(1640, 2640), y=(180, 255, 330, 405, 480), z=1820, wide=20)     # five rails, low side of each; two 480 mm strips on each, 28 V
LOWER = dict(x=(1965, 2965), y=(180, 255, 330, 405, 480), z=1320, wide=20)     # the same again below; cables of both leave at the front end
ARMS = dict(upper=(1700, 2580), lower=(2020, 2720), y=(150, 774), top=((52, 2400)))      # x of the two arms on each lamp rail; a rod of 10 mm runs from each arm's rear end, y 150, to the vines' top rail
CATCH = (2775, 3100, 235, 565, 1655, 1690)                                     # catch tray under the rinse, with a hose of 16 mm inside, down behind the trays at x 3,142, y 560 to the floor tray


def light(): return dict(before=6 * 219, now=20 * 76 * 20 / 23)       # umol/s: bar 219 at 70 W SOURCED; strip 76 at 23 W, 3.3 umol/J SOURCED (reports/gate-3/garden-lamps.md)


if __name__ == "__main__":
    for n in Z: print(f"{n}: middle at x 3,161 z {Z[n]}, x 3,250 {z(n, 3250):.1f}, x 2,150 {z(n, 2150):.1f}, x 2,050 {z(n, 2050):.1f}, x 1,950 {z(n, 1950):.1f}")
    print("far return at its drop, x 4,132:", round(z("far", 4132), 1), "| near return at its drop, x 3,276:", round(z("near", 3276), 1), "| supply at its rise, x 3,244:", round(z("supply", 3244), 1))
    print("gaps, mm:", {k: round(v, 1) for k, v in gaps().items()})
    for n, (a, b) in STOP.items(): f, (o, br) = IN_FLIGHT[n], BRIM[n]; print(f"{n}: stop {a} L, second float {b}, overflow {o}, brim {br}; if the pump had run while filling: {a + f[0]} after a pulse, {a + f[1]} after a long run, over the edge {max(0, a + f[1] - o)}")
    lo = 33 - BATCH; hi = STOP["leaf"][0] - BATCH; print("leaf tank, a stop low enough for a running pump: 33 L, so a batch starts at", lo, "L and lasts", round((lo - 2 - 4) / (22.5 * .4 / 24)), "h; with the change-over contact it starts at", round(hi, 1), "L and lasts", round((hi - 2 - 4) / (22.5 * .4 / 24)), "h")
    print("heights, mm: sun wall", {v: round(height(v)) for v in (20, 40, 41, 42.5)}, "leaves", {v: round(height(v, True)) for v in (18.9, 38.9, 39.9, 41.3)}, "in the narrow tank:", {v: round(21 + v / (.162 * .487)) for v in (30.5, 31.5, 33)})
    print("lost at a torn seal, L:", {k: round(v, 1) for k, v in lost().items()})
    print("standing in the root trays, L, house 3% off: level with one outlet at x 0, y 480:", round(standing(.03, 0, ((0, 480),)), 1), "| level, outlets at both front corners:", round(standing(.03, 0, ((0, 0), (0, 780))), 1), "| tilted 4%:", round(standing(.03), 1), "| tilted, 5% off:", round(standing(.05), 1), "| both outlets blocked:", round(blocked(), 1))
    print("root pan, underside:", {(x, y): round(under(x, y), 1) for x in PAN["x"] for y in PAN["y"]}, "| rim under the gutter:", round(GUTTER - under(3104, 0) - 60, 1), "| lowest rib over the drinking tank:", round(under(2367, 762) - 25.4 - TANK_TOP, 1))
    print("lamp light, umol/s:", {k: round(v) for k, v in light().items()}, "| rails to the rinse:", BAG[0] - UPPER["x"][1], "mm; lower rails reach", LOWER["x"][1] - BAG[0], "mm under it, at 28 V")
