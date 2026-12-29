# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand sums for the gooseneck mount of the concept truck. CALCULATED from ASSUMED load factors. They show that the sizes drawn are sensible; they do not show that a truck's frame, floor or battery can take the load, because nothing about those is published. Braking, side load and bump act together in every line. No fatigue, no weld check."""
G = 9.81; HOUSE, PIN_KG = 5670, 1160                    # kg, limits of the house and its hitch weight
V, H, S = 2.5 * PIN_KG * G / 1e3, .7 * HOUSE * G / 1e3, .3 * HOUSE * G / 1e3      # kN: bump 2.5 times, braking 0.7 g with the house's own brakes dead, side 0.3 g. ASSUMED
YIELD, BALL_YIELD, WB = 355., 650., 3449                # MPa, S355 to 16 mm; quenched and tempered steel for the ball, plain S355 would be 10 percent short; mm. ASSUMED grades
BALL, PINS, RAIL_TOP = 1085, 945, 744; F1, F2 = 230, -580; SPAN = F1 - F2


UP = 1.0 * PIN_KG * G / 1e3                             # kN, the house pulls the ball up. ASSUMED
CHAIN = HOUSE * G / 1e3                                 # kN on one chain: the whole house on the longer side. ASSUMED


def sums(f):
    """f: ball ahead of the rear axle, mm. {what: (MPa, limit)}"""
    b, a, lo = f - F2, F1 - f, BALL - PINS; M0 = H * lo / 1e3                                                      # mm to the rear and front beam; kNm on the pins
    pin = ((V / 4 + M0 / .160 / 2 + S * lo / 260 / 2) ** 2 + (H / 4) ** 2) ** .5
    strong = (V * a * b / SPAN / 1e3 + M0 * max(a, b) / SPAN) / 2 + S * lo / 260 * a * b / SPAN / 1e3; weak = S * a * b / SPAN / 1e3 / 2; W, Wy = (50 * 90 ** 3 - 40 * 66 ** 3) / 12 / 45, 13265
    couple = H * (BALL - RAIL_TOP) / SPAN; share = max(V * b, V * a) / SPAN + couple; Wb = (100 ** 4 - 84 ** 4) / 12 / 50; beam = ((share / 2 + S * (BALL - RAIL_TOP) / 1020) + H / 4) * (510 - 130) / 1e3          # down, side lean and along, added
    static = PIN_KG * G / 1e3; lift = (couple - static * min(a, b) / SPAN) / 4 + S * (BALL - RAIL_TOP) / 1020 / 4; shear = (H ** 2 + S ** 2) ** .5 / 8; chain = CHAIN / 2 / 2 * (510 - 130) / 1e3
    return {"lock pin 30 mm, shear": (pin * 1e3 / 706.9, .58 * YIELD), "hole in the channel web, bearing": (pin * 1e3 / 300, 1.5 * YIELD), "channel, bending both ways": (strong * 1e6 / W + weak * 1e6 / Wy, YIELD), "cross-beam, bending both ways": (beam * 1e6 / Wb, YIELD),
            "posts 60 x 60, bending": ((H ** 2 + S ** 2) ** .5 / 4 * (PINS - 856) * 1e3 / (60 ** 3 / 6), YIELD), "neck of the ball 42 mm": ((H ** 2 + S ** 2) ** .5 * (BALL - 1012) * 1e3 / (3.1416 * 42 ** 3 / 32) + V * 1e3 / 1385, BALL_YIELD),
            "bolt M16 8.8, pull and shear": (((max(lift, 0) * 1e3 / 157) ** 2 + 3 * (shear * 1e3 / 157) ** 2) ** .5, 640.), "ball pulled up: channel flange 12 mm": (UP / 2 * 25 * 1e3 / (260 * 144 / 6), YIELD),
            "chain ring 20 mm, two legs in shear": (CHAIN * 1e3 / 2 / 314, .58 * YIELD), "cross-beam, chain pull": (chain * 1e6 / Wb, YIELD)}


if __name__ == "__main__":
    print(f"loads: down {V:.1f} kN, along {H:.1f} kN, sideways {S:.1f} kN"); worst = 0
    for n, f in (("road place", 50), ("yard place", -380)):
        print(n)
        for k, (s, lim) in sums(f).items(): worst = max(worst, s / lim); print(f"  {k:36s} {s:6.0f} MPa of {lim:4.0f}, {s / lim:4.0%}")
        print(f"  hitch weight on the truck's rear axle {PIN_KG * (1 - f / WB):.0f} kg, on its front axle {PIN_KG * f / WB:+.0f} kg")
    print(f"highest use {worst:.0%}; today's truck: carries {3870 - 3072} kg in all, hitch rating 499 kg against {PIN_KG}, tow rating 4990 kg against {HOUSE}"); assert worst < 1
