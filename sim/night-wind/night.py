# SPDX-License-Identifier: GPL-3.0-or-later
"""When may two people sleep in the parked house without ground anchors? Hand sums for wind from the side, shorter gooseneck (SAF-17).
python sim/night-wind/night.py [--write]     (seconds, plain Python; --write renews results.csv)
CALCULATED, a check beside the shell study, not instead of it. Nothing is measured. Forces in N, lengths in m, wind in m/s."""
import csv, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; G = 9.81; AIR = 1.225; SAFE = 1.5          # 1.5 on the wind's force, SAF-17
CD, CL = 2.0, 1.3                                             # side push and roof lift, the severe pair of sim/deck-shell/house.py, from memory of the wind codes, UNREAD
LOW = dict(x=(2.30, 7.25), z=(0.70, 3.40)); NECK = dict(x=(-0.15, 2.30), z=(1.62, 3.40)); WIDE = 2.42      # body behind the hitch pin; shorter gooseneck, rounded
WHEEL = dict(x=5.67, y=1.01); LEG = dict(x=2.35, y=0.75); HITCH = 0.19                                    # middle of the axles, landing legs, share of the weight in front
KG = dict(people=5200.0, empty=4500.0)                        # two people asleep, water low, 120 kg of belongings inside; lightest, as in the shell study. ASSUMED
GRIP = {"dry, hard": 0.5, "wet, hard": 0.4, "wet grass": 0.3, "ice": 0.1}       # tyres and pads, ASSUMED; dew makes grass wet on most nights
SLOPE = 4.0                                                   # degrees, sideways
TRUCK = dict(axle_kg=1400.0, side=5.5, cd=1.0)                # own load on the truck's rear axle, which holds the ball; half of its side, m2, ASSUMED
PARK = dict(slope=1.0, roll=3.0, off=0.05)                    # allowed slope, degrees; rolling on tyres and springs in gusts, as extra degrees; weight off the middle, m, ASSUMED
ERROR = dict(wind=1.92, gust=1.86, times=2.0)                 # error of wind forecasts two hours ahead at weather stations, m/s (arXiv 2609.12228, worst region); strongest gust of an hour against its mean wind (Fovell and Gallagher 2022): SOURCED. Twice that error: ASSUMED
SHELL = {"dry": 20.0, "wet": 15.0}                            # empty house, coupled, level, factor 1.5: shell study, upper values, NOT REVIEWED (faster-anchors.md)
COUNTED = {7: (15, 47), 11: (50, 87), 15: (84, 97)}            # share of nights, %, lowest and highest of Denver, Minneapolis, Seattle, Phoenix, Atlanta: twin study, typical-year wind times 1.86, 2026-12-25, not reviewed
ANCHOR = dict(test=14000.0, arm=0.222, fy=345.0)              # sideways part and arm as in sim/anchor-stand/stand.py
STAKES = [2514, 692, 2396, 698, 1056, 1356, 688]              # lb, 40 x 1 in tent stakes at 45 degrees, seven sites: American Rental Association, SOURCED


def area():
    """Side of the house, m2, height and place of its middle, m; roof, m2."""
    parts = [((p["x"][1] - p["x"][0]) * (p["z"][1] - p["z"][0]), sum(p["z"]) / 2, sum(p["x"]) / 2) for p in (LOW, NECK)]; a = sum(p[0] for p in parts)
    return a, sum(p[0] * p[1] for p in parts) / a, sum(p[0] * p[2] for p in parts) / a, (LOW["x"][1] - NECK["x"][0]) * WIDE


def speed(q): return math.sqrt(2 * max(q, 0) / AIR)


def split(x, coupled=False):
    """Share of a load at x that the wheels and the front carry; the front stands on its legs, or, hitched, on the ball."""
    f = 0.0 if coupled else LEG["x"]; r = (x - f) / (WHEEL["x"] - f); return r, 1 - r


def middle(ball=False):
    """How far the tipping line lies from the middle, at the weight's own place, m. The ball gives no hold against rolling."""
    r, f = split(WHEEL["x"] * (1 - HITCH), ball); return WHEEL["y"] * r + (0 if ball else LEG["y"] * f)


def tips(kg, slope=0.0, safe=SAFE, ball=False, off=0.0):
    """Gust at which the wind side of the house gets light, m/s. It tips over the line from front leg to wheel, or, when hitched and the ball carries the front, over the wheel."""
    a, z, x, roof = area(); half = middle(ball) - off; s = math.radians(slope)
    return speed(kg * G * (half * math.cos(s) - z * math.sin(s)) / safe / (CD * a * z + CL * roof * half))


def slides(kg, grip, coupled=True, slope=0.0, safe=SAFE):
    """Gust at which the rear or the front starts to slide, m/s. Coupled: the truck's rear axle grips too, and the wind also pushes the truck."""
    a, z, x, roof = area(); s = math.radians(slope); mid = (LOW["x"][1] + NECK["x"][0]) / 2; out = []
    for wind, lift, w, own, extra in zip(split(x, coupled), split(mid, coupled), split(WHEEL["x"] * (1 - HITCH), coupled), (0.0, TRUCK["axle_kg"] * coupled), (0.0, TRUCK["cd"] * TRUCK["side"] * coupled)): out.append(speed((grip * math.cos(s) - math.sin(s)) * (kg * w + own) * G / safe / (wind * CD * a + grip * lift * CL * roof + extra)))
    return min(out)


def margin(): return round(ERROR["wind"] * ERROR["gust"] * ERROR["times"], 1)      # how much more than forecast to expect, m/s


def worst(kg, ball=False): return tips(kg, PARK["slope"] + PARK["roll"], ball=ball, off=PARK["off"])      # tipping with everything against us that is allowed; ball: hitched


def rule():
    """Highest forecast gust for sleeping without anchors, m/s, less the margin: not hitched: smaller of the shell study's figure and ours; and ours alone."""
    m = margin(); out = {}
    for k, g in (("dry", "dry, hard"), ("wet", "wet grass")): own = min(worst(KG["people"]), slides(KG["people"], GRIP[g], False, PARK["slope"])); out[k] = (math.floor(min(SHELL[k], own) - m), math.floor(own - m))
    return out


def water(gust=22.0, grip=0.3):
    """Weight to add so that the lightest, uncoupled house does not slide on wet grass at the gust, kg, all along it."""
    a, z, x, roof = area(); q = AIR / 2 * gust ** 2; mid = (LOW["x"][1] + NECK["x"][0]) / 2
    return round(sum(max(0, SAFE * q * (wind * CD * a + grip * lift * CL * roof) / grip / G - KG["empty"] * w) for wind, lift, w in zip(split(x), split(mid), split(WHEEL["x"] * (1 - HITCH)))), -2)


def thick():
    """Solid shaft that does not bend for good at the test, with its plate, mm, and its weight at 1.5 m length, kg."""
    m = ANCHOR["test"] * math.cos(math.radians(40)) * ANCHOR["arm"] * 1000; d = (6 * m / ANCHOR["fy"]) ** (1 / 3); return round(d), round(math.pi / 4 * (d / 1000) ** 2 * 1.5 * 7850, 1)


def stakes():
    """Tent stakes that hold 21 kN together, at the middle and at the worst of the seven sites, if they shared the pull evenly; kg of one."""
    s = sorted(STAKES); return math.ceil(4725 / s[len(s) // 2]), math.ceil(4725 / s[0]), round(math.pi / 4 * 0.0254 ** 2 * 1.016 * 7850, 1)


def leg_side(gust): a, _, x, _ = area(); return AIR / 2 * gust ** 2 * CD * a * split(x)[1]      # push of the wind that the two front legs take, N

def rows():
    a, z, x, roof = area(); r = [("house from the side", "m2 / middle height, m / roof, m2", f"{a:.1f} / {z:.2f} / {roof:.1f}")]
    for who, kg in KG.items():
        r += [(f"{who}, {kg:.0f} kg", "tips, legs carry the front, factor 1.5 / 1, m/s", f"{tips(kg):.1f} / {tips(kg, safe=1):.1f}"), (f"{who}, {kg:.0f} kg", "tips, ball carries the front / and rolling, 1 degree, 5 cm off, m/s", f"{tips(kg, ball=True):.1f} / {worst(kg, True):.1f}"), (f"{who}, {kg:.0f} kg", "tips, not hitched, rolling, 1 degree, 5 cm off, m/s", f"{worst(kg):.1f}"), (f"{who}, {kg:.0f} kg", "slides, not hitched, 1 degree, dry hard / wet grass, m/s", f"{slides(kg, 0.5, False, 1.0):.1f} / {slides(kg, 0.3, False, 1.0):.1f}"), (f"{who}, {kg:.0f} kg", f"tips on a slope of {SLOPE:.0f} degrees, factor 1.5, m/s", f"{tips(kg, SLOPE):.1f}")]
        for g, f in GRIP.items(): r += [(f"{who}, {kg:.0f} kg", f"slides on {g}, coupled / not coupled, factor 1.5, m/s", f"{slides(kg, f):.1f} / {slides(kg, f, False):.1f}"), (f"{who}, {kg:.0f} kg", f"slides on {g}, slope {SLOPE:.0f}, coupled, m/s", f"{slides(kg, f, True, SLOPE):.1f}")]
    r += [("forecast", "margin, m/s", margin())] + [("forecast gust without anchors, m/s", f"{k}: smaller of both studies / ours alone", "{} / {}".format(*v)) for k, v in rule().items()]
    r += [("side push on the front legs", "at 15 / 22 m/s, N", f"{leg_side(15):.0f} / {leg_side(22):.0f}")]
    return r + [("instead of anchors at 22 m/s, wet", "water, kg", f"{water():.0f}"), ("shaft that stays straight", "mm / kg", "{} / {}".format(*thick())), ("tent stakes for one anchor", "middle site / worst site / kg each", "{} / {} / {}".format(*stakes()))]


if __name__ == "__main__":
    for x in rows(): print(*x, sep=" | ")
    if "--write" in sys.argv:
        with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(("part", "number", "value")); w.writerows(rows())
