# SPDX-License-Identifier: GPL-3.0-or-later
"""Skins and foam of the chosen gooseneck, summed panel by panel. Sizes: plan file of the layout, fifth version, frozen (gate2/interior-short fffbbb7e), kitchen window closed.
Areas are taken at the middle of each panel's thickness: for butted panels that times the thickness is exactly the material. Glued angles, edge frames, patches and skin glue have their own lines in items.yaml.
Build: DEC-005, floor with 20 mm of firmer foam under a 3.0 mm skin (reports/gate-1/weight-savings.md) and sim/deck-shell/house.yaml (gate2/deck-shell). Run: python sim/weight/chosen/skin_panels.py"""
import numpy as np
W, L, H, DECK, DROP = 2.146, 4.676, 2.440, 2.450, 1.149                       # inside width, lower length, height; deck length, deck floor above lower floor, m
XPS, PVC, SKIN, MID = 33, 48, 1900, .35                                       # kg/m3 SOURCED, SOURCED, ASSUMED (a G10/FR4 sheet at a dealer: 0.069 lb/in3 = 1,910, SOURCED); glue between two boards kg/m2, ASSUMED
B = {"wall": (.135, XPS, 2.0, MID), "roof": (.120, PVC, 2.0, 0), "floor": (.135, (115 * XPS + 20 * PVC) / 135, 4.2, 2 * MID), "deck floor": (.065, PVC, 2.4, 0), "wheel cover": (.040, PVC, 2.0, 0)}      # core m, density, both skins mm, middle glue
OPEN = {"garden window": (1.435, 1.5), "bath window": (.66, 1.18), "bed window sun": (.95, .8), "bed window door side": (.95, .8), "rear glass door": (.76, 1.93), "front door": (.906, 2.05), "bay hatch": (.8, .9)}
SKY = 1.824 * .941; WHEEL = (1.8, .252, .172)                                 # wheel box: length, inward, height, m


def thick(z): return B[z][0] + B[z][2] / 1000


def areas():
    t = thick("wall"); w = W + t; low = H + (thick("floor") + thick("roof")) / 2; up = H - DROP + (thick("deck floor") + thick("roof")) / 2; a, b, c = WHEEL
    wall = dict(sides=2 * (L + t) * low, rear=w * low, deck_sides=2 * DECK * up, nose=w * up, step=w * (DROP + (thick("floor") - thick("deck floor")) / 2))
    return {"wall": sum(wall.values()) - sum(x * y for x, y in OPEN.values()), "roof": w * (L + t + DECK) - SKY, "floor": w * (L + t) - 2 * a * b, "deck floor": w * DECK, "wheel cover": 2 * (a * b + a * c + 2 * b * c)}


def per_m2(z, foam=1, skin=1, mid=1): c, r, s, g = B[z]; return c * r * foam + s / 1000 * SKIN * skin + g * mid


def total(**k): return sum(a * per_m2(z, **k) for z, a in areas().items())


if __name__ == "__main__":
    A = areas(); print("\n".join(f"{z:12} {a:5.1f} m2 x {per_m2(z):5.2f} kg/m2 = {a * per_m2(z):4.0f} kg" for z, a in A.items())); print(f"together {sum(A.values()):.1f} m2, {total():.0f} kg")
    print(f"foam 10% heavier, the maker's own limit for PVC, SOURCED, taken for XPS too: {total(foam=1.1) - total():+.0f}; skins 10% thicker or denser: {total(skin=1.1) - total():+.0f}; floor skin 1.2 mm thicker again: {A['floor'] * 1.2e-3 * SKIN:+.0f}")
    o = 2 * (6.7 + 2.42) * 2.7 - 7.7, 6.7 * 2.42 - 1.7, 6.7 * 2.42            # the wall study's own body and outer sizes, floor skins 5.4 mm; openings ASSUMED
    print(f"check, same sums for the wall study's 6.7 m body: {o[0] * per_m2('wall') + o[1] * per_m2('roof') + o[2] * (per_m2('floor') + 1.2e-3 * SKIN):.0f} kg; that study gives 956 - 229 = 727")
