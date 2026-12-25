# SPDX-License-Identifier: GPL-3.0-or-later
"""Leak path of the drinking tank: tray with a pocket for the valves, sump, ways out through the floor ahead of and behind the battery, collars in the garden floor.  python water/plumbing/leak_path.py   writes leak_path.json and leak_path.svg
Room x, y, z in mm, z from the finished floor (837 above the road)."""
import json, math
from pathlib import Path
import leak_ways as L
HERE = Path(__file__).parent
TRAY = dict(x=(2160, 3125), y=(50, 750), floor=150, side=350, skin=120)             # 10 mm of air round the tank; skin: underside of the foam tray
RECESS = dict(x=(3005, 3115), y=(400, 730), high=120)                                # hollow in the tank's rear end (plumbing.yaml): every opening below the water has its valve screwed onto the tank here, three side by side, bores flush with the tank's floor
POCKET = dict(x=(3125, 3165), y=(400, 730))                                          # the tray reaches 40 mm further there, up to the garden's rear wall (x 3,173), so that hands and handles reach the valves
SUMP = dict(x=(2380, 2500), y=(420, 540), floor=100)                                 # under the tray's low part, between the ties at x 2,270 and 2,590
OUT = dict(at=(2440, 480), inside=40, outside=48)                                    # straight down through the floor, dry trap in the floor's thickness; ahead of the battery's keep-out (x 2,540 to 3,760, DEC-055)
TANK_DRAIN = dict(start=3060, end=2440, y=660, outside=60, under=120, fall=.0425)     # 50 mm pipe from the recess forward under the tank: 2.5% and what 1 degree of lean takes away
WATER = 314                                                                          # mm, 165 L over the tank's lowest point (tanks.py)
RIM, COLLAR = 140, 160                                                               # garden floor: edge, and height to which each sleeve is welded or clamped tight


def main():
    flow = lambda mm_head: .5 * math.pi / 4 * (OUT["inside"] / 1000) ** 2 * math.sqrt(2 * 9.81 * mm_head / 1000) * 1000                       # 0.5: entry, trap, bend
    leak = L.hole_l_s(); head = next(h for h in range(1, 400) if flow(h) >= leak); above = head - (TRAY["floor"] - SUMP["floor"])
    long = (TRAY["x"][1] - TRAY["x"][0] - 20) / 1000; hollow = (RECESS["x"][1] - RECESS["x"][0]) * (RECESS["y"][1] - RECESS["y"][0]) * RECESS["high"] / 1e9; wide = (TRAY["y"][1] - TRAY["y"][0] - 20) / 1000; tank, gap = long * wide, (long + .02) * (wide + .02) - long * wide; pocket = (POCKET["x"][1] - POCKET["x"][0]) * (POCKET["y"][1] - POCKET["y"][0]) / 1e6
    level = (WATER * tank - hollow * 1000) / (tank + gap + pocket); lean = math.tan(math.radians(3)) * (POCKET["x"][1] - TRAY["x"][0] + TRAY["y"][1] - TRAY["y"][0]) / 2
    r = dict(tank_drain_z=[round(TANK_DRAIN["under"] - 5 - TANK_DRAIN["outside"]), round(TANK_DRAIN["under"] - 5 - TANK_DRAIN["outside"] - (TANK_DRAIN["start"] - TANK_DRAIN["end"]) * TANK_DRAIN["fall"])], leak_l_s=round(leak, 2), water_over_the_tray_floor_while_it_runs_mm=max(0, round(above)),
             outlet_blocked=dict(level_mm=round(level), at_3_degrees_mm=round(level + lean), under_the_edge_mm=round(TRAY["side"] - level - lean)), kg=dict(pocket=round(((2 * .04 + .33) * .350 + .04 * .33) * .8 * 2.7 + .4, 1), sump_pipe_trap_flap=.9, sleeves=.8))
    (HERE / "leak_path.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); return r


def draw(r):
    import matplotlib; matplotlib.use("Agg"); matplotlib.rcParams["svg.hashsalt"] = "th01"; import matplotlib.pyplot as plt; from matplotlib.patches import Rectangle as R, Circle
    f, ax = plt.subplots(3, 1, figsize=(14, 19), height_ratios=[.8, 1, .9]); W, T_, S, B = "#bcdff5", "#1f6fb4", "#8a4b12", "#777"
    box = lambda a, x, y, z0, z1, **k: a.add_patch(R((x, z0), y - x, z1 - z0, **k)); note = lambda a, s, at, to: a.annotate(s, at, to, fontsize=10, arrowprops=dict(arrowstyle="-", color="#444"), va="center")
    a = ax[0]; a.set_title("1. Along the house, seen from the aisle: ways out, all ahead of or behind the battery", loc="left", fontsize=12)
    box(a, 2100, 4450, -140, 0, fc="#d8cdb8"); box(a, 2170, 3115, 150, 500, fc=W, ec=T_, lw=2); box(a, 3005, 3115, 150, 270, fc="white", ec=T_, lw=2); a.plot([2160, 2160, 2380, 2380, 2500, 2500, 3165, 3165], [495, 146, 146, 100, 100, 146, 146, 495], color=S, lw=3)
    a.plot([2425, 2425], [100, -230], color=S, lw=7); a.plot([3090, 3040, 2470, 2470], [165, 86, 62, -230], color=T_, lw=8, alpha=.8); a.plot([4560, 4560], [40, -230], color="#c0281c", lw=4)
    box(a, 2540, 3760, -480, -150, fc="#eee", ec="#222", lw=2, hatch="//"); a.text(3150, -320, "battery, no hole in the floor above it", ha="center", fontsize=11, bbox=dict(fc="white", ec="none")); box(a, 3775, 4435, -290, -140, fc="#e9e2d3", ec="#7a4a1e", lw=2); a.text(4110, -215, "rear dirty tank", ha="center", va="center", fontsize=10)
    note(a, "leaks from the tray", (2425, -210), (1700, -260)); note(a, "hand drain and frost valve of the tank", (2470, -160), (1700, -340)); note(a, "about 5 L from pump and pipes,\nrear corner (y 110)", (4560, 10), (4050, 170)); a.text(2700, 330, "drinking tank", fontsize=11); box(a, 4390, 4653, 0, 490, fc="none", ec=B, ls="--"); a.text(4390, 505, "water bay", fontsize=10, color=B); a.plot([3173, 3173], [0, 500], color=B, lw=3); a.plot([3206, 3206, 4203, 4203], [500, 175, 175, 500], color=B, ls=":"); a.text(3560, 440, "dosing machine", fontsize=10, color=B); a.set_xlim(1650, 4750); a.set_ylim(-500, 560)
    a = ax[1]; a.set_title("2. Along the house at y 600, seen from the aisle: valves on the tank, inside the tray's pocket", loc="left", fontsize=12)
    box(a, 2650, 3500, -40, 0, fc="#d8cdb8"); box(a, 2650, 3115, 150, 500, fc=W, ec=T_, lw=2); box(a, 3005, 3115, 150, 270, fc="white", ec=T_, lw=2); a.plot([2650, 3165, 3165], [146, 146, 495], color=S, lw=3)
    z = 175; a.plot([3005, 3030], [z, z], color=T_, lw=9); a.add_patch(R((3030, z - 24), 60, 48, fc="#c0281c")); a.plot([3090, 3300], [z, z], color=T_, lw=9); a.add_patch(R((3151, z - 27), 28, 54, fc="#222")); note(a, "three valves side by side, bores flush with the tank's floor:\nmain valve XV-101 (spring shuts it), frost valve DV-101, hand drain 38 mm", (3060, 200), (3320, 330))
    note(a, "black: wall seal, tight for 350 mm of water", (3165, 152), (3320, 90)); a.text(2700, 420, "drinking tank", fontsize=10); a.plot([3173, 3173], [0, 500], color=B, lw=3); a.text(3185, 480, "garden's rear wall", fontsize=10, color=B); a.set_xlim(2640, 3800); a.set_ylim(-60, 540)
    a = ax[2]; a.set_title("3. A pipe through the garden floor: collar", loc="left", fontsize=12)
    box(a, 0, 600, -140, 0, fc="#d8cdb8"); a.plot([0, 270, 270], [4, 4, COLLAR], color=S, lw=4); a.plot([600, 330, 330], [4, 4, COLLAR], color=S, lw=4); a.plot([300, 300], [-200, 230], color="#222", lw=16); [a.add_patch(R((x, 108), 14, 34, fc="#c0281c", zorder=5)) for x in (274, 312)]; a.plot([0, 600], [96, 96], color=T_, ls="--")
    note(a, "sleeve welded to the floor sheet, %d mm high" % COLLAR, (270, 60), (-330, 40)); note(a, "rubber seal, pressed by a screw ring", (326, 125), (660, 140)); note(a, "54 L from one garden tank, 1 degree of lean", (560, 96), (660, 80)); a.text(660, 20, "Where 150 mm does not fit (garden drain,\nrear rim, both holes under the drinking tank):\nthe pipe itself is welded to the sheet", fontsize=10, va="center"); a.set_xlim(-350, 1250); a.set_ylim(-210, 260)
    for a in ax: a.set_aspect("equal"); a.axis("off")
    f.suptitle("TH-01 leak path of the drinking tank. Concept, on paper. Do not build from it. mm", fontsize=13, x=.02, ha="left"); f.tight_layout(rect=(0, 0, 1, .98)); f.savefig(HERE / "leak_path.svg", metadata={"Date": None}); p = HERE.parent.parent / "_scratch/leak_path.png"; p.parent.mkdir(exist_ok=True); f.savefig(p, dpi=70)


if __name__ == "__main__": r = main(); draw(r); [print(f"{k:42} {v}") for k, v in r.items()]
