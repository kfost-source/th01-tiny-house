# SPDX-License-Identifier: GPL-3.0-or-later
"""The chosen gooseneck, the same one 1 m shorter, and the bumper-pull with the 8.0 m body: the same frame checks at 5,670 kg and the same way of counting chassis weight. SIMULATED from ASSUMED sections and weights.
Run with the toolset loaded:  python sim/gooseneck/compare.py     writes compare.txt. House weights without chassis come from the weight study."""
import copy, json, sys
import numpy as np
from scipy.stats import norm
import neck_frame as N
S = N.S; Q0 = copy.deepcopy(N.Q); L_ = 2.20462; CAP = S.C["cap"]; START = N.build
E = dict(next(v for k, v in S.C["options"].items() if k.startswith("E "))); C = dict(N.OPT); LINK = .5      # how far the errors of the parts go together, ASSUMED
HOUSE = {"gooseneck as planned": 5289 - 1330, "gooseneck, 1 m shorter": 3739, "bumper-pull, 8.0 m body": 3842}       # kg without chassis, weight study, 2026-12-24
CHECKS = ["shock 3 g", "braking 0.8 g, all wheels", "house brakes dead, truck stops both at 0.5 g", "side 0.5 g", "side 0.5 g and braking 0.4 g", "one wheel 100 mm up"]
TONGUE = dict(x=[330, 3080], y=[95, 750])                             # two 12 in channels from the coupler to the rail webs, as the drawn frame


def tongue(case, step=100, share=.13, shell=True, joint="clamped", **_):
    c = N.Q["cases"][case]; f = N.Frame(step); L = f.links.append; near = lambda ids, x: N.near(f, ids, x); rl = N.Q["rail"]; ax = 1000 * S.axle_for(N.DES["full"], share); gap = 1000 * S.GAP; wx = [ax - gap / 2, ax + gap / 2]; fr = lambda q, a, b: (q - a) / (b - a); t = N.Q["tongue"]; cr = N.Q["cross"]; W, R = {}, {}; yl = lambda x: np.interp(x, t["x"], t["y"])
    for s in (-1, 1):
        W[s] = f.member("tongue leg", (t["x"][0], s * t["y"][0], rl["z"]), (t["x"][1], s * t["y"][1], rl["z"]), N.sec("C12"), [fr(cr["front"], *t["x"])]); R[s] = f.member("rail", (rl["x"][0], s * rl["y"], rl["z"]), (rl["x"][1], s * rl["y"], rl["z"]), N.sec("C12"), [fr(q, *rl["x"]) for q in [*cr.values(), t["x"][1], *[x - N.Q["axle"]["arm"] for x in wx]]]); L((near(R[s], t["x"][1]), W[s][-1]))
    for n, x in cr.items():
        z = 700 - 63.5; i = f.member("cross-members", (x, -rl["y"], z), (x, rl["y"], z), N.sec("C5"), [(s * yl(x) + rl["y"]) / 2 / rl["y"] for s in (-1, 1)] if n == "front" else ()); L((near(R[-1], x), i[0])); L((near(R[1], x), i[-1]))
        if n == "front": [L((near(W[s], x), min(i, key=lambda k: abs(f.n[k][1] - s * yl(x))))) for s in (-1, 1)]
    if shell: N.box(f, (("shell", R, rl["y"], np.linspace(rl["x"][0] + 50, rl["x"][1] - 30, 14), 1),), joint)
    pin = f.node(0, 0, N.Q["ball_z"], new=True); [L((pin, W[s][0])) for s in (-1, 1)]; return N.finish(f, c, pin, W, R, rl["x"][0], wx, ax)


def setup(name):
    """Set the model to one trailer. Gives the shares to test and the parts whose weight differs from the planned gooseneck: [low, likely, high]."""
    N.Q.clear(); N.Q.update(copy.deepcopy(Q0)); N.build = START; o = dict(E if name.startswith("bumper") else C); 
    if "shorter" in name: o["body"] -= 1.0
    N.OPT = o; N.DES = S.design(name, o); ax = 1000 * S.axle_for(N.DES["full"], o["share"]); a, b = 1000 * o["neck"], 1000 * (o["neck"] + o["body"]); r = N.Q["rail"]["x"]; r[:] = [a, b - 20]; cr = N.Q["cross"]; cr["ahead of the axles"], cr["behind the axles"] = ax - 610, ax + 550; cr["behind the waste tank"] = (ax + 550 + b) / 2; cr["rear"] = b - 50; m = N.Q["mass"]
    if name.startswith("bumper"):
        N.build = tongue; N.Q["tongue"] = TONGUE; N.Q["ball_z"] = 500; cr.pop("lap end"); cr["front"] = a + 45; cr["legs end"] = 3130; cr["between"] = (3130 + ax - 610) / 2; kg = N.sec("C12")["kg"]; tl = 2 * np.hypot(2.75, .655) * kg
        for k in ("neck beams and risers", "laps, gussets at the feet", "pin beam", "light cross-members, foot brace, diagonals", "cover plates, gussets, stiffeners, bolts", "coating of the steel", "edge beams and outriggers of the raised part", "gooseneck coupler", "two landing legs, 40 kN each"): m.pop(k)
        m.update({"tongue legs": [.96 * tl, tl, 1.22 * tl], "plates and bolts, tongue to rails and nose, with 10 kg to stiffen the rail at the legs" : [16, 28, 46], "ball coupler and brackets for the spring bars": [12, 20, 32], "tongue jack": [12, 18, 28]}); k = next(q for q in m if q.startswith("aluminium cross")); m[k] = [v * 7.6 / 6 for v in m[k]]; k = "joints of the aluminium frame"; m[k] = [v * 7 / 6 for v in m[k]]
    return [o["share"], o["most"]], o


def parts():
    w = N.weight()[0] if "tongue" not in N.Q else None; own = {"neck beams and risers": w["neck beams and risers"], "laps, gussets at the feet": w["laps on the rails"] + w["gussets at the riser feet"], "pin beam": w["pin beam"], "light cross-members, foot brace, diagonals": w["light cross-members"] + w["diagonals"]} if w else {}; T = {}
    for k, v in N.Q["mass"].items(): T[k] = list(v); T[k][1] = own.get(k, v[1])
    r = 2 * N.OPT["body"] * N.DES["rail"][1]; T["lower rails"] = [.985 * r, r, 1.22 * r]; return T


def tri(u, a, c, b):
    F = (c - a) / (b - a); return np.where(u < F, a + np.sqrt(u * (b - a) * (c - a)), b - np.sqrt((1 - u) * (b - a) * (b - c)))


def spread(T, link=LINK, n=100000):
    r = np.random.default_rng(2); z = r.standard_normal((n, 1)) * link ** .5 + r.standard_normal((n, len(T))) * (1 - link) ** .5; u = norm.cdf(z); return np.percentile(sum(tri(u[:, i], *v) for i, v in enumerate(T.values())), [5, 50, 95]), sum(v[1] for v in T.values())


def main():
    out = []; say = lambda s: (print(s, flush=True), out.append(s))
    for name, house in HOUSE.items():
        if len(sys.argv) > 1 and sys.argv[1] not in name: continue
        shares, o = setup(name); T = parts(); (lo, md, hi), li = spread(T); say(f"\n{name}: body {o['body']:.2f} m, overall {o['neck'] + o['nose'] + o['body'] + (.1 if o['kind'] == 'ball' else 0):.2f} m, rails {N.DES['rail'][0]}")
        say(f"  chassis kg: low {lo:.0f}, likely {li:.0f}, high {hi:.0f}, middle of the draws {md:.0f}; house {house + li:.0f} ({house + lo:.0f} to {house + hi:.0f}), margin {1 - (house + li) / CAP:.1%} ({1 - (house + hi) / CAP:.1%} to {1 - (house + lo) / CAP:.1%}), room under 10% {.9 * CAP - house - li:+.0f}, under 7% {.93 * CAP - house - li:+.0f}")
        it = N.DES["items"]; b = sum(q[0] for q in it); [say(f"  own list, {lab} {sum(q[0] for q in g):.0f} kg, {s:.0%} on the hitch: axles {S.axle_for(g, s):.2f} m, centre of mass {p['x']:.2f} m behind the hitch, {p['z']:.2f} m up, hitch {p['tongue']:.0f} kg") for lab, g in (("likely", it), ("limit", N.DES["full"])) for s in [shares[0] - .02, *shares] for p in [S.props(g, S.axle_for(g, s))]]
        for how, k in (("frame alone", dict(shell=False)), ("shell clamped", {}), ("shell hinged", dict(joint="hinged"))):
            for c in CHECKS:
                worst = {}; tw = {}
                for s in shares:
                    f, st, P, sup, bal = N.run(c, share=s, step=150, **k); assert abs(bal) < 1e-3
                    for n, v in st.items(): worst[n] = min(worst.get(n, 99), v[1] / v[0])
                    for n, v in f.twist.items(): tw[n] = max(tw.get(n, 0), float(v))
                g = sorted(worst.items(), key=lambda q: q[1])[:3]; say(f"  {how}, {c}: " + ", ".join(f"{n} {v:.2f}{'' if v >= 1.5 else ' UNDER 1.5'}" for n, v in g) + (f"; twist kNm {', '.join(f'{n} {v:.1f}' for n, v in tw.items())}" if tw else ""))
        for k, v in T.items(): say(f"    {k}: {v[0]:.0f}, {v[1]:.0f}, {v[2]:.0f}")
    if len(sys.argv) == 1: (S.HERE / "compare.txt").write_text("\n".join(out).strip() + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
