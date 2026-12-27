# SPDX-License-Identifier: GPL-3.0-or-later
"""The whole flight as beams in space: loads, places and CalculiX files, a second witness to flight3d.py, which finds out first which foot lifts and which sling goes slack.
python sim/door-steps/ccx_flight.py write FOLDER, then ccx NAME for each file (seconds, one core), then ... read FOLDER. Writes simulated.txt beside this file.
Tubes are given as full rectangles with the same area and bending stiffness (their E is scaled). CalculiX's inner forces are wrong in the first and last element of a piece and beside every junction, so every piece has six and the two in its middle are carried on to its ends. Beams only: joints, local pressing and contact are left out."""
import re, sys
from math import cos, sin
from pathlib import Path
import numpy as np
import steps as S
D, N, GAP, A, W = S.D, S.N, S.GAP, S.area, S.flat
R, C, Q, K = D["rail"], D["rail"]["cage"], D["rail"]["post"], D["link"]
TWO = lambda *t: [(i, 165, 2000) for i in t]
# name: angle, loads (tread, place across, N at the front edge), push on the rail's end sideways, fault
RUNS = {"ground_treads_1_2": (S.LEVEL, TWO(1, 2), 0, ""), "ground_treads_2_3": (S.LEVEL, TWO(2, 3), 0, ""), "air_treads_2_3": (S.STOP, TWO(2, 3), 0, ""),
        "ground_both_on_the_lowest": (S.LEVEL, TWO(3, 3), 0, ""), "air_both_on_the_lowest": (S.STOP, [(3, 165, 2000), (3, 0, 2000)], 0, ""), "fault_outer_sling_gone_both_on_the_lowest": (S.STOP, [(3, 165, 2000), (3, 0, 2000)], 0, "sling"), "ground_dragged_sideways": (S.LEVEL, TWO(2, 3), 0, "drag"), "ground_dragged_the_other_way": (S.LEVEL, TWO(2, 3), 0, "drag back"),
        "ground_push_out": (S.LEVEL, [(1, 165, 1334)], 890, ""), "ground_push_in": (S.LEVEL, [(1, 165, 1334)], -890, ""), "air_push_out": (S.STOP, [(3, 165, 1334)], 890, ""), "air_push_in": (S.STOP, [(3, 165, 1334)], -890, ""),
        "ground_two_people_and_push_out": (S.LEVEL, [(1, 165, 1334), (2, 165, 1334)], 890, ""), "air_two_people_and_push_out": (S.STOP, [(2, 165, 1334), (3, 165, 1334)], 890, ""), "air_two_people_and_push_in": (S.STOP, [(2, -165, 1334), (3, -165, 1334)], -890, ""),
        "ground_push_along_out": (S.LEVEL, [(1, 165, 1334)], 890, "along"), "ground_push_along_in": (S.LEVEL, [(1, 165, 1334)], -890, "along"), "air_push_along_out": (S.STOP, [(3, 165, 1334)], 890, "along"), "air_push_along_in": (S.STOP, [(3, 165, 1334)], -890, "along"),
        "fault_outer_sling_gone": (S.STOP, TWO(2, 3), 0, "sling"), "fault_outer_sling_gone_push_out": (S.STOP, [(2, 165, 1334), (3, 165, 1334)], 890, "sling"), "fault_hole_on_the_rails_side": (S.LEVEL, TWO(2, 3), 0, "hole"), "fault_hole_on_the_other_side": (S.LEVEL, [(2, -165, 2000), (3, -165, 2000)], 0, "other hole")}
# Two people squeezed onto one side of the lowest tread, in the air: 2.2 of 2.5 until the links got their filler
RUNS.update({"both_squeezed_to_the_rails_side": (S.STOP, TWO(3, 3), 0, ""), "both_squeezed_away_from_the_rail": (S.STOP, [(3, -165, 2000), (3, -165, 2000)], 0, ""), "both_squeezed_to_the_rails_side_sling_gone": (S.STOP, TWO(3, 3), 0, "sling"),
         "both_squeezed_away_from_the_rail_its_sling_gone": (S.STOP, [(3, -165, 2000), (3, -165, 2000)], 0, "other sling"), "one_away_from_the_rail_one_in_the_middle_its_sling_gone": (S.STOP, [(3, -165, 2000), (3, 0, 2000)], 0, "other sling")})
# A link sits on its pivot through a plastic sleeve, which lets it lean a little: stiffness against leaning = E d l^3 / (12 t), in line with the shaft's own, 40 long. The shaft's E is lowered to give both together
def pin(e):
    p = D["pivot"]; i = np.pi * p["d"] ** 4 / 64; lean = e * p["d"] * K["wide"] ** 3 / 12 / ((p["sleeve"] - p["d"]) / 2); own = 3 * 193000 * i / (K["v"] - D["holder"]["v"]); soft = 193000 / (1 + own / lean); a = (12 * i) ** .25; return a, a, 0, soft, soft / 2.6, (0, 0, 1), 600, 1.5
# name: width along the first axis, height across it, wall (0 full), E, G (CalculiX takes E/2.6 instead: a beam lying at an angle cannot have its own G there), first axis, limit, factor asked
SEC = {"LINK": (K["wide"], K["high"], K["wall"], 17200, 2900, (0, 1, 0), 207, 2.5), "FILLED": (K["wide"], K["high"], K["wall"], 17200, 2900, (0, 1, 0), 207, 2.5), "BAR": (38, 38, D["crossbar"]["wall"], 17200, 2900, (1, 0, 0), 207, 2.5), "CORED": (38, 38, D["crossbar"]["wall"], 17200, 2900, (1, 0, 0), 207, 2.5), "POST": (50, 50, Q["wall"], 17200, 2900, (1, 0, 0), 207, 2.5), "KNEE": (Q["knee_side"], Q["knee_side"], Q["knee_wall"], 205000, 79000, (1, 0, 0), 345, 1.5),
       "RAIL": (38, 38, 4, 17200, 2900, (0, 1, 0), 207, 2.5), "CHEEK": (*C["cheek"], 0, 69000, 26000, (1, 0, 0), 105, 1.5), "REAR": (C["rear_cheek"], C["cheek"][1], 0, 69000, 26000, (1, 0, 0), 105, 1.5), "ARM": (24, 38, 0, 69000, 26000, (0, 1, 0), 105, 1.5), "WEB": (120, 60, 0, 69000, 26000, (0, 1, 0), 105, 1.5), "PIN": pin(D["pivot"]["sleeve_e"]), "GRATE": (100, 25, 0, 6000, 1000, (0, 1, 0), 207, 2.5)}


CORE = {"FILLED": ("LINK", K["filler"]["size"]), "CORED": ("BAR", [25, 25])}      # tubes with an aluminium bar glued in: the links beside the first tread, the first tread's rear crossbar


def props(part):
    """Area, bending stiffness over the height and over the width, twist, the two section moduli; links beside a pivot's hole."""
    w, h, t = SEC[part][:3]
    if part == "RAIL": i = np.pi * (w ** 4 - (w - 2 * t) ** 4) / 64; return np.pi * t * (w - t), i, i, 2 * i, 2 * i / w, 2 * i / w
    if not t: keep = S.HOLED if part in ("CHEEK", "REAR") else 1; return w * h, w * h ** 3 / 12, h * w ** 3 / 12, min(w, h) ** 3 * max(w, h) / 3, W(w, h) * keep, W(h, w) * (S.THIN if keep < 1 else 1)
    if part in CORE:                                                           # tube and aluminium bar as one, counted in glass fibre
        a, y, x, j, *_ = props(CORE[part][0]); e, (d, b), sl = 69000 / SEC[part][3], CORE[part][1], D["pivot"]["sleeve"] if part == "FILLED" else 0; y1, x1 = y + e * b * d ** 3 / 12, x + e * d * b ** 3 / 12; return a + e * d * b, y1, x1, j + 26000 / SEC[part][4] * d * b ** 3 / 3 * (1 - .63 * b / d), (y1 - 2 * K["wall"] * sl ** 3 / 12 - e * b * sl ** 3 / 12) / (h / 2), x1 / (w / 2)
    y, x = S.tube(w, h, t), S.tube(h, w, t); hole = 2 * t * D["pivot"]["sleeve"] ** 3 / 12 / (h / 2) if part == "LINK" else 0; return A(w, h, t), y * h / 2, x * w / 2, 2 * t * (w - t) ** 2 * (h - t) ** 2 / (w + h - 2 * t), y - hole, x


def bored(part):
    """Section modulus sideways where the pivot's hole takes the middle out of the link's wide faces."""
    w, h, t = SEC[part][:3]; sl = D["pivot"]["sleeve"]; lost = 2 * (sl * t ** 3 / 12 + sl * t * ((w - t) / 2) ** 2) + (69000 / SEC[part][3] * sl * K["filler"]["size"][1] ** 3 / 12 if part == "FILLED" else 0); return props(part)[5] - lost / (w / 2)


def twisted(part, stress, turn):
    """Bending and pull together with the shear of a twist. Metal: von Mises. Glass fibre: shares of 207 MPa along the fibres and of 31 MPa in shear added up (31 is a common value for such tubes, ASSUMED)."""
    w, h, t = SEC[part][:3]; thin, deep = min(w, h), max(w, h); turn = turn * (props(CORE[part][0])[3] / props(part)[3] if part in CORE else 1)
    if part == "RAIL": shear = abs(turn) / (np.pi * (w - t) ** 2 / 2 * t)
    elif t: shear = abs(turn) * min((1 + t * (w + h - 2 * t) / ((w - t) * (h - t))) / (2 * (w - t) * (h - t) * t), (3 + 1.8 * thin / deep) / (deep * thin ** 2))      # the outer skin gets more than the middle of a thick wall, at most what a full bar would show
    else: shear = abs(turn) * (3 + 1.8 * thin / deep) / (deep * thin ** 2) / (S.THIN if part in ("CHEEK", "REAR") else 1)
    return stress + shear * 207 / 31 if SEC[part][6] == 207 else (stress ** 2 + 3 * shear ** 2) ** .5


KEEP = {1: 1e5, 2: 1e5, 3: 1e5}                                             # N a mm


def full(part): a, y, x, *_ = props(part); hh, bb = (12 * y / a) ** .5, (12 * x / a) ** .5; return bb, hh, a / (bb * hh)      # full rectangle with the same stiffness, and the share its E gets


def deck(th, loads, push, how, lifted=()):
    xyz, el, rod, eq, runs = {}, {k: [] for k in SEC}, {"TIE": [], "SLING": []}, [], []; V, H, SL = K["v"], D["holder"]["v"], D["stop"]["v"]; near, far = C["bolts_v"]; bolts = []
    def node(*x): xyz[len(xyz) + 1] = np.array(x, float); return len(xyz)
    def beam(name, a, b, n=1):
        last = a; runs.append((name, a, b, len(el[name]), n))
        for j in range(1, n + 1): m = b if j == n else node(*(xyz[a] + (xyz[b] - xyz[a]) * j / n)); el[name].append((last, node(*((xyz[last] + xyz[m]) / 2)), m)); last = m
    def join(a, b, dofs): eq.extend([(a, b, d) for d in dofs])
    at = lambda k, i: (S.A0 + (GAP if k == "B" else 0) + S.ALONG[i] * cos(th), D["plate"]["pivots_z"] - S.ALONG[i] * sin(th)); link, bar = {}, {}; places = (-V, -H, -SL, *([-D["stop"]["v_second"]] if how == "other sling" else []), -165, 0, near, 165, D["stop"]["v_second"], SL, far, H, V)
    for k in "AB":
        for s in (-1, 1):
            for i in range(N + 1):
                u, z = at(k, i); link[k, s, i] = node(u, s * V, z)
                if not i: continue
                a, b = link[k, s, i - 1], link[k, s, i]; way = (xyz[b] - xyz[a]) / np.linalg.norm(xyz[b] - xyz[a]) * K["filler"]["up" if i == 1 else "down"]      # filled on both sides of the first tread's pivot
                if i == 1: m = node(*(xyz[b] - way)); beam("LINK", a, m, 6); beam("FILLED", m, b, 6)
                elif i == 2: m = node(*(xyz[a] + way)); beam("FILLED", a, m, 6); beam("LINK", m, b, 6)
                else: beam("LINK", a, b, 6)
        for i in range(N + 1):
            u, z = at(k, i); row = {v: node(u, v, z) for v in places}; bar[k, i] = row
            for p, q in zip(places, places[1:]): beam("CORED" if (k, i) in (("A", 1), ("B", 0)) else "BAR", row[p], row[q])
            for s in (-1, 1): tip = node(u, s * H, z); beam("PIN", link[k, s, i], tip); join(link[k, s, i], row[s * V], (1, 2, 3)); join(tip, row[s * H], (1, 3))      # pivot: 40 deep in the crossbar's plug, held at both ends, so it turns about its own axis only
    for i in range(N + 1):
        for v in (-H, 0, H):                                                 # grating on its clips: keeps the crossbars level, leaves them free to bend
            beam("GRATE", bar["A", i][v], bar["B", i][v])
        for s in (-1, 1): rod["TIE"].append((bar["A", i][s * V], bar["B", i][s * V]))
    heads, rail_z = [], S.X["under_top"] + R["over_edge"]
    for i in R["posts_on"]:
        (a, _, z), v0 = xyz[bar["A", i][0]], R["v"]["socket"]; u = a + GAP / 2 + R["post_past_tread_middle"]; mids = []
        for k in "AB":                                                       # cheeks clamped to the crossbars at their true distance; the socket stands just beyond the outer bolt
            rear = k == "A"; part, x = ("REAR", xyz[bar[k, i][0]][0] + S.X["side"] / 2 + C["stands_off"] + C["rear_cheek"] / 2) if rear else ("CHEEK", xyz[bar[k, i][0]][0] - S.X["side"] / 2 - C["cheek"][0] / 2); p, q, m = node(x, near, z), node(x, far, z), node(x, v0, z); beam(part, p, q, 3); beam(part, q, m); mids.append(m); beam("ARM", bar[k, i][near], p); beam("ARM", bar[k, i][far], q); bolts.extend([(p, bar[k, i][near]), (q, bar[k, i][far])])
        foot = node(u, v0, z); beam("WEB", mids[0], foot, 2); beam("WEB", foot, mids[1]); up = S.X["under_top"] + sum(Q["jog"]) / 2; out = R["v"]["front"]; p, q, top = node(u, v0, z + up), node(u, out, z + up), node(u, out, z + rail_z)
        beam("KNEE", foot, p, 6); beam("KNEE", p, q, 6); beam("POST", q, top, 6); heads.append(top)
    along = xyz[heads[0]] - xyz[heads[1]]; along = along / np.linalg.norm(along); first, last = node(*xyz[heads[0]]), node(*xyz[heads[1]]); beam("RAIL", first, last, 6); over = node(*(xyz[heads[0]] + along * max(1., (xyz[heads[0]][0] - R["starts_u"] + S.FIRST * (cos(S.LEVEL) - cos(th))) / abs(along[0])))); beam("RAIL", over, first)
    for h, n in zip(heads, (first, last)): join(n, h, (1, 2, 3))              # rail heads: clamp rings that turn, so the rail braces nothing
    arm = node(*(xyz[last] - (0, 0, 60))); beam("WEB", last, arm); grip = node(*(xyz[heads[1]] - (0, 0, 60))); beam("WEB", heads[1], grip); join(arm, grip, (2,))      # keeps the rail's tube from spinning in its rings
    fixed = [(bar[k, 0][s * H], d) for k in "AB" for s in (-1, 1) for d in (1, 2, 3)]
    if th == S.LEVEL: fixed += [(bar[k, N][s * V], 3) for k in "AB" for s in (-1, 1) if (k, s) not in lifted]
    else: rod["SLING"] = [(bar["B", 0][v], bar["A", 1][v]) for s, v in ((-1, -D["stop"]["v_second"] if how == "other sling" else -SL), (1, D["stop"]["v_second"] if how == "sling" else SL)) if ("sling", s) not in lifted]
    out = ["*NODE, NSET=ALL"] + [f"{q}, {x[0]:.4f}, {x[1]:.4f}, {x[2]:.4f}" for q, x in xyz.items()]; e = 0
    for name, rows in {**el, **rod}.items():
        if rows: out.append(f"*ELEMENT, TYPE={'T3D2' if name in rod else 'B32R'}, ELSET={name}")
        for r in rows: e += 1; out.append(", ".join(map(str, (e, *r))))
    for a, b, d in eq: out += ["*EQUATION", "2", f"{a}, {d}, 1., {b}, {d}, -1."]
    for name, (b, h, t, E, G, axis, *_) in SEC.items():
        bb, hh, f = full(name); E *= f; out += [f"*MATERIAL, NAME={name}", "*ELASTIC", f"{E:.1f}, .3", f"*BEAM SECTION, ELSET={name}, MATERIAL={name}, SECTION=RECT", f"{bb:.4f}, {hh:.4f}", ", ".join(map(str, axis))]
    for name, E, a in (("TIE", 69000, 200), ("SLING", 4000, 500)):
        if rod[name]: out += [f"*MATERIAL, NAME={name}", "*ELASTIC", f"{E}., .3", f"*SOLID SECTION, ELSET={name}, MATERIAL={name}", f"{a}."]
    for d, k in KEEP.items():                                                # holders and ground as stiff springs: their stretch gives the force
        if d in [x for _, x in fixed]: out.append(f"*ELEMENT, TYPE=SPRING1, ELSET=KEEP{d}")
        for q, dd in fixed:
            if dd == d: e += 1; out.append(f"{e}, {q}")
        out += [f"*SPRING, ELSET=KEEP{d}", str(d), f"{k:.0f}."]
    out += ["*STEP", "*STATIC", "*CLOAD"]; part = S.EDGE / GAP
    for i, v, load in loads: out += [f"{bar['A', i][v]}, 3, {-load * (1 - part):.2f}", f"{bar['B', i][v]}, 3, {-load * part:.2f}"]
    for i in range(1, N + 1): out += [f"{bar[k, i][0]}, 3, {-S.P['own_weight'] / 6:.2f}" for k in "AB"]          # the flight's own weight
    if how.startswith("drag"):                                                # house slides along its wall: the foot's friction pulls sideways, down at the ground
        turn = 1 if how == "drag" else -1; f = D["foot"]["drag"] * sum(x[2] for x in loads) / 4 * turn; h = S.T["first_top"] - 2 * S.T["rise"] - S.X["under_top"]; out += [line for k in "AB" for s in (-1, 1) for line in (f"{bar[k, N][s * V]}, 2, {f:.2f}", f"{bar[k, N][s * V]}, 4, {f * h:.1f}")]
    side = {"hole": 1, "other hole": -1}.get(how); drop = {bar[k, N][side * V]: D["stop"]["hole"] for k in "AB" if side and (k, side) not in lifted}      # ground lower under one side: the spring is pushed down by that much
    out += [f"{q}, 3, {-KEEP[3] * v:.1f}" for q, v in drop.items()]
    if push: out.append(f"{over}, {1 if how == 'along' else 2}, {push}")
    chains = [(name, a, b, el[name][i:i + n]) for name, a, b, i, n in runs]; return "\n".join(out + ["*EL FILE, SECTION FORCES, OUTPUT=2D", "S", "*NODE FILE, OUTPUT=2D", "U", "*END STEP"]) + "\n", xyz, dict(over=over, heads=heads, fixed=fixed, loads=loads, push=push, chains=chains, sling=rod["SLING"], feet={(k, s): bar[k, N][s * V] for k in "AB" for s in (-1, 1)}, sides=[int(np.sign(xyz[a][1])) for a, _ in rod["SLING"]], eq=eq, rods=rod, pivots=list(link.values()), drop=drop, bolts=bolts, rests={(k, s): bar[k, 0][s * H] for k in "AB" for s in (-1, 1)}, last=[bar["B", N][s * V] for s in (-1, 1)])


def frd(path):
    """Displacements and inner forces from the last blocks of a result file: node -> numbers."""
    got, now = {}, None
    for line in path.read_text().splitlines():
        if line.startswith(" -4"): now = got.setdefault(line.split()[1], {})
        elif line.startswith(" -3"): now = None
        elif now is not None and line.startswith(" -1"): now[int(line[3:13])] = np.array([float(line[13 + 12 * i:25 + 12 * i]) for i in range((len(line) - 13) // 12)])
    return got


def read(folder, name, lifted):
    """Stress at the ends of every long piece, from the two elements in its middle, and what holds the flight."""
    _, xyz, m = deck(*RUNS[name], lifted); got = frd(folder / f"{name}.frd"); f, u = got["STRESS"], got["DISP"]; worst = {}
    for part, a, b, rows in m["chains"]:
        if len(rows) < 6: continue
        area, _, _, _, zy, zx = props(part); p, q = f[rows[2][1]], f[rows[3][1]]
        for g in (p - 2.5 * (q - p), q + 2.5 * (q - p)): worst[part] = max(worst.get(part, 0), abs(g[4]) / zy + abs(g[5]) / zx + abs(g[2]) / area)
    held = sum(-KEEP[d] * (u[q][d - 1] + m["drop"].get(q, 0)) for q, d in m["fixed"] if d == 3)
    return worst, held, u[m["over"]][1], u[m["last"][1]][2] - u[m["last"][0]][2]


if __name__ == "__main__":
    import flight3d
    out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); text = ["SIMULATED with CalculiX by ccx_flight.py, next to the frame program flight3d.py (CALCULATED). Worst stress in MPa at the ends of the long pieces: CalculiX / flight3d. Movements in mm. CalculiX counts glass fibre as stiffer in shear and twist."]
    for name, q in RUNS.items():
        mine = flight3d.settle(name)
        if sys.argv[1] == "write": (out / f"{name}.inp").write_text(deck(*q, mine["lifted"])[0], encoding="ascii", newline="\n"); continue
        w, held, top, slope = read(out, name, mine["lifted"]); text += ["", f"{name}: loads {sum(x[2] for x in q[1]) + S.P['own_weight']}, held up by {held:.0f}", "  " + ", ".join(f"{k} {v:.0f} / {mine['long'][k]:.0f}" for k, v in w.items()), f"  rail's upper end sideways {top:.0f} / {mine['top']:.0f}, lowest tread higher at the rail's side by {slope:.0f} / {mine['slope']:.0f}"]
    if sys.argv[1] == "read": (S.HERE / "simulated.txt").write_text("\n".join(text) + "\n", encoding="utf-8", newline="\n"); print("\n".join(text))
