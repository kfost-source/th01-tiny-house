# SPDX-License-Identifier: GPL-3.0-or-later
"""Sizes the law and truck makers look at, for the three trailers. Hand sums only.
Run: python3 sim/legal-sizes/sizes.py
Report: reports/gate-1/legal-three-trailers.md"""
import pathlib
import yaml

P = yaml.safe_load((pathlib.Path(__file__).parents[2] / "reports/gate-1/params-gooseneck-8600.yaml").read_text(encoding="utf-8"))
v = lambda g, k: P[g][k]["value"] / 1000  # mm to m
FT, FT2 = 0.3048, 0.09290304
W = v("shell", "body_width")
RAISED = v("shell", "body_front_x") - v("shell", "raised_front_x")
LOWER = v("shell", "body_length")
OVERALL = v("limits", "overall_length")
# ASSUMED truck: older Ford crew cab with 8 ft box. Wheelbase and axle to bumper from the sway model, front overhang guessed.
WHEELBASE, AXLE_TO_BUMPER, FRONT = 4.38, 1.326, 0.95
BALL_OUT = 0.25          # ASSUMED, bumper to ball
PIN_AHEAD = 0.05         # gooseneck ball ahead of the rear axle
# ASSUMED heights above the road: underside of floor 0.70; roof top is raised floor + headroom + roof panel
TOP = v("shell", "raised_floor") + v("shell", "raised_headroom") + v("shell", "roof_core") + v("shell", "wall_skin_outside") + v("shell", "wall_skin_inside")
UNDER = 0.70

# overall, lower body, raised part, pin to front of trailer. The shorter gooseneck is 1.0 m off the lower body.
T = {"1 present gooseneck": (OVERALL, LOWER, RAISED, -v("shell", "raised_front_x")),
     "2 gooseneck 1.0 m shorter": (OVERALL - 1.0, LOWER - 1.0, RAISED, -v("shell", "raised_front_x")),
     "3 bumper-pull, 8.0 m body": (9.9, 8.0, 0.0, None)}
truck = FRONT + WHEELBASE + AXLE_TO_BUMPER
print(f"truck {truck:.2f} m; body {W:.3f} m wide = {W/FT:.2f} ft; roof {TOP:.2f} m = {TOP/FT:.1f} ft without roof equipment")
for n, (o, low, up, ahead) in T.items():
    combo = truck + BALL_OUT + o if ahead is None else FRONT + WHEELBASE - PIN_AHEAD + o - ahead
    area = W * (low + up)
    print(f"{n}: overall {o:.2f} m = {o/FT:.1f} ft; body {low+up:.2f} m = {(low+up)/FT:.1f} ft; plan area {area:.1f} m2 = {area/FT2:.0f} ft2; with truck {combo:.1f} m = {combo/FT:.1f} ft")
for label, top in (("body only", TOP), ("with 0.14 m of panels", TOP + 0.14)):
    f = W * (top - UNDER)
    print(f"front, {label}: {f:.2f} m2 = {f/FT2:.0f} ft2")
    g = W * top
    print(f"front, {label}, counted down to the road over the full width (upper bound): {g:.2f} m2 = {g/FT2:.0f} ft2")
# Extra drag against the 60 ft2 test trailer, at 88 km/h. Drag factor 0.6 to 1.0 ASSUMED, no truck shielding.
# The standard counts the outline down to the road, so the like-for-like sum uses the height from the road; it is an upper bound.
for label, f in (("floor to roof", W * (TOP + 0.14 - UNDER)), ("road to roof", W * (TOP + 0.14))):
    for cd in (0.6, 1.0):
        drag = 0.5 * 1.2 * (88 / 3.6) ** 2 * cd * (f - 60 * FT2)
        print(f"extra drag, {label}, factor {cd}: {drag:.0f} N, as much pull as {drag/(0.06*9.81):.0f} kg more trailer on a 6% climb")
print(f"front height left for 60 ft2: {60*FT2/W:.2f} m, so the roof at {UNDER+60*FT2/W:.2f} m")
for pct in (0.13, 0.15):
    print(f"bumper hitch load at 12,500 lb and {pct:.0%}: {12500*pct:.0f} lb")
print(f"truck rating that keeps the pair at 26,000 lb: {26000-12500} lb")
head = UNDER + 60 * FT2 / W - v("layout", "floor_above_road") - (TOP - v("shell", "raised_floor") - v("shell", "raised_headroom"))
print(f"headroom left in a bumper-pull with a 60 ft2 front, no roof panels: {head:.2f} m")
