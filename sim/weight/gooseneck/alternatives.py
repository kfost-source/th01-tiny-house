# SPDX-License-Identifier: GPL-3.0-or-later
"""What the house weighs without its chassis on two other trailers, so that only the chassis is missing. CALCULATED from ASSUMED weights.
Reviewed 2026-12-24. The shorter gooseneck with its sun window cannot be built as drawn: the window runs past the new end wall. In the bumper-pull the lining and wiring counted for the deck stay, for the longer body, and so does the stair wall, which is the bath's side wall.
Run:  python sim/weight/gooseneck/alternatives.py [interior folder]       writes alternatives.txt here"""
from weigh import BASE_ROWS, CAP, D, GOAL, HERE, LB, MASS, PIN, ROOM, items, kg, odds
CH = D["targets"]["chassis"]; W, H = 2.42, 2.70; one = lambda n: sum(float(r["kg"]) for r in MASS if r["item"] == n)
SHELL = lambda b: 930 * (b / 6.7 + (1 - b / 6.7) * 2 * W * H / (2 * W * H + 2 * W * 6.7 + 2 * H * 6.7))      # one-floor body b long outside, by its area, as in the trailer study
PER_M = {"shell": SHELL(6.95) - SHELL(5.95), "finishes": 81 / 17.2 * 2.146, "wiring and ducts": (63 + 27) / 8.4}      # a metre of lower room
rest = kg(items(BASE_ROWS)) - CH; m = 1.0; dine = {k: -one(k) for k in ("sun bench", "far bench", "table")}
FIT = {"stiffer end wall: power hatch 116 mm from the corner": 15, "cupboard for what the benches held": 10, "wiring that does not get shorter": 4, "fold-down table and two stools, layout sketch": 12}      # after the review of 2026-12-24, ASSUMED
CASES = {
    "gooseneck as drawn, 8.4 m": ({}, CH),
    "bumper-pull, 8.0 m body": ({"one shell for two": SHELL(8.0) - one("lower shell") - one("deck shell"), **{k: -one(k) for k in ("stairs", "deck guard", "stiffer shell at the step", "second way out, beyond its ladder", "second ladder at the deck")}, "handrail, most of the curtain": -4, "wardrobe for the open shelf": 11, "angles at the edges": -6, "doublers at the step": -2, "wall between bed and bath, layout sketch": 12, "bed base": 5, "front covers for outdoor units": 3}, None),
    "gooseneck 1.0 m shorter, no table end": ({**{k: -m * v for k, v in PER_M.items()}, **dine, **FIT}, CH - 25 * m),
    "the same, and its sun window is lost too": ({**{k: -m * v for k, v in PER_M.items()}, **dine, **FIT, "rear window made a way out": 1, "sun window at the table": -one("window south 4600") - 3.5}, CH - 25 * m)}


def main():
    out = []
    for n, (ch, c) in CASES.items():
        r = rest + sum(ch.values()); out.append(f"{n}: without chassis {r:.0f} kg ({r - rest:+.0f}). Chassis may weigh {GOAL - r:.0f} kg for 10%, {CAP * .93 - r:.0f} for 7%, {CAP - r:.0f} for the limit" + (f"; with {c:.0f} kg of chassis {r + c:.0f} kg = {(r + c) * LB:.0f} lb, margin {1 - (r + c) / CAP:.1%}" if c else ""))
        o = odds(BASE_ROWS, None, sum(ch.values())); out.append(f"      without chassis, 10 to 90%: {o['p10']:.0f} to {o['p90']:.0f} kg, middle {o['p50']:.0f}. A chassis that weighs exactly {GOAL - o['p50']:.0f} kg gives even odds of the 10% rule, {GOAL - o['p90']:.0f} nine in ten; for the 7%: {CAP * .93 - o['p50']:.0f} and {CAP * .93 - o['p90']:.0f}")
        out += [f"      {k:46}{v:+7.1f}" for k, v in ch.items()]
    v = {k: (b["box"][1] - b["box"][0]) * (b["box"][3] - b["box"][2]) * (b["box"][5] - b["box"][4]) / 1e9 * b["store"] for k, b in ROOM["boxes"].items() if b.get("store")}
    out.append("storage in plan A, m3: " + ", ".join(f"{k} {x:.2f}" for k, x in v.items()) + f"; together {sum(v.values()):.2f}")
    print("\n".join(out)); (HERE / "alternatives.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
