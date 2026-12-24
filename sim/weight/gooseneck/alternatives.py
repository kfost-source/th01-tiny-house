# SPDX-License-Identifier: GPL-3.0-or-later
"""What the house weighs without its chassis on each trailer, all by the same rules. CALCULATED from ASSUMED weights.
Run:  python sim/weight/gooseneck/alternatives.py [interior folder]       writes alternatives.txt here"""
from weigh import BASE_ROWS, CAP, D, GOAL, HERE, LB, MASS, PIN, ROOM, items, kg, odds
CH = D["targets"]["chassis"]; W, H = 2.42, 2.70; one = lambda n: sum(float(r["kg"]) for r in MASS if r["item"] == n)
SHELL = lambda b: 930 * (b / 6.7 + (1 - b / 6.7) * 2 * W * H / (2 * W * H + 2 * W * 6.7 + 2 * H * 6.7))      # one-floor body b long outside, by its area, as in the trailer study
rest = kg(items(BASE_ROWS)) - CH; m = 1.0
GLASS = 6.98, 6.71                                                       # m2 of windows, present and shorter plan, from their openings
SHORT = {"shell": SHELL(5.95 - m) - SHELL(5.95), "finishes": -81 / 17.2 * 2.146, "wiring and ducts": -6.7, "less window glass": (GLASS[1] - GLASS[0]) * (265 / GLASS[0] + 3.5), "folding seats instead of two benches": -20, "smaller table": -3, "fewer back-up bolts": -1.5}      # layout's drawn plan, interior/short on its branch, commit 8b43bde; its list shares 265 kg over the windows whatever their area, corrected here
BUMPER = {"one shell for two": SHELL(8.0) - one("lower shell") - one("deck shell"), **{k: -one(k) for k in ("stairs", "deck guard", "stiffer shell at the step", "second way out, beyond its ladder", "second ladder at the deck")}, "handrail, most of the curtain": -4, "wardrobe for the open shelf": 11, "angles at the edges": -6, "doublers at the step": -2, "wall between bed and bath": 12, "bed base": 5, "front covers for outdoor units": 3, "fewer back-up bolts": -.6}      # stays: lining and wiring counted for the deck, for the longer body; the stair wall, which is the bath's side wall
CASES = {"present gooseneck, 8.4 m": {}, "gooseneck 1.0 m shorter": SHORT, "bumper-pull, 8.0 m body": BUMPER, "bumper-pull, tongue 0.5 m longer": BUMPER}
BATH = .733 * (265 / GLASS[0] + 3.5 - 8.6)                              # kg, a way-out window in the bath, 640 x 1,145 mm, less the wall it replaces: only the shorter plan has one


def main():
    out = []
    for n, ch in CASES.items():
        r = rest + sum(ch.values()); o = odds(BASE_ROWS, None, sum(ch.values())); out.append(f"{n}: without chassis {r:.0f} kg ({r - rest:+.0f}), 10 to 90% {o['p10']:.0f} to {o['p90']:.0f}, middle {o['p50']:.0f}. Chassis may weigh {GOAL - r:.0f} kg for 10%, {CAP * .93 - r:.0f} for 7%, {CAP - r:.0f} for the limit")
        out += [f"      {k:46}{v:+7.1f}" for k, v in ch.items()]
    v = {k: (b["box"][1] - b["box"][0]) * (b["box"][3] - b["box"][2]) * (b["box"][5] - b["box"][4]) / 1e9 * b["store"] for k, b in ROOM["boxes"].items() if b.get("store")}
    out.append("storage in plan A, m3: " + ", ".join(f"{k} {x:.2f}" for k, x in v.items()) + f"; together {sum(v.values()):.2f}")
    print("\n".join(out)); (HERE / "alternatives.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
