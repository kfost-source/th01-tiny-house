# SPDX-License-Identifier: GPL-3.0-or-later
"""A place the house comes back to: gravel with six fixed eyes, held by screw anchors that stay in the ground or by two concrete strips (SAF-17). First page, on paper.
python sim/home-spot/spot.py [--write]     (seconds, plain Python; --write renews results.csv and plan.svg)
CALCULATED by hand formulas, inputs with their source. Nothing is measured. Forces in N, lengths in m. x counts from the hitch pin to the rear, y from the middle line. Wind and house come from sim/night-wind, front-hold and reusable-anchors."""
import csv, importlib.util, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; G = 9.81


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, HERE.parent / path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


H = load("front_hold", "front-hold/hold.py"); R = load("reuse", "reusable-anchors/reuse.py"); N = H.N
WORK, FAIL = 14000.0, 21000.0                                 # pull along a strap: test, and what nothing may break at (24 CFR 3285.402)
LEAN = math.radians(40); GRIP = 0.17                          # strap above the ground (strap-bracket.md); steel legs and tyres on gravel, taken as badly as wet grass, ASSUMED
OUT = 1.507                                                   # eyes from the middle line
EYES = {"front, both sides": (1.97, "both"), "middle, door side": (3.265, "door"), "middle, sun side": (3.89, "sun"), "rear, both sides": (7.10, "both")}      # after the trailer study's changes, not drawn there yet
STRIP = dict(x=(1.55, 7.55), wide=0.70, deep=0.45, off=0.10, kg=2350.0, bars=4, bar_kg=1.55, more=1.35)      # one concrete strip each side, its middle off the eyes, away from the tyres; bars 16 mm lengthwise, kg each metre; more: ties and overlaps, ASSUMED
SOIL = dict(kg=1800.0, passive=3.0, grip=0.35, share=0.4)     # packed gravel; share of the strip's length that leans on it when one end is pulled, ASSUMED
PAD = dict(x=(-1.0, 9.0), y=3.0, deep=0.20, kg=1900.0)        # gravel under house, ladders and steps, packed, ASSUMED
PIER = dict(d=0.40, deep=1.50, clay=25000.0, alpha=0.55, sand=0.33)      # bored pier for each eye; side friction in firm clay and in sand, ASSUMED
YARD, TON = 0.7646, 907.2
USD = dict(gravel=(34, 59), fabric=(50, 120), digger=(240, 575), packer=(60, 160), concrete=(160, 235), steel=(2.0, 3.0), forms=(80, 200), anchor=(40, 60), eye=(50, 150))      # gravel $/ton and concrete $/yard with delivery and small-load fee, digger and packer $ a day: SOURCED in the report; rest ASSUMED
HOURS = dict(dig=5, gravel=8, pack=3, anchors=5, trench=4, steel=6, forms=4, pour=4, test=4)      # person-hours, ASSUMED
MIN = dict(place=5.0, straps=22.0, power=8.0, set_each=138.0, off=10.0)      # minutes, one person: stop on the marks; six straps on ready eyes (anchors-or-not.md); power off and on; six anchors set and tested; straps off, stowed. ASSUMED
CAP = 22.0                                                    # real gust up to which house, windows and brackets have been worked out at all, m/s


def straps(gust, who="people"):
    """Pull along the hardest strap, N, 1.5 on the wind's force: the front one alone holds the front from sliding; and one of three lost while the house wants to tip."""
    old, H.KG = H.KG, N.KG[who]; push, left = H.loads(gust)[1]; H.KG = old; c, s = math.cos(LEAN), math.sin(LEAN)
    return dict(slide=max(0, round((push - GRIP * max(left, 0)) / (c + GRIP * s))), tip=round(R.pull_up(who, 1, gust) / s))


def front_lost(gust, x, who="people"):
    """Front eye lets go: pull along the middle strap at x, which then keeps the front from swinging round the wheels, N."""
    old, H.KG = H.KG, N.KG[who]; push, left = H.loads(gust)[1]; H.KG = old; c, s = math.cos(LEAN), math.sin(LEAN); w, f = N.WHEEL["x"], N.LEG["x"]
    return round((push - GRIP * max(left, 0)) * (w - f) / (w - x) / (c + GRIP * s))


def limit(who="people", pull=WORK, lost=False):
    """Real gust at which the hardest strap reaches the pull, m/s."""
    lo, hi = 0.0, 60.0
    for _ in range(40):
        g = (lo + hi) / 2; t = front_lost(g, 3.89, who) if lost else max(straps(g, who).values()); lo, hi = (g, hi) if t <= pull else (lo, g)
    return round(lo, 1)


def forecast(): return round(min(CAP, limit()) - N.margin())      # highest forecast gust for sleeping, m/s


def strip(pull, water=False, gravel=True, spread=False):
    """How many times one strip holds a pull on its end eye: against lifting that end, sliding, rolling over its inner edge. By weight and the packed gravel beside it. water: ground water up to its top; gravel: the ground beside it helps; spread: pull shared by all three eyes, whole length leans."""
    b = STRIP; long = b["x"][1] - b["x"][0]; weight = long * b["wide"] * b["deep"] * (b["kg"] - 1000 * water) * G; up, side = pull * math.sin(LEAN), pull * math.cos(LEAN); reach = b["x"][1] - EYES["front, both sides"][0]
    lean = 0.5 * (SOIL["kg"] - 1000 * water) * G * b["deep"] ** 2 * SOIL["passive"] * long * (1.0 if spread else SOIL["share"]) * gravel
    return dict(lift=round(weight * long / 2 / (up * (long / 2 if spread else reach)), 2), slide=round((SOIL["grip"] * max(0, weight - up) + lean) / side, 2), roll=round(weight * b["wide"] / 2 / (up * (b["wide"] / 2 - b["off"]) + side * b["deep"]), 2))


def whole(gust, who="people"):
    """All straps of one side together, N: front and rear ends each kept from sliding."""
    old, H.KG = H.KG, N.KG[who]; ends = H.loads(gust); H.KG = old; c, s = math.cos(LEAN), math.sin(LEAN)
    return round(sum(max(0, p - GRIP * max(w, 0)) / (c + GRIP * s) for p, w in ends))


def pier(soil, deep=None):
    """Upward hold of one bored pier, N: its weight and the ground's friction on its side."""
    p = {**PIER, "deep": deep or PIER["deep"]}; around = math.pi * p["d"]; own = math.pi / 4 * p["d"] ** 2 * p["deep"] * STRIP["kg"] * G
    return round(own + (p["clay"] * p["alpha"] * around * (p["deep"] - 0.3) if soil == "clay" else p["sand"] * SOIL["kg"] * G * p["deep"] ** 2 / 2 * around), -2)


def amounts():
    b, p = STRIP, PAD; long = b["x"][1] - b["x"][0]; m3 = 2 * long * b["wide"] * b["deep"]; gravel = (p["x"][1] - p["x"][0]) * 2 * p["y"] * p["deep"] * p["kg"]
    return dict(gravel_tons=round(gravel / TON, 1), concrete_m3=round(m3, 2), concrete_yards=round(m3 / YARD, 1), concrete_kg=round(m3 * b["kg"], -1), steel_kg=round(2 * long * b["bars"] * b["bar_kg"] * b["more"]))


def cost():
    """{way: ((low, high) $, person-hours)}; test gear, straps and the land are not in it."""
    a, u = amounts(), USD; base = [a["gravel_tons"] * u["gravel"][i] + u["fabric"][i] + u["digger"][i] + 2 * u["packer"][i] for i in (0, 1)]; h = HOURS; ground = h["dig"] + h["gravel"] + h["pack"]
    more = [a["concrete_yards"] * u["concrete"][i] + a["steel_kg"] * u["steel"][i] + u["forms"][i] + 6 * u["eye"][i] + u["digger"][i] for i in (0, 1)]
    near = lambda v: tuple(round(x, -2) for x in v)
    return {"gravel, set anchors": (near([b + 6 * x for b, x in zip(base, u["anchor"])]), ground + h["anchors"]), "gravel, two concrete strips": (near([b + m for b, m in zip(base, more)]), ground + h["trench"] + h["steel"] + h["forms"] + h["pour"] + h["test"])}


def minutes(): m = MIN; return dict(strange_lawn=m["set_each"] + m["power"], here=m["place"] + m["straps"] + m["power"], leaving=m["power"] + m["off"])


def miss(side=0.10):
    """Strap angle above the ground, degrees, and its length, m, when the house stands off its marks sideways."""
    y, z = 1.507 - 0.774, 0.615; return [(round(math.degrees(math.atan2(z, y + d))), round(math.hypot(z, y + d), 2)) for d in (-side, 0.0, side)]


def rows():
    r = [(f"hardest strap at {g:.0f} m/s, {w}", "holds front from sliding / one of three lost, tipping, N", "{slide} / {tip}".format(**straps(g, w))) for w in N.KG for g in (18.0, 22.0, 25.0, 45.0)]
    r += [("front eye lost at 22 m/s, people", "middle strap door side / sun side, N", f"{front_lost(22, 3.265)} / {front_lost(22, 3.89)}")]
    r += [(f"strap reaches 14 kN, {w}", "all hold / front eye lost, m/s", f"{limit(w)} / {limit(w, lost=True)}") for w in N.KG] + [("sleeping", "forecast gust, m/s", forecast())]
    r += [(f"one strip, end eye, {n}", "times held: lift / slide / roll", "{lift} / {slide} / {roll}".format(**strip(p, w))) for n, p, w in (("14 kN", WORK, False), ("21 kN", FAIL, False), ("14 kN, water to its top", WORK, True))]
    r += [(f"one strip, end eye, {p / 1000:.0f} kN, by weight alone", "slide", strip(p, gravel=False)["slide"]) for p in (WORK, FAIL)] + [(f"one strip, {n}", "sum, N; times held: lift / slide / roll", "{}; {lift} / {slide} / {roll}".format(p, **strip(p, spread=True))) for n, p in (("all straps at 22 m/s", whole(22.0)), ("14 kN on all three", 3 * WORK))]
    r += [("one bored pier, upward, N", "firm clay / sand / sand, 2.0 m deep", f"{pier('clay'):.0f} / {pier('sand'):.0f} / {pier('sand', 2.0):.0f}"), ("asked of one eye upward, N", "14 / 21 kN", f"{WORK * math.sin(LEAN):.0f} / {FAIL * math.sin(LEAN):.0f}")] + [("amounts", k, v) for k, v in amounts().items()]
    r += [("cost", f"{k}, $ / person-hours", f"{v[0][0]:.0f} to {v[0][1]:.0f} / {v[1]}") for k, v in cost().items()] + [("minutes, one person", k, v) for k, v in minutes().items()]
    return r + [("house 10 cm off its marks", "strap angle, degrees, and length, m", "; ".join(f"{a} {b}" for a, b in miss()))]


def svg():
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 520" font-family="sans-serif" font-size="13"><rect width="900" height="520" fill="#fff"/>']; X = lambda x: 90 + 78 * (x + 1); Y = lambda y: 250 - 70 * y
    rect = lambda x0, x1, y0, y1, c, more="": o.append(f'<rect x="{X(x0):.1f}" y="{Y(y1):.1f}" width="{78 * (x1 - x0):.1f}" height="{70 * (y1 - y0):.1f}" fill="{c}" stroke="#222" stroke-width=".7" {more}/>'); text = lambda x, y, s, a="start": o.append(f'<text x="{X(x):.1f}" y="{Y(y):.1f}" text-anchor="{a}">{s}</text>')
    p, b = PAD, STRIP; rect(*p["x"], -p["y"], p["y"], "#e6dfd0"); text(-0.9, 2.72, "gravel, 10 x 6 m, level to 1 degree")
    for s in (1, -1): rect(*b["x"], *sorted((s * (OUT + b["off"] - b["wide"] / 2), s * (OUT + b["off"] + b["wide"] / 2))), "#b0bec5")
    rect(N.NECK["x"][0], N.LOW["x"][1], -1.21, 1.21, "#ffffff", 'fill-opacity=".75"'); rect(N.NECK["x"][0], 2.30, -1.21, 1.21, "#bbdefb", 'fill-opacity=".6"'); text(1.0, 0.05, "raised bed", "middle"); text(4.7, 0.05, "house", "middle")
    for s in (1, -1):
        for x in (5.22, 6.12): rect(x - 0.36, x + 0.36, s * 1.01 - 0.12, s * 1.01 + 0.12, "#424242")
        rect(2.35 - 0.25, 2.35 + 0.25, s * 0.75 - 0.25, s * 0.75 + 0.25, "#1565c0")
        rect(0.75, 1.25, *sorted((s * 2.1, s * 2.6)), "#ffe082"); text(1.4, s * 2.35 - 0.05, "ladder foot")
    for x, side in EYES.values():
        for s, n in ((1, "door"), (-1, "sun")):
            if side in ("both", n): o.append(f'<line x1="{X(x):.1f}" y1="{Y(s * OUT):.1f}" x2="{X(x):.1f}" y2="{Y(s * 0.774):.1f}" stroke="#c62828" stroke-width="2"/><circle cx="{X(x):.1f}" cy="{Y(s * OUT):.1f}" r="7" fill="#c62828"/>')
    rect(3.48, 4.24, 1.21, 2.2, "#ffe082"); text(3.86, 2.35, "front door, steps"); rect(7.25, 8.3, -0.6, 0.6, "#ffe082"); text(7.78, 0.7, "rear steps", "middle")
    o.append(f'<line x1="{X(-1):.0f}" y1="{Y(0):.0f}" x2="{X(-0.3):.0f}" y2="{Y(0):.0f}" stroke="#222" stroke-dasharray="6 4"/>'); text(-0.95, 0.12, "drive")
    o.append('<circle cx="100" cy="486" r="7" fill="#c62828"/><text x="115" y="490">six fixed eyes with straps</text><rect x="300" y="478" width="26" height="14" fill="#b0bec5" stroke="#222"/><text x="334" y="490">concrete strips, second way only</text><rect x="570" y="478" width="16" height="14" fill="#1565c0"/><text x="594" y="490">front legs</text><rect x="690" y="478" width="16" height="14" fill="#ffe082" stroke="#222"/><text x="714" y="490">ways out</text>')
    o.append('<text x="90" y="514">Seen from above; door side is up. Truck 10 m or more away. Not a build drawing.</text></svg>'); return "\n".join(o) + "\n"


if __name__ == "__main__":
    for x in rows(): print(*x, sep=" | ")
    if "--write" in sys.argv:
        with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(("part", "number", "value")); w.writerows(rows())
        (HERE / "plan.svg").write_text(svg(), encoding="utf-8", newline="\n")
