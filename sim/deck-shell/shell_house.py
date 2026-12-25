# SPDX-License-Identifier: GPL-3.0-or-later
"""Shell model of the whole gooseneck body with its openings, standing on the steel neck and aluminium rails through glue lines and bolts.

Run:  python sim/deck-shell/shell_house.py [first | full] [mesh in mm]
Inputs: house.yaml. Solver and its checks: shell.py. Interior walls, glass and window frames give no help.
"""
import json, sys, time
from pathlib import Path
import numpy as np
import yaml
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent / "shell-joints")]
from heat import lines  # noqa: E402
from shell import AXES, Model, Panel, arm  # noqa: E402
C = yaml.safe_load((HERE / "house.yaml").read_text(encoding="utf-8")); G9 = 9.81; P = C["planes"]; F = C["frame"]; SK = C["skin"]; GL = C["glue"]


class New:                                # a value of bodies.yaml that takes the old one's place whole
    def __init__(self, v): self.v = v


def use(body):
    """Change the inputs in place to one of the trailers in bodies.yaml."""
    class Y(yaml.SafeLoader): pass
    Y.add_constructor("!replace", lambda l, n: New(l.construct_mapping(n, True) if isinstance(n, yaml.MappingNode) else l.construct_sequence(n, True)))
    def mix(a, b):
        for k, v in b.items():
            if isinstance(v, New): a[k] = v.v
            elif isinstance(v, dict) and isinstance(a.get(k), dict): mix(a[k], v)
            else: a[k] = v
    mix(C, yaml.load((HERE / "bodies.yaml").read_text(encoding="utf-8"), Y)[body]); ALL_GLUE[:] = [n for n in ALL_GLUE if RAISED() or n.startswith("rail")]


RAISED = lambda: "tongue" not in F        # has it a raised part over the truck?


def section(name, factor=1.0):
    s = C["sections"][name]; m = C["metals"][s["mat"]]; d = s["d"]
    if s["kind"] == "box": w = s.get("b", d); t = s["t"]; di, wi = d - 2 * t, w - 2 * t; A = d * w - di * wi; Is = (w * d ** 3 - wi * di ** 3) / 12; Iw = (d * w ** 3 - di * wi ** 3) / 12; J = 2 * t * (d - t) ** 2 * (w - t) ** 2 / (d + w - 2 * t); return dict(EA=m["E"] * A, EIs=m["E"] * Is * factor, EIw=m["E"] * Iw, GJ=m["G"] * J, A=A, Ws=2 * Is / d * factor, Ww=2 * Iw / w, tau=1 / (2 * (d - t) * (w - t) * t), fy=m["fy"], rho=m["rho"])
    if s["kind"] == "tube": di = d - 2 * s["t"]; A = np.pi / 4 * (d ** 2 - di ** 2); I = np.pi / 64 * (d ** 4 - di ** 4); return dict(EA=m["E"] * A, EIs=m["E"] * I, EIw=m["E"] * I, GJ=2 * m["G"] * I, A=A, Ws=2 * I / d, Ww=2 * I / d, tau=d / 4 / I, fy=m["fy"], rho=m["rho"])
    b, tf, tw = s["b"], s["tf"], s["tw"]; h = d - 2 * tf; A = 2 * b * tf + h * tw; Is = (b * d ** 3 - (b - tw) * h ** 3) / 12
    if s["kind"] == "beam": Iw = 2 * tf * b ** 3 / 12 + h * tw ** 3 / 12; e = b / 2
    else: c = (2 * b * tf * b / 2 + h * tw * tw / 2) / A; Iw = 2 * (tf * b ** 3 / 12 + b * tf * (b / 2 - c) ** 2) + h * tw ** 3 / 12 + h * tw * (c - tw / 2) ** 2; e = b - c
    J = (2 * b * tf ** 3 + h * tw ** 3) / 3; return dict(EA=m["E"] * A, EIs=m["E"] * Is * factor, EIw=m["E"] * Iw, GJ=m["G"] * J, A=A, Ws=2 * Is / d * factor, Ww=Iw / e, tau=max(tf, tw) / J, fy=m["fy"], rho=m["rho"])


def panel(kind, add=(0, 0), core=None):
    s = C["skins"][kind]; k = core or s["kind"]; q = Panel(s["t"][0] + add[0], s["t"][1] + add[1], s["core"], C["cores"][k]["G"], SK["E"], SK["nu"], SK["G"]); q.kind, q.core = kind, k; q.key = (*q.key, kind, k); return q


def openings():
    out = {}
    for n, (w, a, b, z0, z1) in C["openings"].items():
        x = (a + C["house_zero"], b + C["house_zero"]) if w != "rear" else (a + C["house_y0"], b + C["house_y0"]); z = (z0 + C["house_floor"], z1 + C["house_floor"]) if w != "roof" else (z0 + C["house_y0"], z1 + C["house_y0"]); out[n] = (w, *x, *z)
    return out


def wheel_box():
    """Cut-out over the wheels on each side: first and last place along the house, inner edge from the centre line, top."""
    w = C.get("wheel_box"); mid = float(np.mean(C["axles"]["x"])); return (mid - w["reach"], mid + w["reach"], -C["house_y0"] - w["inward"], C["house_floor"] + w["top"]) if w else None


def near(q, pool, gap): return min((abs(q - p) for p in pool), default=1e9) < gap


def no_strips(O, wb, gap=15.):
    """Edges of openings that fall within 'gap' mm of another edge, on whatever wall, take that edge's place, so that no strip of cells thinner than that runs round the house. False stress was found in such strips on 2026-12-25."""
    X, Y, Z = [P["nose"], P["step_x"], P["front"], P["rear"], *(wb[:2] if wb else ())], [s * q for s in (-1, 1) for q in (P["side"], shared_y(), F["rail"]["y"], *((wb[2],) if wb else ()))], [P["floor"], P["wall_foot"], P["deck"], P["roof"], *((wb[3],) if wb else ())]
    def snap(q, pool):
        best = min(pool, key=lambda p: abs(q - p))
        if abs(q - best) < gap: return best
        pool.append(q); return q
    return {n: (w, *(snap(q, Y if w == "rear" else X) for q in v[:2]), *(snap(q, Y if w == "roof" else Z) for q in v[2:])) for n, (w, *v) in O.items()}


def shared_y():
    """Neck and rail so close to one line lengthwise that the panels get one line of nodes for both; the beams keep their own place."""
    return F["rail"]["y"] if abs(F["neck"]["y"] - F["rail"]["y"]) < 25 else F["neck"]["y"]


def bent(x0, z0, r, a, b, n=3): return [(x0 + r * np.cos(np.radians(q)), z0 + r * np.sin(np.radians(q))) for q in np.linspace(a, b, n + 1)]


def tongue_y(x): t = F["tongue"]; return float(np.interp(x, t["x"], t["y"]))


def build(h=80, glue=1.0, bolts=True, fail=(), extra=None, core=None, shell=True, holes=True, legs=None, tied=(), tied_sides=(-1, 1), slots=False, along=0):
    """glue: stiffness of the elastic strips, 1 as chosen, 0 none. fail: names of glue lines that have let go. extra(kind, s, t) and core(kind, s, t): thicker skins and other foam by place. legs: None on the road, or the legs that touch the ground."""
    m = Model(); O = no_strips(openings(), wheel_box()) if holes else {}; yn, yr, zb = F["neck"]["y"], F["rail"]["y"], F["neck"]["z"]; zr = F["rail"]["z"]; ax = C["axles"]; bx = C["bolts"]; ys = shared_y(); path = F.get("path")
    ox = [q for w, a, b, *_ in O.values() if w != "rear" for q in (a, b)]; up = RAISED(); steps = lambda i: [(O[n][i] + O[n][i + 1]) / 2 + k * (O[n][i + 1] - O[n][i]) / 2 for n in C.get("round_holes", ()) if n in O for k in (-.92, -.71, -.38, .38, .71, .92)]      # a round hole as a stair of small rectangles; side walls only
    wb = wheel_box() if holes else None; over = lambda s: wb and wb[0] < s < wb[1]
    mx = [P["nose"], P["step_x"], P["front"], P["rear"], *(wb[:2] if wb else ()), *ox]; mx += [q for q in steps(1) if not near(q, mx, 12)]; mx += [q for q in (C["slots"]["rail_x"] if slots else []) if not near(q, mx, 25)]          # bolts go to the nearest line
    X = lines(mx, h, fine=h); Y = lines([-P["side"], P["side"], -ys, ys, -yr, yr, *((-wb[2], wb[2]) if wb else ()), *[q for w, a, b, c, d in O.values() for q in ((a, b) if w == "rear" else (c, d) if w == "roof" else ())]], h, fine=h)
    Z = lines([P["floor"], P["wall_foot"], P["deck"], P["roof"], *((wb[3],) if wb else ()), *[q for w, a, b, c, d in O.values() if w != "roof" for q in (c, d)], *steps(3)], h, fine=h)
    for n, L in (("x", X), ("y", Y), ("z", Z)):
        thin = np.diff(L).min()
        if thin < 10: raise ValueError(f"a strip of cells only {thin:.1f} mm wide along {n} at {L[np.diff(L).argmin()]:.0f}: false stress")
    ex = extra or (lambda *a: (0, 0)); cr = core or (lambda *a: None); rnd = C.get("round_holes", ()); inside = lambda n, q, s, t: q[1] < s < q[2] and q[3] < t < q[4] and (n not in rnd or np.hypot((s - (q[1] + q[2]) / 2) / (q[2] - q[1]), (t - (q[3] + q[4]) / 2) / (q[4] - q[3])) < .5); hole = lambda w, s, t: any(q[0] == w and inside(n, q, s, t) for n, q in O.items())
    sub = lambda L, a, b: L[(L >= a - .01) & (L <= b + .01)]
    if shell:
        m.panel("xy", P["roof"], X, Y, lambda s, t: None if hole("roof", s, t) else panel("roof", ex("roof", s, t), cr("roof", s, t)), "roof")
        m.panel("xy", P["floor"], sub(X, P["front"], P["rear"]), Y, lambda s, t: None if over(s) and abs(t) > wb[2] else panel("floor", ex("floor", s, t), cr("floor", s, t)), "floor")
        if wb:                            # thin box over the wheels: inner side, lid, two ends
            thin = panel("cover"); xb, zb_ = sub(X, *wb[:2]), sub(Z, P["floor"], wb[3])
            for sg in (-1, 1):
                yb = sub(Y, *sorted((sg * wb[2], sg * P["side"]))); m.panel("xz", sg * wb[2], xb, zb_, lambda s, t: thin, "wheel box"); m.panel("xy", wb[3], xb, yb, lambda s, t: thin, "wheel box")
                for x in wb[:2]: m.panel("yz", x, yb, zb_, lambda s, t: thin, "wheel box")
        if up: m.panel("xy", P["deck"], sub(X, P["nose"], P["front"]), Y, lambda s, t: panel("deck", ex("deck", s, t), cr("deck", s, t)), "deck")
        for w, y in (("sun", -P["side"]), ("far", P["side"])):
            m.panel("xz", y, X, Z, lambda s, t: None if hole(w, s, t) or (s < P["step_x"] and t < P["wall_foot"]) or (over(s) and t < wb[3]) else panel("wall", ex(w, s, t), cr(w, s, t)), w)
        if up: m.panel("yz", P["nose"], Y, sub(Z, P["wall_foot"], P["roof"]), lambda s, t: panel("wall", ex("nose", s, t), cr("nose", s, t)), "nose")
        m.panel("yz", P["front"], Y, sub(Z, P["floor"], P["deck"]), lambda s, t: panel("wall", ex("front", s, t), cr("front", s, t)), "front")
        m.panel("yz", P["rear"], Y, Z, lambda s, t: None if hole("rear", s, t) else panel("wall", ex("rear", s, t), cr("rear", s, t)), "rear")
    m.nshell = len(m.xyz); m.contact = []; keep = {}; fz = np.array([0, 0, 1.]); co = F["corner"]
    def run(pts, sec, up, name, tag="steel", plates=(), plated=None):
        ns = [m.node(p, tag) for p in pts]
        for a, b in zip(ns, ns[1:]):
            mid = (m.xyz[a] + m.xyz[b]) / 2; near = name in ("neck", "riser") and not path and np.linalg.norm(mid - [F["riser"]["x"], mid[1], zb]) < co["reach"]; m.beam(a, b, section(plated if any(c < mid[0] < d for c, d in plates) else sec, co["factor"] if near else 1), up, name + (" corner" if near else ""))
        return ns
    merge = lambda *a: np.unique(np.round(np.concatenate([np.atleast_1d(q) for q in a]), 2))
    foot = F["foot_brace_z"]
    for sg in (-1, 1):
        if path:                          # frame version 1: neck, two bent corner pieces, riser clear of the front wall, overlap beside the rail
            for name, sec, *way in path:
                pts = []
                for q in way: pts += bent(*q["round"]) if isinstance(q, dict) else [tuple(q)]
                fine = []
                pts = [p for i, p in enumerate(pts) if not i or np.hypot(p[0] - pts[i - 1][0], p[1] - pts[i - 1][1]) > 1]
                for a, b in zip(pts, pts[1:]): fine += [a] + ([(x, a[1]) for x in merge(sub(X, a[0], b[0]), [q[0] for q in F["neck_cross"] if len(q) < 3], F["lap"]["bolts"]) if a[0] + 1 < x < b[0] - 1] if abs(a[1] - b[1]) < 1e-6 else [])
                run([(x, sg * yn, z) for x, z in fine + [pts[-1]]], sec, fz if abs(pts[0][1] - pts[-1][1]) < 1 else (1, 0, 1), name)
        elif up:
            xn = merge(sub(X, *F["neck"]["x"]), F["neck"]["x"], [q[0] for q in F["neck_cross"]]); run([(x, sg * yn, zb) for x in xn], "neck", fz, "neck")
            zz = merge(sub(Z, zr, zb), F["riser"]["z"], foot); run([(F["riser"]["x"], sg * yn, z) for z in zz], "neck", (1, 0, 0), "riser")
            xl = merge(sub(X, *F["lap"]["x"]), F["lap"]["x"], F["lap"]["bolts"]); run([(x, sg * yn, zr) for x in xl], "lap", fz, "lap")
        else:
            t = F["tongue"]; m.tongue = getattr(m, "tongue", {}); xt = merge(sub(X, *t["x"]), t["x"], F["cross"][0], 1000, 1600); xt = xt[xt <= t["x"][1]]; run([(x, sg * tongue_y(x), zr) for x in xt], "C12", fz, "tongue leg")
        xr = merge(sub(X, F["rail"]["x"][0], F["rail"]["x"][1]), F["rail"]["x"], F["cross"], [q[0] for q in F.get("cross_tubes", ())], ax["x"], F["lap"]["bolts"] if up else F["tongue"]["x"][1], C["legs"]["front"][0], C["legs"]["rear"][0], *([*C["mass"]["battery"]["x"], sum(C["mass"]["battery"]["x"]) / 2] if C["mass"].get("battery", {}).get("x") else [])); run([(x, sg * yr, zr) for x in xr], "C12", fz, "rail", plates=F.get("rail_plates", ()), plated="C12 plated")
        for x in F["lap"]["bolts"] if up else ():
            for dz in (-80, 80): m.spring(m.node((x, sg * yn, zr), "steel"), (0, sg * (yr - yn) / 2, dz), m.node((x, sg * yr, zr), "steel"), (0, sg * (yn - yr) / 2, dz), (2e5, 2e5, 2e5), "lap bolts")
    for x, s, *z in F["neck_cross"] if up else (): run([(x, y, z[0] if z else zb) for y in (-yn, -yn / 2, 0, yn / 2, yn)], s, fz, "pin beam" if s == "pin" else "neck cross-members")
    for i, x in enumerate(F["cross"]): run([(x, y, zr) for y in ((-yr, -yr / 2, 0, yr / 2, yr) if up or i else (-yr, -tongue_y(x), 0, tongue_y(x), yr))], "C5", fz, "cross-members")
    for x, s in F.get("cross_tubes", ()): run([(x, y, zr) for y in (-yr, -yr / 2, 0, yr / 2, yr)], s, fz, "battery cross tubes")
    if not up: t = F["tongue"]; run([(t["x"][0], y, zr) for y in (-t["y"][0], 0, t["y"][0])], "pin", fz, "coupler")
    if up: run([(F["riser"]["x"], y, foot) for y in (-yn, 0, yn)], "light", fz, "foot brace") if not path else run([(F["foot_tube"][0], y, F["foot_tube"][1]) for y in (-yn, 0, yn)], "foot", fz, "foot brace")
    for sg in (-1, 1) if up and not path else (): a, b = m.node((F["riser"]["x"], sg * yn, foot), "steel"), m.node((F["riser"]["x"], sg * yn, zr), "steel"); m.beam(a, b, section("neck"), (1, 0, 0), "riser") if foot < zr else None
    for x in ax["x"]:                    # axle tube on its hangers; only for the road
        run([(x, y, ax["z"]) for y in (-ax["wheel_y"], -yr, 0, yr, ax["wheel_y"])], "axle", fz, "axle", "axle")
        for sg in (-1, 1):
            for dx in (-60, 60): m.spring(m.node((x, sg * yr, ax["z"]), "axle"), (dx, 0, 0), m.node((x, sg * yr, zr), "steel"), (dx, 0, ax["z"] - zr), (2e4, 2e4, 2e4), "hanger")
    near_rail = lambda x, sg: min((i for k, i in m.index.items() if k[0] == "steel" and abs(k[2] - sg * yr) < 1 and abs(k[3] - zr) < 1), key=lambda i: abs(m.xyz[i][0] - x))
    pin = m.pin = m.node((0, 0, zb) if up else (F["tongue"]["x"][0], 0, zr), "steel"); m.ball = (0, 0, C["ball_z"] - zb) if up else (-F["tongue"]["x"][0], 0, C["ball_z"] - zr)
    if legs is None:
        m.hold(pin, m.ball, (1e5, 1e5, 1e5), name="pin")
        for i, x in enumerate(ax["x"]):
            for sg in (-1, 1): m.hold(m.node((x, sg * ax["wheel_y"], ax["z"]), "axle"), (0, 0, -ax["z"]), (0, ax["side_k"], ax["wheel_k"]), name=f"wheel {'front' if i == 0 else 'rear'} {'sun' if sg < 0 else 'far'}")
    else:
        st = C["straps"]; ang = np.radians(st["angle"])
        for x in tied:                    # straps to ground anchors, at the rails, only for the storm: a link that slopes outward to the anchor
            for sg in tied_sides:
                i = near_rail(x, sg); top = m.xyz[i]; out_ = zr / np.tan(ang); L = zr / np.sin(ang); turn = np.pi / 2 * along; foot_ = m.node((top[0] + out_ * np.sin(turn), sg * (yr + out_ * np.cos(turn)), 0), "anchor"); m.beam(i, foot_, dict(EA=st["k"] * L, EIs=1e4, EIw=1e4, GJ=1e4, A=1., Ws=1e9, Ww=1e9, tau=0., fy=1e9, rho=0.), (1, 0, 0), f"strap {x:.0f} {'sun' if sg < 0 else 'far'}"); m.hold(foot_, (0, 0, 0), (1e6, 1e6, 1e6), name=f"anchor {x:.0f} {'sun' if sg < 0 else 'far'}")
                for r_ in ((100, 0, 0), (0, 100, 0)): m.hold(foot_, r_, (0, 0, 1e2), name="tiny")
        for n in legs: a, b = n.split(); m.hold(m.node((C["legs"][a][0], (-1 if b == "sun" else 1) * yr, zr), "steel"), (0, 0, -zr), (5, 5, 2e4) if tied else (500, 500, 2e4), name=n)      # in a storm the straps, not the feet, are counted to stop sliding
        for x in ax["x"]: m.hold(m.node((x, 0, ax["z"]), "axle"), (0, 0, 0), (0, 1e-2, 1e-2), name="hanging axle")
    if shell:                             # glue lines: every shell node over a beam, with its share of the length
        w, t = GL["width"], GL["thick"]; ks, kp = GL["G"] * w / t * glue, GL["press"] * w / t * glue
        def line(coords, shell_node, beam_node, r1, r2, normal, name):
            for i, q in enumerate(coords):
                L = ((coords[min(i + 1, len(coords) - 1)] - coords[max(i - 1, 0)]) / 2); k = np.full(3, ks * L); k[normal] = kp * L
                if name in fail: k = np.zeros(3); k[normal] = kp * L          # the parts still press on each other, but do not hold in shear or pull
                if glue: m.contact += [len(m.sp)] if name in fail else []; m.spring(m.node(shell_node(q)), r1, m.node(beam_node(q), "steel"), r2, k, name); keep.setdefault(name, []).append((q, L))
        for sg, side in ((-1, "sun"), (1, "far")):
            dk = C["skins"]["deck"]["core"] / 2 + 1.2; fk = C["skins"]["floor"]["core"] / 2 + 2; wk = C["skins"]["wall"]["core"] / 2 + 1
            if up: line(sub(X, P["nose"], F["neck"]["x"][1]), lambda q: (q, sg * ys, P["deck"]), lambda q: (q, sg * yn, zb), (0, 0, -dk), (0, sg * (ys - yn), 103.5), 2, f"neck to deck, {side}")
            if up and not path: line(sub(Z, P["floor"], zb), lambda q: (P["front"], sg * yn, q), lambda q: (F["riser"]["x"], sg * yn, q), (-wk, 0, 0), (103.5, 0, 0), 0, f"riser to front wall, {side}")
            line(sub(X, P["front"], P["rear"]), lambda q: (q, sg * yr, P["floor"]), lambda q: (q, sg * yr, zr), (0, 0, -fk), (0, 0, 152.5), 2, f"rail to floor, {side}")
            if bolts:
                xs = [q for q in sub(X, P["front"], P["rear"]) if abs(q - bx["x"]) <= max(bx["reach"], h / 2 + 1)]
                for q in xs: m.spring(m.node((q, sg * yr, P["floor"])), (0, 0, -fk), m.node((q, sg * yr, zr), "steel"), (0, 0, 152.5), np.full(3, bx["count"] * bx["k"] / len(xs)), f"bolts, {side}")
            if slots:                     # bolts in holes slotted lengthwise: they hold sideways, up and down, and let the metal shrink
                sb = C["slots"]; bk = C["end_bracket"]; zz = [z for z in sub(Z, P["floor"], P["floor"] + bk["height"])]
                for z in zz: m.spring(m.node((P["rear"], sg * yr, z)), (wk, 0, 0), m.node((P["rear"], sg * yr, zr), "steel"), (wk, 0, z - zr), (0, bk["bolts"] * bx["k"] / len(zz), bk["bolts"] * bx["k"] / len(zz)), f"slotted, bracket 0, {side}")
                for x0, dy, zs, zb_, r1, r2, top in [(x, yr, P["floor"], zr, -fk, 152.5, "rail") for x in sb["rail_x"]] + [(x, yn, P["deck"], zb, -dk, 103.5, "neck") for x in sb["neck_x"]]:
                    ok = sub(X, P["front"], P["rear"]) if top == "rail" else sub(X, P["nose"], F["neck"]["x"][1]); q = ok[np.argmin(abs(ok - x0))]; k = sb[top + "_count"][sb[top + "_x"].index(x0)] * bx["k"]; m.spring(m.node((q, sg * (ys if top == "neck" else dy), zs)), (0, 0, r1), m.node((q, sg * dy, zb_), "steel"), (0, sg * (ys - yn) if top == "neck" else 0, r2), (0, k, k), f"slotted, {top} {x0}, {side}")
    for i in range(len(m.xyz)): m.ground.append((i, (0, 0, 0), np.full(3, 1e-6), np.zeros(3), "tiny"))
    m.lengths = {n: dict(v) for n, v in keep.items()}; m.O = O; m.h = h; m.fail = set(fail); m.X, m.Y, m.Z = X, Y, Z; m.hasshell = shell; return m.assemble()


def masses(m, share=None):
    """List of (node, kg, arm). The rest of the weight lies on the lower floor, sloping along the house so that the pin gets its share."""
    share = share or C["road"]["hitch_share"][1]; M = C["mass"]; L = []; area = {}
    if m.hasshell:
        for name, plane, n, a, b, q in m.el: area.setdefault(name, []).append((n, a * b / 1e6))
        for name, v in area.items():
            tot = sum(a for _, a in v); more = {"roof": M["roof_things"], "deck": M["deck_things"], "front": M["front_wall_things"], "rear": M.get("rear_wall_things", 0)}.get(name, 0) / tot
            for n, a in v: L += [(i, (M["shell_per_m2"] + more) * a / 4, (0, 0, 0)) for i in n]
        if m.O:                           # the power bay on the rim of its hatch
            b = M["power_bay"]; rim = edges(m)[list(m.O).index("power bay")][1]; c = np.array([sum(m.O["power bay"][1:3]) / 2, P["side"] - b["inward"], C["house_floor"] + b["above_floor"]]); L += [(i, b["kg"] / len(rim), tuple(c - m.xyz[i])) for i in rim]
        for (f, w), nm in zip(edges(m), m.O): L += [(i, (10 if nm == "power bay" else M["windows_per_m2"]) * k, (0, 0, 0)) for i, k in w.items()]
    for n1, n2, s, _, name in m.bm:
        if name != "axle": kg = s["A"] * s["rho"] * 1e-9 * np.linalg.norm(m.xyz[n1] - m.xyz[n2]); L += [(n1, kg / 2, (0, 0, 0)), (n2, kg / 2, (0, 0, 0))]
    if M.get("battery"):                  # box with its group, hung on both rails
        b = M["battery"]; at = lambda x: [i for i, p in enumerate(m.xyz) if i >= m.nshell and abs(abs(p[1]) - F["rail"]["y"]) < 1 and abs(p[2] - F["rail"]["z"]) < 1 and abs(p[0] - x) < 1]
        if "hung_at" in b: x1, x2 = b["hung_at"]; back = (b["middle"] - x1) / (x2 - x1); L += [(i, b["kg"] * k / 2, (0, 0, b["middle_z"] - F["rail"]["z"])) for x, k in ((x1, 1 - back), (x2, back)) for i in at(x)]      # on its two cross tubes
        else: on = [i for i, p in enumerate(m.xyz) if i >= m.nshell and abs(abs(p[1]) - F["rail"]["y"]) < 1 and abs(p[2] - F["rail"]["z"]) < 1 and b["x"][0] <= p[0] <= b["x"][1]]; L += [(i, b["kg"] / len(on), (0, 0, 0)) for i in on]
    kg = sum(q[1] for q in L); mx = sum(q[1] * (m.xyz[q[0]][0] + q[2][0]) for q in L); xa = np.mean(C["axles"]["x"]); need = M["total"] - M["running"] - kg; want = share * M["total"] * xa          # moment about the axles
    fl = [(n, a * b) for name, _, n, a, b, _ in m.el if name == "floor"] if m.hasshell else []
    if not fl: fl = [((a, b), 1.0) for a, b, _, _, nm in m.bm if nm == "rail"]
    A = sum(a for _, a in fl); xm = np.array([np.mean([m.xyz[i][0] for i in n]) for n, _ in fl]); ar = np.array([a for _, a in fl]); have = kg * xa - mx; x0 = (ar * xm).sum() / A; v = (ar * (xm - x0) ** 2).sum()
    slope = ((need * xa - (want - have)) - need * x0) / v
    if M["total"] <= C["straps"]["light"]: d = xm - x0; slope = min(max(slope, -need / A / d.max()), need / A / -d.min())      # so little lies on the floor of the lightest house that it cannot keep the full house's balance; then the pin's share changes
    q = need / A + slope * (xm - x0); assert (q > -1e-9).all(), f"load would have to pull up: {q.min()}"
    for (n, a), d in zip(fl, q): L += [(i, d * a / len(n), (0, 0, M["contents_above_floor"] if m.hasshell else 800)) for i in n]
    return L


def edges(m):
    """Glass gives its wind and weight to the nodes round its opening: [(facing, {node: share of area in m2})]."""
    out = []; X = np.array(m.xyz[:m.nshell])
    for w, a, b, c, d in m.O.values():
        s, t, on = {"sun": (0, 2, abs(X[:, 1] + P["side"]) < 1), "far": (0, 2, abs(X[:, 1] - P["side"]) < 1), "rear": (1, 2, abs(X[:, 0] - P["rear"]) < 1), "roof": (0, 1, abs(X[:, 2] - P["roof"]) < 1)}[w]; S, T = X[:, s], X[:, t]
        rim = on & (S > a - 1) & (S < b + 1) & (T > c - 1) & (T < d + 1) & ((abs(S - a) < 1) | (abs(S - b) < 1) | (abs(T - c) < 1) | (abs(T - d) < 1)); n = np.where(rim)[0]; out.append((w, {int(i): (b - a) * (d - c) / 1e6 / len(n) for i in n}))
    return out


def inertia(m, L, a):
    f = np.zeros(6 * len(m.xyz))
    for n, kg, r in L: m.push(f, n, kg * np.asarray(a, float), r)
    return f


def pressure(m, p):
    """p: {panel: N/mm2 along the outward direction}."""
    f = np.zeros(6 * len(m.xyz)); out = {"sun": (0, -1, 0), "far": (0, 1, 0), "nose": (-1, 0, 0), "rear": (1, 0, 0), "roof": (0, 0, 1), "deck": (0, 0, -1), "floor": (0, 0, -1), "front": (-1, 0, 0)}
    for name, _, n, a, b, _ in m.el:
        if name in p:
            for i in n: f[6 * i:6 * i + 3] += p[name] * a * b / 4 * np.array(out[name], float)
    for w, k in edges(m):
        if w in p:
            for i, a in k.items(): f[6 * i:6 * i + 3] += p[w] * a * 1e6 * np.array(out[w], float)
    return f


def at_wheels(m, F):
    f = np.zeros(6 * len(m.xyz))
    for n, r, k, _, name in m.ground:
        if name.startswith("wheel"): m.push(f, n, np.asarray(F, float) / 4, r)
    return f


def cases(m, share=None):
    L = masses(m, share); w = sum(q[1] for q in L); g = lambda x=0, y=0, z=0: inertia(m, L, np.array([x, y, z]) * G9); W = C["mass"]["total"] * G9; wd = C["wind"]; one = g(z=-1)
    out = {"3 g on the road": (3 * one, None), "0.5 g sideways": (one + g(y=.5), None), "0.5 g sideways and braking 0.4 g": (one + g(x=-.4, y=.5) + at_wheels(m, (.4 * w * G9, 0, 0)), None), "braking 0.8 g": (one + g(x=-.8) + at_wheels(m, (.8 * w * G9, 0, 0)), None),
           "house brakes dead, 0.5 g": (one + g(x=-.5), None), "one wheel 100 mm up": (one, {"wheel front sun": (0, 0, 100)}), "1 g": (one, None), "thrown up, 1 g net": (-one, None)}
    if C["road"].get("saf08"): out["0.5 g rearward"] = (one + g(x=.5), None); out["all of SAF-08 at 60%"] = (.6 * (3 * one + g(x=-.8, y=.5) + at_wheels(m, (.8 * w * G9, 0, 0))), None)      # SAF-08 as settled on 2026-12-25
    if m.hasshell: out["headwind with a gust"] = (one + pressure(m, {"nose": -wd["headwind"], "front": -wd["headwind"], "sun": wd["headwind"], "far": wd["headwind"], "roof": wd["headwind"]}), None)
    return out, L


def parked(m, share=None):
    L = masses(m, share); one = inertia(m, L, (0, 0, -G9)); wd = C["wind"]; end = "nose" if RAISED() else "front"; out = {"parked": (one, None)}; pin = np.zeros_like(one); m.push(pin, m.pin, (0, 0, -400 * G9)); out["four people over the pin"] = (one + pin, None)
    if m.hasshell:
        s = wd["storm"]; q = wd["storm_suction"]; out["storm on the sun side"] = (one + pressure(m, {"sun": -.6 * s, "far": .4 * s, end: .5 * q, "rear": .5 * q, "roof": wd["storm_roof"]}), None); out["storm on the far side"] = (one + pressure(m, {"sun": .4 * s, "far": -.6 * s, end: .5 * q, "rear": .5 * q, "roof": wd["storm_roof"]}), None); out["storm on the rear"] = (one + pressure(m, {"rear": -.6 * s, end: .4 * s, "sun": q, "far": q, "roof": wd["storm_roof"]}), None); out["storm on the front"] = (one + pressure(m, {"nose": -.6 * s, "front": -.6 * s, "rear": .4 * s, "sun": q, "far": q, "roof": wd["storm_roof"]}), None)
    return out, L


def judge(m, u, patch=80.0):
    """Lowest safety of every part, on stresses averaged over about 'patch' mm so that a finer mesh does not chase sharp corners."""
    R = {}; S = m.forces(u) if m.hasshell else np.zeros((0, 14)); cen = np.array([np.mean([m.xyz[i] for i in n], 0) for _, _, n, *_ in m.el]) if m.hasshell else None; names = np.array([e[0] for e in m.el])
    if m.hasshell:                       # the step's inside corner is judged on its own
        for w, a, b, c, d in m.O.values():
            lab = next(k for k, v in m.O.items() if v == (w, a, b, c, d)); q = cen[:, 1] if w == "rear" else cen[:, 0]; z = cen[:, 1] if w == "roof" else cen[:, 2]; ring = (np.array([e[0] for e in m.el]) == w) & (q > a - 200) & (q < b + 200) & (z > c - 200) & (z < d + 200); names = np.where(ring, f"{w}, round {lab}"[:44], names.astype("U44"))
        near = np.isin(names, ["sun", "far"]) & RAISED() & (np.hypot(cen[:, 0] - P["step_x"], cen[:, 2] - P["wall_foot"]) < 450); names = np.where(near, np.char.add(names.astype("U44"), ", step corner"), names)
    for name in dict.fromkeys(names):
        ix = np.where(names == name)[0]; Q = S[ix].copy(); c = cen[ix]; ar = np.array([m.el[i][3] * m.el[i][4] for i in ix])
        if m.h < patch * .8:
            from scipy.spatial import cKDTree
            tr = cKDTree(c); Q = np.array([np.average(S[ix[k]], axis=0, weights=ar[k]) for k in tr.query_ball_point(c, patch * .6)])
        el = [m.el[i][5] for i in ix]; cor = [C["cores"][q.core] for q in el]; worst = np.zeros(len(ix))
        for o in (0, 3):
            a, b, t = Q[:, o], Q[:, o + 1], Q[:, o + 2]; worst = np.maximum(worst, np.sqrt((a * a - a * b + b * b) / SK["pull"] ** 2 + t * t / SK["shear"] ** 2)); press = -((a + b) / 2 - np.hypot((a - b) / 2, t)); wr = np.array([.5 * (SK["E"] * k["E"] * k["G"]) ** (1 / 3) for k in cor]); pr = np.clip(press / wr, 1e-9, None); i = pr.argmax()
            if 1 / pr[i] < R.get((name, "skin wrinkles"), (99,))[0]: R[name, "skin wrinkles"] = (1 / pr[i], c[i].round().tolist(), press[i])
        i = worst.argmax(); R[name, "skin breaks"] = (1 / max(worst[i], 1e-9), c[i].round().tolist(), Q[i, :6].round(1).tolist()); v = np.hypot(Q[:, 6], Q[:, 7]) / np.array([k["tau"] for k in cor]); i = v.argmax(); R[name, "core shears"] = (1 / max(v[i], 1e-9), c[i].round().tolist(), np.hypot(Q[i, 6], Q[i, 7]))
    for name, n1, n2, q in m.beams(u):
        s = next(b[2] for b in m.bm if b[0] == n1 and b[1] == n2 and b[4] == name)
        for o, n in ((0, n1), (6, n2)):
            st = abs(q[o]) / s["A"] + abs(q[o + 4]) / s["Ws"] + abs(q[o + 5]) / s["Ww"]; st = np.sqrt(st ** 2 + 3 * (q[o + 3] * s["tau"]) ** 2)      # with plain twist; warping of open sections is not counted
            if s["fy"] / max(st, 1e-9) < R.get((name, "metal yields"), (99,))[0]: R[name, "metal yields"] = (s["fy"] / st, m.xyz[n].round().tolist(), st, [round(q[o + k] / 1e6, 2) for k in (3, 4, 5)])
    lim = GL["lap"] * GL["use"]
    for name, n, f in m.slips(u):
        if name in m.lengths and name not in m.fail:
            nrm = 0 if "riser" in name else 2; x = m.xyz[n]; L = m.lengths[name][x[2] if nrm == 0 else x[0]]; t = np.sqrt(sum(f[i] ** 2 for i in range(3) if i != nrm) + min(0, 0) ) / L / GL["width"]; pull = max(0., f[nrm] * (1 if nrm == 0 else 1)) / L / GL["width"]; e = np.hypot(t, pull)
            if lim / max(e, 1e-9) < R.get((name, "glue"), (99,))[0]: R[name, "glue"] = (lim / e, x.round().tolist(), t, pull)
    b = {}
    for name, n, f in m.slips(u):
        if name.startswith(("bolts", "slotted")): b.setdefault(name, []).append(f)
    for n, v in b.items():               # the worst node of the group, so that opposite forces do not cancel
        cnt = (C["bolts"]["count"] if n[0] == "b" else C["end_bracket"]["bolts"] if "bracket" in n else C["slots"][n.split()[1] + "_count"][C["slots"][n.split()[1] + "_x"].index(int(n.split()[2].strip(",")))]) / len(v); v = max((np.array([f[0], f[1], f[2] if "bracket" in n else max(f[2], 0)]) / cnt / 1000 for f in v), key=np.linalg.norm); R[n, "kN each"] = (3.0 / max(np.linalg.norm(v), 1e-9), v.round(2).tolist())
    return R


def touch(m, f, lift):
    """Answer with failed glue lines that press but do not pull: open the ones in tension, close them again if they overlap."""
    nrm = {i: 0 if m.sp[i][5].startswith("riser") else 2 for i in m.contact}; full = {i: m.sp[i][4][nrm[i]] or m.full[i] for i in m.contact}; m.full = full; shut = {i: True for i in m.contact}
    for _ in range(12):
        want = {i: full[i] if shut[i] else 0. for i in m.contact}; m.change({i: [v if a == nrm[i] else k for a, k in enumerate(m.sp[i][4])] for i, v in want.items() if m.sp[i][4][nrm[i]] != v}); u = m.solve(f, lift); U = u.reshape(-1, 6); new = {i: bool((arm(m.sp[i][1]) @ U[m.sp[i][0]] - arm(m.sp[i][3]) @ U[m.sp[i][2]])[nrm[i]] < 0) for i in m.contact}
        if sum(new[i] != shut[i] for i in new) <= 1: break
        shut = new
    return u


def neck_moment(m, u): return {n: max(abs(q[o + 4]) for name, a, b, q in m.beams(u) if name == n for o in (0, 6)) / 1e6 if any(q[4] == n for q in m.bm) else 0. for n in ("neck corner", "riser corner", "lap", "rail")}


def shell_twist(m, u, x):
    """Twist carried by the shell at a cut x, kNm: shear flows and forces of all panels cut, about the middle of the cut."""
    S = m.forces(u); T = Fy = Fz = Mz = My = 0
    zm = (P["floor"] if x > P["front"] else P["wall_foot"]) / 2 + P["roof"] / 2
    for (name, plane, n, a, b, q), s in zip(m.el, S):
        xs = [m.xyz[i][0] for i in n]
        if plane == "yz" or not min(xs) <= x < max(xs): continue
        c = np.mean([m.xyz[i] for i in n], 0); N = s[8:11]; Mm = s[11:14]; V = np.array([s[6], s[7]]) * q.d
        if plane == "xy": fy, fz = N[2] * b, V[0] * b; T += -fy * (c[2] - zm) + fz * c[1] - Mm[2] * b * 1
        else: fz, fy = N[2] * b, -V[0] * b; T += -fy * (c[2] - zm) + fz * c[1] + Mm[2] * b * 1
        Fy += fy; Fz += fz
    return T / 1e6, Fy / 1e3, Fz / 1e3


def show(R, n=14, below=99): return [f"    {a:28} {b:14} {v[0]:5.2f}  at {v[1]}  {np.round(v[2:], 2).tolist() if len(v) == 3 else v[2:]}" for (a, b), v in sorted(R.items(), key=lambda q: q[1][0])[:n] if v[0] < below]


def stronger(add=2.0, reach=250, step=400, foam=300):
    """Reinforcement by place: 'add' mm more glass fibre on both faces within 'reach' of every opening's corners and 'step' of the step corner; PVC foam within 'foam' of the garden window, the step corner."""
    O = openings(); pts = {w: [(x, z) for q in O.values() if q[0] == w for x in q[1:3] for z in q[3:5]] for w in ("sun", "far", "rear", "roof")}; d = O["door"]; gw = O["garden window"]
    def ex(w, s, t):
        if w in ("rear", "front") and abs(abs(s) - 770) < 200 and t < P["floor"] + 350: return (add, add)          # where the rails and risers press on the end walls
        if any(max(abs(s - x), abs(t - z)) < reach for x, z in pts.get(w, ())): return (add, add)
        return (add, add) if w in ("sun", "far") and np.hypot(s - P["step_x"], t - P["wall_foot"]) < step else (0, 0)
    def cr(w, s, t):
        if w == "sun" and gw[1] - foam < s < gw[2] + foam and gw[3] - foam < t < gw[4] + foam: return "pvc"
        return "pvc" if w in ("sun", "far") and np.hypot(s - P["step_x"], t - P["wall_foot"]) < step else None
    return dict(extra=ex, core=cr)


def tall(n, size): return (C.get("tall_patches") or {}).get(n, size)          # height of the strengthening at an opening's top corners, reaching further down beside it


def patches(whole=400.):
    """Every strengthened place, for the model and for the drawing: wall, middle s (along x, or y on the end walls), middle t (z), width and height in mm, 2 mm more glass fibre on both faces; foam: firmer PVC core there too. 'patches' in the inputs names the corners, front or rear and low or top; on the rear wall front means the sun side."""
    O = openings(); out = []
    for n, cs in C["patches"].items():
        w, a, b, c, d = O[n]; own = C.get("patch_size", {})
        for q in (cs if cs != "all" else ["front low", "front top", "rear low", "rear top"]): size = own.get(f"{n}, {q}", own.get(n, whole)); out.append(dict(wall=w, s=a if "front" in q else b, t=c if "low" in q else d - (tall(n, size) - size) / 2, width=size, height=tall(n, size) if "top" in q else size, foam=n in C.get("firm_foam", ["garden window"]), why=f"{n}, {q}"))
    if C.get("step_patch"): out += [dict(wall=w, s=P["step_x"], t=P["wall_foot"], width=C["step_patch"], height=C["step_patch"], foam=False, why="step over the truck") for w in ("sun", "far")]
    for w in ("front", "rear"):
        top = P["floor"] + C["feet"][w]; out += [dict(wall=w, s=sg * 770., t=(P["floor"] + top) / 2, width=340., height=top - P["floor"], foam=False, why="foot over the rail" + (" and riser" if w == "front" and RAISED() else "")) for sg in (-1, 1)]
    return out


def lean(add=2.0, size=400.):
    """Only the places that fall under 2.0 with plain skins."""
    L = patches(size); more = C.get("patch_add", {}); on = lambda w, s, t, q: q["wall"] == w and abs(s - q["s"]) < q["width"] / 2 and abs(t - q["t"]) < q["height"] / 2
    ff = C.get("floor_foam")
    return dict(extra=lambda w, s, t: (max((more.get(q["why"], more.get(q["why"].rsplit(", ", 1)[0], add)) for q in L if on(w, s, t, q)), default=0),) * 2, core=lambda w, s, t: "pvc" if any(q["foam"] and on(w, s, t, q) for q in L) or (ff and w == "floor" and s < P["front"] + ff[0] and abs(abs(t) - F["rail"]["y"]) < ff[1]) else None)


ALL_GLUE = [f"{n}, {s}" for n in ("neck to deck", "riser to front wall", "rail to floor") for s in ("sun", "far")]
def storms(m, name):
    """One storm on the full house and on the lightest."""
    full = C["mass"]["total"]; out = {name: parked(m)[0][name]}; C["mass"]["total"] = C["straps"]["light"]; out[name + ", lightest"] = parked(m)[0][name]; C["mass"]["total"] = full; return out


def situations(h, parkedtoo=True, **kw):
    """One model at a time, to spare memory, with its load cases: on the road, parked on four legs, storm from each side, one leg off the ground."""
    m = build(h, **kw); yield m, cases(m)[0]
    if parkedtoo:
        four = [f"{a} {b}" for a in ("front", "rear") for b in ("sun", "far")]; m = build(h, legs=four, **kw); yield m, {k: v for k, v in parked(m)[0].items() if "storm" not in k}
        for lee, sg, side in (("far", -1, "sun"), ("sun", 1, "far")): m = build(h, legs=[f"front {lee}", f"rear {lee}"], tied=C["straps_x"], tied_sides=(sg,), **kw); yield m, storms(m, f"storm on the {side} side")      # the windward legs lift; straps on that side hold
        for end, x in C["straps"]["ends"].items(): m = build(h, legs=four, tied=(x,), along=1 if end == "rear" else -1, **kw); yield m, storms(m, f"storm on the {end}")      # only the two lengthwise straps at that end pull
        m = build(h, legs=["front sun", "rear sun", "rear far"], **kw); yield m, {"parked on three legs": parked(m)[0]["parked"]}


def study(h, tag, which=None, parkedtoo=False, say=print, **kw):
    """Lowest safety of every part over the load cases, and how far the frame moves in a 0.5 g side load."""
    out = {}
    info = {}
    for mm, c in situations(h, parkedtoo, **kw):
        for n, (f, lift) in c.items():
            if which and n not in which: continue
            u = touch(mm, f, lift) if mm.contact else mm.solve(f, lift); R = judge(mm, u)
            for k, v in R.items():
                if v[0] < out.get(k, (99,))[0]: out[k] = (v[0], n, *v[1:])
            info[n] = neck_moment(mm, u)
            if n == "0.5 g sideways":
                U = u.reshape(-1, 6); at = lambda x, y, z, t: U[min((i for k, i in mm.index.items() if k[0] == t), key=lambda i: np.abs(mm.xyz[i] - [x, y, z]).sum())]; ax = C["axles"]
                body = (at(P["rear"], 0, P["floor"], "shell")[1] - at(P["front"], 0, P["floor"], "shell")[1]) / (P["rear"] - P["front"]); axle = [(at(x, -ax["wheel_y"], ax["z"], "axle")[0] - at(x, ax["wheel_y"], ax["z"], "axle")[0]) / 2 / ax["wheel_y"] for x in ax["x"]]
                xm = np.mean(ax["x"]); info["side"] = dict(steer=1e3 * (np.mean(axle) - body), shift=at(xm, 0, P["floor"], "shell")[1] - at(xm, 750, F["rail"]["z"], "steel")[1], nose=at(0, 0, P["deck"], "shell")[1] - U[mm.pin][1] if RAISED() else np.nan)
    say(f"\n== {tag}, mesh {h:g} mm: neck corner at 3 g {info.get('3 g on the road', {}).get('neck corner', np.nan):.1f} kNm a side; in a 0.5 g side load the floor shifts {info['side']['shift'] if 'side' in info else np.nan:.1f} mm on the rails, the deck {info['side']['nose'] if 'side' in info else np.nan:.1f} mm over the pin, and the axles turn {info['side']['steer'] if 'side' in info else np.nan:.2f} mrad against the body")
    for (a, b), v in sorted(out.items(), key=lambda q: q[1][0]):
        if v[0] < (2.2 if "yields" not in b else 1.7) or b == "glue" and v[0] < 4: say(f"  {a:34} {b:14} {v[0]:5.2f}  {v[1]}, at {v[2]}, {[np.round(np.asarray(z, float), 2).tolist() for z in v[3:4]]}")
    return out, info


def edge_lines(h, **kw):
    """What the glued angles pass on at every edge where two panels meet: pull across and shear along, N/mm of edge, largest over the load cases, averaged over 200 mm. The glue sum counts two angles (outside, inside) with 'leg' mm glued on each panel."""
    best = {}
    for m, case, f, lift in ((m, n, *v) for m, c in situations(h, **kw) for n, v in c.items()):
        S = m.forces(m.solve(f, lift)); on = {}
        for w, _, n, *_ in m.el:
            for i in n: on.setdefault(i, set()).add(w)
        rows = {}
        for e, (w, _, n, a, b, _) in enumerate(m.el):
            for j, (i, k) in enumerate(((n[0], n[1]), (n[1], n[2]), (n[2], n[3]), (n[3], n[0]))):
                for o in (on[i] & on[k]) - {w}: along = 0 if j % 2 == 0 else 1; rows.setdefault((w, o), []).append((*((m.xyz[i] + m.xyz[k]) / 2), max(0., S[e, 8 + 1 - along]), S[e, 10], a if along == 0 else b))
        for key, r in rows.items():
            r = np.array(r)
            for p in r:
                near = r[np.linalg.norm(r[:, :3] - p[:3], axis=1) <= 100]; v = np.average(np.hypot(near[:, 3], near[:, 4]), weights=near[:, 5])
                if v > best.get(key, (0,))[0]: best[key] = (v, *np.average(near[:, 3:5], axis=0, weights=near[:, 5]), case, p[:3].round().tolist())
    return best


def shell_stiffness(h=80, **kw):
    """The bare shell, no frame: turned by a torque at its rear wall with the nose or the lower front held. Twist per metre as the shear stiffness times thickness of a plain tube of the same size."""
    res = {}
    for part, xa, xb, z0 in (("lower part", 3000, P["rear"] - 480, P["floor"]), ("raised part", 300, 2000, P["deck"])):
        m = build(h, glue=0, bolts=False, **kw); X = np.array(m.xyz[:m.nshell]); free = np.zeros(6 * len(m.xyz)); T = 1e6
        for i, x in enumerate(X):
            if abs(x[0] - P["rear"]) < 1: m.hold(i, (0, 0, 0), (0, 1e5, 1e5))
        m.hold(int(np.argmin(np.abs(X - [P["rear"], 0, P["floor"]]).sum(1))), (0, 0, 0), (1e5, 0, 0)); m.assemble(); f = free; W = 2 * P["side"]; end = np.where(abs(X[:, 0] - P["nose"]) < 1)[0]; H = P["roof"] - P["wall_foot"]
        lo, hi = [end[abs(X[end, 1] - y) < 1] for y in (-P["side"], P["side"])]
        for i in lo: f[6 * i + 2] -= T / W / len(lo)
        for i in hi: f[6 * i + 2] += T / W / len(hi)
        u = m.solve(f).reshape(-1, 6); at = lambda x, y, z: u[int(np.argmin(np.abs(X - [x, y, z]).sum(1)))]; ang = lambda x: ((at(x, P["side"], P["roof"])[2] - at(x, -P["side"], P["roof"])[2]) / W + (at(x, 0, z0)[1] - at(x, 0, P["roof"])[1]) / (P["roof"] - z0)) / 2
        near = lambda x: m.X[np.argmin(abs(m.X - x))]; a, b = near(xa), near(xb); H = P["roof"] - z0; A = W * H; res[part] = dict(Gt_N_per_mm=T * 2 * (W + H) / (4 * A * A) / (abs(ang(b) - ang(a)) / (b - a)), GJ_Nmm2=T / (abs(ang(b) - ang(a)) / (b - a)))
    return res


def tip(light=4500.0):
    """Straps: worst one 1.6 times the mean, as the shell model finds, nine tenths of the weight counted, friction 0.4. Gust that starts to lift the windward legs or wheels of the parked, unanchored house, by hand. Side force and roof lift grow with the square of the wind. light: house without cargo, water and plants and with light parts, ASSUMED."""
    top = P["roof"] + 61; lo = (P["rear"] - P["step_x"] + 68, P["floor"] - 70); dk = (P["step_x"] - P["nose"] + 68, P["wall_foot"]); A = [a / 1e6 * (top - z) if RAISED() or i == 0 else 0. for i, (a, z) in enumerate((lo, dk))]; zc = [(top + z) / 2e3 for _, z in (lo, dk)]; roof = (P["rear"] - P["nose"] + 137) * (2 * P["side"] + 137) / 1e6; q45 = .5 * 1.225 * 45 ** 2; out = []
    for cd, cl, word in ((2.0, 1.3, "severe coefficients, side 2.0 and lift 1.3"), (2.0, 0, "side 2.0, no lift"), (1.3, .7, "milder, side 1.3 and lift 0.7")):
        M = q45 * (cd * sum(a * z for a, z in zip(A, zc)) + 0) / 1e3
        for kg, load in ((C["mass"]["total"], "fully loaded"), (light, "lightest")):
            for b, foot in ((.75, "on its legs"), (1.01, "on its wheels")): over = M + cl * q45 * roof * b / 1e3; hold = kg * G9 * b / 1e3; out.append(dict(wind=word, load=load, foot=foot, tips_kNm=over, holds_kNm=hold, gust_m_s=45 * (hold / over) ** .5, slides_m_s=45 * (.4 * kg * G9 / (q45 * (cd * sum(A) + .4 * cl * roof))) ** .5, strap_up_kN=1.6 * max(0, over - .9 * hold) / (.75 + b) / len(C["straps_x"]), strap_side_kN=max(0, q45 * cd * sum(A) / 1e3 - .4 * max(0, .9 * kg * G9 / 1e3 - cl * q45 * roof / 1e3 + max(0, over - .9 * hold) / (.75 + b))) / len(C["straps_x"])))
    return out


def added_weight(h=100, **kw):
    """kg of corner patches and firmer foam, from the drawing, and of the bolts."""
    a, b = build(h, **kw), build(h); w = lambda m: sum(x * y * ((q.t1 + q.t2) * 1900 + q.c * C["cores"][q.core]["rho"]) for _, _, _, x, y, q in m.el) / 1e9; n = 2 * (C["bolts"]["count"] + sum(C["slots"]["rail_count"]) + sum(C["slots"]["neck_count"]) + C["end_bracket"]["bolts"])
    return dict(patches_and_foam_kg=w(a) - w(b), bolts=n, bolts_kg=n * C["bolts"]["kg"])


def twisted(h, kNm, **kw):
    """The bare shell under a given twist: a pair of forces along the two neck lines of the deck, taken out along the two rail lines of the floor. The same twist runs through the step and the front of the lower part. Glue figures are for those same lines."""
    m = build(h, glue=0, bolts=False, **kw); X = np.array(m.xyz[:m.nshell]); yn, yr = F["neck"]["y"], F["rail"]["y"]; f = np.zeros(6 * len(m.xyz)); keep = [q for q in m.ground if q[4] == "tiny"]; m.ground = keep; w = GL["width"]; peak = 0
    def share(ix): x = X[ix, 0]; o = np.argsort(x); d = np.gradient(x[o]); out = np.zeros(len(ix)); out[o] = d; return out
    for sg in (-1, 1):
        ix = np.where((abs(X[:, 1] - sg * yn) < 1) & (abs(X[:, 2] - P["deck"]) < 1) & (X[:, 0] < F["neck"]["x"][1] + 1))[0]; d = share(ix); f[6 * ix + 2] += sg * kNm * 1e6 / 2 / yn * d / d.sum(); peak = max(peak, kNm * 1e6 / 2 / yn / d.sum() / w)
        ix = np.where((abs(X[:, 1] - sg * yr) < 1) & (abs(X[:, 2] - P["floor"]) < 1))[0]; d = share(ix)
        for i, a in zip(ix, d): m.hold(int(i), (0, 0, -68), (GL["G"] * w / GL["thick"] * a, GL["G"] * w / GL["thick"] * a, GL["press"] * w / GL["thick"] * a), name=f"g{a:.3f}")
    m.assemble(); u = m.solve(f); R = judge(m, u); g = max(np.linalg.norm(q[2]) / float(q[0][1:]) / w for q in m.reactions(u) if q[0][0] == "g"); return {k: v for k, v in R.items() if k[1] in ("skin wrinkles", "skin breaks", "core shears")}, peak, g


if __name__ == "__main__":
    for b in ("short", "bumper"):
        if b in sys.argv: use(b); print("\n#### body:", b)
    h = float(next((a for a in sys.argv[1:] if a.replace(".", "").isdigit()), 80)); t = time.time(); PLAIN = {}; S1 = stronger(); S3 = dict(lean(), slots=True)
    if "first" in sys.argv:
        print("twist stiffness of the bare shell, with openings:", shell_stiffness(h)); print("without openings:", shell_stiffness(h, holes=False)); print("reinforced, with openings:", shell_stiffness(h, **S1))
        study(h, "plain skins", parkedtoo=True); study(h, "reinforced corners", parkedtoo=True, **S1)
        for name, gone in (("one rail's glue gone", ALL_GLUE[-2:-1]), ("both rails' glue gone, bolts left", ALL_GLUE[-2:]), ("neck glue gone", ALL_GLUE[:2]), ("neck and riser glue gone", ALL_GLUE[:4]), ("all glue gone, bolts left", ALL_GLUE)): study(h, name, which=("3 g on the road", "0.5 g sideways", "0.5 g sideways and braking 0.4 g"), fail=gone, **S1)
    if "plain" in sys.argv: study(h, "plain skins, slotted bolts", parkedtoo=True, slots=True)
    if "lean" in sys.argv: study(h, "lean patches, slotted bolts", parkedtoo=True, **S3)
    if "edges" in sys.argv:
        for (a, b), v in sorted(edge_lines(h, **S3).items(), key=lambda q: -q[1][0]): print(f"  {a:6} to {b:6} {v[0]:6.1f} N/mm (pull {v[1]:.1f}, shear {v[2]:.1f}), {v[3]}, at {v[4]}; glue {v[0] / 2 / C['angle']['leg']:.2f} MPa, safety {C['angle']['glue'] / (v[0] / 2 / C['angle']['leg']):.1f}")
    if "storm" in sys.argv: study(h, "storm with all glue counted as gone, slotted bolts", which=[n + w for n in ("storm on the sun side", "storm on the far side", "storm on the rear", "storm on the front") for w in ("", ", lightest")], parkedtoo=True, fail=ALL_GLUE, **S3)
    if "side" in sys.argv:
        S0 = lean(); study(h, "glue whole", which=("3 g on the road", "0.5 g sideways", "0.5 g sideways and braking 0.4 g"), **S3)
        for name, gone in (("one rail's glue gone", ALL_GLUE[-2:-1]), ("both rails' glue gone", ALL_GLUE[-2:]), ("all glue gone", ALL_GLUE)): study(h, name, which=("3 g on the road", "0.5 g sideways", "0.5 g sideways and braking 0.4 g", "braking 0.8 g"), fail=gone, **S3)
    if "rebound" in sys.argv:
        for name, gone in (("glue whole", ()), ("all glue gone", ALL_GLUE)): study(h, "thrown up 1 g net, " + name, which=("thrown up, 1 g net",), fail=gone, **S3)
    if "gone" in sys.argv:
        for name, gone in (("both rails' glue gone", ALL_GLUE[-2:]), ("all glue gone", ALL_GLUE)):
            for tag, kw in (("one bolted place", lean()), ("slotted bolts too", S3)): study(h, f"{name}, {tag}", which=("3 g on the road", "0.5 g sideways", "0.5 g sideways and braking 0.4 g"), fail=gone, **kw)
    if "slots" in sys.argv:
        S2 = dict(S1, slots=True); study(h, "reinforced, slotted bolts", parkedtoo=True, **S2); side = ("3 g on the road", "0.5 g sideways", "0.5 g sideways and braking 0.4 g")
        for name, gone in (("one rail's glue gone", ALL_GLUE[-2:-1]), ("both rails' glue gone", ALL_GLUE[-2:]), ("all glue gone", ALL_GLUE)): study(h, f"{name}, slotted bolts", which=side, fail=gone, **S2)
    if "tip" in sys.argv:
        for q in tip(): print({k: round(x, 1) if isinstance(x, float) else x for k, x in q.items()})
        print("everywhere", added_weight(**S1), "lean", added_weight(**lean()))
    if "twist" in sys.argv:
        for tag, kw in (("plain", PLAIN), ("corners reinforced", S1)):
            m = build(h, **kw); f, _ = cases(m)[0]["1 g"]; one = judge(m, m.solve(f))
            for name, T in (("joints that pass only vertical force, 10.5 kNm", 10.5), ("clamped joints, 6.0 kNm", 6.0)):
                R, a, b = twisted(h, T, **kw); both = {k: (1 / (1 / v[0] + 1 / one[k][0]), v[0], v[1]) for k, v in R.items() if k in one}; print(f"{tag}, {name}: glue at the neck {a:.3f} MPa mean ({1 / a:.1f}), at the rails {b:.3f} peak ({1 / b:.1f})")
                for k, v in sorted(both.items(), key=lambda q: q[1][0])[:5]: print(f"    {k[0]:34} {k[1]:14} with 1 g of weight {v[0]:.2f}, twist alone {v[1]:.2f} at {v[2]}")
    if "rear" in sys.argv:
        for tag, kw in (("plain", PLAIN), ("corners reinforced", S1)):
            out, _ = study(h, tag, parkedtoo=True, say=lambda *a: None, **kw); print(tag)
            for (a, b), v in sorted(out.items(), key=lambda q: q[1][0]):
                if a.startswith("rear") or "power bay" in a or "garden" in a or "step" in a or "kitchen" in a: print(f"  {a:34} {b:14} {v[0]:5.2f} {v[1]}, at {v[2]}, {np.round(np.asarray(v[3], float), 1).tolist()}")
    if "bench" in sys.argv:              # the trailer study: rails held behind the overlap, steel alone, 10 kN at the pin: 11.6 mm up, 37 mm sideways
        m = build(h, shell=False); m.ground = [(i, (0, 0, 0), np.full(3, 1e-3), np.zeros(3), "tiny") for i in range(len(m.xyz))]
        for k, i in m.index.items():
            if k[0] == "steel" and abs(abs(k[2]) - 750) < 1 and abs(k[3] - 547) < 1 and k[1] >= 3000:
                for a in ((0, 0, 0), (0, 100, 0), (0, 0, 100)): m.hold(i, a, (1e7, 1e7, 1e7))
        m.assemble()
        for a, n in ((2, "up"), (1, "sideways")): f = np.zeros(6 * len(m.xyz)); f[6 * m.pin + a] = 1e4; print(f"steel alone, 10 kN {n} at the pin: {m.solve(f)[6 * m.pin + a]:.1f} mm")
        for tag, kw in (("glued shell, corners reinforced", S1), ("glued shell, plain", PLAIN)):
            m = build(h, **kw); m.ground = [q for q in m.ground if q[4] == "tiny"]
            for i, x in enumerate(m.xyz[:m.nshell]):
                if x[0] >= 3000 and abs(x[2] - P["floor"]) < 1: m.hold(i, (0, 0, 0), (1e6, 1e6, 1e6))
            m.assemble()
            for a, n in ((2, "up"), (1, "sideways")): f = np.zeros(6 * len(m.xyz)); f[6 * m.pin + a] = 1e4; print(f"{tag}, floor held behind 3.0 m, 10 kN {n}: {m.solve(f)[6 * m.pin + a]:.2f} mm")
    print(round(time.time() - t), "s")
