# SPDX-License-Identifier: GPL-3.0-or-later
"""Share on the hitch and weight ahead of the neck riser, by hand positions. Likely weights after the owner's plan. CALCULATED from ASSUMED places: read it to one point either way.
Places: middle of each item in mm from the inside of the front wall (floor plan 5, gate2/interior-short fffbbb7e); the pin is 2,437 mm ahead of it. Frame in its own places, frame.py.
Run:  python sim/weight/chosen/balance.py"""
import weights as W, frame as F

PIN, AXLE, LINE = 2437, 5.61, 1.92
SHELL = 1430                                                  # 74% lower shell at 2,338, 26% deck shell at -1,225
X = {"skins": SHELL, "battery system": 3090, "belongings": 2492, "windows": 1766, "other furniture": 1900, "tanks, pumps": 3400, "dosing machine\0": 3704, "cables": 2230, "trays, shelves": 2607, "ground panels with": 2365,
     "climate units": 4844, "uprights, arms": 4950, "roof panels": 800, "plants": 2720, "heated covers": 3000, "ducts": 1200, "edge angles": SHELL, "frames round": 2000, "bathroom": 565, "skylight": 2626, "glue": SHELL, "inverters": 2775, "water on": 2200, "drinking water": 4430, "boards on the rails": 3158, "the canisters": 4430, "garden water's": 2500,
     "hard points": SHELL, "garden panes": 2366, "corner patches": SHELL, "dosing machine base": 3704, "bed\0": -1405, "rear guard": 4971, "worktop": 4000, "controls": 1540, "kitchen board": 4100, "front door": 1493, "fridge": 3628,
     "fire steps": 0, "alarms": 2038, "floor covering": 2000, "ladders": 600, "sun screens": 2590, "outside finish": SHELL, "deck lining": -1300, "interior parts": 2038, "chemicals": 370, "ground panel anchors": 2365, "two roof anchors": 1000,
     "frame under": 2775, "garden blind": 2590, "eye rinse": 2000, "catch tray": 2938, "level unit": 2000, "hinges": 1000, "wool": 0, "reflecting": 2590, "two folding steps": 2794, "two arms on": 1548, "hidden beams": 3082, "quicker hitching": -1500, "for leaving fast": 2300, "stays of": 3000, "small plates": 3000, "table and": 2865, "fire board": 3500, "capacitors": 2775, "bars, flap": -1450, "gas sensors": 3500, "garden floor plates": 2486, "garden floor tray": 3300, "rinse bar": 2300, "rear dirty": 3500, "one lift-out": 1880}
OUT = {"things of": 4242, "table and": 2865, "120 of": 2037, "20 kg of": 2037, "shorter": 2230, "drinking": 2725, "shore": 2500, "anchors": 2365, "garden chem": 370}   # what leaves the house, and from where; 130 kg of belongings stay, middle at 2,297 as in floor plan 5 and at 2,463 since the crates stand behind the folded steps (DEC-084); the loading plan has them near 2,700, about 10 kg less on the hitch. Since 2026-12-29 books, cleaning things and papers live in the kitchen base (sim/loading/rear_load.py, 11.1 kg less on the hitch): the middle of all 270 moves from 2,261 to 2,492


def find(table, name): hit = [x for k, x in table.items() if (name + "\0").startswith(k)]; assert len(hit) == 1, (name, hit); return (hit[0] + PIN) / 1000


def house(battery_x=None, extra=()):
    r = [(v[2], find(X, n) if battery_x is None or not n.startswith("battery system") else (battery_x + PIN) / 1000) for n, v in W.I.items() if n != "chassis"]
    k = W.I["chassis"][2] / sum(q[1] for q in F.R); r += [(q[1] * k, AXLE if q[4] == 5.63 else q[4]) for q in F.R]                                        # frame scaled to the middle of its draws
    return r + [(-v["kg"][1], find(OUT, n)) for n, v in W.D["plan"].items()] + list(extra)


def share(r): return sum(m * (AXLE - x) for m, x in r) / AXLE / sum(m for m, _ in r)


def ahead():
    k = W.I["chassis"][2] / sum(q[1] for q in F.R); shell = sum(v[2] for n, v in W.I.items() if n != "chassis" and find(X, n) == (SHELL + PIN) / 1000)
    return dict(steel=k * sum(q[1] for q in F.R if q[4] < LINE), shell=.22 * shell, rest=134 + 8 + 12 + W.I["bars, flap and brackets at the bed windows"][2])   # 0.22 = part of the shell ahead of the line; 134 = windows, bed, deck parts, roof panels ahead of it in layout version 3, 12 = frames of the bed windows


if __name__ == "__main__":
    r = house(); m = sum(q[0] for q in r); s = share(r); a = ahead()
    mid = W.judge(W.draws([[], False]))["middle"]; print(f"likely {m:.0f} kg, share on the hitch {s:.1%}, {s * m:.0f} kg; at the middle weight of {mid:.0f} kg {s * mid:.0f} kg; steadier in a range: all house parts 100 mm further back {share([(q, x + .1) for q, x in r[:len(W.I) - 1]] + r[len(W.I) - 1:]):.1%}, 100 mm forward {share([(q, x - .1) for q, x in r[:len(W.I) - 1]] + r[len(W.I) - 1:]):.1%}")
    print("ahead of the riser line 1.92 m behind the pin: " + ", ".join(f"{k} {v:.0f}" for k, v in a.items()) + f", together {sum(a.values()):.0f} kg")
