# SPDX-License-Identifier: GPL-3.0-or-later
"""One lithium unit low in a notch in each long side behind the wheels: what it does to straps, anchors, rear jacks and pads (SAF-17, SAF-16).
python sim/battery-and-straps/near.py [--write]     (seconds, plain Python; --write renews results.csv and near.svg)
CALCULATED by hand formulas. Nothing is measured or drawn in CAD. Forces in N, lengths in m; x from the hitch pin to the rear, y from the middle line, z above the ground."""
import csv, importlib.util, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; G = 9.81
spec = importlib.util.spec_from_file_location("spot", HERE.parent / "home-spot/spot.py"); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
H, N, R = P.H, P.N, P.R
SIDE, REAR, TYRES = 1.21, 7.26, (4.83, 6.51)                  # outside of the long wall and of the rear wall; both rear tyres together: sim/strap-bracket/bracket.py
NOTCH = dict(x=(6.57, 7.26), y=(0.81, SIDE)); UNIT = dict(wide=0.465, deep=0.247)      # layout x 4,133 to 4,823 is 6,570 to 7,260 behind the pin; Discover unit: branch gate2/battery-on-board
LOW = (0.25, 0.42)                                            # underside of the unit: 445 mm under the floor's underside or its top; which one is not said there
BAR = dict(y=0.774, z=0.615); OUT = 1.507                     # strap's upper end, anchor
PLACES = {"rear as planned": 7.10, "between": 6.815, "ahead of the wheels": 4.56}      # rear pair of straps
KG_LIST = 412.0                                               # today's battery in the weight list
CASES = {"as counted until now": (0.190, 0.0), "notches, first count": (0.193, 490 - KG_LIST), "notches, lean": (0.197, 431 - KG_LIST)}      # hitch share, extra kg: same branch, sections 4 and 5
DOOR = (3.48, 4.24)                                           # front door, door side
FOOT = dict(radius=0.90, half=0.225)                          # tripod of anchor-stand.md and half its pad


def gap(place):
    """Shortest level distance from the anchor's head to the unit, m; the unit stands in the middle of the notch, at the outer face."""
    m = sum(NOTCH["x"]) / 2; a, b = m - UNIT["wide"] / 2, m + UNIT["wide"] / 2; x = PLACES[place]; return round(math.hypot(max(a - x, 0, x - b), OUT - SIDE), 2)


def strap_at(y): return round(BAR["z"] * (OUT - y) / (OUT - BAR["y"]), 2)      # height of a strap that runs straight out, m


def blocked(place): return NOTCH["x"][0] < PLACES[place] < NOTCH["x"][1] and strap_at(SIDE - UNIT["deep"]) > min(LOW)      # strap would run through the unit


def heavier(case, gust=22.0):
    """Straps, limits and front pads with the new weight and hitch share."""
    share, more = CASES[case]; keep = N.HITCH, R.N.HITCH, dict(N.KG), dict(R.N.KG), H.KG
    N.HITCH = R.N.HITCH = share; N.KG.update({k: v + more for k, v in keep[2].items()}); R.N.KG.update(N.KG); H.KG = N.KG["people"]
    try:
        (pw, ww), (pf, wf) = H.loads(gust); c = H.cases(); hold = P.GRIP; pull = math.cos(P.LEAN) + hold * math.sin(P.LEAN)
        return dict(front=round((pf - hold * wf) / pull), lost=P.front_lost(gust, 3.89), lost_limit=P.limit(lost=True), wheels=pw - hold * ww, legs=pf - hold * wf, front_kg=round(H.KG * N.split(N.WHEEL["x"] * (1 - share))[1]), dry=c["rubber, dry asphalt"][1], ribs=c["ribs, wet lawn, firm clay"][1], wet=c["rubber, wet asphalt"][1])
    finally: N.HITCH, R.N.HITCH = keep[:2]; N.KG.update(keep[2]); R.N.KG.update(keep[3]); H.KG = keep[4]


def rear_strap(place, case="as counted until now", gust=22.0):
    """Pull along the rear strap so that front and rear both stay, turning round the front strap at 1.97; the middle strap is not counted, N."""
    h = heavier(case, gust); f, b = P.EYES["front, both sides"][0], PLACES[place]; need = (max(0, h["wheels"]) * (N.WHEEL["x"] - f) + max(0, h["legs"]) * (N.LEG["x"] - f)) / (b - f); return round(need / (math.cos(P.LEAN) + P.GRIP * math.sin(P.LEAN)))


def foot_and_tyre(x, turned=False):
    """Pad under the tripod's foot beside the rear tyres, m: how far it lies clear of them (minus: it stands in the tyre). turned: this foot set 82 degrees off the inward direction instead of 60."""
    a = math.radians(82 if turned else 60); way = 1 if x < N.WHEEL["x"] else -1; fx, fy, half = x + way * FOOT["radius"] * math.sin(a), OUT - FOOT["radius"] * math.cos(a), FOOT["half"]
    ends = TYRES[0] - fx - half if way > 0 else fx - half - TYRES[1]; return round(max(ends, fy - half - 1.13), 2)


def turned_legs(angles=(82, 190, 300)):
    """Shares of the pull on three legs that stand at these angles, all 0.90 m out; a third each when they stand evenly."""
    a, b, c = angles; w = [math.sin(math.radians(c - b)), math.sin(math.radians(a + 360 - c)), math.sin(math.radians(b - a))]; return tuple(round(v / sum(w), 2) for v in w)


def rows():
    r = [(f"rear pair: {p}, x {x:.3f}", k, v) for p, x in PLACES.items() for k, v in (("strap runs through the unit", "yes" if blocked(p) else "no"), ("anchor head to unit, m", gap(p)), ("pull at 22 m/s, N", rear_strap(p)))] + [("strap", "height at the unit's back / face, m", f"{strap_at(SIDE - UNIT['deep'])} / {strap_at(SIDE)}")]
    r += [("test tripod, foot beside the tyres", f"{t}: clear of it, m, anchor at 7,100 / 6,815 / 4,560 / 3,890", " / ".join(str(foot_and_tyre(x, turned)) for x in (7.10, 6.815, 4.56, 3.89))) for t, turned in (("as drawn", False), ("turned outward", True))] + [("turned tripod", "share of the pull on each leg", " / ".join(map(str, turned_legs())))]
    for c in CASES: h = heavier(c); r += [(c, "front strap / middle one with the front lost, 22 m/s, N", f"{h['front']} / {h['lost']}"), (c, "next strap over 14 kN from, m/s", h["lost_limit"]), (c, "on the front legs, kg", h["front_kg"]), (c, "pads hold to: dry asphalt / firm lawn / wet asphalt, m/s", f"{h['dry']} / {h['ribs']} / {h['wet']}"), (c, "rear pair ahead of the wheels, 22 m/s, N", rear_strap("ahead of the wheels", c))]
    return r


def svg():
    k = 150; X = lambda x: 40 + k * (x - 1.6); Y = lambda y: 265 - k * y; o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 340" font-family="sans-serif" font-size="13"><rect width="940" height="340" fill="#fff"/>']
    rect = lambda a, b, c, d, f: o.append(f'<rect x="{X(a):.1f}" y="{Y(d):.1f}" width="{k * (b - a):.1f}" height="{k * (d - c):.1f}" fill="{f}" stroke="#222" stroke-width=".7"/>'); text = lambda x, y, s: o.append(f'<text x="{X(x):.1f}" y="{Y(y):.1f}">{s}</text>')
    rect(1.6, REAR, 0, SIDE, "#f3efe6"); text(1.7, 0.1, "house, door side, front on the left")
    for a in (5.22, 6.12): rect(a - 0.39, a + 0.39, 0.89, 1.13, "#424242")
    rect(*NOTCH["x"], *NOTCH["y"], "#fff"); m = sum(NOTCH["x"]) / 2; rect(m - UNIT["wide"] / 2, m + UNIT["wide"] / 2, SIDE - UNIT["deep"], SIDE, "#ffb74d"); text(6.6, 0.68, "battery unit"); rect(*DOOR, SIDE, 1.60, "#ffe082"); text(DOOR[0], 1.66, "door, steps"); text(5.4, 0.74, "wheels")
    for x, c, n in ((1.97, "#1565c0", "front"), (3.265, "#1565c0", "middle"), (4.56, "#2e7d32", "new"), (7.10, "#c62828", "blocked")): o.append(f'<line x1="{X(x):.1f}" y1="{Y(BAR["y"]):.1f}" x2="{X(x):.1f}" y2="{Y(OUT):.1f}" stroke="{c}" stroke-width="3"/><circle cx="{X(x):.1f}" cy="{Y(OUT):.1f}" r="7" fill="{c}"/>'); text(x - 0.12, 1.62 if n != "middle" else 1.60, n)
    o.append('<text x="40" y="300">Seen from above, one side. Red: rear strap as planned, it would run through the battery.</text><text x="40" y="320">Green: proposed, a cross-member ahead of the wheels at 4,560. Not a build drawing.</text></svg>'); return "\n".join(o) + "\n"


if __name__ == "__main__":
    for x in rows(): print(*x, sep=" | ")
    if "--write" in sys.argv:
        with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(("part", "number", "value")); w.writerows(rows())
        (HERE / "near.svg").write_text(svg(), encoding="utf-8", newline="\n")
