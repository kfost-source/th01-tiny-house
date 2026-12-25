# SPDX-License-Identifier: GPL-3.0-or-later
"""Places for the battery box, shorter gooseneck: load on the hitch, balance, and how warm a locker inside the body gets.
  python sim/battery-box/places.py      writes places.csv. Hand sums from ASSUMED places and weights; x from the inside of the lower front wall, y from the sun side, z from the floor, mm."""
import csv
from pathlib import Path
PIN, AXLE, HOUSE, SHARE = -2437, 3233, 5715, .173      # layout and trailer studies; likely house weight 2026-12-25
NOW = (4160, 1073, -336)
#            packs with their box, kg, at x, y, z. Weights of all boxes set equal, 341, so that only the place counts
PLACES = {"B under the floor behind the wheels (now)": [(341, 4160, 1073, -336)], "A locker, sun side, rear": [(341, 3985, 330, 500)], "C under the garden, ahead of the axles": [(341, 1834, 623, -336)], "D outside on the rear wall": [(341, 5105, 1850, 300)],
          "E under the neck": [(341, -320, 1073, 250)], "G side boxes, other packs": [(227, 1220, 38, -300), (57, 4450, 38, -300), (57, 4450, 2108, -300)]}
SIZE = dict(x=1.06, y=.66, z=.64)                     # locker A, outside
ROOM_SIDE, OUTER, FLOOR = 1 / (.26 + .025 / .038 + .020 / .021), 1 / (.17 + .045 / .034), .6      # W/m2K inner walls with barrier G when cool, blanket and microporous board (from memory); outer wall with 45 mm foam; W/K to the road side: 0.3 through its own floor, 0.3 for vent, joints and posts (ASSUMED)


def balance(parts):
    m = sum(p[0] for p in parts); arm = lambda x: AXLE - x; load = SHARE * HOUSE + (sum(p[0] * arm(p[1]) for p in parts) - m * arm(NOW[0])) / (AXLE - PIN)
    return load, load / HOUSE, sum(p[0] * (p[2] - NOW[1]) for p in parts) / HOUSE, sum(p[0] * (p[3] - NOW[2]) for p in parts) / HOUSE


def locker_c(room, outdoors, heat, loop):
    """Mean temperature over the days, loop in W/K to the room air. Outdoors is the mean of the hottest week."""
    s = SIZE; a = ROOM_SIDE * (s["x"] * s["y"] + (s["x"] + 2 * s["y"]) * s["z"]) + loop; b = OUTER * s["x"] * s["z"] + FLOOR; return (a * room + b * outdoors + heat) / (a + b)


def hot_week(room, loop):
    """Highest locker temperature in the Phoenix week and in the hard case, with the model of sim/battery-cooling. Never stopped, no fan inside."""
    import sys; sys.path.insert(0, str(Path(__file__).parents[1] / "battery-cooling")); import cool as C, pandas as pd
    s = SIZE; b = C.I["box"]; b["ua_floor_w_k"] = ROOM_SIDE * (s["x"] * s["y"] + (s["x"] + 2 * s["y"]) * s["z"]); ua = OUTER * s["x"] * s["z"] + FLOOR
    T, S, ix = C.weather("Phoenix", Path(__file__).parents[2] / "data/weather"); a = ix.get_loc(pd.Timestamp("2023-07-05 07:00", tz="UTC")); sl = slice(a, a + 408); k = dict(ua=ua, room=room, stop=(99, 98), fans_w=0) | (dict(way="loop", loop_ua=loop) if loop else {})
    return C.run(T[sl], S[sl], add_k=3, **k).t.iloc[240:].max(), C.run(T[sl] + C.I["hot_day_k"], S[sl], add_k=5, mohm=40, **k).t.iloc[240:].max()


def wall_n_mm2(kpa, post_mm=200, sheet=1.0, high=640, post=(40, 20, 2)):
    """Inner wall under an even push: sheet between posts as a held-in strip, steel tube posts from floor to top."""
    p = kpa / 1000; d, b, t = post; z = (b * d ** 3 - (b - 2 * t) * (d - 2 * t) ** 3) / 12 / (d / 2); return p * post_mm ** 2 / 12 / (sheet ** 2 / 6), p * post_mm * high ** 2 / 8 / z


def weight_kg():
    """Locker A without packs. Barrier G is 20.2 kg/m2 with its two steel sheets (reports/gate-3/fire-barrier.md, branch gate3/fire-barrier)."""
    s = SIZE; g = 20.2; inner = s["x"] * s["y"] + (s["x"] + 2 * s["y"]) * s["z"]
    return {"barrier G on top, back and two ends": inner * g, "barrier D, 17 kg/m2, under the packs": s["x"] * s["y"] * 17, "wall between the halves, G": s["y"] * s["z"] * g, "fire-side sheet 1.0 instead of 0.73 mm, for the push": inner * .27 * 7.85, "steel frame: 10 m of posts and ribs, two rings, mounts": 10 * 1.76 + 2 * 2 * (s["x"] + s["y"]) * 1.76 + 4, "outer wall: light panel, hinges, stays, seals (ASSUMED)": 4.5, "drip tray and shelves (ASSUMED)": 4, "vent pipe, gas detector, fuses, short cables, bolts (ASSUMED)": 9, "house wall left out": -s["x"] * s["z"] * 8}


def versions():
    """Totals with packs, kg. Areas in m2 from the sizes below; everything else ASSUMED. Sheet steel 0.73 mm is 5.7 kg/m2, two of them are in barrier G."""
    first = weight_kg(); loop = 7; ours = 271.2; narrow = 6 * 44
    inner = SIZE["x"] * SIZE["y"] + (SIZE["x"] + 2 * SIZE["y"]) * SIZE["z"]; save = {"no wall between the halves": -first["wall between the halves, G"], "room-side sheet 0.4 instead of 0.73 mm": -inner * 2.6, "house floor left out under the locker, barrier stays": SIZE["x"] * SIZE["y"] * (1.8 - 10), "frame without the upper ring's outer half and with lighter mounts": -4}
    light = sum(first.values()) + loop + sum(save.values()); n = dict(x=.85, y=.68, z=.60); less = inner - (n["x"] * n["y"] + (n["x"] + 2 * n["y"]) * n["z"]); in_locker = light - less * 19.7 - (SIZE["x"] * SIZE["y"] - n["x"] * n["y"]) * 8.8
    top = 2.30 * .33 + 2 * .62 * .33; low = 2 * (2.30 * .33) + 2 * 2 * (.62 * .33); front = 2.30 * .33 + 2 * .33 ** 2 + 2 * (.62 * .33 + 2 * .33 ** 2); side = top * 20.2 + low * 7.5 + front * 4 + 12 + 12 + 12 + 6 + 3      # brackets; vents, detectors, fuses; loop; cables; stone shield
    return {"box under the floor, floor barrier 38 to 65": (ours + 70 + 38, ours + 70 + 65), "locker, first sum": (ours + sum(first.values()) + loop,), "locker, light": (ours + light,), "locker, light, narrow packs": (narrow + in_locker,), "side boxes, narrow packs": (narrow + side,), "in the weight lists": (ours + 91,)}, save


if __name__ == "__main__":
    rows = [dict(place=k, hitch_kg=round(b[0]), hitch_share_pct=round(100 * b[1], 1), sideways_mm=round(b[2]), up_mm=round(b[3])) for k, b in ((k, balance(v)) for k, v in PLACES.items())]
    with open(Path(__file__).parent / "places.csv", "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)
    [print(r) for r in rows]
    k = weight_kg(); [print(f"{a}: {v:.1f} kg") for a, v in k.items()]; print(f"SUM {sum(k.values()):.0f} kg without packs, without loop")
    for kpa in (5, 10): print(f"{kpa} kPa: sheet {wall_n_mm2(kpa)[0]:.0f}, posts {wall_n_mm2(kpa)[1]:.0f} N/mm2; push on the back wall {kpa * SIZE['x'] * SIZE['z']:.1f} kN")
    for room in (28, 30, 35): print(f"rooms at {room} C, week / hard:", *(f"loop {l}: {{:.1f}} / {{:.1f}}".format(*hot_week(room, l)) for l in (0, 1.5, 3.6)))
    v, save = versions(); [print(f"{k}: {x:.1f} kg") for k, x in save.items()]; [print(f"{k}: " + " to ".join(f"{x:.0f}" for x in t) + " kg with packs") for k, t in v.items()]
