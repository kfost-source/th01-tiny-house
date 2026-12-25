# SPDX-License-Identifier: GPL-3.0-or-later
"""Ground anchors that can be used again at every stop (SAF-17): pull them straight up through an arm under the floor, so that their shaft does not bend, and stop sliding with short pins through the pads.
python sim/reusable-anchors/reuse.py [--write]     (seconds, plain Python; --write renews results.csv and arm.svg)
CALCULATED by hand formulas, inputs with their source. Nothing is measured. Forces in N, lengths in m unless marked mm. Wind and house come from sim/night-wind/night.py."""
import csv, importlib.util, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; G = 9.81
spec = importlib.util.spec_from_file_location("night_wind", HERE.parent / "night-wind/night.py"); N = importlib.util.module_from_spec(spec); spec.loader.exec_module(N)
GUST = 22.0; UNEVEN = 1.6                                     # SAF-17; hardest strap against the mean, sim/deck-shell/shell_house.py
OUT = 1.507; RAIL = 0.725                                     # anchor and rail from the house's middle line, sim/strap-bracket/bracket.py
TEST = 7000.0; FAIL = 10500.0                                 # straight pull on the spot, and what nothing may break at: proposed here
ARM = dict(h=100.0, b=50.0, t=6.0, long=1.55, fy=240.0)       # aluminium box 6061-T6, mm; no welds
ROD = dict(d=20.0, k=0.20)                                    # threaded rod M20; friction number ASSUMED
FOLD = 11.1                                                   # for a 152 mm plate on a rod: from the review's sum, 8 kN at 3.4 mm
SHAFT = dict(d=19.05, fy=345.0, long=1.22, helix=0.152, plate=4.8, head=0.10, lean=5.0)      # anchor 48 x 3/4 in with a 6 in plate, of the approved kind (Florida list); plate thickness ASSUMED; mm and m; lean: degrees off straight, ASSUMED
SOIL = dict(moist=18000.0, soaked=8200.0, cone=30.0)          # N/m3; half angle of the soil lifted, degrees, ASSUMED
PIN = dict(d=0.025, long=0.60, count=8, clay=20000.0)         # steel pins, four through each big front pad; soft wet clay, Pa, ASSUMED
GROUP = 0.7                                                   # pins in one pad stand close and share badly, ASSUMED
PAD = dict(side=0.70, kg=12.0); LOAN = 15.0                  # front pads, m and kg; driver with its bar, spanner, sledge, pin puller, kg, ASSUMED
OLD = 20 + 18 + 18 + 21 + 23 + 8                              # slanted way, kg: anchors, side plates, tripod, test tools, straps and turnbuckles, driver (anchor-stand.md, strap-bracket.md)
KG = {"arm": 6.9, "rod, nut, load washer, hook": 1.8, "hanger on the rail's bolts": 1.0}; USD = {"anchor": 30, "arm": 70, "rod, load washer, hanger": 100, "pin": 12}      # ASSUMED
MIN = dict(kit=6.0, place=5.0, drive=3.0, arm=2.0, test=3.5, watch=2.5, pin=1.0)      # minutes, one person, ASSUMED; test: tighten, hold one minute, let off; watch: fence, mark, read, as in anchor-stand.py


def pull_up(who="empty", lost=1, gust=GUST):
    """Hardest upward pull on one of three anchors on the wind side, 1.5 on the wind's force already in, front on its legs, everything against us as in night.py; lost: anchors that let go."""
    a, z, x, roof = N.area(); q = N.AIR / 2 * gust ** 2; s = math.radians(N.PARK["slope"] + N.PARK["roll"]); half = N.middle() - N.PARK["off"]
    over = N.SAFE * q * (N.CD * a * z + N.CL * roof * half) - N.KG[who] * G * (half * math.cos(s) - z * math.sin(s)); return round(max(0, over) / (OUT + N.LEG["y"]) * UNEVEN / (3 - lost))


def push_side(who="empty", grip=0.3):
    """What friction does not hold at 22 m/s with 1.5 on wet grass at 1 degree, wheels and front legs, N."""
    a, z, x, roof = N.area(); q = N.AIR / 2 * GUST ** 2; mid = (N.LOW["x"][1] + N.NECK["x"][0]) / 2; g = grip - math.radians(1)
    return tuple(round(max(0, N.SAFE * q * (wind * N.CD * a + grip * lift * N.CL * roof) - g * N.KG[who] * w * G)) for wind, lift, w in zip(N.split(x), N.split(mid), N.split(N.WHEEL["x"] * (1 - N.HITCH))))


def near_leg(pull, who="empty", x=1.97):
    """Load on the front leg beside an anchor that is pulled against the house, N; before and during."""
    own = N.KG[who] * G * N.split(N.WHEEL["x"] * (1 - N.HITCH))[1] / 2; front = N.split(x)[1]; return round(own), round(own + pull * front * (OUT + N.LEG["y"]) / (2 * N.LEG["y"]))


def fold(): return round(250.0 * SHAFT["plate"] ** 2 / 4 * FOLD, -2)      # pull that folds the anchor's round plate, N, even pressure, steel 250 N/mm2


INNER = 0.10                                                  # inner end stops here, so that the arm from the other side fits


def arm(pull):
    """Arm hung under the rail, inner end pressing up against the cross-member's middle: bending there against yield, and what the hanger and the cross-member take."""
    a = ARM; i = (a["b"] * a["h"] ** 3 - (a["b"] - 2 * a["t"]) * (a["h"] - 2 * a["t"]) ** 3) / 12; stress = pull * (OUT - RAIL) * 1000 / (i / (a["h"] / 2))
    return dict(factor=round(a["fy"] / stress, 2), hanger_n=round(pull * (OUT - INNER) / (RAIL - INNER)), inner_n=round(pull * (OUT - RAIL) / (RAIL - INNER)))


def shaft():
    """Bending of the anchor's shaft when the rod leans a little, and the limit, N m; and the plain pull, N/mm2, all at the test."""
    s = SHAFT; return round(TEST * math.sin(math.radians(s["lean"])) * s["head"]), round(s["fy"] * s["d"] ** 3 / 6000), round(TEST / (math.pi / 4 * s["d"] ** 2))


def cone(wet=False, deep=1.12): r = deep * math.tan(math.radians(SOIL["cone"])); return round(math.pi * r * r * deep / 3 * SOIL["soaked" if wet else "moist"], -2)      # weight of the soil an anchor lifts, N, without the soil's own hold


def pin(): return round(0.414 * 9 * PIN["clay"] * PIN["d"] * (PIN["long"] - 1.5 * PIN["d"]), -1)      # side push one short pin holds in soft clay, N (Broms, short pile, free head)


def hand(): return round(ROD["k"] * ROD["d"] / 1000 * TEST)      # torque on the nut at the test, N m


def weight():
    anchor = (math.pi / 4 * (SHAFT["d"] / 1000) ** 2 * SHAFT["long"] + math.pi / 4 * SHAFT["helix"] ** 2 * SHAFT["plate"] / 1000) * 7850; pins = PIN["count"] * math.pi / 4 * PIN["d"] ** 2 * PIN["long"] * 7850
    return dict(anchor=round(anchor, 1), six_all=round(6 * (anchor + sum(KG.values())) + pins + 2 * PAD["kg"] + LOAN), slanted_all=OLD, pins=round(pins), usd=6 * (USD["anchor"] + USD["arm"] + USD["rod, load washer, hanger"]) + PIN["count"] * USD["pin"])


def minutes(n=6): one = MIN["place"] + MIN["drive"] + MIN["arm"] + MIN["test"] + MIN["watch"]; return round(MIN["kit"] + n * one + PIN["count"] * MIN["pin"]), one


def rows():
    r = [("upward pull on one anchor, one lost, N", f"{w}, {g:.0f} m/s", pull_up(w, gust=g)) for w in N.KG for g in (GUST, 45.0)]
    r += [("friction misses on wet grass, N", f"{w}: wheels / front legs", "{} / {}".format(*push_side(w))) for w in N.KG] + [("front leg beside the anchor, N", f"{w}: before / at the test / at 10.5 kN", "{} / {} / {}".format(*near_leg(TEST, w), near_leg(FAIL, w)[1])) for w in N.KG] + [("ground under the big pad at the test", "kPa", round(near_leg(TEST, "people")[1] / PAD["side"] ** 2 / 1000)), ("pins, eight in front", "N", round(PIN["count"] * pin() * GROUP)), ("anchor plate folds at", "N", f"{fold():.0f}")] + [(f"arm at {p:.0f} N", k, v) for p in (TEST, FAIL) for k, v in arm(p).items()]
    r += [("anchor shaft at the test", "bending / limit, N m; pull, N/mm2", "{} / {}; {}".format(*shaft())), ("weight of soil lifted, N", "moist / soaked", "{:.0f} / {:.0f}".format(cone(), cone(True))), ("one pin in soft clay", "N", f"{pin():.0f}"), ("nut at the test", "N m", hand())]
    return r + [("weight, kg, and price", k, v) for k, v in weight().items()] + [("minutes, one person", "six / one anchor", "{} / {}".format(*minutes()))]


def svg():
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 330" font-family="sans-serif" font-size="12"><rect width="800" height="330" fill="#fff"/>']; X = lambda y: 60 + 330 * y; Z = lambda z: 270 - 200 * z
    rect = lambda y, z, w, h, c: o.append(f'<rect x="{X(y):.1f}" y="{Z(z + h):.1f}" width="{330 * w:.1f}" height="{200 * h:.1f}" fill="{c}" stroke="#222" stroke-width=".7"/>'); text = lambda y, z, s: o.append(f'<text x="{X(y):.1f}" y="{Z(z):.1f}">{s}</text>')
    rect(0, 0.70, 1.21, 0.17, "#e8e2d5"); rect(1.05, 0.70, 0.16, 0.55, "#e8e2d5"); text(0.05, 0.76, "floor"); text(0.70, 1.0, "wall of the house"); rect(0, 0.45, 0.70, 0.127, "#cfd8dc"); text(0.05, 0.49, "cross-member"); rect(0.70, 0.395, 0.05, 0.305, "#90a4ae"); text(0.80, 0.62, "rail")
    rect(0.05, 0.27, 1.52, 0.10, "#c62828"); rect(0.08, 0.37, 0.06, 0.08, "#8d6e63"); rect(0.69, 0.25, 0.02, 0.36, "#ef9a9a"); rect(0.76, 0.25, 0.02, 0.36, "#ef9a9a"); text(0.15, 0.20, "arm, taken off for the road"); text(0.85, 0.41, "hanger"); rect(1.497, 0.06, 0.02, 0.42, "#1565c0"); rect(1.47, 0.37, 0.075, 0.07, "#fdd835"); text(1.57, 0.44, "nut, load washer"); text(1.60, 0.14, "rod"); o.append(f'<line x1="20" y1="{Z(0)}" x2="780" y2="{Z(0)}" stroke="#5d4037" stroke-width="2"/>'); rect(1.50, -0.24, 0.014, 0.32, "#5d4037"); rect(1.43, -0.22, 0.152, 0.015, "#5d4037"); text(1.62, -0.12, "anchor, drawn shorter")
    o.append('<text x="20" y="322">Cut across half the house. The nut pulls the anchor straight up and presses the house down. Red: ours. Not a build drawing.</text></svg>'); return "\n".join(o) + "\n"


if __name__ == "__main__":
    for x in rows(): print(*x, sep=" | ")
    if "--write" in sys.argv:
        with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(("part", "number", "value")); w.writerows(rows())
        (HERE / "arm.svg").write_text(svg(), encoding="utf-8", newline="\n")
