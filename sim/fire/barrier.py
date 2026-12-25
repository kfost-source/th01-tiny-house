# SPDX-License-Identifier: GPL-3.0-or-later
"""How warm does the cold side of a barrier above the battery box get? Heat through flat layers in one direction, by small time steps. No edges, screws, gas jets that dig, or melting.
  python3 sim/fire/barrier.py      writes barrier.txt. Inputs, labels, sources: barrier.yaml"""
import math
from functools import lru_cache
from pathlib import Path
import numpy as np, yaml

HERE = Path(__file__).resolve().parent; I = yaml.safe_load((HERE / "barrier.yaml").read_text(encoding="utf-8")); SB = 5.67e-8


def fire(x, t): return x["t"] if x["kind"] == "flat" else 20 + 345 * math.log10(8 * t / 60 + 1)      # ISO 834, within a few degrees of E119 here


@lru_cache(None)
def heat(build, exposure, minutes, gap=True):
    """Cold side by the minute, C. gap: an open air gap above takes heat away; otherwise nothing leaves the cold side, the worst case."""
    x = I["exposures"][exposure]; dx, rho, c, ks = [], [], [], []
    for name in I["builds"][build]:
        l = I["layers"][name]; n = 1 if l["mm"] < 2 else max(int(l["mm"] / 2.5), 2)
        for _ in range(n): dx.append(l["mm"] / 1000 / n); rho.append(l["rho"]); c.append(l["c"] if isinstance(l["c"], list) else [[0, l["c"]]]); ks.append(l["k"])
    dx = np.array(dx); m = np.array(rho) * dx; T = np.full(len(dx), float(I["start"])); out = [T[-1]]; peak = T.copy(); dt = 1.; wet = any(len(v) > 1 for v in c); cap = m * np.array([v[0][1] for v in c])
    for s in range(int(minutes * 60 / dt)):
        if s % 10 == 0:
            r = dx / 2 / np.array([np.interp(t, *zip(*k)) for t, k in zip(T, ks)]); g = 1 / (r[:-1] + r[1:])
        if wet: cap = m * np.array([np.interp(t, *zip(*v)) for t, v in zip(T, c)])
        f = fire(x, s * dt); q = np.zeros(len(T)); h = g * (T[:-1] - T[1:]); q[:-1] -= h; q[1:] += h
        q[0] += x["h"] * (f - T[0]) + I["emissivity"] * SB * ((f + 273) ** 4 - (T[0] + 273) ** 4)
        if gap: q[-1] -= I["back_h"] * (T[-1] - I["back_air"])
        T = T + q * dt / cap; peak = np.maximum(peak, T)
        if (s + 1) % int(60 / dt) == 0: out.append(T[-1])
    return out, peak


def mass(b): return sum(I["layers"][n]["mm"] / 1000 * I["layers"][n]["rho"] for n in I["builds"][b])
def thick(b): return sum(I["layers"][n]["mm"] for n in I["builds"][b])
def price(b):
    p = {}
    for n in I["builds"][b]:
        l = I["layers"][n]
        if l["price"]: p[l["cur"]] = p.get(l["cur"], 0) + l["price"]
    return " + ".join(f"{v:.0f} {k}" for k, v in p.items())
def holds(b, x, gap=True, most=120):
    """Minutes until the cold side passes the floor's limit."""
    return next((m for m, t in enumerate(heat(b, x, most, gap)[0]) if t > I["floor_limit"]), None)


def gas():
    g = I["gas"]; vol = lambda s: s[0] * s[1] * s[2] * 1000; free = vol(g["inside"]) - g["packs"] * vol(g["pack"]); air = g["room_m3"] * 1000; hf = g["hf_g_kwh"] * g["kwh"] / 20 * 24
    pack = [x * g["kwh"] for x in g["l_kwh"]]; hf_in = air * g["hf_limit"] * 1e-6
    return dict(maker=g["module_volume_free"] * 1000 * .25 * g["lel"], pack=pack, free=free, burnable=g["lel"] * free, vent_cm2=g["cell_l"] / g["cell_s"] / 1000 * (g["hot"] + 273) / 293 / g["vent_speed"] * 1e4,
                co_leak=[air * g["co_limit"] * 1e-6 / s for s in g["co_share"]], hf=hf, hf_in=hf_in, tight=hf_in / hf, leak=hf_in / hf * pack[1])


def cell(b, x, m): a, c = (heat(b, x, 120, g)[0][m] for g in (True, False)); return f"{a:.0f} ({c:.0f})"
def row(b):
    m = " / ".join(str(holds(b, "furnace", g) or "over 120") for g in (True, False))
    return " | ".join([b, f"{mass(b):.1f}", f"{thick(b):.0f}", f"{mass(b) * I['cover_m2']:.0f} kg", price(b), cell(b, "furnace", 15), cell(b, "furnace", 30), m, cell(b, "tested", 120), cell(b, "jet", 15), cell(b, "shell", 15)])


def report():
    o = ["Fire barrier above the battery box. HAND SUM in one direction, CALCULATED from SOURCED and ASSUMED inputs. No test, no proof.", "Cold side in C with an open gap above, in brackets with no heat leaving it.",
         f"build | kg/m2 | mm | over {I['cover_m2']} m2 | price per m2, priced layers only | furnace 15 min | furnace 30 min | minutes to {I['floor_limit']} C in the furnace, gap / none | 250 C for 2 h | 1,000 C at once, 15 min | 800 C at once, 15 min"] + [row(b) for b in sorted(I["builds"])]
    p = heat("C steel, 25 mm blanket, 10 mm aerogel, steel", "furnace", 120)[1]; o.append(f"aerogel's hot side in build C, furnace, 2 h: {p[11]:.0f} C (it may see 650)")
    g = gas(); o.append(f"gas of one pack: {g['pack'][0]:.0f} to {g['pack'][1]:.0f} L (the maker's 55 m3 would mean {g['maker']:.0f}); free space in the box {g['free']:.0f} L, burnable after {g['burnable']:.1f} L; vent for the average of one cell, NOT SIZED: {g['vent_cm2']:.0f} cm2")
    o.append(f"leak into the house: carbon monoxide at its limit after {g['co_leak'][1]:.0f} to {g['co_leak'][0]:.0f} L of gas; hydrogen fluoride {g['hf']:.0f} L in one pack's gas, {g['hf_in']:.2f} L may come in, {100 * g['tight']:.2f}%, that is {g['leak']:.1f} L of gas")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    (HERE / "barrier.txt").write_text(report(), encoding="utf-8", newline="\n"); print(report())
