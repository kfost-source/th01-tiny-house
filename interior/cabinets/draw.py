# SPDX-License-Identifier: GPL-3.0-or-later
"""Drawings of the two cupboards from cabinets.yaml.   python interior/cabinets/draw.py      needs matplotlib. Sizes in mm; not a shop drawing."""
from pathlib import Path
import matplotlib; matplotlib.use("svg"); matplotlib.rcParams["svg.hashsalt"] = "th01"
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle
import cabinets as K

HERE = Path(__file__).resolve().parent; INK, SOFT, PAPER, AL, OAK, STEEL, HOT = "#26302b", "#6b746e", "#fbfaf6", "#dfe4e4", "#d9b98f", "#8d989c", "#b4501e"


def page(title, sub, w=15, h=9.4): f = plt.figure(figsize=(w, h), facecolor=PAPER); f.text(.03, .945, title, size=19, weight="bold", color=INK); f.text(.03, .915, sub, size=10.5, color=SOFT); return f
def view(f, box, xl, yl, title): a = f.add_axes(box); a.set_xlim(*xl); a.set_ylim(*yl); a.set_aspect("equal"); a.axis("off"); a.set_title(title, size=11.5, weight="bold", color=INK, loc="left"); return a
def R(a, x0, x1, y0, y1, fc=AL, ec=INK, lw=1, **k): a.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=fc, ec=ec, lw=lw, **k))


def dim(a, x0, y0, x1, y1, t, off=0):
    a.annotate("", (x0, y0), (x1, y1), arrowprops=dict(arrowstyle="<->", color=SOFT, lw=.9, shrinkA=0, shrinkB=0)); v = x0 == x1
    a.text((x0 + x1) / 2 - (14 if v else 0), (y0 + y1) / 2 + (0 if v else 10) + off, t, size=9, color=INK, rotation=90 if v else 0, ha="right" if v else "center", va="center" if v else "bottom")


def note(a, xy, to, t, ha="left"): a.annotate(t, xy, to, size=9, color=INK, ha=ha, va="center", arrowprops=dict(arrowstyle="-", color=SOFT, lw=.8, shrinkA=2, shrinkB=0))


def details(f, y, h):
    a = view(f, [.03, y, .29, h], (-12, 128), (-24, 62), "Corner joint"); R(a, 0, 15, -12, 60); R(a, 15, 85, 15, 30); [R(a, x, x + .1, 15, 30, lw=.4) for x in range(21, 85, 6)]; [R(a, 0, 15, z, z + .1, lw=.4) for z in range(-6, 60, 6)]
    R(a, 15, 40, 13, 15, STEEL); R(a, 15, 17, -10, 13, STEEL); R(a, 0, 15, 60, 61.5, STEEL); note(a, (30, 14), (46, 3), "aluminium angle 25 x 25 x 1,\nglued both ways, 2 rivets each end"); note(a, (12, 61), (24, 52), "every cut edge capped and glued,\nso no steam enters the comb"); a.text(90, 22, "15 mm board,\n0.5 mm skins", size=9, color=SOFT, va="center")
    a = view(f, [.355, y, .29, h], (-12, 128), (-24, 62), "Hinge and latch screws"); R(a, 0, 90, 15, 30); [R(a, x, x + .1, 15, 30, lw=.4) for x in list(range(6, 36, 6)) + list(range(60, 90, 6))]; R(a, 40, 55, 15, 30, "#c9a77a"); R(a, 44.5, 50.5, 17, 30, STEEL); R(a, 45.5, 49.5, 19, 42, "#ffffff"); R(a, 30, 65, 30, 33, STEEL); R(a, 43, 52, 42, 45, STEEL)
    note(a, (41, 18), (6, 3), "hole 15 mm filled with epoxy"); note(a, (48, 18), (54, -8), "M5 nut set in it. Never a screw\nin the 0.5 mm skin alone"); a.text(68, 40, "hinge plate", size=9, color=SOFT)
    a = view(f, [.68, y, .29, h], (-62, 78), (-24, 62), "Fixing to the house wall"); R(a, 0, 1.5, -20, 60, "#7d8f88"); R(a, -60, 0, -20, 60, "#f1efe6", "none"); a.text(-31, 48, "house wall, foam", size=9, color=SOFT, ha="center"); R(a, -4, 0, -4, 44, STEEL); R(a, 6.5, 21.5, -14, 55); R(a, 1.5, 6.5, 8, 32, "#55605b"); R(a, -4, 27, 17, 23, "#ffffff"); R(a, 21.5, 24, 9, 31, STEEL); R(a, 24, 29, 14, 26, STEEL)
    note(a, (-2, 0), (-58, -12), "plate behind the skin:\nthe shell work must place it"); note(a, (28, 20), (34, 38), "M6 with a wide washer"); note(a, (4, 10), (28, -8), "5 mm spacer, air behind"); note(a, (15, 50), (34, 54), "rail of the cupboard")


def overhead():
    q = K.C["cupboards"]["overhead cupboard"]; W, D, H = (q["outer"][k] for k in "WDH"); r = K.cupboard("overhead cupboard", "aluminium honeycomb"); l = K.road("aluminium honeycomb")
    f = page("Overhead cupboard over the hob", f"{W} x {D} x {H} mm. Holds 25 kg. Weighs {r['total']} kg complete, {r['board_kg']} kg of it board with edges and joints. Calculated, not built.")
    a = view(f, [.03, .39, .38, .47], (-130, 780), (-120, 790), "Front, left door taken off"); R(a, 0, 15, 0, H); R(a, W - 15, W, 0, H); R(a, 15, W - 15, 0, 15); R(a, 15, W - 15, H - 10, H); R(a, 15, W - 15, 360, 370); [R(a, 15, W / 2, z, z + 90, "#eceeea") for z in (H - 105, 30)]; [R(a, 15, W / 2, z, z + 40, "#ffffff") for z in (15, 370)]
    for z in (75, H - 60): [a.add_patch(Circle((x, z), 7, fc=HOT, ec="none")) for x in (40, 230)]
    R(a, W / 2 + 2, W - 2, 3, H - 3, "#e4e2d8"); [a.add_patch(Circle((W / 2 + 30, z), 9, fc=INK, ec="none")) for z in (70, 390)]; [R(a, W - 34, W - 6, z - 20, z + 20, STEEL) for z in (110, H - 110)]
    [a.plot([x, x], [0, H + 25], color=INK, lw=1, ls=(0, (4, 3))) for x in (70, 190)]; note(a, (70, 230), (-125, 230), "hood\nduct"); dim(a, 0, -45, W, -45, f"{W}", -42); dim(a, -50, 0, -50, H, f"{H}"); note(a, (40, H - 60), (-125, 610), "8 bolts\nM6, 4 up,\n4 down"); note(a, (40, 385), (60, 300), "lip 40 mm"); note(a, (W / 2 + 30, 390), (W / 2 + 60, 340), "two push latches\non each door"); note(a, (W - 20, H - 110), (W + 25, H - 60), "hinge on\nset-in nuts")
    a = view(f, [.42, .39, .24, .47], (-90, 480), (-120, 790), "From the side, cut"); w = 330; R(a, w, w + 45, -60, H + 40, "#f1efe6"); R(a, w, w + 2, -60, H + 40, "#7d8f88"); o = w - 5 - D; R(a, o, o + 15, 3, H - 3, "#e4e2d8"); R(a, o + 20, w - 5, 0, 15); R(a, o + 20, w - 5, H - 10, H); R(a, o + 20, w - 20, 360, 370); [R(a, w - 20, w - 5, z, z + 90) for z in (H - 105, 30)]; [R(a, w - 32, w + 6, z - 3, z + 3, HOT, "none") for z in (75, H - 60)]; R(a, o + 20, w - 5, -5, 0, STEEL); [R(a, o + 20, o + 30, z, z + 40) for z in (15, 370)]
    dim(a, o, -50, w - 5, -50, f"{D}", -42); note(a, (o + 150, -3), (o + 60, 190), "steel sheet with 5 mm\nof air, over the hob"); a.text(w + 50, 400, "house\nwall", size=9, color=SOFT)
    f.text(.69, .865, "On the road", size=11.5, weight="bold", color=INK)
    for i, (n, v) in enumerate((("Counted, with 25 kg and hood", f"{l['mass']} kg"), ("At 3 g up or down", f"{l['down']:,} N"), ("At 0.8 g along the house", f"{l['forward']} N"), ("At 0.5 g away from the wall", f"{l['side']} N"), ("Each bolt, one of eight open: pull", f"{l['bolt_pull']} N"), ("Each bolt, one of eight open: shear", f"{l['bolt_shear']} N"), ("Hinge screw, other hinge open: pull", f"{l['hinge_screw_pull']} N"), ("Latch, other latch open", f"{l['door_latch']} N"))): f.text(.69, .83 - i * .031, n, size=10, color=SOFT); f.text(.95, .83 - i * .031, v, size=10, color=INK, ha="right")
    f.text(.69, .575, "Small loads for the bolts. The set-in nuts, the glue\nand the plate in the house wall are not tested.", size=10, color=INK, va="top", linespacing=1.5); f.text(.69, .505, f"By part: board {r['kg']['panel']}, edges {r['kg']['edges']}, joints {r['kg']['joints']},\nset-in nuts {r['kg']['fixings']}, paint {r['kg']['finish']}, fittings {r['kg']['fittings']} kg", size=10, color=SOFT, va="top", linespacing=1.5)
    details(f, .04, .30); f.savefig(HERE / "overhead-cupboard.svg", facecolor=PAPER); plt.close(f)


def hob():
    q = K.C["cupboards"]["hob cupboard"]; W, D, H = (q["outer"][k] for k in "WDH"); r = K.cupboard("hob cupboard", "aluminium honeycomb"); d = q["drawers"]; dw, dd = K.size(d["width"], q), K.size(d["depth"], q); fh = (H - 114) / 3
    f = page("Hob cupboard, a type that can change size", f"Drawn at W {W}, D {D}, H {H} mm. Weighs {r['total']} kg complete without worktop and hob, {r['board_kg']} kg of it board with edges and joints. Calculated, not built.", h=7.4)
    a = view(f, [.03, .08, .32, .78], (-140, 760), (-130, 990), "Front, top drawer taken off"); R(a, 0, W, H - 20, H, "#3c4a43"); R(a, 0, 15, 0, H - 20); R(a, W, W + 15, 0, H - 20, "#ffffff", ls="--"); R(a, 15, W, 0, 80, "#c9cdc8"); R(a, 15, W, H - 110, H - 20); R(a, 15, 105, 250, 650, "#f0d6c8"); R(a, 125, 140, 80, H - 110)
    for i in (0, 1): R(a, 3, W - 3, 84 + i * (fh + 3), 84 + i * (fh + 3) + fh, OAK); [a.add_patch(Circle((x, 84 + i * (fh + 3) + fh - 35), 9, fc=INK, ec="none")) for x in (120, W - 120)]
    z = 84 + 2 * (fh + 3); R(a, 153, 153 + dw, z + 15, z + 145, "#efe3cf"); [R(a, x, x + 13, z + 60, z + 105, STEEL) for x in (140, 153 + dw)]
    [R(a, 140, W, 84 + i * (fh + 3) - 20, 84 + i * (fh + 3) + 20) for i in (2,)]; dim(a, 0, -45, W, -45, f"W = {W}", -46); dim(a, -45, 0, -45, H, f"H = {H}"); note(a, (W + 8, 480), (W + 35, 560), "bay panel,\nalready there"); note(a, (300, 84 + fh - 35), (200, 200), ""); a.text(300, 180, "oak fronts, two latches each", size=9, ha="center", color=INK)
    a = view(f, [.36, .08, .30, .78], (-90, 760), (-130, 990), "From the side, cut"); w = D + 5; R(a, w, w + 45, -30, H + 60, "#f1efe6"); R(a, w, w + 2, -30, H + 60, "#7d8f88"); R(a, -8, D, H - 20, H, "#3c4a43"); R(a, D - 252, D, 0, 175, "#d6d8d4"); a.text(D - 126, 88, "wheel cover\n252 x 175", size=9, ha="center", va="center", color=INK); R(a, 40, 55, 0, 80)
    for i in range(3): z = 84 + i * (fh + 3); x = dd - d["short_by"][2 - i]; R(a, 0, 15, z, z + fh, OAK); R(a, 15, 15 + x, z + (15 if i else 10), z + (145 if i else 140), "#efe3cf")
    [R(a, D - 15, D, z, z + 90) for z in (H - 115, 380)]; dim(a, 0, -45, D, -45, f"D = {D}", -46); note(a, (D - 7, 430), (D - 90, 370), "rails to\nthe wall", ha="right")
    f.text(.69, .83, "What changes with the size", size=11.5, weight="bold", color=INK); k0 = r["total"]
    rows = []
    for t, c in (("100 mm wider", dict(W=W + 100)), ("60 mm less deep", dict(D=D - 60)), ("one with 1,000 mm width", dict(W=1000))): old = dict(q["outer"]); q["outer"].update(c); rows.append((t, f"{K.cupboard('hob cupboard', 'aluminium honeycomb')['total'] - k0:+.1f} kg")); q["outer"].update(old)
    for i, (n, v) in enumerate(rows): f.text(.69, .79 - i * .042, n, size=10, color=SOFT); f.text(.93, .79 - i * .042, v, size=10, color=INK, ha="right")
    f.text(.69, .635, "Stays the same", size=11.5, weight="bold", color=INK); f.text(.69, .61, "Corner joints, closed edges, set-in nuts, 5 mm of air at the wall,\ntwo latches on each drawer, no board floor (the drawers hang on\nthe sides), worktop fixed from below.", size=10, color=SOFT, va="top", linespacing=1.55)
    f.text(.69, .455, "Not here", size=11.5, weight="bold", color=INK); f.text(.69, .43, "The board may not get hotter than 60 °C unless ordered for more.\nThe pink part is the room heater's opening: steel sheet and an air\ngap around it, by the heater maker's rules. The kitchen fire study\nmay move the hob.", size=10, color=SOFT, va="top", linespacing=1.55)
    f.text(.69, .235, f"By part: board {r['kg']['panel']}, edges {r['kg']['edges']}, joints {r['kg']['joints']}, set-in nuts {r['kg']['fixings']},\npaint and oak {r['kg']['finish']}, drawer boxes {r['kg']['drawer boxes']}, slides and fittings {r['kg']['fittings']} kg", size=10, color=SOFT, va="top", linespacing=1.55); f.savefig(HERE / "hob-cupboard.svg", facecolor=PAPER); plt.close(f)


if __name__ == "__main__": overhead(); hob()
