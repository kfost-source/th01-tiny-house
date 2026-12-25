# SPDX-License-Identifier: GPL-3.0-or-later
"""3D beam model of neck, risers and lower frame of the chosen gooseneck: strength, fatigue at the corner, parked on its legs, and the weight. SIMULATED from ASSUMED places and sections.
Run with the toolset loaded:  python sim/gooseneck/neck_frame.py [bar length mm]     writes neck.txt and neck.json
Twist stress is counted: closed tubes by their enclosed area, open beams as plain twist, which is an upper bound because their flanges share it.
Left out: help from floor and walls, local stress in welds and at bolts."""
import itertools, json, sys
import numpy as np, yaml
import study as S
from frame3d import E, MAT, Frame, add, props  # noqa: E402
from frame_loads import fatigue_1g, C as CH  # noqa: E402
G = 9.81; Q = yaml.safe_load((S.HERE / "neck.yaml").read_text(encoding="utf-8")); MT = CH["materials"]; NAME, OPT = next((n, o) for n, o in S.C["options"].items() if n.startswith("C "))


def sec(name, f=1.0, up=False):
    """Section for Frame. up: a post, whose own axes are turned: its strong way must act fore and aft."""
    r = Q["sections"][name]; k = MT[r["mat"]]["E"] / E; d, b = r["d"], r["b"]
    if r["kind"] == "channel": p = props(r)
    elif r["kind"] == "bar": p = dict(A=d * b, Iy=b * d ** 3 / 12, Iz=d * b ** 3 / 12, J=d * b ** 3 / 3, zy=d / 2, yz=b / 2, Aw=d * b)
    elif r["kind"] == "tube": t = r["t"]; a = (d - t) * (b - t); p = dict(A=2 * t * (d + b - 2 * t), Iy=(b * d ** 3 - (b - 2 * t) * (d - 2 * t) ** 3) / 12, Iz=(d * b ** 3 - (d - 2 * t) * (b - 2 * t) ** 3) / 12, J=2 * a * a * t / (d + b - 2 * t), zy=d / 2, yz=b / 2, Aw=2 * (d - 2 * t) * t)
    else: h = d - 2 * r["tf"]; p = dict(A=2 * b * r["tf"] + h * r["tw"], Iy=2 * (b * r["tf"] ** 3 / 12 + b * r["tf"] * ((d - r["tf"]) / 2) ** 2) + r["tw"] * h ** 3 / 12, Iz=2 * r["tf"] * b ** 3 / 12 + h * r["tw"] ** 3 / 12, J=(2 * b * r["tf"] ** 3 + h * r["tw"] ** 3) / 3, zy=d / 2, yz=b / 2, Aw=h * r["tw"])
    kg = p["A"] * 1e-6 * MT[r["mat"]]["rho"]; q = {n: p[n] * k * (f if n != "J" else 1) for n in ("A", "Iy", "Iz", "J", "Aw")}; q.update(zy=p["zy"], yz=p["yz"], mat=r["mat"], k=k, kg=kg, Wt=2 * (d - r["t"]) * (b - r["t"]) * r["t"] if r["kind"] == "tube" else p["J"] / max(r.get("tf", b), r.get("tw", b)))
    if up: q.update(Iy=q["Iz"], Iz=q["Iy"], zy=q["yz"], yz=q["zy"])
    return q


DES = S.design(NAME, OPT)


AXLE, SHIFT = [None], [0.]      # AXLE: middle of the axles, m behind the pin, when it is fixed: then the load moves until the hitch carries its share. None: the axles move instead


def items():
    """Everything on the frame at the limit: [kg, x mm, z mm, length mm]."""
    return [(m, 1000 * (x + SHIFT[0]), 1000 * z, 1000 * max(l, .05)) for m, x, z, l in DES["full"] if x != "axle"]


def place(share):
    """Middle of the axles, m. With a fixed place: sets how far everything but the axles has to stand further back (minus: forward) for this share on the hitch."""
    SHIFT[0] = 0.; full = DES["full"]
    if AXLE[0] is None: return S.axle_for(full, share)
    a, b = -.5, .5; at = lambda d: S.axle_for([q if q[1] == "axle" else (q[0], q[1] + d, *q[2:]) for q in full], share)
    for _ in range(40): SHIFT[0] = (a + b) / 2; a, b = (SHIFT[0], b) if at(SHIFT[0]) < AXLE[0] else (a, SHIFT[0])
    return AXLE[0]


def build(case, step=100, share=.19, shell=True, walls=False, joint="clamped"):
    """joint: how the shell holds the beams against twist. clamped, or hinged: passes only up and down forces. The truth lies between."""
    c = Q["cases"][case]; f = Frame(step); near = lambda ids, x, a=0: min(ids, key=lambda i: abs(f.n[i][a] - x)); L = f.links.append; nk, rs, rl, lp, co = (Q[k] for k in ("neck", "riser", "rail", "lap", "corner")); ax = 1000 * place(share); gap = 1000 * S.GAP; wx = [ax - gap / 2, ax + gap / 2]
    N, R, W = {}, {}, {}; fr = lambda q, a, b: (q - a) / (b - a)
    for s in (-1, 1):
        x0, x1 = nk["x"]; cn = co["neck"]; xs = [q[0] for q in Q["neck_cross"].values()] + [Q["diagonals"]["from"][0]]
        N[s] = f.member("neck", (x0, s * nk["y"], nk["z"]), (x1 - cn, s * nk["y"], nk["z"]), sec("neck"), [fr(q, x0, x1 - cn) for q in [*xs, nk.get("light_to", x0)] if q < x1 - cn])
        e = f.member("neck corner", (x1 - cn, s * nk["y"], nk["z"]), (x1, s * nk["y"], nk["z"]), sec("neck", co["factor"]), [fr(q, x1 - cn, x1) for q in xs if q > x1 - cn]); L((N[s][-1], e[0])); N[s] += e
        if "light" in nk: lq = sec(nk["light"]); own = set(N[s]); f.bars = [("neck, light", i, j, lq) if n == "neck" and i in own and f.n[j][0] <= nk["light_to"] + 1 else (n, i, j, q) for n, i, j, q in f.bars]
        t = f.member("riser corner", (x1, s * nk["y"], nk["z"]), (x1, s * nk["y"], nk["z"] - co["reach"]), sec(rs["sec"], up=True)); L((e[-1], t[0]))
        r = f.member("riser", (x1, s * nk["y"], nk["z"] - co["reach"]), (x1, s * nk["y"], rs["z"][0]), sec(rs["sec"], up=True)); L((t[-1], r[0])); W[s] = r
        k = lp["x"][0] + co["lap"]; a = f.member("lap corner", (lp["x"][0], s * lp["y"], rl["z"]), (k, s * lp["y"], rl["z"]), {**sec("lap", co.get("lap_factor", co["factor"])), **({"J": co["lap_J"]} if "lap_J" in co else {})}, [fr(q, lp["x"][0], k) for q in lp["bolts"] if q < k]); b = f.member("lap", (k, s * lp["y"], rl["z"]), (lp["x"][1], s * lp["y"], rl["z"]), sec("lap"), [fr(q, k, lp["x"][1]) for q in lp["bolts"] if q > k]); L((r[-1], a[0])); L((a[-1], b[0])); a += b
        R[s] = f.member("rail", (rl["x"][0], s * rl["y"], rl["z"]), (rl["x"][1], s * rl["y"], rl["z"]), sec("C12"), [fr(q, *rl["x"]) for q in [*Q["cross"].values(), *[x - Q["axle"]["arm"] for x in wx], *lp["bolts"], Q["legs"]["x"], Q["legs"]["rear"]]])
        for q in lp["bolts"]: L((near(a, q), near(R[s], q), lp["stiff"] * lp["rows"]))
    for n, x in Q["cross"].items(): bt = n.startswith("battery"); z = 598 if bt else 700 - 63.5; i = f.member("battery tube" if bt else "cross-members", (x, -rl["y"], z), (x, rl["y"], z), sec("battery tube" if bt else "C5")); L((near(R[-1], x), i[0])); L((near(R[1], x), i[-1]))
    for n, (x, q, *zz) in Q["neck_cross"].items():               # a third entry: its height, inside the web of the upper corner piece
        z = zz[0] if zz else nk["z"]; at = {s: near([k for m in f.bars if m[0] == "riser corner" for k in m[1:3] if f.n[k][1] * s > 0], z, 2) if zz else near(N[s], x) for s in (-1, 1)}; i = f.member("pin beam" if q == "pin" else "neck cross-members", (x, -nk["y"], z), (x, nk["y"], z), sec(q), [.5]); L((at[-1], i[0])); L((at[1], i[-1]))
        if q == "pin": mid = min(i, key=lambda n: abs(f.n[n][1]))
    fb = Q["foot_brace"]; i = f.member("foot tube", (fb["x"], -nk["y"], fb["z"]), (fb["x"], nk["y"], fb["z"]), sec(fb["sec"])); [L((near([k for m in f.bars if m[0] in ("lap", "lap corner") for k in m[1:3] if f.n[k][1] * s > 0], fb["x"]), i[e])) for s, e in ((-1, 0), (1, -1))]
    d = Q["diagonals"]
    for s in (-1, 1): i = f.member("diagonals", (d["from"][0], -s * nk["y"], nk["z"]), (d["to"][0], s * nk["y"], nk["z"]), sec("flat")); L((near(N[-s], d["from"][0]), i[0])); L((near(N[s], d["to"][0]), i[-1]))
    if walls:                                                      # side walls as deep beams tied to neck and rails; only to learn what they would take
        q = Q["walls"]; H1, H2 = 1650, 1000 * S.H; mk = lambda h, o: (lambda g: dict(A=q["t"] * h * g, Iy=q["t"] * h ** 3 / 12 * g, Iz=1e3, J=1e6, zy=h / 2, yz=1, Aw=q["t"] * h * g, Wt=1e9, mat="aluminium", k=1, kg=0))(o * q["E"] / E)
        for s in (-1, 1):
            xa, xb = np.linspace(-150, nk["x"][1] - 40, 6), np.linspace(rl["x"][0] + 60, rl["x"][1] - 60, 9); a = f.member("wall, raised part", (xa[0], s * q["y"], 2600), (xa[-1], s * q["y"], 2600), mk(H1, q["raised"]), [fr(x, xa[0], xa[-1]) for x in xa]); b = f.member("wall, lower", (xb[0], s * q["y"], 2000), (xb[-1], s * q["y"], 2000), mk(H2, q["lower"]), [fr(x, xb[0], xb[-1]) for x in xb]); L((a[-1], b[0]))
            for w_, ids, xx in ((a, N[s], xa), (b, R[s], xb)): [L((near(ids, x), near(w_, x))) for x in xx]
    if shell: box(f, ((("shell, raised part", N, nk["y"], np.linspace(0, nk["x"][1] - 50, 5), Q["shell"]["raised"])), ("shell", R, rl["y"], np.linspace(rl["x"][0] + 50, rl["x"][1] - 30, 11), 1)), joint)
    pin = f.node(0, 0, Q["ball_z"], new=True); L((mid, pin)); return finish(f, c, pin, N, R, nk["x"][1], wx, ax)


near = lambda f, ids, x, a=0: min(ids, key=lambda i: abs(f.n[i][a] - x))


def box(f, pieces, joint):
    """The box of walls, floor and roof: stiff in twist, no help in bending."""
    L = f.links.append; h = Q["shell"]; tw = lambda b, d, g: dict(A=1, Iy=1e3, Iz=1e3, J=4 * (b * d) ** 2 * g / (2 * (b + d)) / (E / 2.66), zy=1e-6, yz=1e-6, Aw=1e9, Wt=1, mat="steel", k=1, kg=0); ar = sec("arm"); last = None
    for nm, ids, y, xx, g in pieces:
        q = tw(1000 * S.W, 1650 if "raised" in nm else 1000 * S.H, h["gt"] * g)
        for x in xx:
            z = f.n[ids[1][0]][2]; hi = 200 if joint == "hinged" else 0; i = f.member("arm", (x, -y, z + hi), (x, y, z + hi), ar, [.5])
            for s, e in ((-1, 0), (1, -1)):
                if not hi: L((near(f, ids[s], x), i[e])); continue
                a = f.node(x, s * y, z, new=True); b = f.node(x, s * y, z + hi, new=True); f.bars.append(("arm", a, b, dict(A=1e5, Iy=1, Iz=1, J=1, zy=1, yz=1, Aw=1, Wt=1, mat="steel", k=1, kg=0))); L((near(f, ids[s], x), a)); L((i[e], b))
            if hi: f.k.update({(n, a): 1.0 if a < 2 else 1e4 for n in i for a in (0, 1, 3, 4, 5)})
            m = min(i, key=lambda n: abs(f.n[n][1]))
            if last is not None:
                a = f.node(*f.n[last], new=True); b = f.node(f.n[m][0], 0, f.n[last][2], new=True); f.bars.append((nm, a, b, q)); L((last, a)); L((m, b))
            last = m


def finish(f, c, pin, N, R, step_x, wx, ax):
    """Loads, axles or legs. N: beams ahead of step_x, R: rails behind it."""
    L = f.links.append; rl = Q["rail"]; rz = rl["z"]
    if "axle_brace" in Q:
        X = f.n; a, b = (Q["cross"][k] for k in ("ahead of the axles", "behind the axles")); at = {(x, s): next(i for n, *ij, q in f.bars if n == "cross-members" for i in ij if abs(X[i][0] - x) < 1 and abs(X[i][1] - s * rl["y"]) < 1) for x in (a, b) for s in (-1, 1)}; z = Q["axle_brace"]["z"]
        for s in (-1, 1): m = f.member("axle brace", (a, .93 * s * rl["y"], z), (b, -.93 * s * rl["y"], z), sec(Q["axle_brace"]["sec"])); L((at[a, s], m[0])); L((at[b, -s], m[-1]))
    f.pin = pin; up, br, sd = c["up"], c.get("brake", 0), c.get("side", 0); tot = 0; it = items() + ([(Q["legs"]["people"], Q["legs"]["people_x"], 2200, 1500), (Q["legs"]["tanks"], Q["legs"]["tanks_x"], 600, 1500)] if c.get("legs") else [])
    pt = {s: (N[s], R[s]) for s in (-1, 1)}
    for m, x, z, ln in it:
        tot += m; n = max(1, round(ln / 100))
        for q in x - ln / 2 + (np.arange(n) + .5) * ln / n:
            w = m / n * G; lo = 0 if (q < step_x and (z > 1100 or "tongue" in Q)) else 1
            for s in (-1, 1): i = near(f, pt[s][lo], q); zb, y = f.n[i][2], max(abs(f.n[i][1]), 100); h = Q["uneven"] / 2 if s > 0 else 1 - Q["uneven"] / 2; e = q - f.n[i][0]; add(f.f, (i, 2), -w * up * h - s * w * sd * (z - zb) / 2 / y); add(f.f, (i, 0), -w * br / 2); add(f.f, (i, 1), w * sd / 2); add(f.f, (i, 4), w * up * h * e - w * br / 2 * (z - zb))
    big = 1e8; w = Q["wheel"]; f.sup = []; run = 1000
    if c.get("legs"):
        for s in (-1, 1):
            for x in (Q["legs"]["x"], Q["legs"]["rear"]): i = near(f, R[s], x); f.k[i, 2] = big; f.k[i, 1] = f.k[i, 0] = 1e3; g = -c.get("sink", 0) if (s > 0 and x == Q["legs"]["x"]) else 0; add(f.f, (i, 2), big * g); f.sup.append((i, g, big))
    else:
        for a in (0, 1, 2): f.k[pin, a] = big
        for x in wx:
            q = Q["axle"]; b, t = q["plate"]; k = MT["steel"]["E"] / E; u, h, w_ = q["side"], q["tall"], q["wall"]; v, g_ = u - 2 * w_, h - 2 * w_; I = (u * h ** 3 - v * g_ ** 3) / 12 * k; Iz = (h * u ** 3 - g_ * v ** 3) / 12 * k; A = (u * h - v * g_) * k; r = x - q["arm"]
            tb = f.member("axle tube", (r, -q["y"], q["tube_z"]), (r, q["y"], q["tube_z"]), dict(A=A, Iy=I, Iz=Iz, J=2 * ((u - w_) * (h - w_)) ** 2 * w_ / (u + h - 2 * w_) * k, zy=h / 2, yz=u / 2, Aw=A / 2, Wt=2 * (u - w_) * (h - w_) * w_, mat="steel", k=k, kg=0))
            for s, e in ((-1, 0), (1, -1)):
                m = f.member("hanger", (r, s * q["y"], q["top"]), (r, s * q["y"], q["foot"]), dict(A=k * b * t, Iy=k * b * t ** 3 / 12, Iz=k * t * b ** 3 / 12, J=k * b * t ** 3 / 3, zy=t / 2, yz=b / 2, Aw=k * b * t, Wt=b * t * t / 3, mat="steel", k=k, kg=0)); L((near(f, R[s], r), m[0])); L((m[-1], tb[e])); h = f.node(x, s * w["y"], 0, new=True); L((tb[e], h)); g = c.get("lift", 0) if (x, s) == (wx[0], -1) else 0; f.k[h, 2] = w["rate"]; f.k[h, 1] = w["side"]; add(f.f, (h, 2), w["rate"] * g); f.sup.append((h, g, w["rate"])); own = next((q[0] for q in DES["full"] if q[1] == "axle"), Q["axle"]["kg"]); add(f.f, (h, 2), -own * G * up / 4); add(f.f, (h, 1), own * G * sd / 4); add(f.f, (h, 0), -own * G * br / 4 if c.get("push") else tot * G * br / 4)
    if c.get("strap"):                                             # one strap pulls down and outwards at an ear under the web of the lower corner piece
        ex, ey, ez = Q["ear"]; i = near(f, [k for m in f.bars if m[0] in ("lap", "lap corner") for k in m[1:3] if f.n[k][1] > 0], ex); d, o = (1000 * v for v in c["strap"]); add(f.f, (i, 2), -d); add(f.f, (i, 1), o); add(f.f, (i, 3), (Q["rail"]["z"] - ez) * o + (Q["neck"]["y"] - ey) * d)
    f.tot, f.ax = tot, ax; return f


def run(case, **kw):
    f = build(case, **kw).solve(); st = {}; f.twist = {}
    if not Q["cases"][case].get("legs"):                            # tyres push, they do not pull. 
        hubs = list(f.sup); w = Q["wheel"]; push = sum(f.f.get((h, 0), 0) for h, g, k in hubs); up0 = {h: f.f.get((h, 2), 0) for h, g, k in hubs}; sh = np.full(4, .25); on = [True] * 4; tr = 0
        for tr in range(80):                                        # side force and braking follow the load on each wheel; a wheel that would pull hangs clear
            for j, (h, g, k) in enumerate(hubs):
                f.k[h, 1] = max(4 * w["side"] * sh[j], 1e-3); f.f[h, 0] = push * sh[j]
                if on[j]: f.k[h, 2] = k; f.f[h, 2] = up0[h]
                else: f.k.pop((h, 2), None); f.f[h, 2] = up0[h] - k * g
            f.solve(); gap = np.array([f.u[6 * h + 2] - g for h, g, k in hubs]); P_ = np.array([max(-k * q, 0) for (h, g, k), q in zip(hubs, gap)]); now = [bool(q < 0) for q in gap]; new = P_ / max(P_.sum(), 1); done = now == on and abs(new - sh).max() < 2e-3
            if abs(gap).max() > 2000 or not any(now): raise RuntimeError(f"{case}: the trailer tips over")
            if done: break
            j = [i for i in range(4) if now[i] != on[i]]
            if j: i = max(j, key=lambda i: abs(gap[i])); on[i] = now[i]                                                    # one change at a time
            sh = .5 * sh + .5 * new
        else: raise RuntimeError(f"{case}: wheels find no rest")
        f.off = tuple(i for i in range(4) if not on[i]); f.sup = [q for q, o in zip(hubs, on) if o]
    else:                                                           # legs push as well: take away the ones that would pull
        for _ in range(3):
            up = [(i, g, k) for i, g, k in f.sup if k * (g - f.u[6 * i + 2]) < -1]
            if not up: break
            i, g, k = min(up, key=lambda q: q[2] * (q[1] - f.u[6 * q[0] + 2])); f.k.pop((i, 2)); f.f[i, 2] -= k * g; f.sup.remove((i, g, k)); f.solve()
    for n, ix, k, T, q, a, b in f.el:
        v = k @ T @ f.u[ix]
        if n.startswith("shell"): f.twist[n] = max(f.twist.get(n, 0), abs(v[3]) / 1e6); continue
        if n == "arm": continue
        for o, p in ((0, a), (6, b)):
            s = (abs(v[o]) / q["A"] + abs(v[o + 4]) * q["zy"] / q["Iy"] + abs(v[o + 5]) * q["yz"] / q["Iz"]) * q["k"]; t = max(abs(v[o + 1]), abs(v[o + 2])) / q["Aw"] * q["k"] + abs(v[o + 3]) / q["Wt"]; e = (s * s + 3 * t * t) ** .5
            if e > st.get(n, (0,))[0]: st[n] = (float(e), 700 if n == "hanger" else MT[q["mat"]]["fy"], [round(float(z)) for z in p], [round(float(z) / 1e3, 1) for z in v[o:o + 3]], [round(float(z) / 1e6, 2) for z in v[o + 3:o + 6]])
    P = [-f.k.get((f.pin, a), 0) * f.u[6 * f.pin + a] / 1000 for a in range(3)]; sup = [k * (g - f.u[6 * i + 2]) / 1000 for i, g, k in f.sup]; f.lifted = 4 - len(f.sup); ext = sum(v for (i, a), v in f.f.items() if a == 2) / 1000 - sum(k * g for i, g, k in f.sup) / 1000; return f, st, P, sup, ext + P[2] + sum(sup)


def weight():
    """kg of the steel neck as modelled, next to the allowance in study.py."""
    L = lambda a, b: abs(b - a) / 1000; nk, rs, lp = Q["neck"], Q["riser"], Q["lap"]; w = 2 * nk["y"] / 1000; co = Q["corner"]
    out = {"neck beams and risers": 2 * (L(nk["x"][0], nk["x"][1] - co["neck"]) * sec("neck")["kg"] - (L(nk["x"][0], nk["light_to"]) * (sec("neck")["kg"] - sec(nk["light"])["kg"]) if "light" in nk else 0) + L(*co["rolled"]) * sec(rs["sec"])["kg"]), "laps on the rails": 2 * co["plate_kg"][0], "gussets at the riser feet": 0, "upper corner pieces": 2 * co["plate_kg"][1], "pin beam": w * sec("pin")["kg"], "light cross-members": 2 * w * sec("light")["kg"] + w * sec(Q["foot_brace"]["sec"])["kg"], "diagonals": 2 * (w ** 2 + L(60, 2150) ** 2) ** .5 * sec("flat")["kg"], "cover plates": 2 * co["neck"] / 1000 * 2 * (co["factor"] - 1) * .5 * sec("neck")["kg"], "gussets, stiffeners, bolts": 30}
    fr = S.FR; nb = S.C["neck_beams"][DES["neck"][0]]; allow = 2 * (OPT["neck"] + OPT["nose"] + fr["neck_lap"]) * DES["neck"][1] + fr["neck_cross"] + fr["neck_corners"]; return out, sum(out.values()), allow


def stiffness():
    """How far the pin moves for 10 kN, mm, steel alone with the lower rails held behind the overlap: up, sideways. And the turn of the corner for 10 kNm on each side, mrad."""
    Q["cases"]["none"] = {"up": 0}; res = []
    for a, F in ((2, 1e4), (1, 1e4)):
        f = build("none", shell=False); f.k = {}; f.f = {}
        for i, q in enumerate(f.n):
            if abs(abs(q[1]) - Q["rail"]["y"]) < 1 and abs(q[2] - Q["rail"]["z"]) < 1 and q[0] >= Q["lap"]["x"][1]: f.k.update({(i, b): 1e9 if b < 3 else 1e13 for b in range(6)})
            else: f.k.update({(i, b): 1e-3 for b in range(6)})
        f.f[f.pin, a] = F; f.solve(); res.append(abs(f.u[6 * f.pin + a]))
        if a == 2: c = max((i for n, i, j, q in f.bars if n == "riser corner"), key=lambda i: f.n[i][2]); res.append(1000 * abs(f.u[6 * c + 4]))
    del Q["cases"]["none"]; return res


def spread(n=200000):
    """Chassis weight range: every part between its low and high on its own, drawn 200,000 times, next to all low and all high."""
    w, *_ = weight(); own = {"neck beams and risers": w["neck beams and risers"], "lower corner pieces with the overlaps": w["laps on the rails"], "upper corner pieces": w["upper corner pieces"], "pin beam": w["pin beam"], "light cross-members, foot brace, diagonals": w["light cross-members"] + w["diagonals"], "lower rails": 2 * OPT["body"] * DES["rail"][1]}
    T = {k: [v[0], own.get(k, v[1]), v[2]] for k, v in Q["mass"].items()}; r = np.random.default_rng(1); t = sum(r.triangular(*v, n) for v in T.values()); return [sum(v[i] for v in T.values()) for i in range(3)], np.percentile(t, [5, 50, 95]), T


def main():
    step = float(sys.argv[1]) if len(sys.argv) > 1 else 100; out, js, W = [], {}, {}; say = lambda s: (print(s), out.append(s))
    for c, d in Q["cases"].items():
        for sh, box in ((a, b) for b in (True, False) for a in ([.19] if d.get("legs") else [.17, .19, .21])):
            f, st, P, sup, bal = run(c, step=step, share=sh, shell=box); tag = "with the shell against twist" if box else "frame alone"; say(f"\n{c}, {tag}" + ("" if d.get("legs") else f", {sh:.0%} on the hitch") + f": {f.tot:.0f} kg on the frame, pin force along/side/up {P[0]:.1f}/{P[1]:.1f}/{P[2]:.1f} kN, wheels or legs {', '.join(f'{x:.1f}' for x in sup)} kN, balance error {1000 * bal:.1f} N" + (f", twist in the shell {f.twist['shell']:.1f} kNm, raised part {f.twist['shell, raised part']:.1f}" if box else "") + (", ONE LEG LIFTS OFF" if f.lifted else ""))
            for n, v in sorted(st.items(), key=lambda t: t[1][1] / t[1][0]): sf = v[1] / v[0]; W[tag, n] = min(W.get((tag, n), (9, "")), (sf, f"{c}, {sh:.0%}")); say(f"  {n:20} {v[0]:5.0f} N/mm2, safety on yield {sf:.2f}{'' if sf >= 1.5 else '  UNDER 1.5'}, at {v[2]}, forces kN {v[3]}, moments kNm {v[4]}")
            js[f"{c}|{sh}|{tag}"] = {n: round(v[1] / v[0], 2) for n, v in st.items()}
    q = Q["corner_checks"]; Q["cases"]["one g"] = {"up": 1}; _, st, *_ = run("one g", step=step, share=.21); del Q["cases"]["one g"]; lim = fatigue_1g("steel, welded cross-member on the flange", .20); a = q["fatigue_class"] / 80
    say("\nlife at 0.20 g rms, stress at 1 g against the limit: " + "; ".join(f"{n} {st[n][0]:.0f} of {lim * k:.0f} N/mm2 = {st[n][0] / lim / k:.2f}" for n, k in (("neck", 1), ("neck corner", a), ("riser corner", a), ("riser", 1), ("pin beam", 1), ("lap corner", a), ("lap", a))) + f"; rail {st['rail'][0]:.0f} of {fatigue_1g('aluminium, bolt holes in the flange', .20):.0f}")
    f, st, P, *_ = run("shock 3 g", step=step, share=.21); M = max(abs(st["neck corner"][4][1]), abs(st["riser corner"][4][2])); s = Q["sections"]["neck"]; tau = M * 1e6 / ((s["d"] - s["tf"]) ** 2 * s["tw"]); say(f"corner web, 3 g: {M:.1f} kNm gives {tau:.0f} N/mm2 of shear against {.577 * 345 / 1.5:.0f}: {'needs a doubler or diagonal stiffener' if tau > .577 * 345 / 1.5 else 'enough'}")
    v = [x for x in f.el if x[0] == "riser"]; foot = max((abs((x[2] @ x[3] @ f.u[x[1]])[o + 5]), abs((x[2] @ x[3] @ f.u[x[1]])[o])) for x in v for o in (0, 6) if abs((x[5], x[6])[o // 6][2] - Q["riser"]["z"][0]) < 1); lp = Q["lap"]["bolts"]; arm = (lp[2] + lp[3] - lp[0] - lp[1]) / 2; F = foot[0] / arm + foot[1] / 2; cap = q["bolts_each_end"] * q["bolt_kN"] * 1000 * q["friction"]; say(f"bolts of the lap, 3 g: {foot[0] / 1e6:.1f} kNm and {foot[1] / 1e3:.1f} kN at the riser's foot, {F / 1e3:.0f} kN on {q['bolts_each_end']} M16, grip {cap / 1e3:.0f} kN, safety on slip {cap / F:.2f}")
    A, sa, _, _, _ = run("shock 3 g", step=step, share=.21, shell=False); B, sb, _, _, _ = run("shock 3 g", step=step, share=.21, shell=False, walls=True); m = lambda f, n, i: max(abs((k @ T @ f.u[ix])[j]) for nn, ix, k, T, q_, a, b in f.el if nn == n for j in (i, i + 6)) / 1e6; say(f"if the side walls are glued on as deep beams, 3 g, each side: neck corner {m(A, 'neck corner', 4):.1f} falls to {m(B, 'neck corner', 4):.1f} kNm; the raised wall then carries {m(B, 'wall, raised part', 4):.1f} kNm and {m(B, 'wall, raised part', 2) * 1000:.1f} kN of shear, the lower wall {m(B, 'wall, lower', 4):.1f} kNm. NOT counted anywhere")
    for l, g in (("steel alone", A), ("shared with the side walls", B)): say(f"  {l}, 3 g: " + ", ".join(f"{n} {v[0]:.0f} N/mm2 (safety {v[1] / v[0]:.2f})" for n, v in (sorted((sb if g is B else sa).items(), key=lambda q: q[1][1] / q[1][0])) if not n.startswith("wall"))[:900])
    z = stiffness(); say(f"steel neck stiffness, rails held behind the overlap: 10 kN at the pin moves it {z[0]:.1f} mm up and turns the corner {z[1]:.2f} mrad; 10 kN sideways {z[2]:.0f} mm without the shell")
    (l0, l1, l2), pc, T = spread(); say(f"chassis weight: likely sum {l1:.0f} kg, all low {l0:.0f}, all high {l2:.0f}; parts varied on their own, 5 to 95%: {pc[0]:.0f} to {pc[2]:.0f}, middle {pc[1]:.0f} kg")
    w, t, al = weight(); say("\nsteel neck, kg: " + ", ".join(f"{k} {v:.0f}" for k, v in w.items()) + f"; together {t:.0f}, allowed in study.py {al:.0f}, difference {t - al:+.0f}"); [say(f"smallest safety on yield, {t}: " + "; ".join(f"{n} {v[0]:.2f} ({v[1]})" for (u, n), v in sorted(W.items(), key=lambda q: q[1][0]) if u == t and v[0] < 2.2)) for t in ("with the shell against twist", "frame alone")]
    if step == 100: (S.HERE / "neck.txt").write_text("\n".join(out).strip() + "\n", encoding="utf-8", newline="\n"); (S.HERE / "neck.json").write_text(json.dumps(dict(safety=js, weight=w, total=t, allowed=al), indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
