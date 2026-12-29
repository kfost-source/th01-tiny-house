# SPDX-License-Identifier: GPL-3.0-or-later
"""Fire under the parked house: foam, lower skin and glue gone over both rails between house x 2,150 and 3,990. Does the floor stay up, calm and in wind, and where does its weight land? SIMULATED with shell_house.py (short, plan5, frame1).
Lost strip: 100 (or 200) wide over each rail; only the 3 mm inner skin is left there. Bolts of the brackets from house x 3,896 on are gone. 'open' takes the middle strip's lower skin too between x 2,584 and 3,732; 'bare' its foam as well.
Run: python sim/deck-shell/floor_burned.py ["whole name of a job" | "part of names~" | struts] [processes]          about 2 minutes a job"""
import sys
from multiprocessing import Pool
import numpy as np
import shell_house as H

ZERO = 2437; HOT = (2150, 3990); GAP = (2584, 3732); E, NU = 18000., .13; Q = E / (1 - NU * NU); D = 135 + 1.5
ALONE = 3 ** 3 / 12 / D ** 2                                  # lower skin that gives the 3 mm inner skin's own bending stiffness
XPS = 9.6; far = 69.; bend = XPS * 135 ** 3 / 12 + XPS * 135 * Q * 3 / (XPS * 135 + Q * 3) * far ** 2
FOAM = bend / Q / D ** 2                                      # the same for inner skin and cool foam together
half = lambda c, b=XPS: b * c ** 3 / 12 + b * c * Q * 3 / (b * c + Q * 3) * ((c + 3) / 2) ** 2          # bending stiffness of the inner skin with c mm of cool foam under it
GIVE = 1.3 / 20                                               # the strip's stiffness when pressed, with the foam's own give over a 50 wide strip in it: 9.6 x (50 + 0.7 x 135) / 135 = 10 N/mm per mm, against 200 for the glue alone
JOBS = {"cold house": {}, "rails burned": dict(wide=50), "rails burned, 200 wide": dict(wide=100), "rails burned, middle open": dict(wide=50, open=FOAM), "rails burned 200 wide, middle open": dict(wide=100, open=FOAM), "rails burned, middle bare": dict(wide=50, open=ALONE),
        "rails burned 300 longer": dict(wide=50, longer=300), "rails burned 300 longer, middle open": dict(wide=50, longer=300, open=FOAM),
        "soft foam under the glue": dict(give=GIVE), "soft foam, rails burned": dict(wide=50, give=GIVE), "soft foam, rails burned 200 wide, middle open": dict(wide=100, open=FOAM, give=GIVE), "soft foam, rails burned 200 wide, middle open, half its foam lost": dict(wide=100, open=half(67) / Q / D ** 2, half=67, give=GIVE),
        "inner skin over the rails burned through too": dict(wide=50, through=True, give=GIVE), "inner skin burned through 200 wide, middle open": dict(wide=100, through=True, open=FOAM, give=GIVE),
        "wheel boxes burned too": dict(wide=50, give=GIVE, boxes=True), "wheel boxes burned too, inner skin burned through 200 wide, middle open": dict(wide=100, through=True, open=FOAM, give=GIVE, boxes=True),
        **{f"ends of the middle, {c} mm of foam left{n}": dict(wide=100, through=True, give=GIVE, ends=c, **k) for c in (110, 70, 40) for n, k in ((", gap whole", {}), (", gap's lower skin gone too", dict(open=FOAM)))},
        "rails themselves gone, battery on the ground, strip burned": dict(wide=50, give=GIVE, norail=True), "rails gone, battery on the ground, strip burned 200 wide, middle open": dict(wide=100, open=FOAM, give=GIVE, norail=True)}


def build(q, **kw):
    a, b = HOT[0] + ZERO - q.get("longer", 0), HOT[1] + ZERO + q.get("longer", 0); g = [v + ZERO for v in GAP]; w = q.get("wide", 0); yr = H.F["rail"]["y"]; own = H.lines
    def grid(pts, h, **k):
        pts = list(pts); more = (a, b, *g) if H.P["nose"] in pts and H.P["rear"] in pts else [s * (yr + d) for s in (-1, 1) for d in (-w, w)] if -H.P["side"] in pts and w else ()
        return own(pts + [v for v in more if not H.near(v, pts, 12)], h, **k)
    base = H.lean(); hot = lambda s, t: w and a < s < b and abs(abs(t) - yr) < w; mid = lambda s, t: q.get("open") and g[0] < s < g[1] and abs(t) < yr - w
    end = lambda s, t: q.get("ends") and a < s < b and not g[0] < s < g[1] and abs(t) < yr - w          # middle strip ahead of and behind the fire floor's gap: lower skin gone, 'ends' mm of foam left
    def extra(p, s, t):
        if p == "floor" and end(s, t): return (half(q["ends"]) / Q / D ** 2 - 1.2, 0)
        # "through": the leaves have to be thinner by far than ALONE, because two leaves 136 apart are stiff (reader's finding: 0.0005 was twice as stiff as the whole skin)
        if p == "floor" and hot(s, t): return (1e-7 - 1.2, 1e-7 - 3) if q.get("through") else (ALONE - 1.2, 0)
        if p == "floor" and mid(s, t): return (q["open"] - 1.2, 0)
        return base["extra"](p, s, t)
    H.lines = grid; cover = H.C["skins"]["cover"]["t"]
    if q.get("boxes"): H.C["skins"]["cover"]["t"] = [.8 ** 3 / 12 / (H.C["skins"]["cover"]["core"] + .4) ** 2, .8]          # wheel boxes keep their inner skin alone
    try: m = H.build(q.get("h", 100), extra=extra, core=base["core"], slots=True, **kw)
    finally: H.lines = own; H.C["skins"]["cover"]["t"] = cover
    new = {}
    for i, (n, _, _, _, k, name) in enumerate(m.sp):
        x = m.xyz[n][0]
        if not w: break
        if name.startswith("rail to floor") and a - 1 < x < b + 1:
            left = 0.
            if abs(x - a) < 1 or abs(x - b) < 1:              # an end node keeps the share of its cool side
                j = int(np.argmin(abs(m.X - x))); lo, hi = m.X[j] - m.X[j - 1], m.X[j + 1] - m.X[j]; left = (lo if abs(x - a) < 1 else hi) / (lo + hi)
            new[i] = k * left
            side = name.split(", ")[1]; m.lengths[f"rail to floor, {side}"][x] *= max(left, 1e-9)
        if name.startswith("slotted, rail") and x > 3896 + ZERO: new[i] = k * 0
    if q.get("give"):
        for i, (*_, k, name) in enumerate(m.sp):
            if name.startswith("rail to floor"): v = np.array(new.get(i, k), float); v[2] *= q["give"]; new[i] = v
    if q.get("norail"):                                       # rail between the ends of the strip without strength; what is left of it hangs on both stubs
        m.bm = [(n1, n2, {k: v * (1e-4 if k in ("EA", "EIs", "EIw", "GJ") else 1) for k, v in s.items()} if name == "rail" and a < (m.xyz[n1][0] + m.xyz[n2][0]) / 2 < b else s, up, name) for n1, n2, s, up, name in m.bm]
    if new: m.change(new)
    if q.get("norail"): m.assemble()
    m.foam = lambda s: q['ends'] if q.get('ends') and not g[0] < s < g[1] else q.get('half', 135); m.hot = hot; m.mid = lambda s, t: mid(s, t) or end(s, t); m.span = (a, b); return m


def report(m, name, u, f):
    keep = m.el; m.el = [("burned" if e[0] == "floor" and (m.hot(*c) or m.mid(*c)) else e[0], *e[1:]) for e in keep for c in [np.mean([m.xyz[i][:2] for i in e[2]], 0)]]; R = {k: v for k, v in H.judge(m, u).items() if k[0] != "burned"}; m.el = keep          # the burned places are judged below, by their own sums
    S = m.forces(u); lab = np.array([e[0] for e in m.el]); c = np.array([np.mean([m.xyz[i] for i in e[2]], 0) for e in m.el]); fl = lab == "floor"; a, b = m.span; out = []
    ln = m.lengths; land = {"ahead of the burned strip": 0., "behind it": 0., "over it": 0.}; bolts = 0.; worst = {}
    for n, i, q in m.slips(u):
        x = m.xyz[i][0]
        if n.startswith(("rail to floor", "bolts", "slotted, rail", "slotted, bracket")): land["ahead of the burned strip" if x < a + 1 else "behind it" if x > b - 1 else "over it"] -= q[2] / 1e3
        if n.startswith("rail to floor"):
            L = ln[n][x]
            if L > 1:
                p = -q[2] / L / 50; k = "front end" if x < a + 1 else "rear end" if x > b - 1 else "over"
                for word, v in ((f"press, {k}", p), (f"pull, {k}", -p)):
                    if v > worst.get(word, (0,))[0]: worst[word] = (v, x - ZERO, n[-4:])
                if abs(x - a) < 210 or abs(x - b) < 210: worst.setdefault("ends", {}).setdefault((k, n.split(", ")[1]), []).append(-q[2] / 1e3)
    hot = fl & np.array([bool(m.hot(p[0], p[1])) for p in c]); mid = fl & np.array([bool(m.mid(p[0], p[1])) for p in c]); U = u.reshape(-1, 6)
    fn = sorted({i for e, z in zip(m.el, fl) if z for i in e[2]}); down = lambda ix: min((U[i][2], *np.round(m.xyz[i][:2] + [-ZERO, 1073])) for i in ix) if ix else 0
    rail = max((-U[i][2] for k, i in m.index.items() if k[0] == "steel" and abs(abs(k[2]) - 750) < 1 and abs(k[3] - H.F["rail"]["z"]) < 1), default=0)
    out.append(f"  {name}: floor sinks at most {-down(fn)[0]:.1f} mm at x {down(fn)[1]:.0f}, y {down(fn)[2]:.0f} (rail {rail:.1f}); lands on the rails, kN: " + ", ".join(f"{k} {v:.1f}" for k, v in land.items()))
    out.append("     glue strip, MPa: " + ", ".join(f"{k} {v[0]:.3f} at x {v[1]:.0f} {v[2].strip()}" for k, v in worst.items() if k != "ends") + "; kN in the 200 mm next to the strip: " + ", ".join(f"{k[0]} {k[1]} {sum(v):.1f}" for k, v in worst.get("ends", {}).items()))
    if hot.any() and m.el[int(np.where(hot)[0][0])][5].t2 > 1:
        s = np.abs(S[hot][:, 3:5]).max(1); bd = 6 * np.abs(S[hot][:, 11:13]).max(1) / 9; j = (s + bd).argmax(); e = [m.el[i][5] for i in np.where(hot)[0]]; t = np.abs(S[hot][:, 5]).max(); V = np.hypot(*(S[hot][:, 6:8] * np.array([q.d for q in e])[:, None]).T).max()
        out.append(f"     inner skin alone over the rails: stretch {s[j]:.1f} + bending {bd[j]:.1f} MPa of 150 at x {c[hot][j][0] - ZERO:.0f}, y {c[hot][j][1] + 1073:.0f}; shear in its plane {t:.1f} of 70; it passes {V:.1f} N/mm across; pressed at most {-S[hot][:, 3:5].min():.1f}")
    if mid.any():
        C_ = np.array([m.foam(p[0]) for p in c[mid]]); M = np.abs(S[mid][:, 11:13]).max(1); T = M * C_ * XPS / half(C_); V = np.hypot(*(S[mid][:, 6:8] * D).T) / C_; j, i = T.argmax(), V.argmax(); out.append(f"     middle without its lower skin: foam pulled {T[j]:.3f} MPa at x {c[mid][j][0] - ZERO:.0f}, y {c[mid][j][1] + 1073:.0f} ({C_[j]} mm of foam left); bending {M.max():.0f} Nmm/mm, skin alone would see {6 * M.max() / 9:.0f} MPa; foam shear {V[i]:.3f} at x {c[mid][i][0] - ZERO:.0f}")
    low = sorted(((v[0], k, v[1]) for k, v in R.items()), key=lambda r: r[0])[:6]; out.append("     lowest safeties: " + "; ".join(f"{k[0]} {k[1]} {v:.2f} at {w[0] - ZERO:.0f}/{w[1] + 1073:.0f}/{w[2]:.0f}" if len(np.shape(w)) and len(w) == 3 and k[1] != "kN each" else f"{k[0]} {v:.2f}" for v, k, w in low))
    out.append("     rail metal: " + ", ".join(f"{k[0]} {v[0]:.1f} ({v[2]:.0f} MPa)" for k, v in R.items() if k[0] == "rail" and k[1] == "metal yields") + "; feet, kN: " + ", ".join(f"{n} {q[2] / 1e3:.1f}" for n, _, q in m.reactions(u) if n != "tiny" and "axle" not in n and not n.startswith("anchor")))
    return out


def struts():
    """Cold house on the road at 1 g: how far the floor's edge at the doors moves against the frame below it, and what a tight strut there would carry."""
    m = build({}); f = H.cases(m)[0]["1 g"][0]; u = m.solve(f); U = u.reshape(-1, 6); out = []; sh = lambda x, y: min((i for i, p in enumerate(m.xyz[:m.nshell]) if abs(p[2] - H.P["floor"]) < 1), key=lambda i: np.hypot(m.xyz[i][0] - x - ZERO, m.xyz[i][1] + 1073 - y)); st = lambda x, y: min((i for k, i in m.index.items() if k[0] == "steel" and abs(k[3] - H.F["rail"]["z"]) < 1), key=lambda i: np.hypot(m.xyz[i][0] - x - ZERO, m.xyz[i][1] + 1073 - y))
    for word, x, y, fx, fy in (("front", 1243, 2090, 1243, 1823), ("front", 1853, 2090, 1853, 1823), ("rear", 4640, 898, 4663, 898), ("rear", 4640, 1381, 4663, 1381)):
        i, j = sh(x, y), st(fx, fy); arm = m.xyz[i] - m.xyz[j]; base = lambda V: V[j][2] + V[j][3] * arm[1] - V[j][4] * arm[0]; p = np.zeros_like(u); m.push(p, i, (0, 0, -1000)); m.push(p, j, (0, 0, 1000), (arm[0], arm[1], 0)); V = m.solve(p).reshape(-1, 6); gap = U[i][2] - base(U); soft = V[i][2] - base(V); p = np.zeros_like(u); m.push(p, i, (0, 0, -1000)); V = m.solve(p).reshape(-1, 6); share = (V[i][2] - base(V)) / soft
        out.append(f"  {word} x {x}, y {y}: floor moves {gap:+.3f} mm against the frame at 1 g; 1 kN closes {-soft:.3f} mm; a tight strut with a stiff arm carries {gap / soft:+.2f} kN at 1 g, and {share:.2f} of a load that stands on the floor over it")
    return "\n".join(["== struts of the folding steps, cold house on its wheels"] + out)


def one(job):
    tag, q = job; H.use("short"); H.use("plan5"); H.use("frame1"); C = H.C
    if q.get("norail"): C["mass"]["total"] -= C["mass"]["battery"]["kg"]; C["straps"]["light"] -= C["mass"]["battery"]["kg"]; C["mass"]["battery"]["kg"] = 0
    out = [f"== {tag}"]; four = [f"{a} {b}" for a in ("front", "rear") for b in ("sun", "far")]
    m = build(q, legs=four); L, area = H.parked(m)[0], 0; calm = L["parked"][0]; cs = {"calm": calm, "calm, four people over the pin": L["four people over the pin"][0]}
    at = lambda x, y: min((i for i, p in enumerate(m.xyz[:m.nshell]) if abs(p[2] - H.P["floor"]) < 1), key=lambda i: np.hypot(m.xyz[i][0] - x - ZERO, m.xyz[i][1] + 1073 - y))
    p = calm.copy()
    for x, y in ((3070, 1073), (3070, 823)): m.push(p, at(x, y), (0, 0, -1500))
    cs["calm, two people in the middle at x 3,070"] = p; p = calm.copy()
    for x, y in ((3700, 480), (3700, 730)): m.push(p, at(x, y), (0, 0, -1500))
    cs["calm, two people beside the strip at x 3,700"] = p
    for v in (15, 25):
        for s in ("sun side", "far side", "front", "rear"): cs[f"gust {v} m/s on the {s}, no straps"] = calm + (L[f"storm on the {s}"][0] - calm) * (v / 45) ** 2
    for n, f in cs.items(): out += report(m, n, m.solve(f), f)
    m = build(q, legs=["front sun", "rear sun", "rear far"]); f = H.parked(m)[0]["parked"][0]; out += report(m, "calm on three legs", m.solve(f), f)
    for sg, side in ((-1, "sun"), (1, "far")):                # all four legs stay in; without the windward ones the model drops through the ground
        m = build(q, legs=four, tied=C["straps_x"], tied_sides=(sg,)); out += report(m, f"45 m/s, strapped, storm on the {side} side", m.solve(H.parked(m)[0][f"storm on the {side} side"][0]), None)
    for end, x in C["straps"]["ends"].items():
        m = build(q, legs=four, tied=(x,), along=1 if end == "rear" else -1); out += report(m, f"45 m/s, strapped, storm on the {end}", m.solve(H.parked(m)[0][f"storm on the {end}"][0]), None)
    return "\n".join(out)


if __name__ == "__main__":
    if "struts" in sys.argv: H.use("short"); H.use("plan5"); H.use("frame1"); print(struts()); sys.exit()
    words = [a for a in sys.argv[1:] if not a.isdigit()]; jobs = {k: v for k, v in JOBS.items() if not words or any(w == k or w.endswith("~") and w[:-1] in k for w in words)}
    with Pool(int(next((a for a in sys.argv[1:] if a.isdigit()), 3)), maxtasksperchild=1) as p:
        for r in p.imap(one, jobs.items(), chunksize=1): print(r, flush=True)
