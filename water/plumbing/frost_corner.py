# SPDX-License-Identifier: GPL-3.0-or-later
"""Does a frost valve open before the pipes it empties freeze?  python water/plumbing/frost_corner.py   writes frost_corner.json
Steady heat flow by hand: a gap between the outer wall and an inner sheet is colder than the room by f times the difference between room and outdoors, f = U k / (1/R + U k).
U of the panel without its inner air film; R from room to gap; k: outer area for each m2 of inner area (1 on a plain wall, more in a corner). All ASSUMED but the panel's U, which is the shared target. Draughts, sun, wet foam and thermal bridges are left out: a trial has to measure it."""
import json
from pathlib import Path
U = 1 / (1 / .30 - .13); FILM = .13                # W/m2K; params/th01.yaml u_opaque 0.30, less the inner film of 0.13 m2K/W
SHEET = FILM + .01 + .10                           # room, thin sheet, gap
FOAM = .015 / .033                                 # 15 mm of foam between the shower and the valve box
BOX, INNER = SHEET + FOAM, FILM + .01 + FOAM       # valve against the outer side of the box, or against its foam: the warmest place it can hang
VENTED, CLOSED = SHEET + .11, SHEET + .28          # linen cabinet with two openings of 60 cm2, and shut: ASSUMED
PLACES = {"plain wall behind the shower's sheets": (SHEET, 1.0), "front corner behind the sheets": (SHEET, 1.4), "front corner, most": (SHEET, 2.0), "linen cabinet's strip, vented": (VENTED, 1.4), "linen cabinet's strip, vented, most": (VENTED, 2.0), "linen cabinet's strip, shut": (CLOSED, 1.4), "linen cabinet's strip, shut, most": (CLOSED, 2.0), "heater bay, shut cupboard": (FILM + .10 + FILM, 1.4), "heater bay, most": (FILM + .10 + FILM, 2.4)}       # heater bay: front wall, far wall and floor around it
VALVES = {"old: on the bath wall, inside": (0.0, None), "new: box in the front corner, least": (INNER, 1.0), "new: box in the front corner": (BOX, 1.4)}
CUP = FILM + .10 + FILM                            # a shut cupboard of 12 mm board, air on both sides
REAR = {"water bay": ((CUP, 1.0), (SHEET, 1.0)), "kitchen": ((CUP, .6), (SHEET, 1.0))}      # valve's cupboard, riser behind its thin cover; .6: the sink cupboard has less outer wall than warm sides
OPENS, SPREAD = 3.0, 1.0                           # Truma: "near 3 C"; spread ASSUMED
ALARM = 5.0


def f(r, k): return 0.0 if k is None else U * k * r / (1 + U * k * r)
def room_when(t, share, out): return (t - share * out) / (1 - share)              # room temperature at which that place has t
def place(room, share, out): return room - share * (room - out)


def main():
    r = dict(u_panel_without_film=round(U, 3), shares={n: round(f(*p), 3) for n, p in PLACES.items()}, valve_shares={n: round(f(*p), 3) for n, p in VALVES.items()}, when_it_opens={})
    for out in (-10, -20, -37):
        o = r["when_it_opens"][f"{out} C outdoors"] = {}
        for v, q in VALVES.items():
            for name, t in (("", OPENS), (f", {SPREAD:.0f} C late", OPENS - SPREAD)): room = room_when(t, f(*q), out); o[v + name] = dict(room=round(room, 1), pipes={n: round(place(room, f(*p), out), 1) for n, p in PLACES.items()})
        o["room at the 5 C alarm, sensor in the same box"] = round(room_when(ALARM, f(*VALVES["new: box in the front corner"]), out), 1)
    w = lambda v: min(t for d in r["when_it_opens"].values() for n, x in d.items() if n.startswith(v) for p, t in x["pipes"].items() if "strip, shut" not in p and "heater bay" not in p)
    r["coldest_pipe_when_the_valve_opens"] = dict(old=w("old"), new=w("new")); r["false_opening_at_18_C_indoors_needs_outdoors_below"] = round((OPENS - 18 * (1 - (s := f(*VALVES["new: box in the front corner"])))) / s)
    late = {o: room_when(OPENS - SPREAD, f(*VALVES["new: box in the front corner, least"]), o) for o in (-10, -20, -37)}; at = lambda q, less=0: {f"{o} C outdoors": round(place(t - less, f(*q), o), 1) for o, t in late.items()}
    r["hard_cases_valve_1_C_late_and_warmest_place"] = {"openings open, all rooms alike": at((VENTED, 2.0)), "openings covered": at((CLOSED, 2.0)), "openings open, linen cabinet 2 K colder than the bath": at((VENTED, 2.0), 2), "heater bay, better corner": at(PLACES["heater bay, shut cupboard"]), "heater bay, worst corner": at(PLACES["heater bay, most"])}
    r["rear_risers_1_C_late"] = {n: {f"{o} C outdoors": round(place(room_when(OPENS - SPREAD, f(*v), o), f(*q), o), 1) for o in (-10, -20, -37)} for n, (v, q) in REAR.items()}
    (Path(__file__).parent / "frost_corner.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); return r


if __name__ == "__main__": print(json.dumps(main(), indent=1))
