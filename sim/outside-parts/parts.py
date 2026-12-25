# SPDX-License-Identifier: GPL-3.0-or-later
"""Skylight, sun screens, dish and the stored ground panels in wind and on the road (SAF-08, SAF-17, VT-07).
python sim/outside-parts/parts.py [--write]     (seconds, plain Python)
CALCULATED by hand formulas. Inputs carry their source; nothing is measured. --write renews results.csv."""
import csv, importlib.util, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; G = 9.81
_s = importlib.util.spec_from_file_location("mounts", HERE.parent / "roof-mounts/mounts.py"); M = importlib.util.module_from_spec(_s); _s.loader.exec_module(M)
ROAD = 105 / 3.6 + 20; STORM = 45.0; LEAVE = 22.0                       # SAF-08, SAF-17, people leave
q = lambda v: 0.5 * M.RHO * v * v
SCREW_N = 1200.0                        # one screw in 2 mm glass fibre, ASSUMED, as in sim/covers on gate2/shades-shutters

SKY = dict(long=1.943, short=0.966, kg_m2=24.5,                         # hole: interior/short/plan.py on gate2/interior-short; glass: sim/weight/savings.yaml
           cp={"working, 1.7": 1.7, "upper, 2.7": 2.7},                 # 1.7 as for the panels. Upper: US code, edge of a flat roof at 2 m2, about 2.15, and 0.55 more inside with a window open; from memory, UNREAD
           bite_mm=25, glue_mpa=0.138,                                  # design tension 20 psi, Pecora appraisal guide; the makers' 5 or 6 to breaking is in it
           screw_every=0.100, cap_mm=(60, 4.0), lip_arm_mm=45, pry=2.0)      # flat aluminium frame in place of the drawn outer lip, screwed down into the glass-fibre frame: width, thickness; pull on the glass edge to the screws; the outer edge pries, so a screw carries twice its share, ASSUMED
GLASS = dict(vac_t=6.0, vac_sheet=3.0, lam_t=4.4, lam_ply=2.0, tempered=93.1, strengthened=46.6, annealed=23.3)     # MPa for a 3 s load at 8 breaks in 1,000: ASTM E1300-03, appendix X8

SCREEN = dict(wide=1.850, bar_kg_m=0.35, bar_face=0.020, magnets_n=100.0, spring_n=39.0, kg=5.4, strip=0.095, strip_every=0.250,      # widest one, garden window: covers.yaml and the report on gate2/shades-shutters
              sky_roll=(1.870, 0.070), sky_kg=4.8, down_factor_22=1.7)
LOOPS = (-0.85, -0.30, 0.30, 0.85); SHARE = 0.85 / (0.85 + 0.30)      # m from mid-length. With an inner loop open the other inner one carries this share, the far end one the rest
STACK = dict(n=8, kg=13.75, long=2.054, high=1.093, thick=0.360, eyes=0.60, strap_n=2224.0, break_n=6672.0)      # weight: interior/concepts.yaml, 110 kg for eight; thickness: layout/layouts.yaml, ASSUMED; strap 1 in: 500 lb working, 1,500 lb breaking load, sellers' pages


def skylight():
    s = SKY; a = s["long"] * s["short"]; kg = a * s["kg_m2"]; out = []
    for name, cp in s["cp"].items():
        p = q(ROAD) * cp; pull = p * a + 3 * G * kg                      # wind and 3 g up at once: harder than the rule, which names them one by one
        line = pull / a * s["short"] / 2                                 # N per metre at the middle of the long side
        cap = SCREW_N / (line * s["screw_every"] * s["pry"]); lip = 6 * line * s["lip_arm_mm"] / 1000 / (s["cap_mm"][1] / 1000) ** 2 / 1e6; p2 = pull / a; ply = 2 * GLASS["vac_sheet"] ** 3
        v, l = GLASS["vac_t"] ** 3, GLASS["lam_t"] ** 3; k = lambda pa, t: 0.61 * pa * (s["short"] * 1000) ** 2 / t ** 2 / 1e6      # MPa: plate held at four edges, twice as long as wide (Roark, 0.61), small bending: too high for thin panes
        out.append(dict(wind=name, pa=round(p), pull_kn=round(pull / 1000, 1), line_n_m=round(line), glue=round(s["glue_mpa"] * s["bite_mm"] * 1000 / line, 2), cap_screws=round(cap, 1), cap_lip_mpa=round(lip),
                        vacuum_pane_mpa=round(k(p2 * v / (v + 2 * GLASS["lam_ply"] ** 3), GLASS["vac_t"]), 1), vacuum_pane_slipping_mpa=round(k(p2 / 2 * ply / (ply + 2 * GLASS["lam_ply"] ** 3), GLASS["vac_sheet"]), 1), laminated_mpa=round(k(p2 * l / (v + l), GLASS["lam_t"]), 1)))
    return out
def cap_kg(): c = SKY["cap_mm"]; return 2 * (SKY["long"] + SKY["short"]) * (c[0] * c[1] * 1e-6 * 2700 + 0.07)      # 0.07 kg/m of screws, ASSUMED
def skylight_kg(): return SKY["long"] * SKY["short"] * SKY["kg_m2"] + cap_kg()


def screens():
    s = SCREEN; bar = s["wide"] * (3 * G * s["bar_kg_m"] + s["bar_face"] * q(ROAD) * 1.0)           # N, along the way the screen travels: 3 g and the wind on the bar's edge
    strip = s["wide"] * s["strip"] * q(ROAD) * M.CP["upper, 2.5"] + 3 * G * s["kg"]; n = int(s["wide"] / s["strip_every"]) + 1
    w, h = s["sky_roll"]; roll = w * h * q(ROAD) * (2.0 ** 2 + 2.5 ** 2) ** 0.5 + 3 * G * s["sky_kg"]                      # skylight's roll, lying lengthwise on the roof, in a gust from the side: drag 2.0, lift 2.5, ASSUMED
    return dict(bar_n=round(bar), magnets=round(s["magnets_n"] / bar, 2), magnets_and_spring=round((s["magnets_n"] + s["spring_n"]) / bar, 2), strip_screws=round(SCREW_N * n / strip, 1),
                sky_roll_n=round(roll), sky_roll_middle_bracket=round(2 * SCREW_N / roll, 1), down_at_10=round(s["down_factor_22"] * (22 / 10) ** 2, 1), down_at_17=round(s["down_factor_22"] * (22 / 17) ** 2, 1))


def aboard(n=STACK["n"]):
    """Stack on edge in the aisle, four loops over it (LOOPS) and a belt round its ends. Every loop has two legs. Factors with an inner loop open, for the worst loop left, on the strap's working load; it breaks at three times that."""
    s = STACK; w = n * s["kg"] * G; t = s["thick"] * n / 8; lean = (s["eyes"] - t) / 2; leg = (s["high"] ** 2 + lean ** 2) ** 0.5 / s["high"]
    return dict(kg=n * s["kg"], up_one_loop=round(2 * s["strap_n"] / leg / (3 * w * SHARE), 2), forward_belt=round(2 * s["strap_n"] / (0.8 * w), 1), forward_n=round(0.8 * w),
                sideways_topple_free=round(t / s["high"] / 0.5, 2), sideways_one_loop=round((w * t / 2 + s["strap_n"] / leg * (t + lean)) / (0.5 * w * s["high"] / 2), 1), eye_n=round(3 * w * SHARE * leg / 2 * 1.5))


def under_nose(v, cp, n=STACK["n"]):
    """Stack lying flat on the ground under the raised floor, four loops, each to its own two anchors, an inner one open; one anchor takes the whole side force. Every anchor's pull along the strap for 2.0 against the wind."""
    s = STACK; w = n * s["kg"] * G; a = s["long"] * s["high"]; up = q(v) * cp * a; side = q(v) * 1.3 * s["long"] * s["thick"] * n / 8
    return dict(up_n=round(up), side_n=round(side), weight_n=round(w), anchor_for_2_n=round(((max(0, 2 * up - w) * SHARE / 2) ** 2 + (2 * side) ** 2) ** 0.5))


def rows():
    r = [("skylight, " + x["wind"], k, v) for x in skylight() for k, v in x.items() if k != "wind"] + [("skylight", "cap_kg", round(cap_kg(), 1)), ("skylight", "kg", round(skylight_kg(), 1))]
    r += [("screens", k, v) for k, v in screens().items()] + [(f"stack of {n} aboard", k, v) for n in (8, 6) for k, v in aboard(n).items()]
    return r + [(f"stack under the nose, {v:.0f} m/s, lift {cp}", k, x) for v in (LEAVE, STORM) for cp in (1.0, 1.5) for k, x in under_nose(v, cp).items()]


if __name__ == "__main__":
    for x in rows(): print(*x, sep=" | ")
    if "--write" in sys.argv:
        with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(("part", "number", "value")); w.writerows(rows())
