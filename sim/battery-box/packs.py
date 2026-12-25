# SPDX-License-Identifier: GPL-3.0-or-later
"""Real packs and their open fire tests: gas from a few cells against the air in the locker, and what a pack that keeps its fire to itself could save.
  python sim/battery-box/packs.py      Hand sums. Sources of every figure: reports/gate-2/battery-packs.md"""
from pathlib import Path
import places as P
L_PER_AH = (.25, .61, 1.5)               # gas from cells that ran away: lowest (Fortress eFlex), one EVE MB31 cell alone (192.5 L from 314 Ah), highest (Pytes V12a, all 16)
BURNABLE = .07                           # share of battery gas in air that burns: 2 L in 30 L, fire barrier study
PACK_L = .155 * .483 * .442 * 1000       # EG4 LifePower4 as in our lists
G, D, A = 20.2, 17.0, 14.6               # kg/m2, build-ups of the fire barrier study


def cells_l(cells, ah=100):
    return tuple(cells * ah * k for k in L_PER_AH)


def free_air_l():
    """Air in the locker beside six packs: barrier 46 mm on the inner sides, top and below, foam 45 mm outside."""
    s = P.SIZE; return (s["x"] - .092) * (s["y"] - .091) * (s["z"] - .092) * 1000 - 6 * PACK_L


def most_saved_kg():
    """Barrier G and the one under the packs both thinned to A, one blanket between two sheets. An upper limit, not a proposal."""
    s = P.SIZE; return (s["x"] * s["y"] + (s["x"] + 2 * s["y"]) * s["z"]) * (G - A) + s["x"] * s["y"] * (D - A)



SKIN_M2, KJ_K = 2 * (.9 * .465 + .9 * .247 + .465 * .247), 136         # one 16 kWh unit, 900 x 465 x 247 mm, 136 kg at 1 kJ/kgK (ASSUMED)


def outdoors(city, w_k=10 * SKIN_M2, inner_k_w=.02, heat_w=7, add_k=0, warmer_w=0):
    """Cells of one unit in open air and full shade, hour by hour over 2023 to 2025. w_k: skin to air, 10 W/m2K when bare; 0.02 K/W from skin to cells; own heat 7 W: all ASSUMED. The warmer runs below 5 and stops above 8 C, as in the manual; it always has power here. Returns air, cells, warmer kWh per hour."""
    import sys; sys.path.insert(0, str(Path(__file__).parents[1] / "battery-cooling")); import cool as C, numpy as np
    air = C.weather(city, Path(__file__).parents[2] / "data/weather")[0] + add_k; r = 1 / w_k + inner_k_w; n = 12; t = air[0]; on = False; cells, used = [], []
    for a in air:
        e = 0
        for _ in range(n): on = t < 5 or (on and t < 8); q = warmer_w if on else 0; t += (heat_w + q - (t - a) / r) * 3600 / n / (KJ_K * 1000); e += q / n / 1000
        cells.append(t); used.append(e)
    return air, np.array(cells), np.array(used)


def ageing(cells, ea=50e3):
    """How much faster than at 25 C the cells age by lying there. Activation energy 50 kJ/mol ASSUMED, about twice as fast per 11 K."""
    import numpy as np; return float(np.mean(np.exp(ea / 8.314 * (1 / 298.15 - 1 / (cells + 273.15)))))


def cold_w(air=-20, cells=8, w_k=10 * SKIN_M2):
    return (cells - air) * w_k


JACKET_W_K = SKIN_M2 / (.13 + .045 / .034) + .5        # 45 mm of foam all round, 0.5 W/K for feet, cables and joints (ASSUMED)
NEW = {"two units": 272, "two makers' brackets": 7.6, "two cradles for the road (ASSUMED)": 24, "stone, sun and rain guards (ASSUMED)": 10, "heat shield toward the house, 2 x 0.9 m2 of build-up A (ASSUMED)": 2 * .9 * A, "winter jackets, not on the road in summer (ASSUMED)": 6, "fuses, cables, detector (ASSUMED)": 8}


if __name__ == "__main__":
    air = free_air_l(); need = air * BURNABLE / (1 - BURNABLE)
    print(f"free air {air:.0f} L, burnable from {need:.0f} L of gas")
    for n in (1, 2, 3, 8, 16): print(f"{n} cells of 100 Ah: " + " / ".join(f"{x:.0f}" for x in cells_l(n)) + f" L, middle one is {cells_l(n)[1] / need:.0f} times what burns")
    print(f"most that a thinner barrier could save: {most_saved_kg():.0f} kg")
    for name, kg, usd in (("EG4 LifePower4 V2", 46.3, 1470.99), ("Epoch V2 Elite", 44, 2399), ("Vatrer", 44, 1659.99), ("SOK", 45, None), ("Epoch rack", 46, 1499)): print(name, f"six: {6 * kg:.0f} kg", f"${6 * usd:,.0f}" if usd else "")
    for c in ("Phoenix", "Atlanta", "Denver", "Seattle", "Minneapolis"):
        for add in (0, 3):
            a, t, _ = outdoors(c, add_k=add); print(f"{c} +{add}: air to {a.max():.1f}, cells to {t.max():.1f}, mean {t.mean():.1f}; hours a year cells above 40/42/45/50: " + "/".join(f"{(t > x).sum() / 3:.0f}" for x in (40, 42, 45, 50)) + f"; ageing x{ageing(t):.1f}")
    a = outdoors("Phoenix")[0]; print("Phoenix, hours a year with AIR above 40/45:", *(f"+{d}: {((a + d) > 40).sum() / 3:.0f}/{((a + d) > 45).sum() / 3:.0f}" for d in (0, 3)))
    for name, ua in (("bare", 10 * SKIN_M2), ("half the air flow", 5 * SKIN_M2), ("jacket left on", JACKET_W_K)):
        for w in (7, 20, 40): _, t, _ = outdoors("Phoenix", w_k=ua, heat_w=w, add_k=3); print(f"Phoenix +3, {name}, own heat {w} W: cells to {t.max():.1f}, hours a year above 45: {(t > 45).sum() / 3:.0f}, mean {t.mean():.1f}")
    _, t, _ = outdoors("Minneapolis", w_k=JACKET_W_K); print(f"Minneapolis jacket, warmer dead: cells to {t.min():.1f}, hours a year below 4 C {(t < 4).sum() / 3:.0f}")
    for name, ua in (("bare, light wind", 10 * SKIN_M2), ("jacket", JACKET_W_K)): print(f"-20 C, {name}: {ua:.1f} W/K, {cold_w(w_k=ua):.0f} W to hold 8 C, {cold_w(w_k=ua) * 72 / 1000:.1f} kWh in 72 h, one unit; 250 W hold {-20 + 250 / ua:.0f} C")
    for name, ua in (("bare", 10 * SKIN_M2), ("jacket", JACKET_W_K)):
        a, t, u = outdoors("Minneapolis", w_k=ua, warmer_w=250); import numpy as np; w72 = np.convolve(u, np.ones(72), "valid").max(); print(f"Minneapolis {name}: air to {a.min():.1f}, cells to {t.min():.1f}, hours a year below 4 C {(t < 4).sum() / 3:.0f}, warmer {u.sum() / 3:.0f} kWh a year, worst 72 h {w72:.1f} kWh, one unit")
    [print(f"{k}: {v:.0f} kg") for k, v in NEW.items()]; print(f"SUM {sum(NEW.values()):.0f} kg against 362 in the weight lists")
