# SPDX-License-Identifier: GPL-3.0-or-later
"""How far a push under the guard lifts the battery's steel frame toward the fire floor, and what helps. CALCULATED: elastic grid of beams, the frame of DEC-055 and the guard together.
  python sim/floor-pack-road/frame_rise.py       prints and writes frame_rise.txt
x, y, z as in sim/floor-pack/dec-055.yaml; the guard's own x and y as in guard_mg.py (house x 2,722, y 610). mm, N."""
from pathlib import Path
import numpy as np
from guard_mg import E, G, LONG, REAR, SLEEVES, model, patch
from guard_mg3 import PLAY, SHOE_K, STRIPS, TRAVEL, V3, assemble, foot_spring

FRONT_X, REAR_X, BAR_X, LEG_X, SHOE_X = 2624., 3692., 3461., 2758.5, 3428.
LEGS = [y + 610 for _, y in SLEEVES[:4]]; UNDER = [y + 610 for y in STRIPS]; BEAMS = (593., 1553.); WEBS = (364., 1782.)      # inner faces of the axle hangers, on which the tubes' angles sit; taken as free to turn there, which is the soft side
TUBE, SIDE, BAR = (80, 80, 4), (40, 80, 4), (68, 50, 5)          # wide, high, wall
STEEL = 7.85e-6


def tube(b, h, t):
    """EI upright, GJ, kg per mm of a rectangular tube; a solid bar if the wall is None."""
    if t is None: return E * b * h ** 3 / 12, G * min(b, h) ** 3 * max(b, h) * .3, b * h * STEEL
    a, c = b - t, h - t; return E * (b * h ** 3 - (b - 2 * t) * (h - 2 * t) ** 3) / 12, G * 2 * t * (a * c) ** 2 / (a + c), (b * h - (b - 2 * t) * (h - 2 * t)) * STEEL


class Grid:
    """Beams along x or y in one plane: w up, turn about x, turn about y at every node."""
    def __init__(s): s.at, s.mem, s.fix, s.tie = [], [], [], []
    def node(s, x, y, new=False):
        for i, p in enumerate(s.at):
            if not new and abs(p[0] - x) + abs(p[1] - y) < .01: return i
        s.at.append((x, y)); return len(s.at) - 1
    def beam(s, points, EI, GJ, last=None):
        n = [s.node(*p) for p in points[:-1]] + [last if last is not None else s.node(*points[-1])]; s.mem += [(a, b, EI, GJ) for a, b in zip(n, n[1:])]
    def solve(s, F):
        n = 3 * len(s.at); K = np.eye(n) * 1e-3
        for a, b, EI, GJ in s.mem:
            (xa, ya), (xb, yb) = s.at[a], s.at[b]; l = abs(xb - xa) + abs(yb - ya); along = abs(yb - ya) < .01; r, q, sign = (2, 1, -1.) if along else (1, 2, 1.); sign *= np.sign(xb - xa + yb - ya)
            B = EI / l ** 3 * np.array([[12, 6 * l, -12, 6 * l], [6 * l, 4 * l * l, -6 * l, 2 * l * l], [-12, -6 * l, 12, -6 * l], [6 * l, 2 * l * l, -6 * l, 4 * l * l]]); T = np.diag([1, sign, 1, sign]); i = [3 * a, 3 * a + r, 3 * b, 3 * b + r]; K[np.ix_(i, i)] += T @ B @ T
            i = [3 * a + q, 3 * b + q]; K[np.ix_(i, i)] += GJ / l * np.array([[1, -1], [-1, 1]])
        for a, b in s.tie: i = [3 * a, 3 * b]; K[np.ix_(i, i)] += 1e8 * np.array([[1, -1], [-1, 1]])
        for a, d in s.fix: K[3 * a + d, 3 * a + d] += 1e9
        return np.linalg.solve(K, F)


def frame(tube_=TUBE, side=SIDE, bar=BAR, rear_tube=None, ties=None, reach=None):
    """The battery's frame. ties: section of two short pieces from the crossbar's middle to the rear tube, pinned there. reach: section of two pieces that lead the crossbar on to the axle hangers. Returns grid, nodes of the four legs' and four shoes' middles, kg over DEC-055."""
    g = Grid(); EI, GJ, m = tube(*tube_); ER, GR, mr = tube(*(rear_tube or tube_)); ES, GS, ms = tube(*side); EB, GB, mb = tube(*bar); inner = [(UNDER[1] + 40), (UNDER[2] - 40)] if ties else []
    g.beam([(FRONT_X, y) for y in sorted({*WEBS, *BEAMS, *LEGS})], EI, GJ); g.beam([(REAR_X, y) for y in sorted({*WEBS, *BEAMS, *inner})], ER, GR); g.beam([(BAR_X, y) for y in sorted({*BEAMS, *UNDER, *inner})], EB, GB)
    for y in BEAMS: end = g.node(REAR_X, y, new=True); g.beam([(FRONT_X, y), (2764., y), (BAR_X, y), (REAR_X, y)], ES, GS, last=end); g.tie.append((end, g.node(REAR_X, y)))          # four M10 at the rear tube: carry up and down, no bending
    for y in inner: e, h, mt = tube(*ties); end = g.node(REAR_X, y, new=True); g.beam([(BAR_X, y), (REAR_X, y)], e, h, last=end); g.tie.append((end, g.node(REAR_X, y)))
    if reach:
        e, h, mh = tube(*reach)
        for y, w in zip(BEAMS, WEBS): end = g.node(BAR_X, w); g.beam([(BAR_X, y), (BAR_X, w)], e, h); g.fix.append((end, 0))
    g.fix += [(g.node(x, y), 0) for x in (FRONT_X, REAR_X) for y in WEBS] + [(g.node(REAR_X, WEBS[0]), 2)]; legs = [(g.node(FRONT_X, y), g.node(LEG_X, y)) for y in LEGS]; shoes = [(g.node(BAR_X, y), g.node(SHOE_X, y)) for y in UNDER]; g.mem += [(a, b, EI * 50, GJ * 50) for a, b in legs + shoes]
    old = 1412 * 2 * tube(*TUBE)[2] + 2 * 988 * tube(*SIDE)[2] + 920 * tube(*BAR)[2]; kg = 1412 * (m + mr) + 2 * 988 * ms + 920 * mb - old + (2 * 157 * mt if ties else 0) + (2 * 209 * mh + 2.5 if reach else 0); return g, [b for _, b in legs], [b for _, b in shoes], kg


def give(f):
    """mm per N of the four legs and the four strips, 8 x 8."""
    g, legs, shoes, _ = f; at = [3 * i for i in legs + shoes]; F = np.zeros((3 * len(g.at), 8)); F[at, range(8)] = 1.; return g.solve(F)[at]


def guard(w, x, y, kN, lost=(), side=50.):
    """Stiffness and load of the elastic guard alone, condensed to four front sleeves, four shoes, four rear sleeves."""
    node, mem, sup, ys, xs, at, _ = model(w | {"more": [(REAR, q) for q in STRIPS]}); n = 3 * len(node); K = assemble(w, node, mem); F = np.zeros(n)
    for p, s in patch(w, ys, xs, at, x, y, side).items(): F[3 * p] += s * kN * 1000
    a = [3 * q for q in sup[:4] + sup[8:] + sup[4:8]]; b = np.setdiff1d(np.arange(n), a); X = np.linalg.solve(K[np.ix_(b, b)], np.c_[K[np.ix_(b, a)], F[b]]); return K[np.ix_(a, a)] - K[np.ix_(a, b)] @ X[:, :12], F[a] - K[np.ix_(a, b)] @ X[:, 12]


def push(D, S, f, short=(0., 0., 0., 0.), lost=()):
    """Loads between guard and frame, N, up is plus: legs (sleeves and bolts, both ways), shoes (push only), rear feet (a sleeve pushes after PLAY, a bolt pulls after TRAVEL); movement of legs and strips and of the guard, mm. D: give() of the frame."""
    foot = foot_spring(); K = np.pad(S, (0, 8)); K[12:, 12:] += np.linalg.inv(D); F = np.r_[f, np.zeros(8)]
    ties = [(i, i, SHOE_K, 0., 0) for i in range(4) if i not in lost] + [(4 + i, 4 + i, SHOE_K, short[i], 1) for i in range(4)] + [(8 + i, 4 + i, foot, PLAY, 1) for i in range(4)] + [(8 + i, 4 + i, foot, -TRAVEL, -1) for i in range(4)]; on, old = frozenset(range(8 - len(lost))), set()
    for _ in range(80):
        k, b = K.copy(), F.copy()
        for t in on: i, j, q, g, _ = ties[t]; j += 12; k[i, i] += q; k[j, j] += q; k[i, j] -= q; k[j, i] -= q; b[i] += q * g; b[j] -= q * g
        u = np.linalg.solve(k, b); air = [u[i] - u[12 + j] - g for i, j, _, g, _ in ties]; new = frozenset(t for t, q in enumerate(ties) if q[4] == 0 or q[4] * air[t] > 0)
        if new == on: break
        old.add(on); on = new if new not in old else on ^ {max(new ^ on, key=lambda t: abs(air[t]))}
    else: raise RuntimeError("contacts keep changing")
    N = np.zeros(12)
    for t in on: i, _, q, _, _ = ties[t]; N[i] += q * air[t]
    return N, u[12:], u[:12]


PLACES = [(x, y) for x in (60., 150., 250., 352., 450., 550., 620., 660., 684.) for y in (62., 121., 235., 311., 376., 463.)]          # a jack anywhere under one half of the guard; the other half mirrors it
FLOOR, MARGIN = 648.5, 3.          # underside of the fire floor; free on top of the worst rise, for build tolerance and the floor's own sag, ASSUMED
DROP, BAR_DROP, GUARD_DROP = 8., 12., 3.          # chosen: the whole frame with the batteries hangs 8 lower, crossbar and tops of the strips 12; the guard only 3, on sleeves 5 shorter, so that it stays over the 280 of step R4
FOOT, FOOT_YIELD = 8., 700.          # new: a plate with an M10 thread welded into the open lower end of each front leg, flush with its rim; before it the guard's sleeve pressed on the 6 mm cradle plate over a hollow
TOPS = {"front tube": 638., "straps over the legs": 642., "corner plates": 642., "side beams": 638., "crossbar": 646., "rear strips": 646., "battery, front lifting ears": 642.5, "battery, rear lifting ears": 642.5}          # dec-055.yaml
_guard = {}


def cached(w, p):
    if (w["t"], w.get("top"), p) not in _guard: _guard[w["t"], w.get("top"), p] = guard(w, *p, 1.)
    return _guard[w["t"], w.get("top"), p]


def rises(f, x, y, kN=45., w=V3, side=50.):
    """Rise in mm of everything under the fire floor for a push at x, y; and the loads."""
    g, legs, shoes, _ = f; D = give(f); S, q = cached(w, (x, y)) if side == 50. else guard(w, x, y, 1., side=side); N, u, own = push(D, S, q * kN); F = np.zeros(3 * len(g.at)); F[[3 * i for i in legs + shoes]] = N[:8] + np.r_[np.zeros(4), N[8:]]; v = g.solve(F); at = lambda n, dx=0.: v[3 * n] - dx * v[3 * n + 2]
    legs_, strips = u[:4], u[4:]; line = lambda X: max(a + (b - a) * (X - LEG_X) / (SHOE_X - LEG_X) for a, b in zip(legs_, strips))
    up = {"front tube": max(at(g.node(FRONT_X, y)) for y in LEGS), "straps over the legs": max(at(n, 37.5) for n in legs), "corner plates": max(at(g.node(2764., y)) for y in BEAMS), "side beams": max(at(g.node(x, y)) for x in (2764., BAR_X) for y in BEAMS), "crossbar": max(at(g.node(BAR_X, y)) for y in UNDER), "rear strips": max(strips), "battery, front lifting ears": line(2801.), "battery, rear lifting ears": line(3416.)}
    m = lambda V, X, a, b: max(abs(sum(p * ((b - Y) if y <= Y else (b - y)) * ((y - a) if y <= Y else (Y - a)) for Y, p in zip(X, V)) / (b - a)) for y in X); tubes = m(N[:4], LEGS, *WEBS) / (tube(*TUBE)[0] / E / 40) / 700; bar = m(N[4:8] + N[8:], UNDER, *BEAMS) / (tube(*BAR)[0] / E / 25) / 700
    return {k: float(q) for k, q in up.items()}, N, {"front tube": float(tubes), "crossbar": float(bar), "hang": float(max(strips - own[8:]))}


def worst(f, kN=45., w=V3):
    """Highest rise of each part over all places of a jack, with the place; the worst shares of strength and how far a rear sleeve hangs."""
    out, hard = {}, {}
    for p in PLACES:
        up, _, h = rises(f, *p, kN, w)
        for k, q in up.items(): out[k] = max(out.get(k, (-9., ())), (q, p))
        for k, q in h.items(): hard[k] = max(hard.get(k, (-9., ())), (q, p))
    return out, hard


def free(drop=0., bar=0.):
    """Air under the fire floor over each part when the frame hangs `drop` lower and crossbar and strips `bar` lower."""
    return {k: FLOOR - z + (bar if k in ("crossbar", "rear strips") else drop) for k, z in TOPS.items()}


WAYS = {"as drawn": {}, "bar 68 x 50 x 8": dict(bar=(68, 50, 8)), "two ties 50 x 50 x 4 from the bar's middle to the rear tube": dict(ties=(50, 50, 4)), "bar led on to the axle hangers": dict(reach=(68, 50, 5)), "ties and bar led on, all walls 6, bar 8": dict(ties=(50, 50, 6), reach=(68, 50, 8), tube_=(80, 80, 6), side=(40, 80, 6), bar=(68, 50, 8)),
        "all tubes, beams and the bar of solid steel": dict(tube_=(80, 80, None), side=(40, 80, None), bar=(68, 50, None))}


def lowered():
    """What changes in sim/floor-pack/dec-055.yaml, z only: the whole frame DROP lower, crossbar with gussets and the strips' tops BAR_DROP."""
    import yaml
    d = yaml.safe_load((Path(__file__).resolve().parents[1] / "floor-pack/dec-055.yaml").read_text(encoding="utf-8")); low = lambda z, a, b: [z[0] - a, z[1] - b]; out = {}
    for n, b in d["boxes"].items():
        if n.startswith("fire_floor"): continue
        c = {"z": low(b["z"], BAR_DROP if n.startswith("crossbar") else DROP, BAR_DROP if n.startswith(("crossbar", "rear_strip")) else DROP)}
        if n == "guard" or n.startswith(("hanger", "keep_free")): c["z"] = [b["z"][0] - GUARD_DROP + n.startswith("hanger_rear"), b["z"][1] - (GUARD_DROP if n == "guard" else DROP + n.startswith("hanger"))]          # every sleeve: 1 for a tab washer above; the rear ones: 1 of play below
        if "ribs_z" in b: c |= {"ribs_z": low(b["ribs_z"], DROP, BAR_DROP), "doubler": {**b["doubler"], "z": low(b["doubler"]["z"], DROP, DROP)}}
        out[n] = c
    r, o = d["rail_angles"], d["gas_outlets"]
    for i in range(1, 5): l = d["boxes"][f"front_leg_{i}"]; out[f"front_foot_{i}"] = {"x": [l["x"][0] + 4.5, l["x"][1] - 4.5], "y": [l["y"][0] + 4.5, l["y"][1] - 4.5], "z": [l["z"][0] - DROP, l["z"][0] - DROP + FOOT], "material": "steel 700", "thread": "M10 through its middle, for the stud of the front sleeve", "corners": "cut off 5 mm, clear of the round inside corners of the leg", "weld": "to the four walls from below, plate bevelled 6 mm, ground flush with the rim"}
    return {"boxes": out, "joints": {"front_leg_to_cross_tube": "as before, 8 lower: gussets z 550 to 630, straps over 630 to 634 and under 546 to 550", "side_beam_to_rear_tube": "four fitted bolts M10, class 8.8, shank 11 in sleeves and holes reamed to 11 H7, so that the joint has no play: 1 mm there would lift the crossbar 0.8", "hangers": "eight threaded sleeves of steel with yield 640 or more; sizes, washers and locks in guard_mg.yaml"}, "gas_outlets": {"z": o["z"] - DROP, "pipe_middle_x_z": [[o["pipe_middle_x_z"][0][0], o["z"] - DROP], *o["pipe_middle_x_z"][1:]]}, "rail_angles": {"tube_leg": {"z": low(r["tube_leg"]["z"], DROP, DROP)}, "shoe": {"z": low(r["shoe"]["z"], DROP, DROP)}, "tube_bolts": {"z": r["tube_bolts"]["z"] - DROP}}}


def merged():
    """dec-055.yaml with those changes."""
    import yaml
    d = yaml.safe_load((Path(__file__).resolve().parents[1] / "floor-pack/dec-055.yaml").read_text(encoding="utf-8")); c = lowered()
    for n, b in c["boxes"].items(): d["boxes"].setdefault(n, {}).update(b)
    d["gas_outlets"].update(c["gas_outlets"])
    for k, v in c["rail_angles"].items(): d["rail_angles"][k].update(v)
    return d


def joints(f):
    """Shares of strength of the frame's joints under a jack of 45 kN, the worst place of each. Bolts class 8.8 and the weld's 453 N/mm2 as in sim/floor-pack/pack_joints.py."""
    out = {}; put = lambda n, v: out.__setitem__(n, max(out.get(n, 0.), float(v))); weld = 510 / .9 / 1.25
    for p in PLACES:
        N = rises(f, *p)[1]; leg, bar = N[:4], N[4:8] + N[8:]; L = WEBS[1] - WEBS[0]; near = sum(q * (WEBS[1] - y) for q, y in zip(leg, LEGS)) / L; end = sum(q * (BEAMS[1] - y) for q, y in zip(bar, UNDER)) / (BEAMS[1] - BEAMS[0]); top = max(leg); pull = top * (LEG_X - 2664) / 84          # near and end: what reaches one end of the front tube and of the crossbar; pull: in the strap over a leg
        put("front tube's end on its two M12", near / 4 / 32400); put("the same on four M16 in the rail's web", near / 4 / 36900); put("side beam's four M10 at the rear tube", end * (BAR_X - FRONT_X) / (REAR_X - FRONT_X) / 4 / 22300); put("crossbar's end weld, on 40 mm of each side", 3 ** .5 * end / (2 * 40 * 4) / weld)
        put("strap over a front leg", pull / 75 / 4 / 355); put("the strap's weld", 3 ** .5 * pull / ((75 + 2 * 57) * 4) / weld); a, c = 33.5, 8.5 + 6; put("new foot in a front leg, bent until it yields, on a free rim", top * (1 - 2 * c / 3 / a) / (2 * np.pi * .9 * FOOT_YIELD * FOOT ** 2 / 4) / (1 - 10 / 67)); put("front sleeve of yield 640, 15 over its flats, M10 bore", top / (np.pi / 4 * 17 ** 2 - 14.7 - np.pi / 4 * 10 ** 2) / 640); put("cradle plate alone over the hollow, as drawn", top * (1 - 2 * 8.5 / 3 / a) / (2 * np.pi * 355 * 36 / 4))
    return out


def sags(w=V3):
    """How far the guard comes up against the cradles' bearers, which rise with the frame, mm: 45 kN anywhere but the free sides, and 31 there."""
    D = give(frame()); best = {}
    node, mem, sup, ys, xs, at, _ = model(w | {"more": [(REAR, q) for q in STRIPS]}); n = 3 * len(node); K = assemble(w, node, mem); a = [3 * v for v in sup[:4] + sup[8:] + sup[4:8]]; b = np.setdiff1d(np.arange(n), a); inv = np.linalg.inv(K[np.ix_(b, b)])
    for p in PLACES:
        kN = 31. if p[1] < 100 else 45.; S, q = cached(w, p); _, u, own = push(D, S, q * kN); F = np.zeros(n); U = np.zeros(n)
        for i, s in patch(w, ys, xs, at, *p).items(): F[3 * i] += s * kN * 1000
        U[a] = own; U[b] = inv @ (F[b] - K[np.ix_(b, a)] @ own); near = [(U[3 * i] - u[j] - (u[4 + j] - u[j]) * (x - 36.5) / 669.5) for i, (x, y) in enumerate(node) if 135 <= x <= 645 for j, m in enumerate((74.5, 363.5, 562.5, 851.5)) if abs(y - m) < 45]; k = "free side, 31 kN" if kN < 45 else "elsewhere, 45 kN"; best[k] = max(best.get(k, 0.), float(max(near)))
    return best


def table():
    out = ["jack of 45 kN anywhere under the guard, highest rise in mm (place in the guard)"]; f0 = None
    for n, k in WAYS.items(): f = frame(**k); f0 = f0 or f; w, h = worst(f); out.append(f"{n}, {f[3]:+.0f} kg: " + ", ".join(f"{a} {q[0]:.1f}" for a, q in w.items()) + f"; front tube {h['front tube'][0]:.2f} and crossbar {h['crossbar'][0]:.2f} of strength 700")
    w, h = worst(f0); mid, curb = rises(f0, 352., 463., side=80.)[0], rises(f0, 352., 235., 30., side=150.)[0]; a, b = free(), free(DROP, BAR_DROP); out.append(f"as drawn, part: worst rise at (x, y), at the painted place, curb with 30 kN | free as drawn | free with the frame {DROP:.0f} and the bar {BAR_DROP:.0f} lower, spare over the worst rise")
    out += [f"  {k}: {q[0]:.1f} at {q[1][0]:.0f}, {q[1][1]:.0f}; {mid[k]:.1f}; {curb[k]:.1f} | {a[k]:.1f} {'touches' if a[k] <= q[0] else 'free'} | {b[k]:.1f}, {b[k] - q[0]:.1f}" for k, q in w.items()]
    out.append(f"a rear sleeve hangs at most {h['hang'][0]:.1f} mm under its strip"); out.append("joints under the same jack, share of strength: " + ", ".join(f"{k} {v:.2f}" for k, v in joints(f0).items())); out.append(f"guard against the cradles' bearers, {14 + GUARD_DROP - DROP:.0f} mm free: " + ", ".join(f"{k} {v:.1f}" for k, v in sags().items())); return "\n".join(out) + "\n"


if __name__ == "__main__":
    import yaml
    T = table(); Path(__file__).with_name("frame_rise.txt").write_text(T, encoding="utf-8"); print(T)
    Path(__file__).with_name("lower_frame.yaml").write_text(f"# SPDX-License-Identifier: GPL-3.0-or-later\n# For CAD: the battery's frame {DROP:.0f} mm lower, crossbar and tops of the rear strips {BAR_DROP:.0f}, the guard {GUARD_DROP:.0f}, so that a jack under the guard leaves the fire floor alone. Written by frame_rise.py, design stage. Replaces the same keys of sim/floor-pack/dec-055.yaml, front_foot_1 to 4 are new; everything unnamed stays. The guard's own places: guard_mg.yaml.\n" + yaml.safe_dump(lowered(), sort_keys=False, default_flow_style=None, width=200), encoding="utf-8")
