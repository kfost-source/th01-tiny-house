# SPDX-License-Identifier: GPL-3.0-or-later
"""Tank bars, straps and used-water drains: loads, stresses, weight, drawing.  python water/plumbing/supports.py
Every tank is taken FULL, although it travels empty: somebody will forget. Loads from SAF-06: 3 g up and down, 0.8 g braking, 0.5 g sideways; 1.5 on yield."""
import json, math
from pathlib import Path
import empties as C
HERE = Path(__file__).parent; D = C.load(); G = 9.81; STOP, SIDE, DOWN, UP = .8, .5, 3.0, 2.0      # up: 3 g less the weight itself
WEB = dict(kg=.163, wll_n=1334, src="Lift-All endless cam strap 1 in, 300 lb working load, 0.36 lb, SOURCED (https://uline.com/Product/Detail/H-5565/Cargo-Control/LiftAll-Endless-Cam-Buckle-Style-Tie-Downs-1-x-15-1000-lb-Capacity)")
def angle(b, t=3): a = b * t + (b - t) * t; c = (b * t * t / 2 + (b - t) * t * (t + (b - t) / 2)) / a; i = b * t ** 3 / 12 + b * t * (c - t / 2) ** 2 + t * (b - t) ** 3 / 12 + (b - t) * t * (t + (b - t) / 2 - c) ** 2; return dict(kg_m=a * 2.7e-3, z_mm3=i / (b - c))      # equal aluminium angle
LIMIT = 160                                                                  # 6061-T6, 240 MPa yield from memory, over 1.5; no welds, no holes in the middle third
PIPE = {"1 1/4 in": .655, "1 1/2 in": .774, "3 in": 2.08}                      # kg/m, schedule 40 PVC, SOURCED: https://www.westlakepipe.com/sites/default/files/PL-LC-001-US-EN-0522.1_D1785-D2665.pdf
VENT = math.pi * 30.2 * 1.8 * .91e-3                                          # kg/m, 32 x 1.8 mm PP drain pipe, CALCULATED; carries air only


def plate(depth_m, gap_m, t_mm): return 6 * (1000 * G * depth_m * gap_m ** 2 / 10) / (t_mm / 1000) ** 2 / 1e6      # MPa in the tank's floor between two bars, water at rest


def beam(load_n, m, sec): return round(load_n * m / 8 / sec["z_mm3"] * 1e3)      # MPa, evenly loaded, resting at both ends


def slung(kg, box, bars, wall, litres, size):
    """Tank on stiff aluminium bars across it, each hung at both ends from the floor frame. A loose flat strap would have to sag to carry."""
    x, y = box[1] - box[0], box[3] - box[2]; gap = y / bars; m = kg + litres; sec = angle(size); s = plate(litres / 1000 / ((x - 70) * (y - 70) / 1e6), gap / 1000, wall); each = m * G * DOWN / bars
    return dict(full_kg=round(m), bars=bars, gap_mm=round(gap), bar_mpa=beam(each, x / 1000, sec), hanger_n=round(each / 2), tank_floor_mpa_at_rest=round(s, 1), tank_floor_mpa_3g=round(s * DOWN, 1),
                stop_n=round(m * G * STOP), side_n=round(m * G * SIDE), kg=round(bars * ((x + 100) / 1000 * sec["kg_m"] + .24) + .6, 1))      # 0.24 kg for two hangers and bolts, four corner stops of 0.15 kg


def shell_kg(t):
    x, y, z = ((t["box"][i + 1] - t["box"][i]) / 1000 - (.06, .06, .03)[i // 2] for i in (0, 2, 4)); c = t.get("toilet_chamber"); inner = (x + (c["y"][1] - c["y"][0]) / 1000) * z if c else 0
    return round((2 * x * y + 2 * (x + y) * z + inner) * t["wall_mm"] * .95 + (4.7 if c else 2.0), 1)      # valve seat, ports and flanges: 4.7 fits the 14 kg of the old waste tank, 2.0 ASSUMED


def main():
    t = D["used_tanks"]; l = C.used_litres(D); f, r = (sum(v for k, v in l.items() if k.startswith(n)) for n in ("front", "rear")); o = {}; kf, kr = shell_kg(t["front"]), shell_kg(t["rear"])
    o["front tank"] = slung(kf, t["front"]["box"], 5, t["front"]["wall_mm"], f, 40); o["rear tank"] = slung(kr, t["rear"]["box"], 4, t["rear"]["wall_mm"], r, 40)
    m = 219; bars = 5; sec = angle(50); w = m * G * DOWN
    o["drinking tank"] = dict(full_kg=m, webs=3, up_n=round(m * G * UP), web_share=round(m * G * UP / 6 / WEB["wll_n"], 2), end_stop_each_n=round(m * G * STOP / 2), side_stop_each_n=round(m * G * SIDE / 2), edge_mpa=beam(w / 2 / 2, .555, sec), bar_mpa=beam(w / (bars - 1), .70, sec), tank_floor_mpa_at_rest=round(plate(.32, 1.11 / (bars - 1), 6), 1),
                              kg=round((2 * (1.11 + .70) + (bars - 2) * .70 + 6 * .17) * sec["kg_m"] + .3 + 3 * WEB["kg"] + 6 * .06 + 8 * .1, 1))
    o["garden tanks"] = dict(full_kg=180, webs=4, up_n=round(180 * G * UP), web_share=round(180 * G * UP / 8 / WEB["wll_n"], 2), stop_n=round(180 * G * STOP), side_n=round(180 * G * SIDE), kg=round(4 * WEB["kg"] + 8 * .06 + 6 * .1, 1)); o["vessels, feed tank, flush cup"] = dict(kg=.8)
    straps = round(sum(v["kg"] for v in o.values()), 1)
    dr = {q["id"]: round(q["m"] * PIPE[q["size"]], 2) for q in D["used"]}; dr |= {"two vents through the roof, 2.6 m": round(5.2 * VENT, 2), "five dry traps": 1.0, "backwater valve and hand valve": .6, "hose to pump the garden low": .3, "fittings": .8, "caps and hose ends": .5}
    old = round(6.8 * PIPE["1 1/2 in"] + 2.1 * PIPE["1 1/4 in"] + .62, 1); drains = round(sum(dr.values()), 1)
    out = dict(loads=o, straps_kg=straps, straps_kg_before=15, drains=dr, drains_kg=drains, drains_kg_before=11, first_drawing_pipe_kg=old, tanks_kg=dict(front=kf, front_before=14, rear=kr, rear_before=8.4, second_dump_valve=.8),
               net_kg=round(straps - 15 + drains - 11 + kf - 14 + kr - 8.4 + .8, 1)); (HERE / "supports.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    for k, v in out.items(): print(k, v)
    return out


def draw(out):
    import matplotlib; matplotlib.use("Agg"); matplotlib.rcParams["svg.hashsalt"] = "th01"; import matplotlib.pyplot as plt; from matplotlib.patches import Rectangle as R
    f, (a, b) = plt.subplots(2, 1, figsize=(15, 11), height_ratios=[3, 1.35]); t = D["used_tanks"]; T = lambda ax, x, y, s, **k: ax.text(x, y, s, **(dict(fontsize=10, ha="center", va="center", zorder=9) | k))
    a.add_patch(R((0, 0), 4676, 2146, fc="#fafaf7", ec="#777", lw=2)); T(a, 2338, 2230, "Seen from above. Sun side at the bottom, front step wall at the left. mm", fontsize=12)
    for n, x in (("front", t["front"]["box"]), ("rear", t["rear"]["box"])):
        a.add_patch(R((x[0], x[2]), x[1] - x[0], x[3] - x[2], fc="#e9e2d3", ec="#7a4a1e", lw=2)); n5 = out["loads"][n + " tank"]["bars"]
        for i in range(n5): y = x[2] + (i + .5) * (x[3] - x[2]) / n5; a.add_patch(R((x[0] - 50, y - 16), x[1] - x[0] + 100, 32, fc="#555", ec="none", zorder=4))
        for cx, sx in ((x[0], 1), (x[1], -1)):
            for cy, sy in ((x[2], 1), (x[3], -1)): a.plot([cx - 14 * sx, cx - 14 * sx, cx + 80 * sx], [cy + 80 * sy, cy - 14 * sy, cy - 14 * sy], color="#c0281c", lw=5, zorder=5)
    c = t["front"]["toilet_chamber"]; a.add_patch(R((c["x"][0], c["y"][0]), c["x"][1] - c["x"][0], c["y"][1] - c["y"][0], fc="#c9a27a", ec="#7a4a1e", lw=3, zorder=3)); a.plot([454, 750], [1000, 1000], color="#7a4a1e", lw=3, ls=(0, (3, 1)), zorder=3); l = C.used_litres(D); T(a, 304, 1590, f"toilet\n{l['front, toilet']} L", fontsize=9); T(a, 455, 440, f"grey {l['front, grey']} L", fontsize=9); T(a, 3237, 1420, f"REAR TANK under the floor\nkitchen, {l['rear, kitchen']} L", fontsize=9, bbox=dict(fc="white", ec="none", alpha=.85)); T(a, 455, 1870, "FRONT TANK under the floor", fontsize=9, bbox=dict(fc="white", ec="none", alpha=.85))
    a.add_patch(R((2170, 60), 1110, 700, fc="#d9ebf8", ec="#1f6fb4", lw=2, zorder=6, alpha=.9)); T(a, 2725, 180, "DRINKING TANK, 200 L, on a stand 175 high", fontsize=9)
    for x in (2355, 2725, 3095): a.add_patch(R((x - 12, 40), 24, 740, fc="#e07b16", zorder=7))
    for x, y in ((2146, 200), (2146, 540), (3280, 200), (3280, 540)): a.add_patch(R((x, y), 24, 80, fc="#c0281c", zorder=8))
    for x in (2450, 3000):
        for y in (36, 760): a.add_patch(R((x - 40, y), 80, 24, fc="#c0281c", zorder=8))
    for x0, x1, y0, y1 in ((1610, 1970, 5, 795), (1970, 2162, 255, 800)): a.add_patch(R((x0, y0), x1 - x0, y1 - y0, fc="#dfeedd", ec="#3b7d3b", lw=2)); [a.add_patch(R((x0 - 15, y0 + k * (y1 - y0) - 12), x1 - x0 + 30, 24, fc="#e07b16", zorder=7)) for k in (.3, .7)]
    T(a, 1790, 900, "GARDEN TANKS on the floor", fontsize=9)
    for q in D["used"]: x, y = q["at"]; a.plot(x, y, "o", ms=13, color="#222", zorder=10); T(a, x + 45, y + (62 if q["id"] != "D2" else -70), q["id"], fontsize=10, weight="bold", ha="left", bbox=dict(fc="white", ec="none", pad=.5, alpha=.8))
    a.plot([3770, 3520], [1650, 1650], color="#222", lw=3, zorder=9); a.plot([835, 700], [685, 685], color="#222", lw=3, zorder=9); a.plot([3616, 3500], [520, 520], color="#222", lw=3, zorder=9)
    a.set_xlim(-150, 4800); a.set_ylim(-60, 2300); a.set_aspect("equal"); a.axis("off")
    b.add_patch(R((0, -140), 4676, 140, fc="#d8cdb8")); T(b, 1500, -70, "floor"); T(b, 2338, 620, "Seen from the sun side, same scale along the house", fontsize=12)
    for x, l in ((t["front"]["box"], "front tank"), (t["rear"]["box"], "rear tank")): b.add_patch(R((x[0], x[4]), x[1] - x[0], x[5] - x[4], fc="#e9e2d3", ec="#7a4a1e", lw=2)); b.plot([x[0] - 45, x[0] - 6, x[0] - 6, x[1] + 6, x[1] + 6, x[1] + 45], [-140, -140, x[4] - 6, x[4] - 6, -140, -140], color="#555", lw=4); T(b, (x[0] + x[1]) / 2, (x[4] + x[5]) / 2, l, fontsize=9)
    b.add_patch(R((2170, 175), 1110, 325, fc="#d9ebf8", ec="#1f6fb4", lw=2)); b.add_patch(R((2170, 135), 1110, 40, fc="#999")); [b.add_patch(R((x, 0), 40, 135, fc="#999")) for x in (2170, 2705, 3240)]; [b.add_patch(R((x - 12, 130), 24, 378, fc="#e07b16", zorder=6)) for x in (2355, 2725, 3095)]
    b.add_patch(R((1610, 0), 552, 490, fc="#dfeedd", ec="#3b7d3b", lw=2)); b.set_xlim(-150, 4800); b.set_ylim(-420, 680); b.set_aspect("equal"); b.axis("off")
    T(b, -100, -400, "grey: aluminium bar 40 x 40 x 3, hung at both ends     orange: webbing 25     red: stops     black dots: drains, each straight down through the floor", ha="left", fontsize=11)
    a.set_title(f"TH-01 tank straps and used-water drains. Bars, straps and stand {out['straps_kg']} kg, drains {out['drains_kg']} kg. Concept, on paper. Do not build from it.", fontsize=13, loc="left")
    f.savefig(HERE / "supports.svg", bbox_inches="tight", metadata={"Date": None}); p = HERE.parent.parent / "_scratch/supports.png"; p.parent.mkdir(exist_ok=True); f.savefig(p, dpi=90, bbox_inches="tight")


if __name__ == "__main__": draw(main())
