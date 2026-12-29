# SPDX-License-Identifier: GPL-3.0-or-later
"""The axle hangers' knees (DEC-074) beside the floor battery and its fire floor (DEC-055): free room with the axles moved, room for the hangers' bolts, and how warm a knee's foot makes the rail and the house floor in a fire below.
  python3 sim/floor-pack/knee_notch.py      writes knee_notch.txt. CALCULATED by hand from partly ASSUMED inputs, for comparing covers; nothing burned, no flame simulated."""
import itertools, math, sys
from pathlib import Path
import numpy as np, yaml

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "sim/floor-pack-road"))
HOUSE, MID = 2437, 1073; load = lambda p: yaml.safe_load((ROOT / p).read_text(encoding="utf-8"))
D = load("sim/floor-pack/dec-055.yaml"); H = load("sim/gooseneck/axle_hanger.yaml")["knee"]; F1 = load("chassis/frame-v1.yaml")
FACE = F1["rails"]["web"][0]      # inner face of the rail's web, frame y
PLATE = D["axle_hangers"]["plate"]; SHIM = 3; FOOT = H["foot"]["t"]; WASHER, HEAD = 4, 10      # washer and low head ASSUMED; with plate, shim and foot they make the trailer's 45 (42 here, 3 for tolerance)
JACKET = (25, 70)      # mm of wool, mm of the bar from the upper bolt down
MOVES = (-D["axles_may_move"]["forward"], 0, D["axles_may_move"]["back"])


def knee(end, move):
    """Points on the surface of one knee, sun side, house axes: bar, ears, foot, lower block."""
    c = D["axle_hangers"]["tube_middles_x"][end == "rear"] + move; lo = np.array([c, MID - H["low"][0], H["low"][1]], float); hi = np.array([c + H["meets"][end] * (H["high"][0] - H["low"][0]) / (FACE - PLATE - H["low"][0]), MID - H["high"][0], H["high"][1]], float)
    plan = (hi - lo) * [1, 1, 0]; plan /= np.linalg.norm(plan); side = np.array([-plan[1], plan[0], 0]); u = (hi - lo) / np.linalg.norm(hi - lo); up = np.cross(side, u); up *= np.sign(up[2]); L = np.linalg.norm(hi - lo); w, t = H["bar"]; out = {}
    s = np.linspace(-w / 2, L + w / 2, 80); half = np.where(s < 0, np.sqrt(np.maximum((w / 2) ** 2 - s ** 2, 0)), np.where(s > L, np.sqrt(np.maximum((w / 2) ** 2 - (s - L) ** 2, 0)), w / 2))
    out["bar"] = np.array([lo + a * u + b * h * up + d * side for a, h in zip(s, half) for b in np.linspace(-1, 1, 9) for d in (-t / 2, t / 2)])
    f = H["foot"]; y0 = MID - FACE + PLATE + SHIM; grid = lambda x, y, z: np.array(list(itertools.product(np.linspace(*x, 30), np.linspace(*y, 8), np.linspace(*z, 12))))
    out["foot and heads"] = grid([c + v for v in f["x"][end]], [y0, y0 + FOOT + WASHER + HEAD], f["z"]); half_w = 6.2 + f["ear"]
    e = [hi + a * plan + d * side for a in np.linspace(-25, abs((hi[1] - y0 - FOOT) / plan[1]), 12) for d in (-half_w, half_w)]
    out["ears"] = np.array([[p[0], p[1], z] for p in e for z in np.linspace(*f["ears_z"], 8)])
    out["block"] = np.array([[*(lo + a * plan + d * side)[:2], z] for a in np.linspace(-40, 40, 9) for d in (-14, 14) for z in np.linspace(382, H["fork"]["up"], 5)]); return out


def room():
    """Least air between each knee and everything of the battery, mm: {(end, move): [(mm, part of the knee, part of the battery)]}"""
    import frame_rise; d = frame_rise.merged(); b = {n: v for n, v in d["boxes"].items() if not n.startswith(("keep_free", "fire_floor"))}; r = d["rail_angles"]
    for part in ("web_leg", "tube_leg", "shoe"):
        for i, x in enumerate(r[part]["x"]): b[f"{part} {i + 1}"] = {"x": x, "y": r[part]["y"], "z": r[part]["z"]}
    out = {}
    for end in ("front", "rear"):
        for m in MOVES:
            l = []
            for part, p in knee(end, m).items():
                for n, v in b.items():
                    q = np.array([v[a] for a in "xyz"], float); l.append((float(np.linalg.norm(np.maximum(np.maximum(q[:, 0] - p, p - q[:, 1]), 0), axis=1).min()), part, n))
            out[end, m] = sorted(l)
    return out


def ends():
    """Air along the road between the tubes' faces and plug, outlet with 15 fitted, guard, with the axles at the ends of their play and 5 of the tube's own tolerance."""
    t, tol = D["axle_tubes"]["x"], F1["axles"]["tubes"]["tolerance"]; back, fwd = D["axles_may_move"]["back"], D["axles_may_move"]["forward"]; g = load("sim/floor-pack-road/guard_mg.yaml")["battery_guard"]["box"]["x"]
    return {"plugs to front tube, axles back": D["boxes"]["box_1"]["x"][0] - 132 - t[0][1] - back - tol, "15 at the outlet to rear tube, axles forward": t[1][0] - fwd - tol - D["gas_outlets"]["x"] - 15, "guard to front tube, axles back": g[0] - t[0][1] - back - tol, "guard to rear tube, axles forward": t[1][0] - fwd - tol - g[1],
            "rear hanger as made to the packer, axles back (so it is cut at x 3748)": D["rail_angles"]["packer_beyond_hanger"]["x"][0] - D["axle_hangers"]["x"][1][1] - back, "the same once cut": D["rail_angles"]["packer_beyond_hanger"]["x"][0] - 3748}


def wrapped(end, move, mm=JACKET[1]):
    """Air between the jacket round the bar's upper end and the battery's steel, mm."""
    import frame_rise; b = frame_rise.merged()["boxes"]; p = knee(end, move)["bar"]; c = D["axle_hangers"]["tube_middles_x"][end == "rear"] + move; low = np.array([c, MID - H["low"][0], H["low"][1]]); L = np.linalg.norm(p - low, axis=1).max() - H["bar"][0] / 2; p = p[np.linalg.norm(p - low, axis=1) > L - mm]
    return min(float(np.linalg.norm(np.maximum(np.maximum(np.array([v[a][0] for a in "xyz"]) - p, p - np.array([v[a][1] for a in "xyz"])), 0), axis=1).min()) for n, v in b.items() if not n.startswith(("keep_free", "fire_floor"))) - JACKET[0]


def bolt():
    """What a hanger bolt at a knee needs toward the battery to go in from the inside, and what the fire floor leaves in front of the foot."""
    under = FOOT + SHIM + PLATE + 7.4 + 16 + 2 * WASHER + 14.8 + 4; std = next(v for v in (60, 65, 70, 75, 80, 90, 100) if v >= under); face = MID - FACE + PLATE + SHIM + FOOT; j = D["fire_floor_joint"]
    return dict(shank=under, bolt=std, needs=std + HEAD, was=390 - face, now=j["upper_board_ends_y"][0] - face)


# ---- heat, one knee's foot with its piece of hanger and rail, W, J, K, m. All lumps
STEEL, ALU, SB = 7850 * 550, 2700 * 950, 5.67e-8; WOOL = ([20, 260, 538, 816, 982], [.035, .06, .11, .18, .25]); MICRO = ([20, 200, 400, 600, 800], [.021, .023, .026, .030, .036])      # barrier.yaml
def heat(fire, jacket=0., cap=0., knee=True, low=0., minutes=30):
    """Per minute: hottest place of the rail's web over z 578, the floor's skin over the 15.5 mm gap above hanger and foot, and the metal at the rail's top, C; the house floor is glued on there. A slice of rail as wide as the foot; nothing leaves it sideways: careful. The hanger hangs bare below the rail in every case, fire on both faces.
    jacket: mm of wool round foot, ears and the bar's upper end; cap: mm of microporous board on top of foot and hanger. low: mm of wool on both faces of the hanger below the rail. knee=False: the hanger alone behind the rail's 10 mm board, the state before."""
    wide, seen = .144, .0705; bar = H["bar"][0] / 1e3 * H["bar"][1] / 1e3; n = 11; seg = .265 / n; per = 2 * sum(H["bar"]) / 1e3; rows = 11; dz = .290 / rows; up = 4      # web and hanger from z 394 to 684 in rows; the foot lies on the top four
    C = dict(foot=wide * .106 * .015 * STEEL, ears=2 * .006 * .086 * .075 * STEEL + .012 * .045 * .05 * STEEL, skin=wide * .028 * .0012 * 1900 * 1200, low=wide * .2 * .010 * STEEL); CW = wide * dz * (.010 * STEEL + .0234 * ALU); GW = (40 * .010 + 170 * .0234) * wide / dz
    T = {k: 35. for k in C}; W = np.full(rows, 35.); B = np.full(n, 35.); K = np.full(4, 35.); out = [(35., 35., 35.)]; dt = .25; wrap = round(JACKET[1] / 1e3 / seg)
    q = lambda t: 25 * (fire - t) + .8 * SB * ((fire + 273) ** 4 - (t + 273) ** 4)
    def through(t, mm, k):      # quasi-steady through a cover, which itself takes no heat: careful
        if not mm: return q(t)
        s = fire - 30.
        for _ in range(3): p = np.interp((s + t) / 2, *k) / (mm / 1e3) * (s - t); s = fire - p / 200
        return p
    for i in range(int(minutes * 60 / dt)):
        d = {k: 0. for k in C}; dB = np.zeros(n); dW = np.zeros(rows); bare = rows - up if knee else rows      # rows count from below
        dW[:bare] += [through(t, 10, MICRO) * wide * dz for t in W[:bare]]; f = GW * np.diff(W); dW[:-1] += f; dW[1:] -= f
        d["low"] += through(T["low"], low, WOOL) * wide * .4; f = 40 * .010 * wide / .02 * (T["low"] - W[0]); d["low"] -= f; dW[0] += f
        if knee:
            d["foot"] += through(T["foot"], jacket, WOOL) * (wide - .024) * seen; d["ears"] += through(T["ears"], jacket, WOOL) * 2 * .086 * .075; g = 40 * 2 * .006 * .086 / .0375 * (T["ears"] - T["foot"]); d["ears"] -= g; d["foot"] += g
            dB += [(through(b, jacket, WOOL) if m < wrap else q(b)) * per * seg for m, b in enumerate(B)]
            f = 40 * bar / seg * np.diff(B); dB[:-1] += f; dB[1:] -= f; g = 40 * bar / seg * (B[0] - T["ears"]); dB[0] -= g; d["ears"] += g
            g = 2000 * wide * dz * (T["foot"] - W[-up:]); dW[-up:] += g; d["foot"] -= g.sum()
        top = max(T["foot"], W[-1]) if knee else W[-1]; a = wide * .028; e = lambda x, y, gap: .7 * SB * ((x + 273) ** 4 - (y + 273) ** 4) + .045 / gap * (x - y)
        if cap:
            z = cap / 1e3 / 4; lam = lambda t: np.interp(t, *MICRO); f = np.array([lam(top) / (z / 2) * (top - K[0]), *(lam((K[j] + K[j + 1]) / 2) / z * (K[j] - K[j + 1]) for j in range(3)), e(K[3], T["skin"], .0155 - cap / 1e3)]) * a; first, last = f[0], f[4]; K += (f[:4] - f[1:]) * dt / (a * z * 280 * 950)
        else: first = last = e(top, T["skin"], .0155) * a
        d["skin"] += last
        if knee: d["foot"] -= first
        else: dW[-1] -= first
        for k in T: T[k] += d[k] * dt / C[k]
        B += dB * dt / (bar * seg * STEEL); W += dW * dt / CW
        if (i + 1) % int(60 / dt) == 0: out.append((W[-up:].max(), T["skin"], W[-1]))
    return out


CASES = {"hanger alone behind the rail's 10 mm board, as before the knees": dict(knee=False), "the same, 10 mm cap on the hanger's top": dict(knee=False, cap=10), "knee's foot bare": {}, "foot bare, 10 mm cap on top": dict(cap=10), "jacket of 25 mm wool round foot, ears and 70 mm of bar": dict(jacket=25), "the same jacket and the cap": dict(jacket=25, cap=10), "the same, jacket only 13 thick everywhere": dict(jacket=13, cap=10), "jacket, cap, and 25 mm wool on the hanger below the rail too, axle tube left out": dict(jacket=25, cap=10, low=25)}
def past(r, i, limit): return next((m for m, v in enumerate(r) if v[i] > limit), None)


def report():
    o = ["Knees of the axle hangers beside the battery's fire floor. HAND SUMS, CALCULATED from partly ASSUMED inputs. Battery frame at its lower height (lower_frame.yaml).", "", f"Air between knee and battery, mm, axles {MOVES[0]:+d} / 0 / {MOVES[2]:+d} (minus is toward the truck); the three nearest"]
    o += [f"  {e} knee, axles {m:+d}: " + "; ".join(f"{v:.0f} {p} to {n}" for v, p, n in l[:3]) for (e, m), l in room().items()] + ["", "Along the road, mm, 5 of the tubes' tolerance taken off"] + [f"  {k}: {v:.0f}" for k, v in ends().items()]
    o += [f"  jacket of {JACKET[0]} round the bar's upper {JACKET[1]} to the battery's steel, {e} knee, axles {m:+d}: {wrapped(e, m):.0f}" for e in ("front", "rear") for m in MOVES]
    b = bolt(); o += ["", f"Hanger bolt at a knee: M16 x {b['bolt']}, to go in from the inside it needs {b['needs']:.0f} in front of the foot. Main board's edge at y 390 left {b['was']:.0f}, the new edge leaves {b['now']:.0f}", "", "Heat, 30 minutes of flat fire below: rail's web behind the foot, floor's skin over the air gap above it, metal at the rail's top (nothing leaves them, no spread sideways, rail's flange as a heat sink left out: careful). Minutes until the web passes 200 C, skin and rail's top 75 C"]
    for t in (800, 1000):
        for n, k in CASES.items(): r = heat(t, **k); o.append(f"  {t} C, {n}: web {r[-1][0]:.0f}, floor over the gap {r[-1][1]:.0f}, rail's top {r[-1][2]:.0f}; " + ", ".join(f"{w} " + (f"{p} min" if p else "over 30") for w, p in (("web", past(r, 0, 200)), ("floor over the gap", past(r, 1, 75)), ("rail's top", past(r, 2, 75)))))
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    (HERE / "knee_notch.txt").write_text(report(), encoding="utf-8", newline="\n"); print(report())
