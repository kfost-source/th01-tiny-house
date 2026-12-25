# SPDX-License-Identifier: GPL-3.0-or-later
"""A burning tyre beside the tray: heat through skin, board, tray and module, one dimension, implicit steps.
  python sim/floor-pack-road/tyre_fire.py      writes tyre_fire.txt.  SIMULATED; flame and board data ASSUMED"""
from pathlib import Path
import numpy as np, yaml
from scipy.linalg import solve_banded

HERE = Path(__file__).resolve().parent
F = yaml.safe_load((HERE / "loads.yaml").read_text(encoding="utf-8"))["tyre_fire"]
SB = 5.67e-8


def run(board, mm, face="side", minutes=None, dt=5.0, dx=0.0025, hours=5, scale=1.0):
    """Hottest value of the outermost 10 mm of cells, and when each mark is passed (minutes)."""
    minutes = minutes or F["minutes"]; m = F["module"]; n = max(2, round(mm / 1000 / dx)) if mm else 0; nm = round(m["deep"][face] / 0.005); T0 = F["start"]
    b = F["boards"][board]; kT = np.array(b["k"]).T
    d = np.r_[F["skin_mm"] / 1000, np.full(n, mm / 1000 / n if n else 0), F["tray_mm"] / 1000, np.full(nm, 0.005)]
    C = np.r_[7900 * 500 * d[0], b["rho"] * b["cp"] * d[1:n + 1], 2700 * 900 * d[n + 1], np.full(nm, m["rho"] * m["cp"] * 0.005)]
    T = np.full(len(d), float(T0)); out = {}; top = T0; rev = []
    for s in range(int(hours * 3600 / dt)):
        t = (s + 1) * dt / 60; Tg = F["flame"][face] if t <= minutes else 30.0
        k = np.r_[20.0, scale * np.interp(T[1:n + 1], kT[0], kT[1]), 160.0, np.full(nm, m["k"])]; r = d / 2 / k; R = r[:-1] + r[1:]; R[n + 1] += F["air_gap_R"]; g = 1 / R
        a, q = T[0] + 273.15, Tg + 273.15; hr = F["h" ] + F["eps"] * SB * (a * a + q * q) * (a + q)
        D = C / dt; D[:-1] += g; D[1:] += g; D[0] += hr; rhs = C / dt * T; rhs[0] += hr * Tg
        T = solve_banded((1, 1), np.vstack([np.r_[0, -g], D, np.r_[-g, 0]]), rhs); cell = T[n + 2:n + 4].mean()
        for name, lim in F["marks"].items():
            if cell >= lim and name not in out: out[name] = round(t)
        top = max(top, cell)
    return dict(board=board, mm=mm, face=face, minutes=minutes, top=top, rho=b["rho"], **out)


def rail(mm=0.0, web=0.0074, fail=250.0, dt=1.0, inner=35.0, inner_mm=0.0):
    """Minutes until the aluminium web of the main rail beside the tyre reaches fail C, one side in the flame, the other in air or fire gas of "inner" C, bare or behind inner_mm of board."""
    b = F["boards"]["microporous board, sealed in"]; kT = np.array(b["k"]).T; T, t, Tg, C = float(F["start"]), 0.0, F["flame"]["side"], 2700 * 900 * web
    while T < fail and t < 7200:
        if mm: q = np.interp((Tg + T) / 2, *kT) * (Tg - T) / (mm / 1000)
        else: q = F["h"] * (Tg - T) + F["eps"] * SB * ((Tg + 273) ** 4 - (T + 273) ** 4) * 0.5      # half: bare aluminium mirrors part of it, ASSUMED
        if inner_mm: i = np.interp((inner + T) / 2, *kT) * (inner - T) / (inner_mm / 1000)
        else: i = (10 if inner < 100 else F["h"]) * (inner - T) + (0.5 * F["eps"] * SB * ((inner + 273) ** 4 - (T + 273) ** 4) if inner >= 100 else 0)
        T += (q + i) * dt / C; t += dt
    return t / 60 if T >= fail else None


def line(r): return f"{r['board'] if r['mm'] else 'no board, skin and tray only':32s} {r['mm']:3d} mm  {r['face']:5s} {r['minutes']} min  cells at most {r['top']:4.0f} C  " + ", ".join(f"{k} after {r[k]} min" for k in F["marks"] if k in r) + f"  board {r['rho'] * r['mm'] / 1000:.1f} kg/m2"


if __name__ == "__main__":
    t = [line(run("mineral fibre board", 0, f)) for f in ("side", "below")]
    t += [line(run(b, mm, f, q)) for b in F["boards"] for f, q in (("side", 60), ("side", 30), ("below", 60)) for mm in (15, 25, 40)]
    t += ["checks: finer grid and step " + line(run("aerogel blanket", 25, dt=2.0, dx=0.00125)), "board conducts half as much again " + line(run("aerogel blanket", 25, scale=1.5)), "the same, thicker " + line(run("aerogel blanket", 40, scale=1.5)), "microporous, half as much again " + line(run("microporous board, sealed in", 25, scale=1.5))]
    t += [f"main rail beside the tyre at {f} C: " + ", ".join(f"{('bare' if not m else f'{m} mm microporous')} after {rail(m, fail=f) or 'more than 120'} min" for m in (0, 10, 15, 25)) for f in (200, 250)]
    show = lambda v: f"{v:.0f} min" if v else "more than 120 min"
    t += [f"rail to 200 C, 25 mm on the outer face, inner face {('bare' if not k else f'behind {k} mm')}, fire gas of {g} C inside: {show(rail(25, fail=200, inner=g, inner_mm=k))}" for g in (300, 500, 650) for k in (0, 10, 25)]
    old = F["skin_mm"]; F["skin_mm"] = 0.5
    t += [f"thinner, skin 0.5 mm: {line(run('microporous board, sealed in', mm, f, scale=k))}, board leaks x{k}" for mm, f in ((15, "below"), (20, "below"), (25, "side")) for k in (1, 1.5)]; F["skin_mm"] = old
    s = "\n".join(t) + "\n"; (HERE / "tyre_fire.txt").write_text(s, encoding="utf-8"); print(s)
