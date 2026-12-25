# SPDX-License-Identifier: GPL-3.0-or-later
"""The shower that reuses its water: left out of the first version, what is reserved for it, what is lost until then.  python water/plumbing/loop.py"""
import json
from pathlib import Path
import empties as C
HERE = Path(__file__).parent; D = C.load(); L = D["loop_shower"]


def lost():
    """Litres a day and days per tank: short shower (chosen), loop shower, and an 8 minute shower without a loop."""
    use = L["drinking_l_day"] - 24; grey = C.used_litres(D)["front, grey"]; o = {}
    for n, each in (("short shower, 12 L", 12), ("loop shower, 12 L, 8 min", 12), ("8 min without a loop, 5 L/min", 40)): o[n] = dict(l_day=2 * each, drinking_days=round(200 / (use + 2 * each), 1), grey_days=round(grey / (2 * each + 8), 1))
    return o


def main():
    r = dict(left_out_kg=round(sum(L["parts_kg"].values()), 1), reserved_now_kg=round(sum(L["now_kg"].values()), 2), lost=lost()); (HERE / "loop.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); print(json.dumps(r, indent=1)); return r


def draw():
    import matplotlib; matplotlib.use("Agg"); matplotlib.rcParams["svg.hashsalt"] = "th01"; import matplotlib.pyplot as plt; from matplotlib.patches import Rectangle as R
    f, a = plt.subplots(figsize=(13, 6.4)); now, later = "#222", "#c0281c"
    def box(x, y, w, h, t, c, ls="-"): a.add_patch(R((x, y), w, h, fc="white", ec=c, lw=2, ls=ls, zorder=3)); a.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=10, color=c, zorder=4)
    def pipe(p, c, ls="-"): a.plot(*zip(*p), color=c, lw=3, ls=ls, zorder=2)
    pipe([(2.5, 5.6), (2.5, 4.9)], now); box(1.2, 5.6, 2.6, .5, "Fixed head, fresh water only", now); box(.6, 1.7, 3.8, .45, "Shower pan with sump", now); pipe([(2.5, 1.7), (2.5, .5)], now); box(1.2, 0, 2.6, .5, "Front tank, grey side", now)
    a.text(2.62, 1.42, "D1, 1 1/2 in", fontsize=9); a.plot(2.5, 1.0, "s", ms=13, color=now, zorder=5); a.text(2.3, 1.0, "Dry trap. Later a dump valve\nin the pan holds the water back", fontsize=9, ha="right", va="center")
    pipe([(4.0, 1.7), (4.0, 1.0), (5.0, 1.0)], now); a.plot([5.0, 5.0], [.8, 1.2], color=now, lw=5); a.text(4.1, 1.32, "2nd outlet,\ncapped", fontsize=9, ha="left", va="center")
    box(5.7, .55, 7.0, 2.6, "", later, "--"); a.text(9.2, 2.92, "Space kept free, 400 x 250 x 400 mm, place to be agreed with layout", fontsize=10, color=later, ha="center")
    for x, t in ((5.95, "Hair screen,\npump\n2.5 kg"), (7.65, "Fine filter\n2.0 kg"), (9.35, "Two UV lamps\n0.6 kg"), (11.05, "Loop heater,\nflow switch,\n45 °C cut-out\n2.5 kg")): box(x, .8, 1.4, 1.3, t, later, "--")
    pipe([(5.0, 1.0), (5.95, 1.0)], later, "--"); [pipe([(x, 1.45), (x + .3, 1.45)], later, "--") for x in (7.35, 9.05, 10.75)]
    pipe([(11.75, 2.1), (11.75, 2.65), (12.9, 2.65), (12.9, 3.9), (8.2, 3.9)], later, "--"); pipe([(8.2, 3.9), (4.6, 3.9)], now); a.plot([8.2, 8.2], [3.7, 4.1], color=now, lw=5); a.text(8.4, 4.25, "1/2 in return pipe in the shower's wall, laid now, both ends capped", fontsize=9, ha="right"); box(3.3, 3.65, 1.3, .5, "Hand shower\nport, capped", now)
    box(9.6, 4.6, 3.1, .8, "Empty conduit from the power bay\nand a free breaker place, 1.7 kW", now); pipe([(11.75, 4.6), (11.75, 4.15)], now)
    a.text(0, -.55, "black: built now, 0.6 kg     red, dashed: fitted later, 9.6 kg     No link to drinking water: the fixed head stays the only fresh outlet", fontsize=10.5); a.set_xlim(-.2, 13.2); a.set_ylim(-.8, 6.5); a.axis("off"); a.set_title("TH-01 shower that reuses its water: prepared, not fitted. Concept, on paper. Do not build from it.", fontsize=13, loc="left")
    f.savefig(HERE / "loop.svg", bbox_inches="tight", metadata={"Date": None}); p = HERE.parent.parent / "_scratch/loop.png"; p.parent.mkdir(exist_ok=True); f.savefig(p, dpi=90, bbox_inches="tight")


if __name__ == "__main__": main(); draw()
