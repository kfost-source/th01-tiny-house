# SPDX-License-Identifier: GPL-3.0-or-later
"""A closed battery unit in open air beside the house: how far its gas and a possible flame reach. Hand sums, no simulation, no test. Wind, hot gas rising and corners are NOT modelled.
  python3 sim/fire/open_unit.py      writes open_unit.txt. Inputs, sources: open_unit.yaml
  python3 sim/fire/open_unit.py --litres 300 --seconds 60 [--limit 5.8] [--co 0.085]      distances for another product; writes nothing.
      litres: all gas it lets out, carbon dioxide included; seconds: how fast; limit: lower burning limit of that gas, %; co: its share of carbon monoxide"""
import argparse, math
from pathlib import Path
import yaml
import barrier as B, blast as X

HERE = Path(__file__).resolve().parent; I = yaml.safe_load((HERE / "open_unit.yaml").read_text(encoding="utf-8")); G = I["gas"]


def burnable(): return G["h2"] + G["thc"] + G["co"]                      # litres, four cells
def limit():
    """Share of the whole gas, carbon dioxide included, that just burns in air: Le Chatelier's rule. Carbon dioxide counts as doing nothing."""
    return (burnable() + G["co2"]) / sum(G[k] / I["lel"][k] for k in ("h2", "thc", "co"))
def energy(): return sum(G[k] * I["heat"][k] for k in ("h2", "thc", "co")) / 1000      # MJ, four cells


def reach(cells, share, part):
    """Radius in m of still, evenly mixed gas at this share of the lower limit. part: 0.5 on the ground in the open, 0.25 against a wall."""
    v = (burnable() + G["co2"]) / 1000 * cells / G["cells"] / (limit() / 100 * share); return (3 * v / (4 * math.pi * part)) ** (1 / 3), v


def flame(cells, seconds):
    """All gas of these cells burns outside in this time: power in kW, height in m against a wall, distance at which 2.5 kW/m2 is left."""
    q = energy() * 1000 * cells / G["cells"] / seconds; d = I["flame"]["width"]
    return q, .235 * (2 * q) ** .4 - 1.02 * d, math.sqrt(I["flame"]["radiant"] * q / (4 * math.pi * I["flame"]["people"]))


def downwind(x, cells, seconds):
    """Share of the gas in the air, %, x m straight downwind on the ground."""
    w = I["wind"]; q = (burnable() + G["co2"]) / 1000 * cells / G["cells"] / seconds; return 100 * q / (math.pi * w["speed"] * w["spread"][0] * w["spread"][1] * x * x)


def hf_ppm(x, g_kwh, cells=4, seconds=300):
    w = I["wind"]; litres = g_kwh * w["cell_kwh"] * cells / 20 * 24; return downwind(x, cells, seconds) * 1e4 * litres / ((burnable() + G["co2"]) * cells / G["cells"])


def at_least(cells, seconds, percent):
    """Distance in m straight downwind at which the gas falls to this share of the air, by the same rough rule as downwind()."""
    return math.sqrt(downwind(1, cells, seconds) / percent)


def distances(litres, seconds, lower=None, co=None):
    """Any product, from the gas of its fire test: metres to a quarter of the lower limit in still air on open ground, the same in light wind, and to the limit for carbon monoxide."""
    w = I["wind"]; lower = lower or limit(); co = I["gas"]["co"] / (burnable() + G["co2"]) if co is None else co
    k = 100 * litres / 1000 / seconds / (math.pi * w["speed"] * w["spread"][0] * w["spread"][1])      # percent x m2
    return (3 * litres / 1000 / (lower / 400) / (2 * math.pi)) ** (1 / 3), math.sqrt(k / (lower / 4)), math.sqrt(k * co * 1e4 / I["out"]["co_limit"])


def pulled_out(gap):
    """Unit standing free, this gap from the wall: heat on the wall from four cells in 5 minutes and from two in 30 s, kW/m2, and how far a leaning flame of two cells passes the wall, m (below 0: it stays short)."""
    o = I["out"]; r = gap + o["half"]; k = I["flame"]["radiant"] / (4 * math.pi * r * r); return k * flame(4, 300)[0], k * flame(2, 30)[0], tall_free(2, 30) * math.sin(math.radians(o["lean"])) - r


def tall_free(cells, seconds):
    """Flame height with air from all sides, m; flame() counts twice the heat because a wall stands behind."""
    return max(0, .235 * flame(cells, seconds)[0] ** .4 - 1.02 * I["flame"]["width"])


def hood():
    h = I["hood"]; l, d, z = h["inside"]; a, b, c = X.I["pack"]; side, below = l * z - 2 * a * 3 * c, l * d - 2 * a * b       # what the packs leave clear
    return {n: dict(h, whole=True, open=o) for n, o in {"long side open": side, "bottom open": below, "bottom and half the side": below + side / 2, "bottom and whole side": below + side}.items()}


def report():
    o = ["Closed battery unit in open air. CALCULATED by hand from the unit test S1 and ASSUMED values. Nothing here is a tested distance.", "",
         f"four cells: {burnable():.0f} L that burn + {G['co2']} L carbon dioxide; lower limit of the mixture about {limit():.1f} %, heat if burnt {energy():.0f} MJ", "",
         "gas, still air, evenly mixed | volume at the lower limit, m3 | radius on the wall, m | radius at a quarter of the limit, m"]
    for c in (1, 4, 16): (r, v), (r4, _) = reach(c, 1, .25), reach(c, .25, .25); o.append(f"{c} cells | {v:.1f} | {r:.1f} | {r4:.1f}")
    u = I["under"]; v = u["wide"] * u["long"] * u["high"]; o += ["", f"space under the house {u['wide']} x {u['long']} x {u['high']} m = {v:.0f} m3; four cells make {reach(4, 1, .25)[1]:.0f} m3 burnable. One bay between beams, {u['bay']} m3: one cell makes it {(burnable() + G['co2']) / G['cells'] / 1000 / u['bay'] * 100:.0f} % gas, limit {limit():.1f} %",
          "", "gas burns outside | kW | flame height on the wall, m | 2.5 kW/m2 at, m"]
    for n, c, s in I["flame"]["cases"]: q, h, r = flame(c, s); o.append(f"{n} | {q:.0f} | {h:.1f} | {r:.1f}")
    a = I["shield"]; o += ["", "shield behind two units side by side, kg"] + [f"{n}, {a['wide'] * h:.1f} m2 | " + " | ".join(f"build-up {k} {a['wide'] * h * m:.0f}" for k, m in a["builds"].items()) for n, h in a["heights"].items()]
    o += ["", "cold side of the shield, C, after 5 / 10 / 20 minutes, open gap behind (no gap) | flame of 1,000 C on it | no flame, case at 250 C"]
    for b in sorted(B.I["builds"]):
        if b[0] in a["builds"]: o.append(b + " | " + " | ".join(" / ".join(f"{x[m]:.0f} ({y[m]:.0f})" for m in (5, 10, 20)) for x, y in ((B.heat(b, e, 20, True)[0], B.heat(b, e, 20, False)[0]) for e in ("jet", "tested"))))
    o += ["", "six packs under a hood closed on three sides | clear opening, m2 | bar, slow / fast gas (rule used outside its range)"]
    for n, p in hood().items(): o.append(f"{n} | {p['open']:.2f} | {X.pressure(p, 'low', True):.2f} / {X.pressure(p, 'high', True):.2f}")
    o += ["", f"downwind on the ground in {I['wind']['speed']} m/s, m | gas in %, four cells in 5 minutes | one cell in 30 s | (limit {limit():.1f}, a quarter {limit() / 4:.1f}) | carbon monoxide, ppm, four cells | hydrogen fluoride, ppm, low to careful end | heat from two cells in 30 s, kW/m2"]
    for x in I["wind"]["at"]: d = downwind(x, 4, 300); o.append(f"{x} | {d:.1f} | {downwind(x, 1, 30):.1f} | | {d * 1e4 * G['co'] / (burnable() + G['co2']):.0f} | " + " to ".join(f"{hf_ppm(x, h):,.0f}" for h in I["wind"]["hf_g_kwh"]) + f" | {I['flame']['radiant'] * flame(2, 30)[0] / (4 * math.pi * x * x):.2f}")
    o += ["", "unit slid or swung out, gap to the wall, m | heat on the wall, kW/m2, four cells in 5 minutes / two in 30 s | leaning flame of two cells reaches past the wall by, m"]
    for g in I["out"]["gaps"]: a, b, c = pulled_out(g); o.append(f"{g} | {a:.1f} / {b:.1f} | {c:.1f}")
    c4 = I["gas"]["co"] / (burnable() + G["co2"]) * 1e6
    o += ["", f"in {I['wind']['speed']} m/s straight at an opening, least distance unit to opening, m: a quarter of the lower limit, four cells in 5 minutes / one fast cell {at_least(4, 300, limit() / 4):.1f} / {at_least(1, 30, limit() / 4):.1f}; carbon monoxide {I['out']['co_limit']} ppm, four cells {at_least(4, 300, I['out']['co_limit'] / c4 * 100):.1f}. At half the wind 1.41 times as far",
          f"still air, on open ground, four cells: burnable to {reach(4, 1, .5)[0]:.1f} m, a quarter to {reach(4, .25, .5)[0]:.1f} m",
          "", "any product, by the gas it lets out, m: still air to a quarter of the limit | light wind, gas in 30 s: a quarter of the limit / carbon monoxide | the same, gas in 5 minutes"]
    for v in I["out"]["volumes"]: a, b = distances(v, 30), distances(v, 300); o.append(f"{v} L | {a[0]:.1f} | {a[1]:.1f} / {a[2]:.1f} | {b[1]:.1f} / {b[2]:.1f}")
    return "\n".join(o) + "\n"


def main():
    p = argparse.ArgumentParser(); [p.add_argument("--" + n, type=float) for n in ("litres", "seconds", "limit", "co")]; a = p.parse_args()
    if a.litres:
        if not a.seconds: p.error("--seconds is needed too: how fast the gas comes decides the distance in wind")
        if a.seconds <= 0 or not 1 <= (a.limit or 5) <= 15 or a.co is not None and not 0 < a.co < 1: p.error("seconds above 0, limit in % from 1 to 15, co as a share between 0 and 1")
        d = distances(a.litres, a.seconds, a.limit, a.co); print("LARGEST: {:.1f} m. Run the fastest single cell as well and take the largest of all; on a calm night about 2.7 times as far".format(max(d)))
        print("still air {:.1f} m, light wind {:.1f} m to a quarter of the lower limit; carbon monoxide {:.1f} m. Rough hand sums, not a safe distance".format(*d))
    else: (HERE / "open_unit.txt").write_text(report(), encoding="utf-8"); print(report())


if __name__ == "__main__": main()
