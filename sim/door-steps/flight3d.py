# SPDX-License-Identifier: GPL-3.0-or-later
"""The whole flight as a frame in space, solved here with numpy: hinges at every pivot and at the rail's heads, feet that can only press, slings that can only pull. CALCULATED. mm, N, MPa.
Run: python sim/door-steps/flight3d.py     writes flight3d.txt. Loads and places stand in ccx_flight.py, whose CalculiX files are the second witness."""
import numpy as np
import ccx_flight as F
import steps as S
LIMIT, ASK = {k: v[6] for k, v in F.SEC.items()}, {k: v[7] for k, v in F.SEC.items()}; PULL = S.R["cage"]["bolt"]["pull"][0]


def solve(name, lifted=()):
    """One straight solve. Springs hold what is tied: 1e7 N/mm, stiffer than any part by far."""
    text, x, m = F.deck(*F.RUNS[name], lifted); n = len(x); K, load = np.zeros((6 * n, 6 * n)), np.zeros(6 * n); beams = []; spot = lambda *q: [6 * (a - 1) + d for a in q for d in range(6)]
    for part, a, b, rows in m["chains"]:
        area, high, wide, twist, *_ = F.props(part); E, G, axis = F.SEC[part][3:6]
        for p, _, q in rows:
            d = x[q] - x[p]; l = np.linalg.norm(d); t = d / l; e1 = np.array(axis, float); e1 -= t * (e1 @ t); e1 /= np.linalg.norm(e1); R = np.kron(np.eye(4), np.array([t, e1, np.cross(t, e1)])); k = np.zeros((12, 12))
            for i, v in ((0, E * area / l), (3, G * twist / l)): k[np.ix_([i, i + 6], [i, i + 6])] += v * np.array([[1, -1], [-1, 1]])
            for at, turn, inertia, s in ((1, 5, wide, 1), (2, 4, high, -1)):                                   # along the first axis: over the width; across it: over the height
                c = 6 * l * s; k[np.ix_([at, turn, at + 6, turn + 6], [at, turn, at + 6, turn + 6])] += E * inertia / l ** 3 * np.array([[12, c, -12, c], [c, 4 * l * l, -c, 2 * l * l], [-12, -c, 12, -c], [c, 2 * l * l, -c, 4 * l * l]])
            j = spot(p, q); K[np.ix_(j, j)] += R.T @ k @ R; beams.append((part, p, q, j, k @ R, len(rows), R[:6, :6]))
    def pull(a, b, stiff): d = x[a] - x[b]; l = np.linalg.norm(d); g = np.r_[d, np.zeros(3), -d, np.zeros(3)] / l; j = spot(a, b); K[np.ix_(j, j)] += stiff / l * np.outer(g, g); return j, stiff / l * g
    for a, b in m["rods"]["TIE"]: pull(a, b, 69000 * 200.)
    slings = [pull(a, b, 4000 * 500.) for a, b in m["rods"]["SLING"]]
    for a, b, d in m["eq"]: j = [6 * (a - 1) + d - 1, 6 * (b - 1) + d - 1]; K[np.ix_(j, j)] += 1e7 * np.array([[1, -1], [-1, 1]])
    for q, d in m["fixed"]: K[6 * (q - 1) + d - 1, 6 * (q - 1) + d - 1] += F.KEEP[d]
    rows = text.splitlines(); i = rows.index("*CLOAD") + 1
    while not rows[i].startswith("*"): a, d, v = rows[i].split(","); load[6 * (int(a) - 1) + int(d) - 1] += float(v); i += 1
    used = np.flatnonzero(np.diag(K)); u = np.zeros(6 * n); u[used] = np.linalg.solve(K[np.ix_(used, used)], load[used]); U = u.reshape(-1, 6); worst, long = {}, {}; ends = {}; holes = set(m["pivots"])
    for part, p, q, j, kr, count, turn in beams:
        f = kr @ u[j]; area, _, _, _, zy, zx = F.props(part)
        if part == "PIN": continue
        if part in ("LINK", "FILLED"):
            for node, back in ((p, turn.T @ f[:6]), (q, turn.T @ f[6:])): ends[node] = ends.get(node, 0) - back         # what the link's pieces give to the node they meet in
        for e, at in ((f[:6], p), (f[6:], q)):
            pure = abs(e[4]) / zy + abs(e[5]) / zx + abs(e[0]) / area; v = abs(e[4]) / zy + abs(e[5]) / F.bored(part) + abs(e[0]) / area if part in ("LINK", "FILLED") and at in holes else pure; v = F.twisted(part, v, e[3])
            if v > worst.get(part, (0,))[0]: worst[part] = (v, x[p])
            if count >= 6: long[part] = max(long.get(part, 0), pure)
    for node in m["pivots"]:                                                       # bolt at the plug's face: the link's force at its lever, and the link's own twisting out of plane
        g = ends[node]; arm = np.array([0, np.sign(x[node][1]) * (S.LK["wide"] / 2 + S.D["pivot"]["tie"]), 0]); b = g[3:] + np.cross(arm, g[:3]); v = np.hypot(b[0], b[2]) / (np.pi * S.D["pivot"]["d"] ** 3 / 32)
        if v > worst.get("PIN", (0,))[0]: worst["PIN"] = (v, x[node])
    shut = 0                                                                       # pull the cage's bolts need: tipping over the washer plate's edges, 38 high and 24 wide, and straight pull
    for part, p, q, j, kr, *_ in beams:
        if part != "ARM": continue
        f, g = (kr @ u[j])[:6], -(kr @ u[j])[6:]; at = f + (g - f) * S.X["side"] / 2 / np.linalg.norm(x[q] - x[p]); shut = max(shut, abs(at[4]) / 19 + abs(at[5]) / 12 + max(0, at[0], -at[0]))
    held = {q: -F.KEEP[d] * (U[n_ - 1][d - 1] + m["drop"].get(n_, 0)) for n_, d in m["fixed"] if d == 3 for q in [n_]}
    return dict(shut=float(shut), worst=worst, long=long, feet={k: held[q] for k, q in m["feet"].items() if q in held}, rests={k: held[q] for k, q in m["rests"].items()}, slings=dict(zip(m["sides"], (float(g @ u[j]) for j, g in slings))), top=U[m["over"] - 1][1], slope=U[m["last"][1] - 1][2] - U[m["last"][0] - 1][2], balance=sum(held.values()) + load[2::6].sum() + F.KEEP[3] * sum(m["drop"].values()))


def settle(name):
    """Takes away feet that would pull and slings that would push, one at a time, until all that is left presses or pulls as it can."""
    off = []
    for _ in range(8):
        r = solve(name, off); wrong = {**{k: v for k, v in r["feet"].items() if v < -1}, **{("sling", k): v for k, v in r["slings"].items() if v < -1}}
        if not wrong: return {**r, "lifted": tuple(off)}
        off.append(min(wrong, key=wrong.get))
    raise SystemExit(f"{name}: nothing holds the flight")


def factors(name, r): return {k: (LIMIT[k] / v, ASK[k], v, at) for k, (v, at) in r["worst"].items() if k not in ("GRATE", "WEB", "ARM")}


def report():
    q = ["CALCULATED by flight3d.py: beams, hinges at pivots and rail heads, feet that only press, slings that only pull. Glass fibre against breaking, metal against yield. Pivots: bent at the plug's face by the link's force and by the link's own bending sideways. Faults ask the same factors."]
    for name in F.RUNS:
        r = settle(name); q += ["", f"{name}: " + ("loose: " + ", ".join(f"{a} {b:+d}" for a, b in r["lifted"]) if r["lifted"] else "all feet or slings at work")]
        for k, (f, ask, v, at) in factors(name, r).items(): q.append(f"  {'PIVOT' if k == 'PIN' else k}: {v:.0f} of {LIMIT[k]}, {f:.2f} times, {ask} asked, near u {at[0]:.0f} v {at[1]:.0f} z {at[2]:.0f}" + ("" if f >= ask else "   FAILS"))
        q.append(f"  cage's bolts need {r['shut']:.0f} N of pull to keep from tipping, {PULL} given: {PULL / r['shut']:.2f} times, 1.5 asked" + ("" if PULL >= 1.5 * r["shut"] else "   FAILS"))
        q.append("  holders, rear and front crossbar: " + ", ".join(f"side {s:+d} {r['rests']['A', s]:.0f} and {r['rests']['B', s]:.0f}" for s in (-1, 1)) + ("; slings " + ", ".join(f"{s:+d} {v:.0f}" for s, v in r["slings"].items()) if r["slings"] else ""))
        q.append(f"  rail's upper end sideways {r['top']:.0f}, lowest tread higher at the rail's side by {r['slope']:.0f}")
    keep = F.SEC["PIN"]; q += ["", "THE SAME WITH ANOTHER SLEEVE between pivot and link, worst of all cases"]
    for e in S.D["pivot"]["sleeve_range"]:
        F.SEC["PIN"] = F.pin(e); low = {}
        for name in F.RUNS:
            for k, (f, *_) in factors(name, settle(name)).items(): low[k] = min(f, low.get(k, 99))
        q.append(f"  sleeve of {e} MPa: " + ", ".join(f"{'PIVOT' if k == 'PIN' else k} {low[k]:.2f}" for k in low))
    F.SEC["PIN"] = keep; return "\n".join(q) + "\n"


if __name__ == "__main__": text = report(); (S.HERE / "flight3d.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
