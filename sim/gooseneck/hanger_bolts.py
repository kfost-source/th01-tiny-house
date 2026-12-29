# SPDX-License-Identifier: GPL-3.0-or-later
"""Bolts that hold an axle hanger, and with it the battery's cross tube (DEC-055), on the rail's web. Forces from the frame model, bolts and wear by hand. CALCULATED, friction and weld classes ASSUMED.
Run with the toolset loaded and ccx on the path:  python sim/gooseneck/hanger_bolts.py     writes hanger_bolts.txt"""
import numpy as np, yaml
import neck_frame as N, savings as V, rail_local as R, axle_hanger as A
from frame_loads import fatigue_1g
D = yaml.safe_load((N.S.HERE.parent.parent / "chassis/frame-v1.yaml").read_text(encoding="utf-8"))["hanger_bolts"]
FACE, ZR = 721., D["z"]; AREA, FU = 157., 800.; GRIP = .7 * FU * AREA * D["friction"]                       # one friction face, N; thread in the shear plane


def group(cols, loads, own=()):
    """Shear and pull of the worst bolt, N. loads: [(columns that carry it, point, force, moment about the point)]; each load is spread over its own bolts as a stiff plate would, then summed bolt by bolt."""
    S = {(x, z): np.zeros(3) for x in cols for z in ZR}
    for use, p, f, m in loads:
        B = np.array([(x, z) for x in use for z in ZR], float); c = B.mean(0); d = np.array([p[0] - c[0], abs(p[1]) - FACE, p[2] - c[1]]); f = np.array(f, float); m = np.array(m, float) + np.cross(d, f); q = B - c; J = (q ** 2).sum()
        for (x, z), (u, w) in zip(B, q): S[x, z] += [f[0] / len(B) + m[1] * w / J, f[1] / len(B) - m[0] * w / (q[:, 1] ** 2).sum() + m[2] * u / max((q[:, 0] ** 2).sum(), 1), f[2] / len(B) - m[1] * u / J]
    return max(((float(np.hypot(v[0], v[2])), abs(float(v[1])), k) for k, v in S.items()), key=lambda t: t[0] + t[1] * D["friction"])


def push(f, s):
    """What each knee of side s puts on the rail: (x of its axle tube, point where its line meets the hanger, force)."""
    o = []
    for n, ix, k, T, q, a, b in f.el:
        if n == "arm" and a[1] * s > 0 and abs(a[2] - A.D["knee"]["low"][1]) + abs(b[2] - A.D["knee"]["high"][1]) < 1: d = (b - a) / np.linalg.norm(b - a); o.append((a[0], b + d * (A.Y0 - 4 - abs(b[1])) / abs(d[1]), -float((k @ T @ f.u[ix])[6]) * d))
    return o


def main():
    V.setup(); N.Q["axle"]["wall"] = A.D["last"]["wall"]; N.build = A.lean_build; out = []; say = lambda t: (print(t, flush=True), out.append(t)); one = {}
    say(f"CALCULATED by hand from the frame model's forces, {V.SHARES[1]:.1%} of 5,670 kg on the hitch. M16 class 8.8: one friction face holds {GRIP / 1000:.1f} kN, shank at yield in the thread {.6 * FU * AREA / 1.25 / 1000:.0f} kN. Battery {D['battery_kg']} kg, {D['front_share']:.0%} of it on the front tube")
    for c in ("one g", "shock 3 g", "side 0.5 g", R.SB, "braking 0.8 g, all wheels", "one wheel 100 mm up"):
        up = N.Q["cases"][c].get("up", 1); f = N.run(c, share=V.SHARES[1], step=100, shell=False)[0]
        for name, share in (("front", D["front_share"]), ("rear", 1 - D["front_share"])):
            w = []
            for s in (-1, 1):
                L = R.loads(f, s); h = sorted((q for q in L if q[0] == "hanger"), key=lambda q: q[1][0])[name == "rear"]; t = min((q for q in L if q[0] == "battery tube"), key=lambda q: abs(q[1][0] - h[1][0])); col = D[name]["hanger"]; tc = D[name]["tube"]; mir = np.array([-1, 1, -1]) if s < 0 else np.ones(3); fl = np.array([1, s, 1]); al = sorted(set(col) | set(tc))
                a = [(col, h[1], h[2] * fl, h[3] * np.array([s, 1, s]))]; g = D["battery_kg"] * 9.81 * share / 2; ow = N.Q["cases"][c]; b = [(tc, t[1], t[2] * fl, t[3] * np.array([s, 1, s])), (tc, np.array([t[1][0], 700., 590.]), np.array([-ow.get("brake", 0) * g, ow.get("side", 0) * g, -up * g]), np.zeros(3))]; w.append((group(al, a), group(al, a + b)))
            x, y = (max((q[i] for q in w), key=lambda t: t[0] + t[1] * D["friction"]) for i in (0, 1)); hold = (y[0] + y[1] * D["friction"]) / GRIP; one[c, name] = (x, y); say(f"  {c}, {name}: hanger alone {x[0] / 1000:.1f} kN across and {x[1] / 1000:.1f} pull on the worst bolt; with the battery's tube {y[0] / 1000:.1f} and {y[1] / 1000:.1f} at {y[2]}; uses {hold:.0%} of the grip, times 1.5 {1.5 * y[0] / (.6 * FU * AREA / 1.25):.0%} of the shank")
    N.Q["cases"][A.SIDE] = {"up": 1, "side": .1}; W = dict(V.WEB[0]); new = A.D["web_plate"]["t"]; W["thicker"] = [q if q[0] < 4000 else (*q[:2], new) for q in W["thicker"]]; lim, net = R.LIM["holes in the flange"] / V.RIDE / 1.2, 1 / (1 - 2 * 17.5 / 281); lead = lambda S: np.abs(np.linalg.eigvalsh(S[..., [0, 3, 4, 3, 1, 5, 4, 5, 2]].reshape(-1, 8, 3, 3))).max((1, 2))
    say(f"  LIFE OF THE RAIL'S WEB at the holes, plate of {new}, hanger plates bend with it between their bolt rows, holes taken off, 60% on one axle, limit {lim:.1f} N/mm2 at 1 g; shake {A.D['ride']['up']} g up and {A.D['ride']['side']} g sideways, second number {A.D['ride']['side_high']}")
    for lab, k, s, floor in (("frame alone, door side", dict(shell=False), 1, True), ("frame alone, door side, floor's glue gone", dict(shell=False), 1, False), ("frame alone, sun side", dict(shell=False), -1, True), ("shell hinged, door side", dict(joint="hinged"), 1, True)):
        f, g = (R.frame(c, share=V.SHARES[1], **k) for c in ("one g", A.SIDE)); kn = [push(q, s) for q in (f, g)]; hx = sorted({float(p[0]) for n, p, *_ in R.loads(f, 1) if n == "hanger"}); a, b = (R.solve(q, s, 12, floor=floor, knees=k_, over=(V.WEB[1][0], (hx[0] - 440, hx[0] + 280), *V.WEB[1][2:]), ribs=[N.Q["rail"]["x"][0] - 10], hangers=[(x - 225, x + 225, A.BOTH["t"][A.end_of(x)]) for x in hx], **W) for q, k_ in zip((f, g), kn))
        u, v = lead(a["S"]), lead(10 * (b["S"] - a["S"])); ok = (a["part"] == "WEBP") & (a["cen"][:, 0] > 4590) & (a["cen"][:, 0] < 6240); r = [(use := np.where(ok, np.hypot(A.D["ride"]["up"] * u, q * v) / A.D["ride"]["up"] * net / lim, 0))[i := int(np.argmax(use))] for q in (A.D["ride"]["side"], A.D["ride"]["side_high"])]
        say(f"    {lab}: {r[0]:.2f} and {r[1]:.2f} at {a['cen'][i].round().astype(int).tolist()}, {u[i]:.0f} N/mm2 at 1 g up, {v[i]:.0f} at 1 g sideways")
    say("  wear of the hanger plates at their bolts: axle_hanger.txt")
    (N.S.HERE / "hanger_bolts.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
