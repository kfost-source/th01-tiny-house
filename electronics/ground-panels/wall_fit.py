# SPDX-License-Identifier: GPL-3.0-or-later
"""Which thin panels fit on the sun wall of layout's second plan (gate2/interior-short af72790)? Room, distances, weight, volts, width. CALCULATED; S = SOURCED, A = ASSUMED.
Run: python3 electronics/ground-panels/wall_fit.py   (prints; numbers are used in reports/gate-2/wall-panels-again.md)"""
FLOOR = .837                                                                                    # S  m above the road; x from the truck-end wall of the lower room
WALLS = {"lower room": (0, 4.813, .70, 3.414), "raised bed": (-2.587, 0, 1.623, 3.414)}         # S  outer faces, as in walls.yaml
OPENINGS = {"garden window": (1.665, 3.515, FLOOR + .8, FLOOR + 2.3), "bath window": (.5, 1.16, FLOOR + .92, FLOOR + 2.1), "bed window": (-2.05, -1.1, FLOOR + 1.39, FLOOR + 2.19),
            "bath fan": (.64, .74, FLOOR + 2.25, FLOOR + 2.35), "mushroom outlet": (1.36, 1.46, FLOOR + 2.15, FLOOR + 2.25), "wheel opening": (2.333, 4.133, .70, FLOOR + .172)}
CANS = (3.62, 4.12, 1.0, 1.5)                                                                   # A  box for two diesel cans, only when parked
WAYS_OUT, CLEAR, EDGE = ("bath window", "bed window"), .91, .02                                 # A  no rule read gives a distance for panels; 0.91 m is borrowed from batteries. EDGE: least gap to edges and openings
PANEL = dict(long=1.218, wide=.545, w=100, kg=1.9, voc=25.2, vmp=21.2, mm=2, box_mm=16)         # S  Sunman eArc 100 W: size and weight from one sheet, volts from the shop of the newer one with the box behind; box height A
FOUR = {"over the wheel": (2.33, 1.03), "rear 1": (3.575, 1.52), "rear 2": (3.575, 2.085), "rear 3": (3.575, 2.65)}      # left x, bottom z, all lying
KG = dict(glue=.7, shutdown=.49, pipe_and_leads=5, controller=5, sheet_m2=3.6)                  # A; controller as electrical; sheet: 3 mm clear polycarbonate
COLD, HOT = 1 + .0028 * 59, 1 - .004 * 40                                                       # A  -34 C and a cell at 65 C


def box(p): x, z = p; return x, x + PANEL["long"], z, z + PANEL["wide"]
def gap(a, b): return max(b[0] - a[1], a[0] - b[1], 0), max(b[2] - a[3], a[2] - b[3], 0)
def clash(a, b): return all(g < 1e-9 for g in gap(a, b)) and a[0] < b[1] - 1e-9 and b[0] < a[1] - 1e-9 and a[2] < b[3] - 1e-9 and b[2] < a[3] - 1e-9
def distance(a, b): x, z = gap(a, b); return (x * x + z * z) ** .5


def free_m2(step=.02):
    n = 0
    for x0, x1, z0, z1 in WALLS.values():
        for i in range(round((x1 - x0) / step)):
            for j in range(round((z1 - z0) / step)): x, z = x0 + (i + .5) * step, z0 + (j + .5) * step; n += not any(b[0] < x < b[1] and b[2] < z < b[3] for b in OPENINGS.values())
    return n * step * step


def weigh(sheet=False):
    n = len(FOUR); return n * (PANEL["kg"] + KG["glue"] + KG["shutdown"]) + KG["pipe_and_leads"] + KG["controller"] + (n * PANEL["long"] * PANEL["wide"] * KG["sheet_m2"] if sheet else 0)


def volts(): n = len(FOUR); return n * PANEL["voc"] * COLD, n * PANEL["vmp"] * HOT


if __name__ == "__main__":
    print(f"bare wall {free_m2():.1f} m2; four panels {weigh():.0f} kg, {weigh(True):.0f} with a sheet in front; {volts()[0]:.0f} V cold and open, {volts()[1]:.0f} V hot at work")
    for k, p in FOUR.items(): print(k, [round(v, 3) for v in box(p)], {w: round(distance(box(p), OPENINGS[w]), 2) for w in WAYS_OUT})
    print("width, mm:", 2420 + 3 + PANEL["mm"], "glued, box on the front", 2420 + 3 + PANEL["mm"] + PANEL["box_mm"], "on 16 mm strips and 3 mm glue, box behind", 2420 + 3 + PANEL["box_mm"] + PANEL["mm"], "with the sheet", 2420 + 3 + PANEL["box_mm"] + PANEL["mm"] + 3, "limit 2438")
    print(f"rear panels to the rear glass door, along the outside: {4.813 - box(FOUR['rear 1'])[1] + .137 + .700:.2f} m; row with one panel bypassed, hot: {3 * PANEL['vmp'] * HOT:.0f} V")
