# SPDX-License-Identifier: GPL-3.0-or-later
"""A closed battery unit in open air beside the house: how far its gas and a possible flame reach. Hand sums, no simulation, no test. Wind, hot gas rising and corners are NOT modelled.
  python3 sim/fire/open_unit.py      writes open_unit.txt. Inputs, sources: open_unit.yaml"""
import math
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
    return "\n".join(o) + "\n"


if __name__ == "__main__": (HERE / "open_unit.txt").write_text(report(), encoding="utf-8"); print(report())
