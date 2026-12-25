# SPDX-License-Identifier: GPL-3.0-or-later
"""Pressure in the battery box when its gas burns at once, for an opening of a given size, by the published rules for explosion vents. Outside the range those rules were made for: a box this small and this full. No simulation, no test.
  python3 sim/fire/blast.py      writes blast.txt. Inputs, sources: blast.yaml"""
import math
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent; I = yaml.safe_load((HERE / "blast.yaml").read_text(encoding="utf-8"))


def surface(s): return 2 * (s[0] * s[1] + s[0] * s[2] + s[1] * s[2])
def volume(s): return s[0] * s[1] * s[2]
def free(p): return volume(p["inside"]) - I["packs"] * volume(I["pack"])


def turbulence(p, su, pred, packs):
    """How much faster the flame gets by itself, through the opening, and along the packs."""
    a = surface(p["inside"]); s = p["across"]; d = 2 * s[0] * s[1] / (s[0] + s[1]); dv = math.sqrt(4 * p["open"] / math.pi)
    re = I["rho"] * su * d / 2 / I["mu"]; f1 = max(1, (re / 4000) ** I["theta"])
    v = min(math.sqrt(2e5 * pred / I["rho"]), I["sound"]); f2 = max(1, I["beta1"] * (I["rho"] * v * dv / 2 / I["mu"] / 1e6) ** (2.37e-3 / su))
    over = I["packs"] * surface(I["pack"]) / a - I["obstacle_free"]
    return f1 * f2 * (math.exp(math.sqrt(over)) if packs and over > 0 else 1)


def needed(p, gas, pred, packs):
    """Opening in m2 that keeps the pressure at pred. The low form of the rule up to 0.5 bar, the other above."""
    g = I["gas"][gas]; s = surface(p["inside"]); cd = I["cd"]["wall" if p["whole"] else "part"]; k = g["su"] * I["rho"] * turbulence(p, g["su"], pred, packs) / I["gu"] / cd; b = 1 / I["gamma_b"]
    if pred <= .5: return s * k / 2 * ((g["pmax"] + 1) ** b - 1) / math.sqrt(pred)
    r = ((pred + 1) / (g["pmax"] + 1)) ** b; return s * k * (1 - r) / (r - (1 / (g["pmax"] + 1)) ** b)


def pressure(p, gas, packs):
    """The highest pressure that the opening leaves; a closed box's own if the opening does next to nothing."""
    return next((x / 1000 for x in range(1, int(I["gas"][gas]["pmax"] * 1000)) if needed(p, gas, x / 1000, packs) <= p["open"]), I["gas"][gas]["pmax"])


def flow(cells, cm2):
    """Pressure in Pa that drives the hot gas of so many cells through the always open vent."""
    f = I["flow"]; t = (f["hot"] + 273) / 293; q = f["peak_l_s"] / 1000 * cells * t; return .5 * I["rho"] / t * (q / (f["cd"] * cm2 / 1e4)) ** 2


def report():
    o = ["Blast in the battery box. HAND SUM by rules made for larger, emptier rooms. CALCULATED from SOURCED and ASSUMED inputs. No test, no proof.",
         "place | free air L | burnable after L of gas | clear opening m2 | pressure in bar with the packs in the way, slow gas / fast gas"]
    o += [f"{p['name']} | {free(p) * 1000:.0f} | {free(p) * 1000 * I['lel']:.1f} | {p['open']:.2f} | {pressure(p, 'low', True):.2f} / {pressure(p, 'high', True):.2f}" for p in I["places"].values()]
    o.append("clear opening for 0.1 bar in A, slow / fast gas: " + " / ".join(f"{needed(I['places']['A2'], g, .1, True):.2f}" for g in I["gas"]) + f" m2, of {0.92 * 0.57:.2f} there")
    o.append("always open vent, Pa in the box: " + "; ".join(f"{c} cells: " + ", ".join(f"{a} cm2 {flow(c, a):.0f}" for a in (80, 200, 400)) for c in I["flow"]["cells"]))
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    (HERE / "blast.txt").write_text(report(), encoding="utf-8", newline="\n"); print(report())
