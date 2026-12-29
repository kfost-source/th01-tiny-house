# SPDX-License-Identifier: GPL-3.0-or-later
"""The two warm trays shaped round shell's uprights (reports/gate-2/shell-rear-units.md): where water spills when the house leans, how cold floor, rims and corners get with the cable's path, how long a dead cable is covered, refrigerant pipes and weights. The geometry here is read by meltwater_fit.py too.
Report: reports/gate-3/tray-fit.md. python sim/moisture/tray_fit.py (10 seconds). CALCULATED from ASSUMED inputs; nothing measured. mm, plan axes, z of the LOWER tray; the upper one is the same part 665 higher."""
import math
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve

sys.path.insert(0, str(Path(__file__).resolve().parent))
import meltwater as MW  # noqa: E402

UP = 665                                                    # upper tray over the lower one
SIDE = 10                                                   # foam and skin outside the metal rim; 20 below the floor
OUT = dict(x=(4867, 5193), y=(1500, 2220))                  # outer edge, 12 clear of the uprights
TONGUE = {"lower": (4823, 4867, 1815, 2084), "upper": (4823, 4867, 2014, 2084)}      # reaches the wall between the two uprights: under spout and boot, or at the boot alone
NOTCH = dict(x=(4900, 4960), y=2220, z=285)
RIM = (300, 317)                                            # upper edge at the notch's end and at the end toward the door
COLLAR = dict(d=30, z=317, at=[(x, y) for x in (4949, 5159) for y in (1611, 2109)])
FLOOR, FALL = 260, .02
SPOUT = {"lower": (4840, 1851), "upper": (4857, 2054)}
FUNNEL = (4380, 2065, 310)                                  # kitchen funnel's rim: water/plumbing/plumbing.yaml
REST = lambda q: [(4893, 1520), (4985, 1520), (4985, q), (4893, q), (4893, 2202), (5088, 2202), (5088, 1520), (5178, 1520), (5178, 2202)]
CABLE = {"lower": [(4843, 1851), (4843, 2062), (4893, 2062), *REST(2090)], "upper": [(4857, 2054), (4843, 2030), (4893, 2030), *REST(2065)]}      # middle of a round heating cord of 5, glued under the sheet: four runs, no crossing; the last one passes between collars and rim
TAIL, TAIL_W = {"lower": .3, "upper": .9}, 10.             # m through the wall and down the boot, W/m: a thin self-regulating cable there, because a cord of constant power inside foam would run hot
W_M, SHEET, K = 27., .6, 160.                               # W/m, a cord of constant power; mm; W/mK of a common sheet alloy, from memory: ASSUMED
AIR, FOAM = 12., 1 / (.02 / .034 + .08)                     # W/m2K over the floor; through foam and the air below
PIPE = {"gas 3/8": (9.52, .8), "liquid 1/4": (6.35, .8)}; WRAP = 9    # wall ASSUMED
STEP = 5


def metal(x, y, which):
    """inside the metal rim?"""
    a, b, c, d = TONGUE[which]; s = SIDE
    return ((OUT["x"][0] + s <= x) & (x <= OUT["x"][1] - s) & (OUT["y"][0] + s <= y) & (y <= OUT["y"][1] - s)) | ((a + s <= x) & (x <= OUT["x"][0] + s) & (c + s <= y) & (y <= d - s))


def grid(which):
    x = np.arange(4823, OUT["x"][1], STEP) + STEP / 2; y = np.arange(*OUT["y"], STEP) + STEP / 2; X, Y = np.meshgrid(x, y, indexing="ij"); return X, Y, metal(X, Y, which)


def rim_z(y): return RIM[0] + (RIM[1] - RIM[0]) * (OUT["y"][1] - y) / (OUT["y"][1] - OUT["y"][0])


def edge(which):
    X, Y, M = grid(which); P = np.pad(M, 1); return M & ~(P[2:, 1:-1] & P[:-2, 1:-1] & P[1:-1, 2:] & P[1:-1, :-2])


def levels(lean, which="lower", dirs=72):
    """Worst over all directions of a lean: room left between the water's level when the notch runs and the next edge; water held up to the notch; puddle that stays with the spout open."""
    X, Y, M = grid(which); E = edge(which); up = UP * (which == "upper"); sx, sy = SPOUT[which]; nx, ny = np.mean(NOTCH["x"]), NOTCH["y"]; floor = FLOOR + FALL * np.hypot(X - sx, Y - sy); out = dict(rim=1e9, collar=1e9, funnel=1e9, litres=1e9, puddle=0)
    near = E & ~((Y > ny - 25) & (X > NOTCH["x"][0] - 10) & (X < NOTCH["x"][1] + 10))
    for a in np.linspace(0, 2 * math.pi, dirs, endpoint=False):
        g = lean * np.array([math.cos(a), math.sin(a)]); lev = lambda x, y, z, x0, y0: z + g[0] * (x - x0) + g[1] * (y - y0)      # a flat water face, seen from the leaning house
        L = np.max([lev(X, Y, NOTCH["z"], x0, ny) for x0 in (nx,)], 0)
        out["rim"] = min(out["rim"], (rim_z(Y) - L)[near].min()); out["collar"] = min(out["collar"], min(COLLAR["z"] - lev(x, y, NOTCH["z"], nx, ny) for x, y in COLLAR["at"]))
        if which == "lower": out["funnel"] = min(out["funnel"], FUNNEL[2] - lev(*FUNNEL[:2], NOTCH["z"], nx, ny))
        out["litres"] = min(out["litres"], (np.clip(L - floor, 0, None) * M).sum() * STEP ** 2 / 1e6); out["puddle"] = max(out["puddle"], (np.clip(lev(X, Y, FLOOR, sx, sy) - floor, 0, None) * M).max())
    return out


def fin(high, both, base=1.):
    """W/K for each metre of a rim this high (m), and how much of the floor's warmth is left at its upper edge."""
    kt = K * SHEET / 1000; m = math.sqrt(both / kt); return kt * m * math.tanh(m * high), 1 / math.cosh(m * high)


def heat(which, out, air=AIR, w_m=None, wet=0.):
    """wet: share of the floor under a film of water, which gives off vapour to outdoor air of 90% humidity (Lewis number 0.87)."""
    w_m = w_m or W_M
    X, Y, M = grid(which); idx = -np.ones(M.shape, int); idx[M] = np.arange(M.sum()); kt = K * SHEET / 1000; A = (STEP / 1000) ** 2; n = M.sum(); loss = np.full(n, (air + FOAM) * A); q = np.zeros(n); r, c, v = [], [], []
    for ax in (0, 1):
        a = idx[:-1] if ax == 0 else idx[:, :-1]; b = idx[1:] if ax == 0 else idx[:, 1:]; ok = (a >= 0) & (b >= 0); a, b = a[ok], b[ok]; r += [a, b, a, b]; c += [b, a, a, b]; v += [np.full(a.size, -kt)] * 2 + [np.full(a.size, kt)] * 2
        for s in (0, 1):                                     # rims
            P = np.pad(M, 1); nb = (P[2:, 1:-1], P[:-2, 1:-1])[s] if ax == 0 else (P[1:-1, 2:], P[1:-1, :-2])[s]; e = M & ~nb; loss[idx[e]] += [fin((rim_z(yy) - FLOOR) / 1000, air + 2.5)[0] * STEP / 1000 for yy in Y[e]]
    for px, py in COLLAR["at"]:                              # collars: a fin round the post, spread over the cells they stand on
        ring = M & (np.abs(np.hypot(X - px, Y - py) - COLLAR["d"] / 2) < STEP * .75); loss[idx[ring]] += (fin((COLLAR["z"] - FLOOR) / 1000, air + 5)[0] * math.pi * COLLAR["d"] / 1000 + 15 * math.pi * 18 * 2e-6 / .08) / ring.sum()
    length = 0
    for (x0, y0), (x1, y1) in zip(CABLE[which], CABLE[which][1:]):
        l = math.hypot(x1 - x0, y1 - y0); length += l; k = max(2, int(l))
        for t in (np.arange(k) + .5) / k:
            i, j = int((x0 + t * (x1 - x0) - 4823) // STEP), int((y0 + t * (y1 - y0) - OUT["y"][0]) // STEP); q[idx[i, j]] += w_m * l / k / 1000
    r, c = np.concatenate(r + [np.arange(n)]), np.concatenate(c + [np.arange(n)]); T = np.full(M.shape, np.nan); t = np.full(n, max(out, 2.)); rate = wet * air / 1010 / .87 ** (2 / 3) * 2.5e6 * A; W = lambda x: MW.wet(MW.ps(x), 101325.); W, dry = np.vectorize(W), MW.wet(.9 * MW.ps(out), 101325.)
    for _ in range(1 if not wet else 5):                    # vapour made straight round the last answer
        k = rate * (W(t + .5) - W(t - .5)) if wet else 0; g = rate * (W(t) - dry) - k * (t - out) if wet else 0; t = out + spsolve(coo_matrix((np.concatenate(v + [loss + k]), (r, c)), (n, n)).tocsr(), q - g)
    T[M] = t
    end = M & (Y > NOTCH["y"] - 30) & (X > NOTCH["x"][0]) & (X < NOTCH["x"][1]); left = fin((NOTCH["z"] - FLOOR) / 1000, air + 2.5)[1]
    return dict(T=T, length=length / 1000, watts=q.sum(), floor=np.nanmin(T), where=tuple(int(v.ravel()[np.nanargmin(T)]) for v in (X, Y)), notch=out + (np.nanmin(T[end]) - out) * left)


def limit(which, air=AIR, key="floor", wet=1.):
    """Coldest outdoor air at which this spot stays at 0 C with the cable on all the time."""
    a, b = -30., 5.
    for _ in range(9):
        m = (a + b) / 2; a, b = (m, b) if heat(which, m, air, wet=wet)[key] < 0 else (a, m)
    return b


def pipe_kg_m(): return sum(math.pi * (d - w) * w * 8.94e-3 + math.pi * (d + WRAP) * WRAP * 35e-6 for d, w in PIPE.values()) + .04      # copper, foam of 35 kg/m3, 0.04 for its skin and tape


ROUTES = {"garden": [(4676, 2020, 2070), (4838, 2020, 2060), (4838, 2236, 2050), (4838, 2236, 1330), (4866, 2252, 1240), (4950, 2252, 1150)], "rooms": [(4676, 600, 2100), (4838, 600, 2090), (4838, 640, 2020), (4838, 2171, 1996), (4838, 2171, 665), (4866, 2252, 575), (4950, 2252, 485)]}      # middle of the pair, its two pipes side by side along the wall; holes from the plan; valves on the units' corner side ASSUMED


def weights():
    s = 2.7 * SHEET; a0 = .37 * .72; old = 2 * s * (a0 + 2 * 1.09 * .035) + 2 * 35 * .02 * (a0 + 2 * 1.09 * .035) + .1; h = (np.mean(RIM) - FLOOR) / 1000; new = .1
    for w in CABLE: a = grid(w)[2].sum() * STEP ** 2 / 1e6; p = 2 * (OUT["x"][1] - 4823 - 2 * SIDE + 720 - 2 * SIDE) / 1000; new += s * (a + p * h) + 35 * (.02 * a + .01 * p * h)
    return {"trays against 1.69": new - old, "longer cable": .1 * (sum(heat(w, 0.)["length"] + TAIL[w] for w in CABLE) - 6.2), "eight collars": 8 * s * math.pi * COLLAR["d"] / 1000 * .057, "eight rubber hats": 8 * .008, "sump": .04, "aluminium tape over the cords": .1}


if __name__ == "__main__":
    steady, hard = .67, 1.                                  # L/h of both units: wettest hour of five cities' weather, both flat out at 0 C (meltwater.py)
    for lean in (0, .0175, .03):
        for w in ("lower", "upper"):
            q = levels(lean, w); p = 1 if w == "lower" else .5; print(f"lean {lean * 100:.2f}%, {w} tray: rim {q['rim']:.1f} over the water when the notch runs, collars {q['collar']:.1f}" + (f", kitchen funnel {q['funnel']:.1f}" if p == 1 else "") + f"; holds {q['litres']:.1f} L to the notch: {q['litres'] / steady / p:.1f} h in the wettest hour, {q['litres'] / hard / p:.1f} h flat out; puddle at most {q['puddle']:.1f} mm")
    print("with the old even rim of 295:", {f"{l * 100:.2f}%": round(295 - 285 - l * math.hypot(263, 720), 1) for l in (0, .0175, .03)}, "mm at the end toward the door")
    for w in CABLE:
        h = heat(w, -5., wet=1.); print(f"{w} tray: cord {h['length']:.2f} m, {h['watts']:.0f} W, with its tail {h['watts'] + TAIL[w] * TAIL_W:.0f} W; stuck on and dry, its hottest spot stands {np.nanmax(heat(w, 0.)['T']):.0f} K over the air; wet at -5 C: floor from {h['floor']:.1f} at {h['where']} to {np.nanmax(h['T']):.1f}, notch lip {h['notch']:.1f}")
        for wet in (0., .5, 1.): print(f"   {wet * 100:3.0f}% of the floor wet: 0 C held down to {limit(w, wet=wet):.1f} floor, {limit(w, key='notch', wet=wet):.1f} notch; strong wind {limit(w, 25., wet=wet):.1f}, {limit(w, 25., 'notch', wet):.1f}")
    b = math.log(55 / 25) / (2 * math.pi * .034); print(f"boot in its foam: {b * W_M:.0f} K over the air with the tray's cord in it, {b * TAIL_W:.0f} K with {TAIL_W:.0f} W/m")
    print(f"one pipe pair {pipe_kg_m():.2f} kg/m")
    for n, p in ROUTES.items(): l = sum(math.dist(a, b) for a, b in zip(p, p[1:])) / 1000 + .4; print(f"  {n} unit: {l:.1f} m with 0.4 for its loop, {l * pipe_kg_m():.1f} kg; bought at 16 ft (4.88 m): {4.88 * pipe_kg_m():.1f} kg, {4.88 - l:.1f} m over; at 25 ft {7.62 * pipe_kg_m():.1f} kg; with the old height {l + (.36 if n == 'garden' else .34):.1f} m")
    W = weights(); print({k: round(float(v), 2) for k, v in W.items()}, f"together {sum(W.values()):+.2f} kg")
