# SPDX-License-Identifier: GPL-3.0-or-later
"""Version 3 of the guard under the two MG batteries: cures for the sheet between two runners and for the rear strips. CALCULATED; the stone's limit is set by the 26 runs of version 2 (rerun/guard_mg.txt, SIMULATED).
  python sim/floor-pack-road/guard_mg3.py       prints and writes guard_mg3.txt
Axes and units as in guard_mg.py."""
from pathlib import Path
import numpy as np
from guard_mg import CHOSEN, E, LONG, REAR, SLEEVES, WAYS, WIDE, bay, model, patch, props, sag, weight

START, REACH = 65., 10.          # first slot; the sheet helps this far beside the stone, chosen so that the runs of both thicknesses give one stress
STRIPS = (62., 376., 550., 864.)          # middles of the four rear strips, y in the guard
PLAY, TRAVEL, FOOT_AT = 1., 3., [q + 17 for q in STRIPS]          # mm until a rear sleeve pushes on its foot, mm a rear bolt's disc springs give before the bolt pulls on it; strips along the crossbar, whose ends lie at the side beams' middles (guard y -17 and 943)
SHOE_K = 3e5          # N/mm of a shoe with its shims and of a front leg, ASSUMED
SHOE_KG, BLOCKS_KG = 4 * 60 * 6 * 33.5 * 7.85e-6 + .2, 4 * 18 * 18 * 25 * 7.85e-6          # four shoes and disc springs in, four rear blocks out
WELD_N = 510 / .9 / 1.25          # N/mm2, combined stress in a weld, as sim/floor-pack/pack_joints.py
V2_THIN = WAYS["4 closer runners, 2 mm"]
SHEET = {"version 2: slots 14 x 22 every 30": CHOSEN, "a. fewer slots, every 50": CHOSEN | dict(slot=(14, 22, 50)), "b. thicker, 3 mm": CHOSEN | dict(t=3.), "c. thirteen runners, 28 apart": CHOSEN | dict(n=13, pitch=70, slot=(14, 16, 30)),
         "d. gaps without slots": CHOSEN | dict(slot=(14, 0, 50)), "e. fewer and shorter slots, 14 x 16 every 50": CHOSEN | dict(slot=(14, 16, 50)), "f. the same in 2 mm": V2_THIN | dict(pitch=76, foot=42, slot=(14, 16, 50))}
V3, WIDER, LIGHT = SHEET["e. fewer and shorter slots, 14 x 16 every 50"], SHEET["a. fewer slots, every 50"], SHEET["f. the same in 2 mm"]


def nominal(w, x, kN=40., d=30., reach=REACH):
    """Shear stress in N/mm2, load over net steel, along the line through the slots' ends and along the runners' webs, for a stone in the middle of a gap at x."""
    sx, sy, every = w["slot"]; t = w["t"]; web = kN * 500 / ((d + 2 * reach) * t)
    if not sy: return 0., web
    g = np.arange(x - d / 2 - reach + .05, x + d / 2 + reach, .1); solid = (g - START) % every >= sx; under = np.abs(g - x) < d / 2; inner = (solid & under).sum() * .1 * min(d, sy); outer = max(0., d - sy) * d
    return kN * 500 * inner / (inner + outer) / (solid.sum() * .1 * t), web


def seen(reach=REACH):
    """Stress at which the runs tore, and the stress they stood on a runner's foot, where no slot is near."""
    tore = [("2.5 mm", CHOSEN, 38.), ("2 mm", V2_THIN, 37.), ("2 mm, soft", V2_THIN, 34.)]; return {n: nominal(w, 352., k, reach=reach)[0] for n, w, k in tore}, {"2.5 mm, soft, strain 5.0%": 20000 / 50 / 2.5, "2 mm, soft, strain 7.2%": 20000 / 50 / 2.}


LIMIT = min(seen()[0].values())


def tears(w, reach=REACH):
    """kN at which the stone tears the sheet at the slots, at its worst place along x, and that place."""
    if not w["slot"][1]: return float("inf"), 0.
    limit = min(seen(reach)[0].values()); return min((40 * limit / max(nominal(w, x, reach=reach)[0], 1e-9), x) for x in np.arange(300, 300 + w["slot"][2], .5))


def strip(foot, shoe, down=12., ahead=12., aside=48., off=3.):
    """Rear strip 75 wide and `down` thick below z 470, share of 355: `foot` N come through the sleeve beside it (as forward_stop.strip counts), `shoe` N through the shoe under it, `off` beside its middle plane."""
    return ((foot + shoe) / 75 / down + (foot * ahead + shoe * off) * 6 / 75 / down ** 2 + foot * aside * 6 / down / 75 ** 2) / 355


def foot_spring(down=12.):
    """N/mm of a strip's foot against its crossbar: the bending ahead over 116 mm and aside over 290."""
    return 1 / (12 ** 2 * 116 / (E * 75 * down ** 3 / 12) + 48 ** 2 * 290 / (E * down * 75 ** 3 / 12))


def foot_weld():
    """kN a rear foot's weld stands: block 20 x 20 x 25 beside the strip's edge, which it meets over only 4 mm in x (dec-055.yaml), so two upright fillets 25 long, throat 4. The push stands 10 mm aside of them, which bends them, and 8 ahead, which twists them in their own plane."""
    J, far = 4 * 2 * (25 ** 3 / 12 + 25 * 2 ** 2), (12.5 ** 2 + 2 ** 2) ** .5; bend, twist, straight = 10 * 6 / (2 * 4 * 25 ** 2), 8 / J, 1 / 200; return WELD_N / (2 * bend ** 2 + 3 * ((straight + 2 * twist) ** 2 + (12.5 * twist) ** 2)) ** .5 / 1000


def give():
    """mm per N at the four strips when one of them pushes the crossbar up: its own bending (68 x 50 x 5, 960 between the side beams), the side beams' and the two cross tubes' (80 x 80 x 4, 1,500 between the rails), all free to turn at their ends."""
    I, L = (68 * 50 ** 3 - 58 * 40 ** 3) / 12, 960.; bend = lambda p, q, I, L: min(p, q) * (L - max(p, q)) * (L * L - min(p, q) ** 2 - (L - max(p, q)) ** 2) / (6 * E * I * L)
    beam, tube, long, at = (40 * 80 ** 3 - 32 * 72 ** 3) / 12, (80 ** 4 - 72 ** 4) / 12, 1068., 837.; own = (at * (long - at)) ** 2 / (3 * E * beam * long); share = (at / long) ** 2 + (1 - at / long) ** 2          # side beams 40 x 80 x 4 between the tubes, crossbar 837 along
    C = np.array([[own * (p == q) + share * bend(p, q, tube, 1500.) for q in (270., 1230.)] for p in (270., 1230.)]); S = np.array([[1 - a / L, a / L] for a in FOOT_AT]); return np.array([[bend(p, q, I, L) for q in FOOT_AT] for p in FOOT_AT]) + S @ C @ S.T


def bar_share(N):
    """Crossbar's largest moment as share of its strength 700, for the push of the four strips in N."""
    L = 960.; left = sum(r * (L - p) for r, p in zip(N, FOOT_AT)) / L; return max(abs(left * p - sum(r * (p - q) for r, q in zip(N, FOOT_AT) if q < p)) for p in FOOT_AT) * 25 / ((68 * 50 ** 3 - 58 * 40 ** 3) / 12) / 700


def links(S, f, short=(0., 0., 0., 0.), foot=None, shoes=True):
    """Loads between guard and strips, N, up is plus. S, f: stiffness and load of the guard at its four shoes and then its four rear sleeves, everything else condensed.
    As drawn the sleeves take push and pull. With shoes: a shoe pushes once its strip is `short` mm nearer, a sleeve after PLAY, a bolt pulls after TRAVEL. Returns shoes, feet, movement of the eight, rise of the crossbar at the four strips."""
    foot = foot or foot_spring(); K = np.pad(S, (0, 4)); K[8:, 8:] += np.linalg.inv(give()); F = np.r_[f, np.zeros(4)]; old = set()
    ties = [(4 + i, i, foot, PLAY, 1) for i in range(4)] + [(4 + i, i, foot, -TRAVEL, -1) for i in range(4)] + [(i, i, SHOE_K, short[i], 1) for i in range(4)] if shoes else [(4 + i, i, foot, 0., 0) for i in range(4)]; on = frozenset(range(8, 12) if shoes else range(4))
    for _ in range(80):
        k, b = K.copy(), F.copy()
        for t in on: i, j, q, g, _ = ties[t]; j += 8; k[i, i] += q; k[j, j] += q; k[i, j] -= q; k[j, i] -= q; b[i] += q * g; b[j] -= q * g
        u = np.linalg.solve(k, b); air = [u[i] - u[8 + j] - g for i, j, _, g, _ in ties]; new = frozenset(t for t, q in enumerate(ties) if q[4] == 0 or q[4] * air[t] > 0)
        if new == on: break
        old.add(on); on = new if new not in old else on ^ {max(new ^ on, key=lambda t: abs(air[t]))}
    else: raise RuntimeError("contacts keep changing")
    N = np.array([q[2] * air[t] if t in on else 0. for t, q in enumerate(ties)]); return (N[8:], N[:4] + N[4:8], u[:8], u[8:]) if shoes else (np.zeros(4), N, u[:8], u[8:])


def guard_at_rear(w, x, y, kN, lost=()):
    """Stiffness and load of the elastic guard on its front sleeves, condensed to the four shoes and the four rear sleeves."""
    node, mem, sup, ys, xs, at, _ = model(w | {"more": [(REAR, q) for q in STRIPS]}); n = 3 * len(node); K = assemble(w, node, mem); F = np.zeros(n)
    for p, s in patch(w, ys, xs, at, x, y).items(): F[3 * p] += s * kN * 1000
    for i in range(4): K[3 * sup[i], 3 * sup[i]] += 0 if i in lost else SHOE_K          # front legs
    a = [3 * q for q in sup[8:] + sup[4:8]]; b = np.setdiff1d(np.arange(n), a); X = np.linalg.solve(K[np.ix_(b, b)], np.c_[K[np.ix_(b, a)], F[b]]); return K[np.ix_(a, a)] - K[np.ix_(a, b)] @ X[:, :8], F[a] - K[np.ix_(a, b)] @ X[:, 8]


def rear(w, x, y, kN=45., shoes=True, short=(0., 0., 0., 0.), down=12., lost=()):
    """The rear row for a jack at x, y: loads of feet and shoes, share of the hardest strip, crossbar's share, its rise in mm, drop of the rear sleeves under their strips. lost: front sleeves without load."""
    shoe, feet, u, up = links(*guard_at_rear(w, x, y, kN, lost), short, foot_spring(down), shoes)
    return dict(feet=feet, shoes=shoe, strip=max(strip(max(p, 0), q, down) for p, q in zip(feet, shoe)), bar=bar_share(feet + shoe), rise=max(up), drop=max(up - u[4:]))


def assemble(w, node, mem):
    """Stiffness of the elastic grid, as in guard_mg.sag."""
    _, EI, GJ, _, _, EE, net = props(w); K = np.eye(3 * len(node)) * 1e-3
    for a, e, kind, l in mem:
        i = [3 * a, 3 * a + 1, 3 * a + 2, 3 * e, 3 * e + 1, 3 * e + 2]; k = np.zeros((6, 6)); r = 0.
        if kind == "sheet": r = w["foot"] / 2; ei, ll, d = E * w.get("top", w["t"]) ** 3 / 12 * l * net, abs(node[e][1] - node[a][1]) - 2 * r, 2
        else: ei, ll, d = (EI, l, 1) if kind == "run" else (EE, l, 2)
        B = ei / ll ** 3 * np.array([[12, 6 * ll, -12, 6 * ll], [6 * ll, 4 * ll * ll, -6 * ll, 2 * ll * ll], [-12, -6 * ll, 12, -6 * ll], [6 * ll, 2 * ll * ll, -6 * ll, 4 * ll * ll]]); T = np.eye(4); T[0, 1], T[2, 3] = r, -r; j = [0, d, 3, 3 + d]; k[np.ix_(j, j)] += T.T @ B @ T
        if kind == "run": k[np.ix_([2, 5], [2, 5])] += GJ / l * np.array([[1, -1], [-1, 1]])
        K[np.ix_(i, i)] += k
    return K


def rears(w=V3, **how):
    """Hardest of each over the whole rear half, and the place."""
    out = [(rear(w, x, y, **how), x, y) for x in (440., 520., 600., 650., 684.) for y in [62, *range(105, 470, 20)]]; return {k: max((float(abs(q[k])), x, y) for q, x, y in out) for k in ("strip", "bar", "rise", "drop")} | {"foot": max((max(q["feet"]) / 1000, x, y) for q, x, y in out), "pull": max((-min(q["feet"]) / 1000, x, y) for q, x, y in out), "shoe": max((max(q["shoes"]) / 1000, x, y) for q, x, y in out)}


REARS = {"0. as drawn, load enters beside the strip": (dict(shoes=False), 0.), "1. strip 18 instead of 12 mm below": (dict(shoes=False, down=18.), 4 * 75 * 115.5 * 6 * 7.85e-6),
         "2. shoe on the guard right under each strip": (dict(), SHOE_KG - BLOCKS_KG), "   2 with the second shoe 0.5 mm short": (dict(short=(0., .5, 0., 0.)), SHOE_KG - BLOCKS_KG), "   2 with the second shoe 1 mm short": (dict(short=(0., 1., 0., 0.)), SHOE_KG - BLOCKS_KG)}


def table():
    a, b = seen(); out = ["stress at the slots when the runs tore, N/mm2: " + ", ".join(f"{k} {v:.0f}" for k, v in a.items()) + f"; limit {LIMIT:.0f}. On a runner's foot the runs stood: " + ", ".join(f"{k} {v:.0f}" for k, v in b.items()), "SHEET, stone 30 mm, 40 kN"]
    for n, w in SHEET.items():
        k, x = tears(w) if w["pitch"] - w["foot"] >= 30 else (float("inf"), 0); out.append(f"  {n}: {weight(w)[0]:.1f} kg, slots {weight(w)[1]:.3f} m2, bay {100 * bay(w)[2]:.0f}% open; " + (f"tears at the slots at {k:.0f} kN (x {x:.0f})" if k < 200 else "no slot under the stone" if w["slot"][1] == 0 else "stone rests on the runners") + f"; along the webs {nominal(w, 300.)[1]:.0f} N/mm2")
    out.append("the same with another reach of the sheet beside the stone, each with the limit its own fit gives: spread of the three tears, then kN for a, e, f"); out += [f"  {q} mm: {max(seen(q)[0].values()) / min(seen(q)[0].values()):.2f}; " + ", ".join(f"{tears(w, q)[0]:.0f}" for w in (WIDER, V3, LIGHT)) for q in (6, 8, 10, 12, 13, 15, 17)]
    out.append("REAR STRIPS, 45 kN jack anywhere from x 440 to 684")
    for n, (how, kg) in REARS.items(): q = rears(**how); out.append(f"  {n}, {kg:+.1f} kg: strip {q['strip'][0]:.2f} (x {q['strip'][1]:.0f}, y {q['strip'][2]}), foot {q['foot'][0]:.0f} kN of {foot_weld():.0f} for its weld, bolt pulls {max(q['pull'][0], 0):.0f}, sleeve hangs {q['drop'][0]:.1f} mm, shoe {q['shoe'][0]:.0f} kN; crossbar {q['bar'][0]:.2f}, rises {q['rise'][0]:.1f} mm")
    q = rears(LIGHT); out.append(f"  2 with the 2 mm guard: strip {q['strip'][0]:.2f}, foot {q['foot'][0]:.0f} kN, bolt pulls {max(q['pull'][0], 0):.0f}, crossbar {q['bar'][0]:.2f}")
    for t, how in (("as drawn", dict(shoes=False)), ("with shoes", {})): q = rear(V3, 352., 463., **how); out.append(f"painted middle, {t}: strip {q['strip']:.2f}, foot {max(q['feet']) / 1000:.0f} kN, crossbar {q['bar']:.2f}, rises {q['rise']:.1f} mm")
    out.append(f"foot spring {foot_spring() / 1000:.0f} kN/mm; strip with 45 kN on its foot {strip(45000, 0):.2f}, on its shoe {strip(0, 45000):.2f}; run's case x 600 y 349 as drawn: " + ", ".join(f"{p / 1000:.0f}" for p in rear(V3, 600., 349., shoes=False)["feet"]) + " kN"); return "\n".join(out) + "\n"


if __name__ == "__main__": T = table(); Path(__file__).with_name("guard_mg3.txt").write_text(T, encoding="utf-8"); print(T)
