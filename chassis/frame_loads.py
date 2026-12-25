# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Loads on the frame rails by hand sums: shear and bending along the house, then the lightest rail that carries them.

Run with the toolset loaded:  python chassis/frame_loads.py      CALCULATED from ASSUMED places and masses.
The frame carries everything alone here; help from the shell is not counted.
"""
import sys
from math import gamma
from pathlib import Path
import numpy as np, yaml
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
for d in ("params", "sim/towing", "layout"): sys.path.insert(0, str(ROOT / d))
import check_layout as K  # noqa: E402
C = yaml.safe_load((HERE / "chassis.yaml").read_text(encoding="utf-8")); G = 9.81
CAP = K.v("chassis", "design_mass"); TONGUE = K.v("layout", "tongue_load"); BODY = (K.v("shell", "body_front_x"), K.v("shell", "body_front_x") + K.v("shell", "body_length"))
X = np.arange(0, 8501, 10.0)                                     # mm behind the ball


def blocks(water=None, total=CAP):
    """Masses on the frame as [kg, start mm, end mm]. The axles, wheels and brakes stand on the road and are left out."""
    it = K.items(K.CHOSEN, water); run = K.C["spread"]["running gear"]["kg"]; out = []
    for m, x, z, ln in it:
        if x == "axle": continue
        a, b = BODY if ln == "box" else (1000 * (x - ln / 2), 1000 * (x + ln / 2)); a, b = (a, b) if ln == "box" or a >= 0 else (0, b - a)
        out.append((m, max(a, 0), min(b, BODY[1])))
    left = total - run - sum(b[0] for b in out); out.append((left, BODY[0] + 200, BODY[1] - 400))        # items not counted yet, up to the cap: spread over the floor
    return out, run


def axle_place(bl, run, tongue_kg):
    m = sum(b[0] for b in bl); s = sum(b[0] * (b[1] + b[2]) / 2 for b in bl); return s / (m - tongue_kg)


def places(ax):
    """Axle centres to check: as planned for this mass, and both ends of the mount."""
    a, (lo, hi) = K.v("layout", "axle_x"), K.C["under_floor"]["adjust"]; return [ax, a - lo, a + hi]


def plate_ends(b):
    """Ends of the web plate behind the hanger centred at b. A plate may not stop beside a cross-member: it then runs on past the clip angle."""
    w = C["frame"]["web_plate"]; e = [b - w["half"], b + w["half"]]
    for q in C["frame"]["cross"].values():
        for i, s in enumerate((-1, 1)):
            if abs(e[i] - q["x"]) < w["past"]: e[i] = q["x"] + s * w["past"]
    return e


def columns(b, half=170, near=40):
    """x of the hanger's bolt columns, for a hanger centred at b, and the hanger's two ends. The paired angles of a cross-member beside it set two columns; the rest go as far out as they fit.
    If an angle's bolts would cut the hanger's edge, the plate is left wider on that side. It is cut to size after the house is weighed."""
    f = C["frame"]; tw = f["sections"]["C5"]["tw"]; g, leg = f["clip"]["gauge"], f["clip"]["leg"]; got = []; end = [b - f["hanger"]["half"], b + f["hanger"]["half"]]; shut = []
    for k in f["clip"]["short"]:
        w = f["cross"][k]["x"] - f["sections"]["C5"]["b"] / 2
        for x in (w - g, w + tw + g):
            if abs(x - b) < f["hanger"]["half"] + 20: got.append(x); end = [min(end[0], x - 25), max(end[1], x + 25)]
        shut.append((w - leg - 18, w + tw + leg + 18))
    for x in sorted((b + q for q in range(-half, half + 1, 5)), key=lambda x: -abs(x - b)):
        if len(got) < 5 and all(abs(x - y) >= near for y in got) and not any(p < x < q for p, q in shut): got.append(x)
    return sorted(got), end


def lines(bl, supports):
    """Shear N and bending N mm along X at 1 g for the whole house. supports: [(x, kg up)]. Sagging is positive."""
    w = np.zeros_like(X); dx = X[1] - X[0]
    for m, a, b in bl: c = np.clip(np.minimum(X + dx / 2, b) - np.maximum(X - dx / 2, a), 0, None); w += m * c / c.sum()
    for x, r in supports: w[np.argmin(abs(X - x))] -= r
    V = -np.cumsum(w) * G; return V, np.cumsum(V) * dx, w.sum()


def envelope(bl, run, tongue_kg):
    """Largest sagging and hogging moment and shear at every place, all axle cases, 1 g, whole house."""
    ax = axle_place(bl, run, tongue_kg); m = sum(b[0] for b in bl); s = sum(b[0] * (b[1] + b[2]) / 2 for b in bl); lo, hi, vm = [], [], []; gap = K.C["under_floor"]["gap"]
    for d in (a - ax for a in places(ax)):
        for f in C["loads"]["axle_share"]:
            eff = ax + d + (0.5 - f) * gap                       # centre of push of the two axles
            t = m - s / eff; A = m - t; V, M, r = lines(bl, [(0, t), (ax + d - gap / 2, f * A), (ax + d + gap / 2, (1 - f) * A)]); lo.append(M); hi.append(M); vm.append(abs(V))
    return ax, np.max(hi, 0), np.min(lo, 0), np.max(vm, 0)


def section(r):
    d, b, tf, tw = (r[k] for k in ("d", "b", "tf", "tw")); n = 2 if r["kind"] == "tube" else 1; h = d - 2 * tf
    A = 2 * b * tf + n * h * tw; I = 2 * (b * tf ** 3 / 12 + b * tf * ((d - tf) / 2) ** 2) + n * tw * h ** 3 / 12; return dict(A=A, I=I, S=2 * I / d, Aw=n * h * tw, kg_m=A * 1e-6 * C["materials"][r["mat"]]["rho"])


def fatigue_1g(detail, rms):
    """Largest stress at 1 g that lasts the asked life. Narrow-band random ride, Miner's sum, no cut-off for small cycles (safe side)."""
    f, q = C["fatigue"], C["fatigue_details"][detail]; N = f["km"] / f["km_h"] * 3600 * f["hz"] * f["life_factor"]; m = q["m"]
    return q["C"] * (q["ref"] / N) ** (1 / m) / (2 * 2 ** 0.5 * gamma(1 + m / 2) ** (1 / m) * rms)


if __name__ == "__main__":
    bl, run = blocks(); T = K.C; tongue = TONGUE; ax, hi, lo, V = envelope(bl, run, tongue); L = C["loads"]
    print(f"on the frame {sum(b[0] for b in bl):.0f} kg, running gear {run} kg, axle centre {ax:.0f} mm behind the ball at {tongue:.0f} kg tongue load")
    i, j = np.argmax(hi), np.argmin(lo); print(f"1 g, whole house: sagging {hi[i]/1e6:.1f} kNm at x {X[i]:.0f}, hogging {lo[j]/1e6:.1f} kNm at x {X[j]:.0f}, shear {V.max()/1e3:.1f} kN; at the body front {hi[180]/1e6:.1f} kNm")
    one = max(hi.max(), -lo.min()) * L["uneven_rails"] / 2; print(f"one rail, 1 g: {one/1e6:.2f} kNm; at 3 g {3*one/1e6:.1f} kNm")
    for n, q in C["fatigue_details"].items(): print(f"  {n:52} may see at 1 g: " + ", ".join(f"{fatigue_1g(n, r):.0f} N/mm2 at {r} g rms" for r in C["fatigue"]["rms_g"].values()))
    for n, r in C["rails"].items():
        s = section(r); m = C["materials"][r["mat"]]; g1 = one / s["S"]; sf = m["fy"] / (L["shock"] * g1); need = max(L["safety_yield"] / sf, 0)
        ds = [k for k in C["fatigue_details"] if k.startswith(r["mat"])]; print(f"{n:36} S {s['S']/1e3:.0f} cm3, {s['kg_m']:.1f} kg/m, 1 g {g1:.0f} N/mm2, 3 g safety on yield {sf:.2f} (1.5 asked); fatigue use " + ", ".join(f"{g1 / fatigue_1g(k, C['fatigue']['rms_g']['used']):.2f} {k.split(', ')[1]}" for k in ds) + f"; two rails of 6.7 m {13.4*s['kg_m']:.0f} kg")
