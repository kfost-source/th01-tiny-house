# SPDX-License-Identifier: GPL-3.0-or-later
"""Writes CalculiX files of the whole flight as beams in space, for what the hand sums leave out: racking, a sideways push on the rail, one sling only, one runner in a hole.
PREPARED, NOT RUN. Runs belong on the owner's computer once the battery guard's runs are done:  python sim/door-steps/ccx_flight.py OUTFOLDER, then ccx NAME for each file. Seconds each, one core.
Hinges: link and crossbar have nodes of their own at a pivot, tied in all but the turning about the pivot. Compare first with steps.py: 'two people in the air' must give its link bending within 10%."""
import sys
from math import cos, sin
from pathlib import Path
import steps as S
D, N, L, GAP = S.D, S.N, S.L, S.GAP
RUNS = {"ground_treads_1_2": (S.LEVEL, [(1, 1), (2, 1)], 0, "both"), "air_treads_2_3": (S.STOP, [(2, 1), (3, 1)], 0, "both"), "air_one_sling": (S.STOP, [(2, 1), (3, 1)], 0, "one"), "ground_rail_push": (S.LEVEL, [(1, 1)], 890, "both"), "air_rail_push": (S.STOP, [(3, 1)], 890, "both"), "one_runner_in_a_hole": (S.LEVEL, [(2, 1), (3, 1)], 0, "hole")}


def deck(th, loads, push, how):
    nodes, el, eq, n = {}, {"LINK": [], "BAR": [], "POST": [], "SLING": []}, [], [0]; V = D["link"]["v"]; H = D["holder"]["v"]; SL = D["stop"]["v"]      # crossbar nodes: link, holder and about the rail's socket, sling, a person
    def node(*x): n[0] += 1; nodes[n[0]] = x; return n[0]
    def tie(a, b, dofs): eq.extend([(a, b, d) for d in dofs])
    at = lambda k, i: (S.A0 + (GAP if k == "B" else 0) + S.ALONG[i] * cos(th), D["plate"]["pivots_z"] - S.ALONG[i] * sin(th)); link, bar = {}, {}
    for k in "AB":
        for s in (-1, 1):
            last = None
            for i in range(N + 1):
                u, z = at(k, i); m = node(u, s * V, z); link[k, s, i] = m
                if last:
                    a = nodes[last]; mids = [node(*(p + (q - p) * j / 4 for p, q in zip(a, nodes[m]))) for j in (1, 2, 3)]; chain = [last, *mids, m]; el["LINK"] += list(zip(chain, chain[1:]))
                last = m
        for i in range(N + 1):
            u, z = at(k, i); row = [node(u, v, z) for v in (-V, -H, -SL, -165, 0, 165, SL, H, V)]; bar[k, i] = row; el["BAR"] += list(zip(row, row[1:]))
            tie(link[k, -1, i], row[0], (1, 2, 3, 4, 6)); tie(link[k, 1, i], row[-1], (1, 2, 3, 4, 6))
    for i in range(N + 1):                                                   # grating and socket: hold the two crossbars of a tread level and side by side
        for j in (1, 4, 7): el["BAR"].append((bar["A", i][j], bar["B", i][j]))
    for i in range(N + 1):                                                   # tie bars at the crossbars' ends
        for j in (0, 8): el["BAR"].append((bar["A", i][j], bar["B", i][j]))
    heads = []
    for i in D["rail"]["posts_on"]:
        a, b = nodes[bar["A", i][7]], nodes[bar["B", i][7]]; foot = node((a[0] + b[0]) / 2, a[1], a[2]); el["BAR"] += [(bar["A", i][7], foot), (foot, bar["B", i][7])]; low, out_, top = (node(nodes[foot][0], v, a[2] + 44 + h) for v, h in ((a[1], 235), (D["rail"]["v"]["front"], 235), (D["rail"]["v"]["front"], 900))); heads.append(top); el["POST"] += [(foot, low), (low, out_), (out_, top)]
    el["POST"].append(tuple(heads)); fixed = [(bar[k, 0][j], d) for k in "AB" for j in (1, 7) for d in (1, 2, 3)]
    if th == S.LEVEL: fixed += [(bar[k, N][j], 3) for k in "AB" for j in ((0,) if how == "hole" else (0, 8))]
    else: el["SLING"] = [(bar["B", 0][j], bar["A", 1][j]) for j in ((2,) if how == "one" else (2, 6))]
    out = ["*NODE, NSET=ALL"] + [f"{q}, {x:.3f}, {y:.3f}, {z:.3f}" for q, (x, y, z) in nodes.items()]; e = 0
    for name, pairs in el.items():
        if not pairs: continue
        out.append(f"*ELEMENT, TYPE={'T3D2' if name == 'SLING' else 'B31'}, ELSET={name}")
        for a, b in pairs: e += 1; out.append(f"{e}, {a}, {b}")
    for a, b, d in eq: out += ["*EQUATION", "2", f"{a}, {d}, 1., {b}, {d}, -1."]
    out += ["*MATERIAL, NAME=GLASS", "*ELASTIC", "17200., .3", "*MATERIAL, NAME=WEB", "*ELASTIC", "4000., .3"]
    for name, (b, h, t), axis in (("LINK", (D["link"]["wide"], D["link"]["high"], D["link"]["wall"]), "0., 1., 0."), ("BAR", (D["crossbar"]["side"],) * 2 + (D["crossbar"]["wall"],), "1., 0., 0."), ("POST", (D["rail"]["post"]["side"],) * 2 + (D["rail"]["post"]["wall"],), "0., 1., 0.")): out += [f"*BEAM SECTION, ELSET={name}, MATERIAL=GLASS, SECTION=BOX", f"{b}, {h}, {t}, {t}, {t}, {t}", axis]
    if el["SLING"]: out += ["*SOLID SECTION, ELSET=SLING, MATERIAL=WEB", "500."]
    out += ["*BOUNDARY"] + [f"{q}, {d}" for q, d in fixed] + ["*STEP", "*STATIC", "*CLOAD"]
    for i, side in loads: over = S.EDGE / GAP; out += [f"{bar['A', i][5]}, 3, {-S.P['test'] * (1 - over):.1f}", f"{bar['B', i][5]}, 3, {-S.P['test'] * over:.1f}"]
    if push: out.append(f"{heads[0]}, 2, {push}")
    return "\n".join(out + ["*NODE PRINT, NSET=ALL", "U, RF", "*EL FILE, SECTION FORCES", "S", "*EL PRINT, ELSET=LINK", "S", "*END STEP"]) + "\n"


if __name__ == "__main__":
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for name, q in RUNS.items(): (out / f"{name}.inp").write_text(deck(*q), encoding="ascii", newline="\n"); print(name, "written, NOT RUN")
