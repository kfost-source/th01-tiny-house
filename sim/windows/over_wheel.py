# SPDX-License-Identifier: GPL-3.0-or-later
"""A wheel burns under the parked house: how long does the garden window above it last, and what do a ledge, a steel sheet or another glass change? Hand sums on published window tests.
python sim/windows/over_wheel.py          writes over-wheel.md
python sim/windows/over_wheel.py --check  fails when over-wheel.md is out of date"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import windows as W
HERE = Path(__file__).resolve().parent; O = W.C["over_wheel"]; WIDE, HIGH = W.HOLE["garden"]; SILL = 800      # mm above the lower floor, version3.py


def flame(kw): return .235 * kw ** .4 - 1.02 * O["size_m"]      # height, m; Heskestad


def heat(kw, z):
    """On the wall z mm above the lower floor, middle of the flame, kW/m2."""
    w = O["wall"]; most = w["e"] * (1 - math.exp(-w["k"] * kw ** (1 / 3))); r = (z - O["base"]) / 1e3 / flame(kw)
    return most if r <= w["level"] else w["tip"] * r ** (-5 / 3) if r > 1 else most - (r - w["level"]) / (1 - w["level"]) * (most - w["tip"])


def seconds(q, pane): return [1e3 * x / q for x in O["load"][pane]]      # least, middle, once the flames are at full height


def behind_steel(q): s = O["steel"]; return q * s["front"] * s["back"] / (s["front"] + s["back"])      # a bare sheet with air behind passes this on, steady, kW/m2


def behind_wool(q):
    """The same with wool on the sheet's back: sheet as hot as a body that gives back all it gets, far side at 100 C."""
    hot = (q * 1e3 / 5.67e-8) ** .25; return O["wool"]["k"] / (O["wool"]["mm"] / 1e3) * (hot - 373) / 1e3


def kg():
    s = O["steel"]["kg_m3"] / 1e3; w = O["wool"]; c = O["curtain"]; l = O["lip"]; wide, high = ((n + 2 * O["shutter"]["over"]) / 1e3 for n in (WIDE, HIGH)); a = wide * high; sheet = s * O["steel"]["mm"]; d, t = c["tube"]
    return {"ledge": s * O["steel"]["ledge_mm"] * l["deep"] * l["long"] / 1e6 * 1.4, "sheet": a * sheet + O["shutter"]["frame_kg"], "with wool": a * (sheet + w["mm"] / 1e3 * w["kg_m3"] + w["foil_kg_m2"]) + O["shutter"]["frame_kg"],
        "curtain": a * c["kg_m2"] + math.pi * (d - t) * t * wide * s / 1e3 + 2 * high * c["rail_kg_m"] + c["rest_kg"]}      # ledge: 1.4 for folds, hinges, stays


def roll(): c = O["curtain"]; return math.sqrt(c["tube"][0] ** 2 + 4 / math.pi * c["mm"] * (HIGH + 2 * O["shutter"]["over"]))      # cloth all rolled up, mm


def text():
    rows = []; f = lambda x, p: "{:.0f} / {:.0f}".format(*seconds(x, p))
    for n, kw in O["fire_kw"].items():
        q = heat(kw, SILL); rows += [f"| **{n}, {kw:,} kW:** heat at the lower / upper edge of the glass | {q:.0f} / {heat(kw, SILL + HIGH):.0f} kW/m2 |", f"| {n}: outer pane breaks, earliest / middle | {f(q, 'outer')} s |", f"| {n}: second tempered pane, earliest / middle of those that failed | {f(q, 'inner')} s |",
            *[f"| {n}, ledge that takes off {c:.0%}: heat / second pane | {q * (1 - c):.0f} kW/m2 / {f(q * (1 - c), 'inner')} s |" for c in O["lip"]["cut"]], f"| {n}: passed on by a steel sheet outside, bare / with wool behind | {behind_steel(q):.0f} / {behind_wool(q):.0f} kW/m2 |"]
    k = kg(); p = O["people"]; rows += [f"| Needed at the beds, from full flames: siren and people, middle / slow waking / slowest | {' / '.join(str(O['siren'] + v) for v in p.values())} s |", f"| Weight: ledge / steel shutter / steel shutter with wool / falling curtain | {k['ledge']:.0f} / {k['sheet']:.0f} / {k['with wool']:.0f} / {k['curtain']:.0f} kg |", f"| Roll of the curtain, tight / with loose turns | {roll():.0f} / {roll() + O['curtain']['spare']:.0f} mm |"]
    return "\n".join(["<!-- made by sim/windows/over_wheel.py, do not edit -->", "# Garden window above a burning wheel", "", "CALCULATED by hand sums on published tests of other windows. Glass only, in a sound frame. Seconds count from flames at full height, not from the first flame. Nothing was burned. Numbers: `windows.yaml`, over_wheel.", "", "| | |", "| --- | --- |", *rows, ""])


if __name__ == "__main__":
    f = HERE / "over-wheel.md"; s = text()
    if "--check" in sys.argv: sys.exit(0 if f.exists() and f.read_text(encoding="utf-8") == s else "over-wheel.md is out of date: run python sim/windows/over_wheel.py")
    f.write_text(s, encoding="utf-8", newline="\n"); print(s)
