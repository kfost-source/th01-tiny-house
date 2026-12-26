# SPDX-License-Identifier: GPL-3.0-or-later
"""Tank trays, straps and used-water drains: loads, stresses, weight, drawing.  python water/plumbing/supports.py
Every tank is taken FULL, although it travels empty: somebody will forget. Loads from SAF-06: 3 g up and down, 0.8 g braking, 0.5 g sideways; 1.5 on yield."""
import json, math
from pathlib import Path
import empties as C
HERE = Path(__file__).parent; D = C.load(); G = 9.81; STOP, SIDE, DOWN, UP = .8, .5, 3.0, 2.0      # up: 3 g less the weight itself
WEB = dict(kg=.5, wll_n=3114, src="Lift-All ratchet strap 1 in, 15 ft, hooks, 700 lb, 1.1 lb, L446A101, SOURCED (https://airgas.com/product/Tools-and-Hardware/MRO-%26-Plant-Maintenance/Material-Handling-Pulling-Lifting-%26-Leveling/p/L446A101); the page also says 1k load, so ask which it is")
CATCH = {"front wall": [(0, 1720), (0, 2070)], "door-side wall": [(120, 2146), (400, 2146)], "posts on the floor": [(100, 1665), (380, 1665)]}      # x, y of what carries the small tank under the stairs (x 10 to 470, y 1,650 to 2,140, bottom z 440, 30 L); two posts stand in the wool of the heater's box, clear of the pipes at x 440 and 600
TIES, STRAPS = (2270, 2590, 2890), ((2330, 2430), (2840, 2940))
def feet_up():
    """N up on each cross tie's end, the worst of every way to lose one strap of each pair. Equal pull at both ends of a strap; the long beam taken as cut over the middle tie; the tank's weight not taken off."""
    e = strap_end(FULL, 2); a, b, c = TIES; most = dict.fromkeys(TIES, 0)
    for s in STRAPS[0]:
        for r in STRAPS[1]: now = {a: e * (b - s) / (b - a), b: e * (s - a) / (b - a) + e * (c - r) / (c - b), c: e * (r - b) / (c - b)}; most = {k: max(v, now[k]) for k, v in most.items()}
    return most
def catch_tank():
    """Stiff shelf on six points, only straight down: the largest force on one of them at 3 g and 1.5 with any one lost (SAF-08), full. It rides empty; the points are sized full all the same."""
    import numpy as np; p = [q for v in CATCH.values() for q in v]; f = 34 * G * DOWN * 1.5; worst = 0
    for lost in range(-1, len(p)):
        q = np.array([s for i, s in enumerate(p) if i != lost], float); a = np.c_[np.ones(len(q)), q - (240, 1895)].T; r = a.T @ np.linalg.solve(a @ a.T, [f, 0, 0]); worst = max(worst, abs(r).max())
    return dict(full_kg=34, largest_on_one_point_n=round(worst), along_n=round(34 * G * STOP * 1.5), across_n=round(34 * G * SIDE * 1.5), post_foot_mpa=round(worst / (4 * 37 * 3), 1), kg=1.4)      # two posts of angle 40 x 40 x 3 and a rail between them, 0.6 kg a metre, feet; kg ASSUMED


LONG = (D["water_tanks"]["drinking"]["x"][1] - D["water_tanks"]["drinking"]["x"][0]) / 1000; FULL = D["water_tanks"]["drinking"]["litres"] + 17      # m; kg with tank and tray
LOW, FRONT, PULL = D["water_tanks"]["drinking"]["y_low"][1] - 262, 755, 751                    # mm: width of the tank's low part; y where everything of the tank ends, 7 mm short of the garden's front rail and feet (y 762); y where the straps hook on
MID = (262 + PULL) / 2                                                       # y halfway between the straps' two ends
def strap_end(kg, places): return kg * G * DOWN * 1.5 / 2 / places                # N on each end of the strap that is left: 3 g up, 1.5 on it (SAF-08), two straps side by side at each place and one of them lost; the tank's own weight is not taken off
def angle(b, t=3): a = b * t + (b - t) * t; c = (b * t * t / 2 + (b - t) * t * (t + (b - t) / 2)) / a; i = b * t ** 3 / 12 + b * t * (c - t / 2) ** 2 + t * (b - t) ** 3 / 12 + (b - t) * t * (t + (b - t) / 2 - c) ** 2; return dict(kg_m=a * 2.7e-3, z_mm3=i / (b - c))      # equal aluminium angle
LIMIT = 160                                                                  # 6061-T6, 240 MPa yield from memory, over 1.5; no welds, no holes in the middle third
PIPE = {"1 1/4 in": .655, "1 1/2 in": .774, "3 in": 2.08}                      # kg/m, schedule 40 PVC, SOURCED: https://www.westlakepipe.com/sites/default/files/PL-LC-001-US-EN-0522.1_D1785-D2665.pdf
THIN = {"1 1/4 in": math.pi * 38.2 * 1.8 * .91e-3, "1 1/2 in": math.pi * 48.2 * 1.8 * .91e-3}      # kg/m, 40 and 50 x 1.8 mm PP drain pipe, CALCULATED; only where a hand reaches every joint
VENT = math.pi * 30.2 * 1.8 * .91e-3                                          # kg/m, 32 x 1.8 mm PP drain pipe, CALCULATED; carries air only


def beam(load_n, m, sec): return round(load_n * m / 8 / sec["z_mm3"] * 1e3)      # MPa, evenly loaded, resting at both ends


def tray(load_kg_m2, span_m, g=1.0):
    """Two aluminium skins of 0.5 mm glued to the 30 mm foam (XPS) that the tank needs anyway, held at two edges. MPa in the skins, MPa of shear in the foam, mm of sag."""
    q = load_kg_m2 * G * g; d, t = .0305, .0005; ei = 70e9 * t * d * d / 2; return dict(skin_mpa=round(q * span_m ** 2 / 8 / d / t / 1e6, 1), foam_shear_mpa=round(q * span_m / 2 / d / 1e6, 3), sag_mm=round((5 * q * span_m ** 4 / 384 / ei + q * span_m ** 2 / 8 / (FOAM_G * d)) * 1000, 1))
SKINS = 3.2                                                                  # kg/m2, two skins of 0.5 mm and glue, CALCULATED; the foam is counted with the heated covers
FOAM_G, FOAM_SHEAR = 8e6, .20                                                # Pa, MPa: shear stiffness and strength of XPS of 300 kPa, ASSUMED from memory
EDGE = angle(30)
def wedge(x, y): return x * y * (.04 * x / 2 + .02 * y / 4) * 35                 # kg of foam that fills the slope under a floor falling 4% and 2%, so that all of it is carried


def slung(kg, box, wall, litres):
    """Tank lying with its whole floor on its tray; the tray hangs by an angle along both long edges, four hangers each. Angle and hangers lie within the 30 mm of side foam, so nothing stands outside the tank's own outline."""
    x, y = (box[1] - box[0]) / 1000, (box[3] - box[2]) / 1000; m = kg + litres; rest, bump = tray(m / x / y, x), tray(m / x / y, x, DOWN); each = m * G * DOWN / 8
    return dict(full_kg=round(m), rest=rest, at_3g=bump, edge_mpa=beam(each, y / 4, EDGE), hanger_n=round(each), stop_n=round(m * G * STOP), side_n=round(m * G * SIDE), kg=round(x * y * SKINS + 2 * y * EDGE["kg_m"] + 8 * .15 + .6 + wedge(x, y), 1))      # 0.15 kg for hanger and bolts, four corner stops of 0.15 kg


def walls_mpa():
    """Front dirty tank, 90% full by mistake, 3 g and 1.5 (SAF-08). Lid: water thrown up at 2 g over the weight, strip between two welded inner walls, 355 mm. Inner wall: water on one side only, 0.5 g sideways across the widest cell, held at floor and lid. MPa; polyethylene gives way at about 20 (from memory)"""
    t = D["used_tanks"]["front"]; ys = sorted([t["box"][2] + 30, *t["walls_y"], *t["walls_more"], t["box"][3] - 30]); wide = max(b - a for a, b in zip(ys, ys[1:])) / 1000; h = .163; up = 1000 * G * h * UP * 1.5; side = 1000 * G * (h / 2 + SIDE * wide / 2) * 1.5; tall = .2
    return dict(widest_cell_mm=round(wide * 1000), lid=round(6 * up * wide ** 2 / 12 / (t["wall_mm"] / 1000) ** 2 / 1e6, 1), lid_if_4_mm=round(6 * up * wide ** 2 / 12 / .004 ** 2 / 1e6, 1), inner_wall=round(6 * side * tall ** 2 / 12 / (t["light_mm"] / 1000) ** 2 / 1e6, 1))


def shell_kg(t):
    x, y, z = ((t["box"][i + 1] - t["box"][i]) / 1000 - (.06, .06, .03)[i // 2] for i in (0, 2, 4)); c = t.get("toilet_chamber"); inner = (len(t["walls_y"]) + len(t.get("walls_more", []))) * x * z
    w = t.get("light_mm", t["wall_mm"])      # floor (it lies on its tray everywhere), sides and inner walls; the lid keeps wall_mm
    return round((x * y * t["wall_mm"] + (x * y + 2 * (x + y) * z + inner) * w) * .95 + (4.7 if c else 2.0), 1)      # valve seat, ports, flanges and the two tubes: 4.7 fits the 14 kg of the old waste tank, 2.0 ASSUMED


def main():
    t = D["used_tanks"]; l = C.used_litres(D); f, r = (sum(v for k, v in l.items() if k.startswith(n)) for n in ("front", "rear")); o = {}; kf, kr = shell_kg(t["front"]), shell_kg(t["rear"])
    o["front tank"] = slung(kf, t["front"]["box"], t["front"]["wall_mm"], f); o["rear tank"] = slung(kr, t["rear"]["box"], t["rear"]["wall_mm"], r)
    # Drinking tank with a step: low part y 262 to 740, floor at 150; 202 mm of it reach over the wheel cover (top at 172), floor at 208. One tray of the same kind under both, on two rows of legs at y 262 and 740.
    # From the tank to the front: 10 mm of air, in which it may bulge, tray side 0.8 within y 750, strap 2.5 or stop 5, end at y 755. Buckles lie on top of the tank. The front legs' feet, y 712 to 752, stand on the ties over the outer bolts (y 725), which go through both
    # Three cross ties on the floor, y 262 to 752, at x 2,270, 2,590 and 2,890 (garden's two long floor plates): no foot stands on the wheel cover (it ends at y 252). What pulls up at each end: feet_up(). Two bolts at each of the six places (y 355 and 415, 665 and 725): with one bolt a place, a lost one makes the tie pry and its neighbour takes 4.6 to 7.7 kN (reviewer's sum, floor stiffness ASSUMED)
    # First tie aluminum box 40 x 40 x 4. The other two solid bars 60 x 25, bolts sunk in: the tank's drain pipe (leak_path.py) passes over them at y 660, bottom at z 37 and 50
    # End stops stand on the two long beams, not on a tie: a tie 40 mm wide would tip. The legs, 6 of 110 mm, then bend by the push in turn
    sec0 = angle(40); TIE_KG = .490 * (576 + 2 * 60 * 25) * 2.7e-3; box_z, bar_z = (40 ** 4 - 32 ** 4) / 12 / 20, 60 * 25 ** 2 / 6; feet = feet_up(); up = max(feet.values()); lever = max(PULL - 695, 385 - 262); tie_mpa = round(up * lever / min(box_z, bar_z)); tie_bolts_n = {f"x {x:,}": dict(y_385=round(2 * u * (695 - MID) / 310), y_695=round(2 * u * (MID - 385) / 310)) for x, u in feet.items()}
    reach_mpa = round(FULL * .65 * G * DOWN / LONG * .225 ** 2 / 2 / (sec0["z_mm3"] * 1e-9) / 1e6); strap_mpa = round(strap_end(FULL, 2) * 50 / sec0["z_mm3"])      # the long beams: 225 mm past the last tie, weight at 3 g and 65% of it on one row; strap at x 2,940, 50 mm past that tie
    leg_mpa = round(FULL * G * STOP * 1.5 * 110 / 12 / sec0["z_mm3"])
    m = FULL; over = 41; low = m - over; sec = angle(40); row = (low * LOW / 2 + over * (LOW + 101)) / LOW * G * DOWN      # N on the row beside the wheel cover
    o["drinking tank"] = dict(full_kg=m, rest=tray(low / LONG / LOW * 1000, LOW / 1000), at_3g=tray(low / LONG / LOW * 1000, LOW / 1000, DOWN), row_n=round(row), edge_mpa=beam(row * .32 / LONG, .32, sec), arm_mpa=round(over * G * DOWN / 3 * .101 / sec["z_mm3"] * 1e3), tie_mpa=tie_mpa, tie_bolts_n=tie_bolts_n, beam_past_the_last_tie_mpa=reach_mpa, beam_under_the_last_strap_mpa=strap_mpa, bolts_a_place=2, bolt_with_its_partner_lost_n=5000, leg_mpa=leg_mpa, webs=4, up_n=round(m * G * UP), strap_end_n=round(strap_end(m, 2)), web_share=round(strap_end(m, 2) / WEB["wll_n"], 2), one_end_stop_left_n=round(m * G * STOP * 1.5), one_side_stop_left_n=round(m * G * SIDE * 1.5), one_side_stop_left_mpa=round(m * G * SIDE * 1.5 * 40 / (120 * 5 ** 2 / 6)),      # stop: angle of 5 mm, 120 wide, pushed 40 mm over the beam
                              
                              kg=round(LONG * .68 * (SKINS + 1.05) + 2 * (LONG + .68) * .32 * .8 * 2.7 + (2 * LONG + 3 * .17 + 3 * .12 + 3 * .2) * sec["kg_m"] + TIE_KG + .8 + 4 * WEB["kg"] + 8 * .06 + 8 * .1 + .3 + LONG * .68 * .0055 * 35, 1))      # tray, its sides as high as the tank, 0.8 mm; rows, legs, arms; feet and bolts; webs, anchors, stops; 40 mm drain and two sensors
    # Narrow garden tank (51 kg): two U-shaped strips 60 x 8 under it, turned up 80 mm at both ends, x 1,970 to 2,158; push taken 50 mm up, one strip lost
    u_kg = 2 * (.188 + 2 * .08) * .06 * .008 * 2700; u_mpa = round(51 * G * STOP * 1.5 * 50 / (60 * 8 ** 2 / 6))
    o["garden tanks"] = dict(full_kg=180, webs=4, up_n=round(180 * G * UP), strap_end_n=round(strap_end(180 * .284 / .389, 1)), web_share=round(strap_end(180 * .284 / .389, 1) / WEB["wll_n"], 2), stop_n=round(180 * G * STOP), side_n=round(180 * G * SIDE), kg=round(4 * WEB["kg"] + 8 * .06 + 6 * .1 + u_kg, 1), narrow_tank_stop_mpa=u_mpa, narrow_tank_along_n=round(51 * G * STOP * 1.5), narrow_tank_across_n=round(51 * G * SIDE * 1.5)); o["vessels, feed tank, flush cup"] = dict(kg=.8, treatment_kg=48, treatment_along_n=round(48 * G * STOP * 1.5), treatment_across_n=round(48 * G * SIDE * 1.5))
    o["catch tank under the stairs"] = catch_tank()
    straps = round(sum(v["kg"] for v in o.values()), 1)
    dr = {q["id"]: round(q["m"] * (THIN if q.get("thin") else PIPE)[q["size"]], 2) for q in D["used"]}; dr |= {"three vents, two and two joined at the ceiling, two through the roof": round(7.2 * VENT, 2), "six dry traps": 1.2, "capped funnel": .2, "backwater valve and two hand valves": .8, "hose to pump the garden low": .3, "fittings": .8, "caps and hose ends": .5}
    old = round(6.8 * PIPE["1 1/2 in"] + 2.1 * PIPE["1 1/4 in"] + .62, 1); drains = round(sum(dr.values()), 1)
    out = dict(loads=o, front_tank_walls_mpa=walls_mpa(), straps_kg=straps, straps_kg_before=15, drains=dr, drains_kg=drains, drains_kg_before=11, first_drawing_pipe_kg=old, tanks_kg=dict(front=kf, front_before=14, rear=kr, rear_before=8.4, second_dump_valve=.8),
               net_kg=round(straps - 15 + drains - 11 + kf - 14 + kr - 8.4 + .8, 1)); (HERE / "supports.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    for k, v in out.items(): print(k, v)
    return out


def draw(out):
    import matplotlib; matplotlib.use("Agg"); matplotlib.rcParams["svg.hashsalt"] = "th01"; import matplotlib.pyplot as plt; from matplotlib.patches import Rectangle as R
    f, (a, b) = plt.subplots(2, 1, figsize=(15, 11), height_ratios=[3, 1.35]); t = D["used_tanks"]; T = lambda ax, x, y, s, **k: ax.text(x, y, s, **(dict(fontsize=10, ha="center", va="center", zorder=9) | k))
    a.add_patch(R((0, 0), 4676, 2146, fc="#fafaf7", ec="#777", lw=2)); T(a, 2338, 2230, "Seen from above. Sun side at the bottom, front step wall at the left. mm", fontsize=12)
    for n, x in (("front", t["front"]["box"]), ("rear", t["rear"]["box"])):
        a.add_patch(R((x[0], x[2]), x[1] - x[0], x[3] - x[2], fc="#e9e2d3", ec="#7a4a1e", lw=2))
        for ex in (x[0], x[1] - 30): a.add_patch(R((ex, x[2]), 30, x[3] - x[2], fc="#555", ec="none", zorder=4)); [a.add_patch(R((ex - 6, x[2] + (i + .5) * (x[3] - x[2]) / 4 - 25), 42, 50, fc="#111", ec="none", zorder=5)) for i in range(4)]
        for cx, sx in ((x[0], 1), (x[1], -1)):
            for cy, sy in ((x[2], 1), (x[3], -1)): a.plot([cx, cx, cx + 80 * sx], [cy + 80 * sy, cy, cy], color="#c0281c", lw=5, zorder=5)
    c = t["front"]["toilet_chamber"]; a.add_patch(R((c["x"][0], c["y"][0]), c["x"][1] - c["x"][0], c["y"][1] - c["y"][0], fc="#c9a27a", ec="#7a4a1e", lw=3, zorder=3)); [a.plot([680, 680], [920, 1305], color="#7a4a1e", lw=6, zorder=4), T(a, 630, 1140, "40 mm tubes", fontsize=8, rotation=90)]; [a.plot([t["rear"]["box"][0] + 35, t["rear"]["box"][1] - 35], [w, w], color="#7a4a1e", lw=3, ls=(0, (3, 1)), zorder=3) for w in t["rear"]["walls_y"]]; l = C.used_litres(D); T(a, 430, 1070, f"toilet\n{l['front, toilet']} L", fontsize=9); T(a, 455, 440, f"grey {l['front, grey']} L, both sides", fontsize=9); T(a, 455, 1520, "grey", fontsize=9); T(a, sum(t["rear"]["box"][:2]) / 2, 1420, f"REAR TANK under the floor\nkitchen, {l['rear, kitchen']} L", fontsize=9, bbox=dict(fc="white", ec="none", alpha=.85)); T(a, 455, 1870, "FRONT TANK under the floor", fontsize=9, bbox=dict(fc="white", ec="none", alpha=.85))
    a.add_patch(R((2170, 60), 945, 680, fc="#d9ebf8", ec="#1f6fb4", lw=2, zorder=6, alpha=.9)); T(a, 2642, 180, "DRINKING TANK, 165 L, steps over the wheel cover", fontsize=9)
    for x in (2330, 2430, 2840, 2940): a.add_patch(R((x - 12, 40), 24, 713, fc="#e07b16", zorder=7))
    for x, y in ((2160, 262), (2160, 660), (3115, 262), (3115, 660)): a.add_patch(R((x, y), 10, 80, fc="#c0281c", zorder=8))
    for x in (2450, 3000):
        for y in (45, 750): a.add_patch(R((x - 60, y), 120, 5, fc="#c0281c", zorder=8))
    for x0, x1, y0, y1 in ((1610, 1970, 5, 755), (1978, 2150, 255, 760)): a.add_patch(R((x0, y0), x1 - x0, y1 - y0, fc="#dfeedd", ec="#3b7d3b", lw=2)); [a.add_patch(R((x0 - 15, y0 + k * (y1 - y0) - 12), x1 - x0 + 30, 24, fc="#e07b16", zorder=7)) for k in (.3, .7)]
    T(a, 1790, 900, "GARDEN TANKS on the floor", fontsize=9)
    for q in D["used"]: x, y = q["at"]; a.plot(x, y, "o", ms=13, color="#222", zorder=10); T(a, x + 45, y + (62 if q["id"] != "D2" else -70), q["id"], fontsize=10, weight="bold", ha="left", bbox=dict(fc="white", ec="none", pad=.5, alpha=.8))
    for q in D["used"]: (u, v), (x, y) = q["fixture"], q["at"]; a.plot(*(([u, x, x], [v, v, y]) if q["id"] == "D7" else ([u, u, x], [v, y, y])), color="#222", lw=3, zorder=9); a.plot(u, v, "o", ms=8, mfc="white", mec="#222", zorder=10)
    a.add_patch(R((2110, 5), 1910, 247, fc="none", ec="#999", lw=1.5, ls="--", zorder=8)); a.add_patch(R((3206, 50), 997, 610, fc="none", ec="#444", lw=1.5, ls=":", zorder=8)); T(a, 3500, 560, "dosing machine", color="#444"); a.add_patch(R((3640, 310), 525, 330, fc="none", ec="#a33", lw=1.5, zorder=8)); T(a, 3925, 480, "its can", color="#a33"); a.add_patch(R((4390, 5), 263, 215, fc="#d9ebf8", ec="#1f6fb4", lw=2)); T(a, 4520, 265, "water bay"); T(a, 3700, 100, "wheel cover", fontsize=9, color="#777")
    a.set_xlim(-150, 4800); a.set_ylim(-60, 2300); a.set_aspect("equal"); a.axis("off")
    b.add_patch(R((0, -140), 4676, 140, fc="#d8cdb8")); T(b, 1500, -70, "floor"); T(b, 2338, 620, "Seen from the sun side, same scale along the house", fontsize=12)
    for x, l in ((t["front"]["box"], "front tank"), (t["rear"]["box"], "rear tank")): b.add_patch(R((x[0], x[4]), x[1] - x[0], x[5] - x[4], fc="#e9e2d3", ec="#7a4a1e", lw=2)); b.plot([x[0], x[0], x[0], x[1], x[1], x[1]], [-140, -140, x[4] - 6, x[4] - 6, -140, -140], color="#555", lw=4); T(b, (x[0] + x[1]) / 2, (x[4] + x[5]) / 2, l, fontsize=9)
    b.add_patch(R((2170, 150), 945, 350, fc="#d9ebf8", ec="#1f6fb4", lw=2)); b.plot([2170, 3115], [208, 208], color="#1f6fb4", lw=1.5, ls="--"); T(b, 2540, 235, "step", fontsize=8); b.add_patch(R((2170, 120), 945, 30, fc="#999")); [b.add_patch(R((x, 0), 40, 120, fc="#999")) for x in (2250, 2570, 2870)]; [b.add_patch(R((x - 12, 130), 24, 378, fc="#e07b16", zorder=6)) for x in (2330, 2430, 2840, 2940)]
    b.add_patch(R((1610, 0), 552, 490, fc="#dfeedd", ec="#3b7d3b", lw=2)); b.set_xlim(-150, 4800); b.set_ylim(-420, 680); b.set_aspect("equal"); b.axis("off")
    T(b, -100, -400, "dark grey: edge angle and hangers of the tray that carries the whole tank floor     orange: webbing 25     red: stops     white dot: fixture, black dot: where its pipe goes through the floor", ha="left", fontsize=11)
    a.set_title(f"TH-01 tank trays, straps and used-water drains. Trays, straps and stand {out['straps_kg']} kg, drains {out['drains_kg']} kg. Concept, on paper. Do not build from it.", fontsize=13, loc="left")
    f.savefig(HERE / "supports.svg", bbox_inches="tight", metadata={"Date": None}); p = HERE.parent.parent / "_scratch/supports.png"; p.parent.mkdir(exist_ok=True); f.savefig(p, dpi=90, bbox_inches="tight")


if __name__ == "__main__": draw(main())
