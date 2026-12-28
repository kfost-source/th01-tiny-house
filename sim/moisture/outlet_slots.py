# SPDX-License-Identifier: GPL-3.0-or-later
"""The fresh-air exchanger behind two slots flush with the walls (interior's way, DEC-084; cuts as shell allows them, reports/gate-3/shell-open-points.md, section 4b): string between them, pressure at 15 and 45 L/s, snow, frost at the two windows beside the outlet, falling ice.
Report: reports/gate-3/rear-wall-leak.md, section 5. python sim/moisture/outlet_slots.py (1 second). CALCULATED by hand formulas from mostly ASSUMED inputs, nothing measured."""
import math

ROOF, WIDTH = 2560, 2420                                            # top of the roof, outer width, mm
OUT = dict(x=(50, 190), z=(1980, 2110)); IN = dict(x=(90, 310), z=(2215, 2325)); FLAP = dict(x=(360, 860), z=(2075, 2295))
ASK = dict(ours=3000, maker=3048)                                   # maker of the exchanger: 10 ft from an exhaust outlet, way of measuring unsaid, SOURCED from its manual
RHO_WARM, RHO_COLD, FREE = 1.2, 1.35, .55                           # kg/m3; free share of a slot behind grille and insect screen, ASSUMED
LOSS = dict(slot=1.8, bend=1.2, friction=.03)                       # velocity heads; slot on its free area, sharp bend, ASSUMED
FAN = {15: 340., 45: 180.}                                          # Pa outside the exchanger that its highest speed can press at 32 and 95 CFM, SOURCED from the maker's table (1.4 and 0.72 in. of water; it ends at 1.4 and 35 CFM)
HOT, COLD = dict(t=20., rh=.5), dict(t=-20., rh=.8)
MOIST, HEAT, PRE = .58, .74, -7.                                    # exchanger's shares, SOURCED for 24 L/s; preheater's setting


def string(a=OUT, b=IN):
    gap = max(a["x"][0] - b["x"][1], b["x"][0] - a["x"][1], 0)
    return math.hypot(ROOF - a["z"][1] + WIDTH + ROOF - b["z"][1], gap)


def pressure(q, block=140, wool=25, wall=115, flat=(220, 96), out=(136, 126), into=(216, 106), rho=RHO_COLD):
    """Pa in the used and the fresh stream outside the exchanger. Outside sizes in mm less `wool` of insulation on every side: `block` the square ducts, `wall` the depth left for the turn inside the 137 wall, `flat` the duct over the stairs. Slots 4 smaller than shell's cuts, for its glass-fibre box of 2. Bends, metres, preheater 10 and silencers 5 each at 45 L/s: ASSUMED."""
    def head(a, b): v = q / 1000 / (a * b * 1e-6); return .5 * rho * v * v
    def way(a, b, bends, m): return (bends * LOSS["bend"] + LOSS["friction"] * m / (2 * a * b / (a + b) / 1000)) * head(a, b)
    d, w, k = block - 2 * wool, wall - 2 * wool, (q / 45) ** 2; slot = lambda s: LOSS["slot"] * head(s[0], s[1] * FREE)
    return dict(used=slot(out) + way(out[0], w, 1, .1) + way(d, d, 4, 2.1) + 5 * k, fresh=slot(into) + way(into[0], w, 1, .1) + way(flat[0] - 2 * wool, flat[1] - 2 * wool, 0, .55) + way(d, d, 4, 2.2) + 15 * k, duct_m_s=q / 1000 / (d * d * 1e-6))


def most(limit=lambda q: min(348., 348. - (q - 16.5) * 5.9), **k):
    """Highest flow, L/s, at which both streams stay under the fan's table (straight line from 1.4 in. at 35 CFM to 0.72 at 95)."""
    return max(q for q in range(15, 60) if max(pressure(q, **k)[s] for s in ("used", "fresh")) <= limit(q))


def sat(t):
    """g/m3 of water in full air, over ice below 0 °C."""
    a, b = (22.46, 272.62) if t < 0 else (17.62, 243.12); return 216.7 * 6.112 * math.exp(a * t / (b + t)) / (273.15 + t)


def used_air():
    inside, outside = HOT["rh"] * sat(HOT["t"]), COLD["rh"] * sat(COLD["t"]); g = inside - MOIST * (inside - outside); t = HOT["t"] - HEAT * (HOT["t"] - PRE)
    return dict(t=t, g_m3=g, full_g_m3=sat(t), kg_day=g * .015 * 86400 / 1000, outside=outside)


def frost(d, wind=1., hours=8., q=15., high=.13):
    """Frost, kg/m2, on a part as cold as the outdoors, d metres down the wind, wind along the wall all night. Plume: slot's height plus 0.2 d on each free side, ASSUMED; 0.008 m/s to the surface, ASSUMED."""
    u = used_air(); area = (high + .4 * d) * (.05 + .2 * d); share = min(1., q / 1000 / (wind * area)); extra = u["outside"] + share * (u["g_m3"] - u["outside"]) - sat(COLD["t"])
    return max(0., extra) * .008 * hours * 3.6


def ice(kg=.2, head=1000):
    """Joules of a piece that falls from the slot onto a bent head this high over the road (mm); floor 845 over the road."""
    return kg * 9.81 * (OUT["z"][0] + 845 - head) / 1000


FIRST = dict(out=(140, 80), into=(220, 50), flat=(220, 110))       # interior's first slots, too small

if __name__ == "__main__":
    print("string to the intake", string(), "to the hood's flap", round(string(OUT, FLAP)), ASK)
    for name, k in (("first slots, 25 of insulation", FIRST), ("shell's slots, 25", {}), ("shell's slots, 20", dict(wool=20)), ("shell's slots, 15", dict(wool=15)), ("shell's slots, square ducts of 160, 25", dict(block=160))):
        print(name, {q: {a: round(b, 1) for a, b in pressure(q, **k).items()} for q in (15, 45)}, "fan has", FAN, "most L/s", most(**k))
    for s in ((220, 50), (216, 106)): print("intake", s, "m/s in its free area at 15 / 45", [round(q / 1000 / (s[0] * s[1] * 1e-6 * FREE), 1) for q in (15, 45)])
    print("up inside the wall, 220 x 100, m/s", [round(q / 1000 / .022, 2) for q in (15, 45)], "snow stays down under 1.0")
    print("used air", {a: round(b, 2) for a, b in used_air().items()})
    for n, d in (("bath window", .31), ("guide's distance", .9), ("bed window", 1.15)): print(n, d, "m: kg/m2 in a night", [round(frost(d, w), 3) for w in (.5, 1, 3)], "at 45 L/s", round(frost(d, 1, q=45), 3), "24 hours", round(frost(d, 1, 24), 2))
    print("ice of 0.2 kg on a bent head, J", round(ice(), 1))
