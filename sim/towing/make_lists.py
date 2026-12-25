# SPDX-License-Identifier: GPL-3.0-or-later
"""Weight lists for the sway runs: the interior's list, with its chassis rows taken out and the trailer study's parts ('likely' kg, compare.txt) put in at the places of its frame model
(neck beams from -120 to 2,190 mm behind the pin, risers at 2,190, laps to 3,000, front legs at 2,350, tongue legs from 330 to 3,580 mm behind the ball); places not in that model are ASSUMED.
python sim/towing/make_lists.py short|ball <interior list> <compare.txt>     writes layout_<which>.csv"""
import csv, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; PIN = 2.437; BODY = {"short": 4.676, "ball": 7.726}; HEAD = {"short": "gooseneck, 1 m shorter", "ball": "bumper-pull, tongue 0.5 m longer"}      # room x = 0 lies 2.437 m behind the pin, and as far behind the ball with the longer tongue
# start of the part's name: metres behind the hitch (None: middle of the lower floor, "axle", "rear"), metres above the road, length
AT = {"neck beams": (1.43, 1.55, 2.3), "laps": (2.6, .6, .8), "pin beam": (0, 1.6, .2), "light cross": (1.6, 1.4, 1.5), "cover plates": (2.1, 1.2, .6), "hitch beam": (0, 1.4, .3), "lower rails": (None, .55, 0), "aluminium cross": (None, .6, 0), "joints of": (None, .6, 0), "coating": (1.8, 1.3, 2.2),
      "edge beams": (1.1, 1.85, 2.4), "tank cradles": (3.6, .5, 1), "web plates": (None, .55, 0), "axle hangers": ("axle", .5, 1.2), "gooseneck coupler": (0, 1.2, .2), "chains": (0, .9, .2), "two landing legs": (2.35, 1.0, .3), "rear jacks": ("rear", .5, .4), "extra for two rear": ("rear", .5, .4),
      "sixteen strap": (None, .55, 0), "brackets inside": (None, .55, 0), "two 7000": ("axle", .397, .9), "crossed flats": ("axle", .5, .9), "small metal": (None, .55, 0), "four 16": ("axle", .397, .9), "small parts": ("axle", .397, .9), "extra for four legs": (None, .55, 0),
      "allowance": (2.35, .8, .5), "tongue legs": (1.95, .55, 3.25), "plates and bolts": (2.8, .6, .8), "ball coupler": (.15, .55, .3), "tongue jack": (.6, .7, .2)}


def parts(path, which):
    """Name and likely weight of each chassis part of one trailer."""
    on, out = False, []
    for ln in Path(path).read_text(encoding="utf-8").splitlines():
        if ln and not ln.startswith(" "): on = ln.startswith(HEAD[which])
        m = on and re.match(r"    (\S.*): *(-?\d+), *(-?\d+), *(-?\d+)$", ln)
        if m: out.append((m[1], float(m[3])))
    assert out and len({n for n, _ in out}) == len(out), "parts missing or listed twice for " + which; return out


def main(which, src, comp):
    L = BODY[which]; rows = [r for r in csv.DictReader(open(src, encoding="utf-8")) if r["budget_line"] != "chassis"]; [r.pop("concept", None) for r in rows]; off = []
    for n, kg in parts(comp, which):
        k = [q for q in AT if n.startswith(q)]; assert len(k) == 1, (n, k); x, z, l = AT[k[0]]; X = PIN + L / 2 if x is None else PIN + L - .2 if x == "rear" else x
        rows.append(dict(budget_line="chassis", item=n, kg=kg, room_x_mm="axle" if x == "axle" else round(1000 * (X - PIN)), y_mm=1073, above_road_mm=round(1000 * z), length_mm=round(1000 * (l or L)))); off += [(kg, X)] * (x != "axle")
    with open(HERE / f"layout_{which}.csv", "w", encoding="utf-8", newline="") as f: w = csv.DictWriter(f, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
    m = sum(k for k, _ in off); print(f"{which}: {sum(float(r['kg']) for r in rows):.0f} kg, chassis {sum(float(r['kg']) for r in rows if r['budget_line'] == 'chassis'):.0f}, of it away from the axles {m:.0f} kg with its centre {sum(k * x for k, x in off) / m:.2f} m behind the hitch")


if __name__ == "__main__": main(*sys.argv[1:])
