# SPDX-License-Identifier: GPL-3.0-or-later
"""Fixing close to a window hole: a long plate glued behind the outer skin along the hole's edge, bush 40 or 35 mm from it, pulled outward. Half model in solid elements, hole edge bare (no window frame counted), far edges held. SIMULATED with CalculiX; hand sum: plate as a beam on the foam.
Run: python sim/fixings/edge.py"""
import subprocess
import tempfile
from pathlib import Path
import numpy as np
import fixing as F
SKIN = 18000.          # stiffness of the skins, MPa


def run(d, w, L, tp, foam="xps", R=None, s=None, web=0., back=False, x0=0., along=0., arm=10., on_strip=0.):
    """d: bush from the hole's edge; the plate reaches from x0 to w off the edge, is L long and tp thick. s: a row of bolts every s (a plate each, or one long one if s = L). web: solid glass fibre strip in the hole's edge that joins both skins. back: bolt right through to a plate glued on the inside. along: kN along the wall, away from the hole, for each kN of pull, acting arm mm outside the skin. on_strip: the pull acts not on a bolt but on this length of the strip's face in the hole, as a window or door frame pushes.
    Per kN of pull: highest foam pull and shear, plate stress, movement."""
    row = s is not None; ye = (s or 0) / 2; R = R or w + 320
    c, to, ti = 135, 1.2, .8; g = lambda a, b, n: np.linspace(a, b, n + 1)
    x = np.unique(np.round(np.concatenate([g(0, max(x0, web), 1 + int(max(x0, web) // 40)), [web], g(max(x0, web), d, 4), g(d, w, 4) if w > d else [w], [d - 10, d + 10], w + np.geomspace(6, R - w, 9)]), 3)); y = np.unique(np.round(np.concatenate([g(0, L / 2, 9), (g(L / 2, ye, 1 + int((ye - L / 2) // 12)) if ye > L / 2 else [L / 2]) if row else L / 2 + np.geomspace(6, R - L / 2, 8)]), 3)); z = np.array(([-tp] if back else []) + [0, ti, 30, 65, 95, 115, ti + c - tp - 4, ti + c - tp, ti + c, ti + c + to])
    m2 = lambda v: np.unique(np.concatenate([v, (v[1:] + v[:-1]) / 2])); X, Y, Z = m2(x), m2(y), m2(z); N = lambda i, j, k: 1 + (i * len(Y) + j) * len(Z) + k; E = {"PLATE": [], "FOAM": [], "TOP": [], "BOT": [], "WEB": []}; used = set(); e = 0
    for i in range(len(x) - 1):
        for j in range(len(y) - 1):
            for k in range(len(z) - 1):
                if z[k] < 0 and (x[i] >= w - 1e-6 or x[i] < x0 - 1e-6 or y[j] >= L / 2 - 1e-6): continue             # nothing beside the inside plate
                e += 1; a, b, q = 2 * i, 2 * j, 2 * k; P = lambda *s: N(a + s[0], b + s[1], q + s[2]); zm = (z[k] + z[k + 1]) / 2; mid = ((x[i] + x[i + 1]) / 2, (y[j] + y[j + 1]) / 2, zm)
                n = [P(*s) for s in ((0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0), (0, 0, 2), (2, 0, 2), (2, 2, 2), (0, 2, 2), (1, 0, 0), (2, 1, 0), (1, 2, 0), (0, 1, 0), (1, 0, 2), (2, 1, 2), (1, 2, 2), (0, 1, 2), (0, 0, 1), (2, 0, 1), (2, 2, 1), (0, 2, 1))]; used |= set(n)
                E["PLATE" if back and zm < 0 else "TOP" if zm > ti + c else "BOT" if zm < ti else "WEB" if mid[0] < web else "PLATE" if not back and tp and zm > ti + c - tp and x0 < mid[0] < w and mid[1] < L / 2 else "FOAM"].append((e, n, mid))
    T = ["*NODE,NSET=ALL"] + [f"{N(i, j, k)},{u:.4f},{v:.4f},{q:.4f}" for i, u in enumerate(X) for j, v in enumerate(Y) for k, q in enumerate(Z) if N(i, j, k) in used]; mats = {"WEB": (18000, .13), "PLATE": (69000, .33), "FOAM": F.FOAM[foam][:2], "TOP": (SKIN, .13), "BOT": (SKIN, .13)}; E = {k: v for k, v in E.items() if v}
    for k, v in E.items(): T += [f"*ELEMENT,TYPE=C3D20R,ELSET={k}"] + [", ".join(map(str, [q[0], *q[1][:14]])) + ",\n" + ", ".join(map(str, q[1][14:])) for q in v] + [f"*MATERIAL,NAME=M{k}", "*ELASTIC", f"{mats[k][0]},{mats[k][1]}", f"*SOLID SECTION,ELSET={k},MATERIAL=M{k}"]
    at = lambda f: [N(i, j, k) for i, u in enumerate(X) for j, v in enumerate(Y) for k, q in enumerate(Z) if N(i, j, k) in used and f(u, v, q)]; zt = ti + c
    load = at(lambda u, v, q: abs(q - (-tp if back else zt)) < 1e-3 and np.hypot(u - d, v) < 11)
    if on_strip: load = at(lambda u, v, q: u < 1e-6 and v < on_strip / 2 + 1 and 30 < q < 116)
    at_x = {N(i, j, k): u for i, u in enumerate(X) for j in range(len(Y)) for k in range(len(Z))}
    T += ["*BOUNDARY"] + [f"{n},2,2" for n in at(lambda u, v, q: v < 1e-6 or row and v > ye - 1e-6)] + [f"{n},3,3" for n in at(lambda u, v, q: u > R - .01 or not row and v > R - .01)] + [f"{n},1,1" for n in at(lambda u, v, q: u > R - .01)] + ["*NSET,NSET=LOAD"] + [f"{n}," for n in load] + ["*STEP", "*STATIC", "*CLOAD"] + [f"{n},3,{500 / len(load) - 500 * along * arm * (at_x[n] - d) / sum((at_x[m] - d) ** 2 for m in load):.4f}" for n in load] + ([f"{n},1,{500 * along / len(load):.4f}" for n in load] if along else []) + ["*NODE PRINT,NSET=LOAD", "U"] + [q for k in E for q in (f"*EL PRINT,ELSET={k}", "S")] + ["*END STEP"]
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t: (Path(t) / "a.inp").write_text("\n".join(T)); p = subprocess.run([F.CCX, "a"], cwd=t, env=F.ENV, capture_output=True, text=True); assert (Path(t) / "a.dat").exists(), p.stdout[-600:]; txt = (Path(t) / "a.dat").read_text()
    pos = {q[0]: (k, q[2]) for k, v in E.items() for q in v}; S = {k: [] for k in E}; key = None; mv = []; ends = {}
    for l in txt.splitlines():
        q_ = l.split(); key = "s" if "stresses" in l else "u" if "displacements" in l else key
        if q_ and q_[0].isdigit():
            if key == "u": mv.append(float(q_[3]))
            else:
                k, m = pos[int(q_[0])]; S[k].append((np.hypot(m[0] - d, m[1]), [float(q) for q in q_[2:8]]))
                if k == "WEB" and (m[2] < 30 or m[2] > 115 + 1): ends.setdefault(int(q_[0]), []).append(S[k][-1][1])
    FP, FS = F.FOAM[foam][2:4]; f = np.array([s for _, s in S["FOAM"]]); pl = np.array([s for r, s in S.get("PLATE", []) if r > 14] or np.zeros((1, 6))); vm = np.sqrt(.5 * ((pl[:, 0] - pl[:, 1]) ** 2 + (pl[:, 1] - pl[:, 2]) ** 2 + (pl[:, 2] - pl[:, 0]) ** 2) + 3 * (pl[:, 3:] ** 2).sum(1)).max(); sk = np.array([s for r, s in S["TOP"] if r > 14])
    return dict(pull=np.percentile(abs(f[:, 2]), 99.8), shear=np.percentile(np.hypot(f[:, 4], f[:, 5]), 99.8), both=np.percentile(np.sqrt((f[:, 2] / FP) ** 2 + (f[:, 4] ** 2 + f[:, 5] ** 2) / FS ** 2), 99.8), plate=vm, skin=abs(sk[:, :2]).max(), move=np.mean(mv), strip=max((np.hypot(np.hypot(a[2], a[4]), a[5]) * web for a in (np.mean(v, 0) for v in ends.values())), default=0.))          # strip: N for each mm of its edge, in the glue to a skin


def line(who, d, foam, w, L, tp, **kw):
    q = run(d, w, L, tp, foam, **kw); f = F.FOAM[foam]; A = {"foam in pull": f[2] / 2 / q["pull"], "foam in shear": f[3] / 2 / q["shear"], "foam, pull and shear together": .5 / q["both"], "skin": 75 / q["skin"], "plate": 160 / q["plate"]}; k = min(A, key=A.get)
    print(f"{who}, bolt {d} mm from the hole, {foam}, plate {w - kw.get('x0', 0):.0f} x {L} x {tp} mm{''.join(f', {a} {b}' for a, b in kw.items())}, {(w - kw.get('x0', 0)) * L * tp * 2.7e-3:.0f} g a bolt: {A[k]:.1f} kN a bolt ({k}); " + ", ".join(f"{a} {b:.1f}" for a, b in A.items()) + f"; moves {q['move']:.2f} mm per kN", flush=True)


if __name__ == "__main__":
    B = ("bed", 40, "xps", 80, 250); line(*B, 5); line(*B, 5, s=250); line(*B, 5, s=250, web=5.)
    print("bed, lower row, 160 mm from the hole; upper row pressed")
    for x0, w, tp in ((120, 200, 5), (100, 220, 5), (100, 220, 8), (80, 240, 8)): line("bed, lower row", 160, "xps", w, 250, tp, x0=x0, s=250)
    line("bed, lower row, 350 mm apart", 160, "xps", 220, 250, 8, x0=100, s=350); line("bed, lower row, firm foam", 160, "pvc", 220, 250, 5, x0=100, s=250)
    print("plate 120 x 120 x 5 mm: how far from a hole")
    for gap in (0, 20, 50, 100, 200, 350): line(f"gap to the hole {gap} mm", gap + 60, "xps", gap + 120, 120, 5, x0=gap)
    print("plate 120 x 120 x 5 mm, 350 mm from any hole: how far from the next plates of an endless row")
    for gap in (0, 40, 80, 130, 200, 300): line(f"gap to the next plate {gap} mm", 410, "xps", 470, 120, 5, x0=350, s=120 + gap)
