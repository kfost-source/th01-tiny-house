# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Concept sums and drawings: how the shell steps up over the truck bed on a gooseneck, and the joint details.

Run:  python sim/shell-joints/step.py     writes step.json, step.png and details.png
Shape from the gooseneck study before its review (2026-12-24), provisional. Everything here is concept level.
"""
import json
from pathlib import Path
import joints as J
HERE = Path(__file__).resolve().parent
S = dict(lower_outside=5950, lower_floor=837, deck_up=1063, deck_clear=2650, deck_headroom=1377, roof_line=3547, rails=1500, neck_length=2300)
NECK = dict(moment_1g=17.3e6, I=2 * 25.8e6, E=210000.)      # Nmm for the house at the cap and mm4 of two 8 in 18 lb/ft steel beams; moment from the gooseneck study, I ASSUMED from memory
SKIN = dict(E=18000., G=3500., t=J.OD + J.ID)               # both skins of one side wall; shear modulus ASSUMED
KT = 3.0                                                    # stress rise at the inside corner of the step, ASSUMED for a rounded corner


def sums():
    """Two bounds: the side walls work alone, or together with the full width of roof and deck floor. The hitch pushes the neck up, so the inside corner of the step is pulled; it is pressed only when the house rebounds, ASSUMED 1 g."""
    d = J.F + S["deck_headroom"] + J.R; t = SKIN["t"]; L = S["neck_length"]; b = J.v("body_width"); steel = 3 * NECK["E"] * NECK["I"] / L ** 3; wrinkle = .5 * (SKIN["E"] * 9.6 * 6.4) ** (1 / 3)
    out = dict(deck_wall_depth_mm=d, underside_of_deck_above_road_mm=S["lower_floor"] + S["deck_up"] - J.F, skin_buckles_on_XPS_at_MPa=wrinkle, doublers_kg=2 * 2 * .4 * .4 * .002 * 1900)
    for name, I in (("walls alone", 2 * t * d ** 3 / 12), ("walls with roof and floor", 2 * t * d ** 3 / 12 + 2 * b * t * (d / 2 - 65) ** 2)):
        wall = 1 / (L ** 3 / (3 * SKIN["E"] * I) + 1.2 * L / (SKIN["G"] * 2 * t * d)); share = wall / (wall + steel); s = share * NECK["moment_1g"] * (d / 2) / I * KT
        out[name] = dict(share_of_neck_moment=share, corner_pull_at_3g_MPa=3 * s, pull_safety=150 / (3 * s), corner_press_at_1g_rebound_MPa=s, press_safety=wrinkle / s, pull_safety_with_2mm_doublers=150 / (3 * s) * (t + 4) / t)
    return out


def weight():
    """Glass-fibre angles and their glue at the panel edges, kg. Glue 0.3 mm thick under every leg, 1,200 kg/m3, ASSUMED."""
    kg = lambda width, t: width / 1e3 * (t * 1.9 + .3 * 1.2); inside = kg(80, 2.0); per = dict(floor=kg(J.F + 120, 2.0) + inside, roof=kg(J.R + 120, 1.5) + inside, corner=kg(J.W + 120, 1.5) + inside, step=kg(120, 2.0) + inside)      # the corner angle covers the end wall's open edge
    L, B, H = 6.7, 2.42, 2.7; lo, dk = S["lower_outside"] / 1e3, S["deck_clear"] / 1e3; hd = (S["deck_headroom"] + J.R + J.F) / 1e3
    m = dict(present_body=dict(floor=2 * (L + B), roof=2 * (L + B), corner=4 * H, step=0), gooseneck=dict(floor=2 * lo + 2 * B + 2 * dk + B, roof=2 * (lo + dk + B), corner=2 * H + 2 * hd + 2 * S["deck_up"] / 1e3, step=B))
    return dict(kg_per_m=per, metres=m, kg={k: sum(per[q] * x for q, x in v.items()) for k, v in m.items()}, wall_study_allowed_for_the_same_edges_kg=1.2 * 4 * (L + B + H))


COL = dict(xps="#9ecae1", pvc="#3182bd", grp="#222222", tape="#bdbdbd", epdm="#756bb1", core_frame="#c7e9c0", glass="#41b6c4", gap="#edf8fb", vac="#edf8fb", spacer="#f16913", steel="#d94801", inox="#d94801", al="#fdae6b", glue="#fee391", hollow="#756bb1", seal="#41b6c4")


def draw(o):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    fig, ax = plt.subplots(2, 3, figsize=(14, 9.5), layout="constrained")
    show = [("wall to floor", (-40, 330, -45, 330), "outside", [("glass-fibre angle 2 mm, outside,\nlaps 60 mm over wall and floor", (-1, 175), (60, 300)), ("glass-fibre angle 40 x 40 x 2 mm, inside", (170, F_ + 1), (185, 205)), ("XPS", (70, 70), None), ("firm PVC 20 mm", (260, 126), None), ("XPS", (70, 230), None)]),
            ("wall to roof", (-40, 330, -45, 330), "outside", [("glass-fibre angle 1.5 mm", (-1, 170), (70, 300)), ("inside angle 40 x 40 x 2 mm", (170, J.R + 1), (185, 200)), ("PVC 120 mm", (230, 60), None), ("XPS", (70, 230), None)]),
            ("wall corner", (-40, 330, -45, 330), "outside", [("glass-fibre angle", (-1, 170), (70, 310)), ("inside angle", (170, J.W + 1), (200, 215)), ("long wall runs through", (70, 250), None), ("end wall", (250, 70), None)]),
            ("window edge", (-40, 260, 300, 560), "outside", [("closing strip 3 mm", (20, 398.5), (150, 330)), ("foam-filled glass-fibre frame", (85, 415), (150, 420)), ("rubber", (52, 446), (150, 455)), ("vacuum pane outside,\nlaminated pane inside", (65, 520), (130, 520)), ("wall", (70, 340), None)]),
            ("skylight edge", (-140, 220, 260, 520), "outside", [("glass", (-68, 500), (30, 495)), ("curb: 100 mm PVC foam,\nglass-fibre skins", (-40, 380), (-130, 278)), ("roof", (60, 330), None)]),
            ("wheel cover", (-40, 520, -45, 420), "outside", [("wall's inner skin stops here", (137, 235), (170, 350)), ("cover 40 mm PVC foam", (240, 218), (180, 290)), ("tyre space, outdoors", (150, 80), None), ("floor", (430, 70), None)])]
    for a, (g, lim, _, notes) in zip(ax.flat, show):
        f, args, *_ = J.JOINTS[g][J.CHOSEN[g]]; b, _ = f(*args)
        for x0, x1, y0, y1, m in b:
            if isinstance(m, int): a.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc="#fff5eb" if m == J.IN else "white", ec="none"))
            else: a.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=COL[m], ec=COL[m], lw=.8 if m == "grp" else 0))
        for s, p, q in notes:
            if q is None: a.text(*p, s, fontsize=8, ha="center", va="center", color="white" if "firm" in s or "PVC 120" in s else "black")
            else: a.annotate(s, p, q, fontsize=8, arrowprops=dict(arrowstyle="-", lw=.8), va="center", bbox=dict(fc="white", ec="none", alpha=.8, pad=1))
        a.set_xlim(lim[0], lim[1]); a.set_ylim(*((lim[3], lim[2]) if g == "wall to roof" else (lim[2], lim[3]))); a.set_aspect("equal"); a.set_title(f"{g[0].upper()}{g[1:]}", fontsize=11); a.tick_params(labelsize=7)
    fig.suptitle("Joint details, mm. Outdoors white, room cream. All parts are design proposals (ASSUMED). No metal crosses the foam.", fontsize=11); fig.savefig(HERE / "details.png", dpi=110); plt.close(fig)
    fig, a = plt.subplots(figsize=(12, 5.6), layout="constrained"); fl, dk = S["lower_floor"], S["lower_floor"] + S["deck_up"]; W, F, R = J.W, J.F, J.R; top = S["roof_line"]; xl = S["deck_clear"]; x1 = xl + S["lower_outside"]
    rect = lambda x, y, w, h, c, **k: a.add_patch(Rectangle((x, y), w, h, fc=c, **k))
    rect(0, top - R, x1, R, COL["pvc"]); rect(0, dk - F, W, top - R - dk + F, COL["xps"]); rect(0, dk - F, xl + W, F, COL["xps"]); rect(xl, fl - F, W, dk - fl, COL["xps"]); rect(xl, fl - F, x1 - xl, F, COL["xps"]); rect(x1 - W, fl, W, top - R - fl, COL["xps"])
    rect(100, dk - F - 207, xl - 100, 207, "#fdae6b"); rect(xl - 207, fl - F - 254, 207, dk - fl + 254, "#fdae6b"); rect(xl - 207, fl - F - 254, x1 - xl + 207, 254, "#fdae6b")
    rect(xl - 200, dk - F - 0, 400, 400, "none", ec="#d94801", lw=2, ls="--")
    a.annotate("2 mm doublers inside and outside on both side walls,\nrounded corner, no opening within 0.5 m", (xl + 200, dk + 200), (xl + 700, dk + 650), fontsize=9, arrowprops=dict(arrowstyle="-")); a.annotate("deck floor and lower front wall lap over each other;\nangles inside and outside as at every other joint", (xl + 70, dk - 60), (xl + 700, dk - 350), fontsize=9, arrowprops=dict(arrowstyle="-"))
    a.annotate("steel neck stays outdoors, glued to the deck\nthrough 5 mm of elastic glue", (1300, dk - F - 100), (300, fl + 150), fontsize=9, arrowprops=dict(arrowstyle="-")); a.text(1300, dk + 600, "sleeping deck, 1.38 m headroom", ha="center", fontsize=9); a.text(xl + 3000, fl + 500, "lower room, 2.44 m high", ha="center", fontsize=9)
    a.plot([-300, x1 + 200], [0, 0], color="#888"); a.set_xlim(-300, x1 + 200); a.set_ylim(-50, top + 150); a.set_aspect("equal"); a.set_xlabel("mm"); a.set_title("Shell stepping up over the truck bed, lengthwise section. Provisional shape, concept only", fontsize=11); fig.savefig(HERE / "step.png", dpi=110); plt.close(fig)


F_ = J.F
if __name__ == "__main__":
    o = dict(sums(), weight=weight()); draw(o); print(json.dumps(o, indent=1)); (HERE / "step.json").write_text(json.dumps(o, indent=1) + "\n", encoding="utf-8", newline="\n")
