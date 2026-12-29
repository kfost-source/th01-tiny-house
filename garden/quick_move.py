# SPDX-License-Identifier: GPL-3.0-or-later
"""The garden's part of leaving in about 1½ hours (DEC-094): which tank levels all year, how fast down to 25 L, how long the plants last, strength and pH, and what the garden adds to the time table.
    python garden/quick_move.py            sums, seconds
    python garden/quick_move.py --times    also the leaving times with sim/quick-move/target.py, about four minutes
CALCULATED from ASSUMED drinking, pumps and minutes (garden/moving_day.py); the smallest delivery is SIMULATED (level_unit/small_batches.cpp). Nothing built or tried."""
import copy, math, sys
from pathlib import Path
import moving_day as M
L = M.LOOPS; NORMAL, JULY = 22.5, 30.0
FULL = dict(leaves=38.9, sun_wall=40.0, roots=30.5)          # full marks with the pump at rest, params/th01.yaml garden_full_*
STEP = 20.0                                                  # L, one delivery; the program starts none under .45 x 43 L of room
LOW = .25 * 43                                               # L, the level unit's low mark (level_unit/unit_cases.cpp)
SLOW_LEAF = 6.0                                              # L/min, leaf pump held back while it drains: plumbing's way outdoors takes 6 until a trial allows 12
OPTIONS = {"A, B: 25 L all year": dict(low={n: l["moves"] for n, l in L.items()}, step=0), "C: 25 to 61 L, 12 L a delivery": dict(low={n: l["moves"] for n, l in L.items()}, step=12), "D: levels as today, one button": dict(low={n: FULL[n] - STEP for n in L}, step=STEP)}


def hours(level, name, drink): return (level - M.DEAD - L[name]["in_flight"]) / (drink * L[name]["share"]) * 24


def lamp_hours(level, name, drink): return hours(level, name, drink) / 24 * 16 / .85          # all of it in the lamp hours, when 85% is drunk in 16 h


def drain_minutes(top): return {n: max(0, top[n] - L[n]["moves"]) / (SLOW_LEAF if n == "leaves" else L[n]["flow"]) for n in L}


def plain_float(name, days, salts, drink=NORMAL, alkalinity=2.5):
    """Strength and pH after `days` when a float replaces every litre drunk by plain water and no plant food comes. salts: strength of what the plants take, as a share of the strength round the roots. alkalinity meq/L is the most the handbook allows for the house tank."""
    l = L[name]; v = l["moves"] + l["wet"]; d = drink * l["share"] * days; left = math.exp(-salts * d / v); p = 1.14 * l["ec"] / 1.74 * left
    alk = lambda x, p: .014 * (1 + 4.8e-7 / 10 ** -x) * 4.8e-7 / (10 ** -x + 4.8e-7) + p / (1 + 10 ** (6.75 - x)) - 1000 * 10 ** -x
    goal = alk(l["ph"], p) + alkalinity * d / v; lo, hi = 3.0, 9.5
    for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if alk(m, p) < goal else (lo, m)
    return l["ec"] * left, lo


def move_now(name, level, water=0.0, salts=.6):
    """Strength on arrival after an hour's notice: the tank stands at `level` since its last delivery, is let down to the travel level, then a hot day's drive."""
    l = L[name]; v0 = FULL[name] + l["wet"]; d = FULL[name] - level; c = l["ec"] * (v0 - salts * d) / (v0 - d); v = l["moves"] + l["wet"]; q = 9.0 * l["share"]
    return c, c * (v - salts * q) / (v - q), c * (v - salts * q) / (v - q + water)


r = lambda x, k=0: {n: round(v, k) for n, v in x.items()}
if __name__ == "__main__":
    for o, s in OPTIONS.items():
        top = {n: s["low"][n] + s["step"] for n in L}; print(f"{o}: {sum(s['low'].values()):.0f} to {sum(top.values()):.0f} L in the tanks, L to let down at most {sum(max(0, top[n] - L[n]['moves']) for n in L):.0f}, minutes {r(drain_minutes(top), 1)}, together {max(drain_minutes(top).values()):.0f}")
        for q, d in ((NORMAL, "normal day"), (JULY, "July")): print(f"   refill stops at the lowest level, {d}: hours over day and night {r({n: hours(s['low'][n], n, q) for n in L})}, in lamp hours {r({n: lamp_hours(s['low'][n], n, q) for n in L}, 1)}" + (f"; full {r({n: hours(top[n], n, q) for n in L})}; low mark after {r({n: max(0, s['low'][n] - LOW) / (q * L[n]['share']) * 24 for n in L})}, left then {r({n: hours(min(LOW, s['low'][n]), n, q) for n in L})}" if s["step"] else ""))
    m = drain_minutes({n: s + 20 for n, s in OPTIONS["D: levels as today, one button"]["low"].items()}); print("D through plumbing's way at 6 L/min, leaves first, then the other two:", round(m["leaves"] + max(m["sun_wall"], m["roots"])), "minutes, and 2 of rest before the trim")
    print("the older hose, one loop after the other at full pump: minutes", round(sum((FULL[n] - L[n]["moves"]) / L[n]["flow"] for n in L)))
    print("a day at 25 L needs deliveries of: L above the pump's reach", r({n: L[n]["moves"] - M.DEAD - L[n]["in_flight"] for n in L}, 1), "so a day, normal / July", {q: round(sum(q * L[n]["share"] / (L[n]["moves"] - M.DEAD - L[n]["in_flight"]) for n in L), 1) for q in (NORMAL, JULY)})
    for t in (1, 2, 3): print(f"plain water by float at 25 L, day {t}: strength", {n: [round(plain_float(n, t, s)[0], 1) for s in (.6, 1.0)] for n in L}, "pH in water of 2.5 meq/L", {n: [round(plain_float(n, t, s)[1], 1) for s in (.6, 1.0)] for n in L})
    for w, lev in (("just fed", FULL), ("delivery due", {n: FULL[n] - STEP for n in L})): print(f"an hour's notice, {w}: strength leaving / after a hot drive / with 5 L plain water", {n: [round(x, 1) for x in (*move_now(n, lev[n])[:2], move_now(n, lev[n], 5)[2])] for n in L})
    print("hours on the road from 25 L, lamps off, normal / hot", {n: [round(M.lasts(L[n]["moves"], n, q)) for q in (4.0, 9.0)] for n in L}, "| after a hot day's drive, 5 L poured in, lamps off, a hot day", {n: round((L[n]["moves"] - 9 * L[n]["share"] + 5 - M.DEAD - L[n]["in_flight"]) / (9 * L[n]["share"]) * 24) for n in L}, "a normal day", {n: round((L[n]["moves"] - 9 * L[n]["share"] + 5 - M.DEAD - L[n]["in_flight"]) / (4 * L[n]["share"]) * 24) for n in L})
    if "--times" in sys.argv:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sim/quick-move")); import target as T
        lev = T.fast | T.T["level"]; base = T.steps("leave", lev, ("tanks",)); S = lambda m, need, run=(0, 0, 0), **k: dict(min=list(m), run=list(run), needs=list(need), text="", **k)
        def add(run=None, acid=None, garden=None, stock=None, batch=0):
            """Order by the rules: outside hose on and strength measured, then the button; plant food first, acid after it, the can when the loops have run out, the rinse bag only when the can is done too; then both waste tanks at the same sewer opening, their strips read when nothing more comes; the outside hose off after the shore plug (wiring's shock rule)."""
            s = copy.deepcopy(base); end = ["tanks"]
            if run: s["measure"] = S((2, 3, 7), ["look"]); s["tanks"] = S((1, 1, 2), ["measure"], run)          # measure: strength and pH of three loops, water into a strong one. The outside hose has lain there since arriving (reports/gate-3/garden-water-out.md)
            if stock: s["stock"] = S(stock, ["look"]); s["acid"]["needs"] = ["stock"]
            if acid: s["acid"]["min"] = list(acid); s["can"] = S((4, 6, 10), ["acid", "tanks"]); end = ["can"]
            if garden: s["garden"] = S(garden, ["look"]); s["bag"] = S((1, 1, 2), ["can"], (3, 5, 8)); s["out"]["needs"].append("garden"); s["waste"]["needs"].append("bag"); s["waste"]["run"] = [4, 7, 12]          # the bag's 22.5 L of clean water pass the front tank
            if run: s["waste"]["needs"] += end; s["hoses"]["min"] = [a + b for a, b in zip(s["hoses"]["min"], (1, 1, 3))]
            if batch: s["batch"] = S((0, 0, 0), ["look"], (batch - 10, batch, batch + 5)); s["stock" if stock else "acid"]["needs"] = ["batch"]; s["tanks"]["needs"].append("batch")
            return s
        D = (13, 17, 27); G = (6, 10, 17); A = (4, 6, 12)
        for n, s in {"their table, garden always at 25 L": add(), "D, one button": add(D), "D, and the can, plants, lids, feed tank, rinse bag": add(D, A, G), "the same, and the plant food into bottles, today's rule": add(D, A, G, (10, 15, 25)), "the same, a delivery just begun": add(D, A, G, (10, 15, 25), 30)}.items():
            q = T.odds(s)[0]; print(f"leaving, {n}: " + " / ".join(f"{x:.0f}" for x in T.three(s)) + f", drawn middle {q[1]:.0f}, 8 of 10 {q[0]:.0f} to {q[2]:.0f}")
