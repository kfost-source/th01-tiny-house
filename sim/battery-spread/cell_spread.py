# SPDX-License-Identifier: GPL-3.0-or-later
"""Does one failed cell set off the next? A row of flat battery cells, heat only, in two directions: along the row and up and down.
Gas, flame, pressure, melting and crushed parts are NOT modelled. Checked against two published tests; says nothing about a real pack.
  python3 sim/battery-spread/cell_spread.py      writes cell_spread.txt. Inputs, sources: cell_spread.yaml"""
import math
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import yaml

HERE = Path(__file__).resolve().parent; I = yaml.safe_load((HERE / "cell_spread.yaml").read_text(encoding="utf-8"))
D = I["design"]; NX, NZ = 9, 6


def layer(kind, mm, worn=1.0):
    """Conductance of what lies between two cells, W/m2K, as a function of the two facing temperatures."""
    b = I["between"]; d = mm / 1000
    if kind == "bare": return lambda a, c: np.full_like(a, b["bare"])
    if kind == "aerogel":
        k = b["aerogel"]; s = (k["k400"] - k["k20"]) / 380
        return lambda a, c: worn * (k["k20"] + s * np.clip((a + c) / 2 - 20, 0, 800)) / d
    if kind == "gap":
        g = b["gap"]; e = 1 / (2 / g["emissivity"] - 1)
        return lambda a, c: g["k"] / d + e * 5.67e-8 * ((a + 273) ** 2 + (c + 273) ** 2) * (a + c + 546)
    if kind == "fixed": return lambda a, c: np.full_like(a, float(mm))      # mm is then the conductance itself
    return lambda a, c: np.full_like(a, b[kind] / d)


def run(cell, n, between, heat, first=(0,), heater=0.0, start=None, base=True, air=None, react=None, hours=None, lid=0.0, extra=0.0, weak=(), kx=None, dt=0.5, plate_m=None, stop_all=True, plate=None, pad=None, loss=1.0):
    """first: cells that fail at time 0 from inside (heater = 0), or, with a heater in W on the outer face of cell 0, none.
    lid: kJ of hot gas put on the top of each cell next to a failed one. extra: kJ put into each cell next to a failed one by a shared wire. weak: joints (0 = between cells 0 and 1) left bare. loss: share of the heat losses to the surroundings.
    Returns times at which each cell ran away (None: it did not), the hottest mean, the hottest face and the last temperature of each."""
    c = I["cells"][cell]; r = dict(I["react"], **(react or {})); a = {x: y * loss for x, y in dict(I["air"], **(air or {})).items()}; cp = I["cp"]; kx = kx or I["kx"]; T0 = D["start"] if start is None else start
    rho = c["kg"] / (c["t"] * c["w"] * c["h"]); dx = c["t"] / NX; dz = c["h"] / NZ; C = c["kg"] * cp / NX / NZ
    T = np.full((n, NX, NZ), float(T0)); left = np.ones_like(T); amb = T0
    gx = kx * c["w"] * dz / dx; gz = I["kz"] * c["w"] * dx / dz; face = c["w"] * dz; ghalf = 2 * kx * face / dx
    p = dict(I["plate"], **(plate or {})); pm = plate_m or p["m"]; P = np.full(n, float(T0)); pitch = c["t"] + .003
    Cp = p["rho"] * p["cp"] * pm * c["w"] * pitch; gp = p["k"] * pm * c["w"] / pitch
    gb = 1 / (pad or I["base"]["pad_m"] / I["base"]["pad_k"]) * c["w"] * dx
    A, B1 = 1 / 60, math.log(50) / (1 / (r["T1"] + 273.15) - 1 / (r["T2"] + 273.15)); rise = heat * 1000 / cp
    gone = [None] * n; peak = T.mean((1, 2)); hot = T.max((1, 2)); burst = np.zeros(n, bool); burst[list(first) if not heater else []] = True
    gave = np.zeros(n); bare = layer("bare", 0); t = 0.0; end = (hours or D["hours"]) * 3600; faces = np.zeros((n, 2)); weak = list(weak)
    while t < end:
        dT = np.zeros_like(T)
        q = gx * (T[:, 1:] - T[:, :-1]); dT[:, :-1] += q; dT[:, 1:] -= q
        q = gz * (T[:, :, 1:] - T[:, :, :-1]); dT[:, :, :-1] += q; dT[:, :, 1:] -= q
        if n > 1:
            l, m = T[:-1, -1], T[1:, 0]; U = between(l, m)
            if weak: U[weak] = bare(l[weak], m[weak])
            g = 1 / (2 / ghalf + 1 / (U * face)); q = g * (m - l); dT[:-1, -1] += q; dT[1:, 0] -= q
        dT -= a["h_side"] * 2 * dx * dz * (T - amb)                                   # the two narrow sides
        dT[:, :, -1] -= a["h_top"] * c["w"] * dx * (T[:, :, -1] - amb)
        for i, j in ((0, 0), (-1, -1)):                                               # outer faces of the row
            dT[i, j] -= a["h_side"] * face * (T[i, j] - amb) if not (heater and i == 0 and gone[0] is None) else 0
        if base:
            q = gb * (T[:, :, 0] - P[:, None]); dT[:, :, 0] -= q; f = q.sum(1) - a["h_under"] * c["w"] * pitch * (P - amb)
            f[:-1] += gp * (P[1:] - P[:-1]); f[1:] += gp * (P[:-1] - P[1:]); P += f * dt / Cp
        else: dT[:, :, 0] -= a["h_side"] * c["w"] * dx * (T[:, :, 0] - amb)
        if heater and gone[0] is None: dT[0, 0] += heater / NZ
        rate = np.minimum(A * np.exp(np.clip(-B1 * (1 / (T + 273.15) - 1 / (r["T2"] + 273.15)), -50, 12)), r["top"])
        rate = rate * np.minimum(1, left * 5)                                          # full speed until a fifth is left, then dying away
        rate[burst] = np.maximum(rate[burst], rise / D["burst_s"])
        rate = np.minimum(rate, left * rise / dt); left -= rate * dt / rise
        if lid or extra:
            for i in range(n):
                if gone[i] is None and gave[i] < 1 and any(0 <= j < n and gone[j] is not None for j in (i - 1, i + 1)):
                    dT[i, :, -1] += lid * 1000 / 60 / NX; dT[i] += extra * 1000 / 60 / NX / NZ; gave[i] += dt / 60
        T += dT * dt / C + rate * dt; t += dt
        mean = T.mean((1, 2)); peak = np.maximum(peak, mean); hot = np.maximum(hot, T.max((1, 2)))
        faces = np.maximum(faces, np.stack([T[:, 0].mean(1), T[:, -1].mean(1)], 1))
        for i in np.nonzero(left.mean((1, 2)) < .5)[0]:
            if gone[i] is None: gone[i] = t
        if stop_all and all(g is not None for g in gone): break
    return {"gone": gone, "peak": peak, "hot": hot, "faces": faces, "end": T.mean((1, 2)), "plate": P.copy(), "used": 1 - left.mean((1, 2))}


def count(res): return sum(g is not None for g in res["gone"])
def spread(res, first=1): return count(res) > first


# --- check against published tests
def test_50(kind="bare", mm=0, heat=None, **k):
    """S1: four cells wrapped in ceramic board, 500 W heater on the first until it runs away."""
    return run("50 Ah", 4, layer(kind, mm), heat or I["heat"]["usual"], heater=500, hours=3, **dict(dict(start=20, base=False, air=I["check"]), **k))


def test_100(kind="bare", mm=0, **k):
    """S2: four cells in the open, 800 W heater, heat and losses as published there."""
    return run("100 Ah S2", 4, layer(kind, mm), I["heat"]["high"], heater=800, hours=3, **dict(dict(start=17.5, base=False, air={"h_side": 15.0, "h_top": 15.0}), **k))


# --- our own row
def row(cell, kind="aerogel", mm=3, heat="usual", first=(0,), worn=1.0, lid_share=0.0, wire=False, **k):
    c = I["cells"][cell]; l = I["lid"]; k.setdefault("dt", 2.0)
    return run(cell, D["row"], layer(kind, mm, worn), I["heat"][heat], first=first, lid=lid_share * l["gone"] * c["kg"] * l["cp"] * l["over"], extra=I["wire_kj_per_ah"] * c["ah"] if wire else 0, **k)


def hand(cell, mm, heat="usual"):
    """The hand sum. Rise of a neighbour, K: a) all heat shared by two cells, nothing lost; b) steady, failed cell 500 K hotter, heat leaving through the foot of the neighbour."""
    c = I["cells"][cell]; k = I["between"]["aerogel"]; G = (k["k20"] + k["k400"]) / 2 * c["w"] * c["h"] / (mm / 1000); foot = c["w"] * c["t"]
    Gb = foot / (c["h"] / 2 / I["kz"] + I["base"]["pad_m"] / I["base"]["pad_k"]); return I["heat"][heat] * 1000 / I["cp"] / 2, 500 * G / (G + Gb)


def rounds(k, heat="usual", corner=False, fed_kj=0.0, floor=0.0):
    """Round cells, each one lump, six neighbours: hottest neighbour, C. fed_kj: electricity that the cells beside it push into the shorted one. floor: W/K from each cell to a metal floor that stays at the start temperature."""
    r = I["round"]; ny, nx = r["side"], r["rows"]; C = r["kg"] * I["cp"]; face = r["d"] * r["facing"] * r["h"]; G = 1 / (r["mm"] / 1000 / k / face + r["d"] / 2 / r["k_cell"] / face)
    T = np.full((ny, nx), float(D["start"])); f = (0, 0) if corner else (ny // 2, nx // 2); T[f] += (I["heat"][heat] * r["kg"] + fed_kj) * 1000 / C; best = 0.0
    for _ in range(int(6 * 3600 / 5)):
        q = np.zeros_like(T)
        def pair(a, b, c, d):
            w = G * (T[c, d] - T[a, b]); np.add.at(q, (a, b), w); np.add.at(q, (c, d), -w)
        y, x = np.mgrid[0:ny, 0:nx]
        m = x < nx - 1; pair(y[m], x[m], y[m], x[m] + 1)
        for s in (0, -1):                                      # the row above is shifted by half a cell, every second row the other way
            xx = x + s + (y % 2); m = (y < ny - 1) & (xx >= 0) & (xx < nx); pair(y[m], x[m], y[m] + 1, xx[m])
        q -= floor * (T - D["start"]); T += q * 5 / C; o = T.copy(); o[f] = 0; best = max(best, o.max())
    return best


def verdict(r, first=(0,)):
    """Cells beyond the first that ran away, and of the others the hottest mean, the hottest face and the largest share of heat already released."""
    near = [i for i, g in enumerate(r["gone"]) if g is None and i not in first]; more = count(r) - len(first)
    return (more, max(r["peak"][i] for i in near), max(r["faces"][i].max() for i in near), max(r["used"][i] for i in near)) if near else (more, 0, 0, 0)


def say(r, first=(0,)):
    m, p, f, u = verdict(r, first)
    if m: return f"{m} MORE RUN AWAY"
    return f"stays, neighbour {p:.0f} mean, {f:.0f} at its face" + (f", MAY VENT, {100 * u:.0f}% of its heat used" if f >= D["vent"] else "")


def _one(job): return row(*job[0], **dict(job[1]))


def report():
    """All rows are listed in a first pass, run side by side, then written down."""
    jobs, done = [], {}
    def ask(*a, **k):
        key = (a, tuple(sorted((x, tuple(sorted(y.items())) if isinstance(y, dict) else y) for x, y in k.items())))
        if key not in done: jobs.append((key, (a, k))); return {"gone": [None] * D["row"], "peak": np.zeros(D["row"]), "faces": np.zeros((D["row"], 2)), "used": np.zeros(D["row"])}
        return done[key]
    tail(ask)
    with ProcessPoolExecutor() as pool: done.update(zip([k for k, _ in jobs], pool.map(_one, [j for _, j in jobs])))
    return "\n".join(head() + tail(ask)) + "\n"


def head():
    o = ["Does one failed cell set off the next? Heat only. SIMULATED, sim/battery-spread/cell_spread.py. Temperatures in degrees C.", "", "1. Check against published tests"]
    a, b = test_50(), test_50("aerogel", 3); t = lambda r: ", ".join("-" if g is None else f"{g:.0f}" for g in r["gone"])
    o += [f"  four 50 Ah cells, bare: run away at {t(a)} s; test: all four, 2216 s in all. Hottest means {', '.join(f'{x:.0f}' for x in a['peak'])}; test 342 to 409 at the surface",
          f"  the same with 3 mm aerogel: {t(b)}; second cell front {b['faces'][1][0]:.0f}, back {b['faces'][1][1]:.0f}; test: only the first, front 168, back 139",
          "    (heat 400 kJ/kg and the losses were chosen on this pair of tests)"]
    c = test_100(); g = c["gone"]; o += [f"  four 100 Ah cells, bare, nothing chosen: {t(c)} s, steps {', '.join(f'{y - x:.0f}' for x, y in zip(g, g[1:]))}; published 518, 331, 501"]
    lim = [u for u in (200, 150, 120, 100, 80, 60, 40) if count(test_100("fixed", u)) == 1]; o += [f"  the same, highest conductance between cells that stops it: {lim[0]} W/m2K of those tried; published 100", ""]
    return o


def tail(row):
    o = ["2. A row of eight, 45 at the start, the END cell fails from inside, 6 mm aluminium under the row", "   aerogel mm | hand sum: shared by two, steady | usual heat | high heat | high heat, no plate"]
    for cell in ("50 Ah", "100 Ah", "280 Ah"):
        for mm in (1, 2, 3, 5, 8):
            h = hand(cell, mm); o.append(f"  {cell}, {mm} | {D['start'] + h[0]:.0f}, {D['start'] + h[1]:.0f} | {say(row(cell, mm=mm))} | {say(row(cell, mm=mm, heat='high'))} | {say(row(cell, mm=mm, heat='high', base=False))}")
    o += ["", "3. Other things between the cells, high heat, plate, end cell"]
    for cell in ("100 Ah", "280 Ah"):
        for k, mm in (("bare", 0), ("mica", 2), ("gap", 3), ("gap", 10), ("potting", 5), ("aerogel", 3)): o.append(f"  {cell}, {k} {mm} mm: {say(row(cell, k, mm, 'high'))}")
    o += ["", "4. What can go wrong, high heat, plate"]
    cases = [("as designed, end cell", {}), ("cell in the middle", dict(first=(3,))), ("sheets worn or wet, twice the heat through", dict(worn=2.0)), ("cells stand loose on the plate, ten times the resistance", dict(pad=0.02)), ("no plate at all", dict(base=False)),
             ("hot gas: 5% of its heat on each neighbour's lid", dict(lid_share=.05)), ("hot gas: 15%", dict(lid_share=.15)), ("a parallel cell feeds its neighbour's heat through the wire", dict(wire=True)), ("one sheet missing beside the failed cell", dict(weak=(0,))),
             ("two neighbours fail at once at the end", dict(first=(0, 1))), ("two fail at once with one between them", dict(first=(0, 2))), ("three at once", dict(first=(0, 1, 2))), ("worn sheets, loose cells, 5% gas together", dict(worn=2.0, pad=0.02, lid_share=.05)), ("worn sheets and 5% gas", dict(worn=2.0, lid_share=.05)), ("start at 55 instead of 45", dict(start=55)), ("half the heat loss to the surroundings", dict(loss=.5)), ("no heat loss to the surroundings", dict(loss=0.0)),
             ("cells that run away 10 degrees earlier", dict(react={"T1": 107, "T2": 170})), ("20 degrees earlier", dict(react={"T1": 97, "T2": 160}))]
    for cell, mm in (("50 Ah", 3), ("100 Ah", 3), ("280 Ah", 3), ("280 Ah", 5), ("280 Ah", 8)):
        o.append(f"  {cell}, {mm} mm"); o += [f"    {n}: {say(row(cell, mm=mm, heat='high', **k), k.get('first', (0,)))}" for n, k in cases]
    o += ["", "5. A tyre fire shield round the tray, 280 Ah, 3 mm, end cell: usual heat | high heat"]
    o += [f"  {n}: {say(row('280 Ah', air=a))} | {say(row('280 Ah', heat='high', air=a))}" for n, a in I["shields"].items()]
    o += ["", "6. The tray wrapped in insulation, 280 Ah, 3 mm, end cell, high heat, by warmth at the start"]
    for n, u in I["wrapped"].items():
        for s in I["wrapped_start"]: o.append(f"  {n}, {s}: {say(row('280 Ah', heat='high', air=dict.fromkeys(('h_under', 'h_side', 'h_top'), u), start=s))}")
        o.append(f"    usual heat, 45: {say(row('280 Ah', air=dict.fromkeys(('h_under', 'h_side', 'h_top'), u)))}")
    o += [f"  no insulation, moving air, {s}, high heat: {say(row('280 Ah', heat='high', start=s))}" for s in I["bare_start"]]
    u = dict.fromkeys(("h_under", "h_side", "h_top"), 1.5); o += [f"  fire board, 45, high heat, aluminium {mm} mm under all cells: {say(row('280 Ah', heat='high', air=u, plate_m=mm / 1000))}" for mm in I["wrapped_plates_mm"]]
    o += ["", "7. The open frame as drawn, 280 Ah, 3 mm, end cell, by warmth at the start; under the cells only the maker's thin steel case"]
    st = dict(plate=I["steel_case"], plate_m=I["steel_case"]["m"])
    for n, a in I["open_frame"].items():
        o += [f"  {n}, {s}, high heat: {say(row('280 Ah', heat='high', air=a, start=s, **st))}" for s in I["open_start"]] + [f"    usual heat, 45: {say(row('280 Ah', air=a, **st))}"]
        o += [f"    high heat, 25, 5% of the hot gas on the neighbours: {say(row('280 Ah', heat='high', air=a, start=25, lid_share=.05, **st))}", f"    high heat, 25, one narrow side of the cells cooled instead of two: {say(row('280 Ah', heat='high', air=dict(a, h_side=a['h_side'] / 2), start=25, **st))}",
              f"    high heat, 45, if the maker has 6 mm of aluminium under all cells: {say(row('280 Ah', heat='high', air=a))}"]
    r = I["round"]; o += ["", "8. Round cells of 15 Ah, 6 mm of foam, six neighbours, no metal floor counted; hottest neighbour"]
    for n, k in (("usual", dict()), ("high heat, worn foam", dict(heat="high", worn=1)), ("the same, corner cell", dict(heat="high", worn=1, corner=True)), ("corner, and its 17 parallel cells empty a tenth of themselves into it", dict(heat="high", worn=1, corner=True, fed_kj=17 * r["ah"] * 3.2 * 3.6 / 10))):
        w = k.pop("worn", 0); o.append(f"  {n}: {rounds(r['k'][w], **k):.0f}")
    return o


if __name__ == "__main__":
    text = report(); (HERE / "cell_spread.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
