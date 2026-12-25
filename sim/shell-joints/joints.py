# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Dew-point map of every shell joint (SYS-005, VT-09): builds each joint from boxes, solves the heat flow, compares with the dew point.

Run:  python sim/shell-joints/joints.py [quick]     writes joints.csv, joints.json and joints.png beside this file. Under a minute.
All sizes in mm. Skins and foam come from params/th01.yaml; the parts at the joints are this study's proposals (ASSUMED).
"""
import csv, json, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent; sys.path[:0] = [str(HERE), str(ROOT / "params")]
from check_params import load  # noqa: E402
from heat import BAY, IN, OUT, solve  # noqa: E402
P = load(); SH = P["shell"]; v = lambda k: SH[k]["value"]
# W/mK. XPS and PVC from sim/wall-core. Glass fibre 0.58: Strongwell's figure for pultruded shapes, 4 BTU in/(h ft2 F), used for skins too (safe side).
K = dict(xps=P["materials"]["core"]["conductivity"]["value"], pvc=.028, grp=.58, al=160., steel=50., inox=16., glue=.25, glass=1.0, seal=.25, tape=.05, ply=.13,
         spacer=.14, gap=.012 / .55, vac=.0002 / 1.21, epdm=.25, hollow=.08, core_frame=.035)        # spacer: a foam strip between the panes, the best warm-edge kind. gap: 12 mm argon with a low-e face. vac: gives 0.7 W/m2K through the bare vacuum pane. ASSUMED
OD, WC, ID = v("wall_skin_outside"), v("wall_core"), v("wall_skin_inside"); W = OD + WC + ID            # wall
RC = v("roof_core"); R = OD + RC + ID; FB, FT, FF = 1.2, 3.0, 20.0; FX = WC - FF; F = FB + WC + FT       # roof; floor skins and the firm top foam, DEC-016
ARM = 450.0; AIR = 30
T_IN, RH, T_OUT = 21.0, .55, -10.0; GARDEN = (22.0, .70)
GLASSY = ("window edge", "window corner", "skylight edge", "skylight corner", "door sill")      # judged at 0.13; 0.20 is shown as a harder check
MESH = {2: (8, 1.0), 3: (30, 3.0)}; FINER = {2: (4, .4), 3: (25, 2.0)}
RS = {"room": .13, "sheltered": .20, "still": .25}          # ISO 13788 as quoted by a software maker's help page: 0.13 glass and frames, 0.25 other surfaces (corners, behind things)


def dew(t, rh):
    g = np.log(rh) + 17.62 * t / (243.12 + t); return 243.12 * g / (17.62 - g)      # Magnus formula


def wall(y0, y1, x=0.0, flip=False):      # upright panel, outside at x going to larger x
    return [(x, x + OD, y0, y1, "grp"), (x + OD, x + OD + WC, y0, y1, "xps"), (x + OD + WC, x + W, y0, y1, "grp")]


def floor(x0, x1): return [(x0, x1, 0, FB, "grp"), (x0, x1, FB, FB + FX, "xps"), (x0, x1, FB + FX, FB + WC, "pvc"), (x0, x1, FB + WC, F, "grp")]
def air(x0, x1, y0, y1): return [(x0, x1, y0, y1, OUT)]


def wall_floor(kind):
    """The wall stands on the floor; the floor runs out to the wall's outer face. Outside at the left and below."""
    A = W + ARM; H = F + ARM; b = [(-AIR, A, -AIR, H, OUT), (W, A, F, H, IN), *floor(0, A), *wall(F, H)]
    if kind == "wall runs past the floor": b = [(-AIR, A, -AIR, H, OUT), (W, A, F, H, IN), *floor(W, A), *wall(0, H)]
    if kind == "aluminium":               # usual trailer build: aluminium tube round every panel edge
        b += [(0, 40, FB, F - FT, "al"), (3, 37, FB + 3, F - FT - 3, "tape"), (OD, W - ID, F, F + 40, "al"), (OD + 3, W - ID - 3, F + 3, F + 37, "tape"), (-3, 0, -3, F + 60, "al")]
    elif kind == "channel":               # glass-fibre channel closes each panel edge
        b += [(0, 3, FB, F - FT, "grp"), (OD, W - ID, F, F + 3, "grp"), (-2, 0, -2, F + 60, "grp"), (-2, 60, -2, 0, "grp"), (W, W + 40, F, F + 2, "grp"), (W, W + 2, F, F + 40, "grp")]
    else:                                 # foam to foam; angles only outside and inside
        b += [(-2, 0, -2, F + 60, "grp"), (-2, 60, -2, 0, "grp"), (W, W + 40, F, F + 2, "grp"), (W, W + 2, F, F + 40, "grp")]
        if kind == "frame":               # an aluminium outrigger under the floor, cold, right up to the edge
            b += [(0, A, -AIR, 0, "al"), (-2, 0, -2, F + 60, "grp")]
        if kind == "trim": b += [(-4, -2, -4, F + 60, "al"), (-4, 60, -4, -2, "al")]
    return b, [(W, F)]


def wall_roof(kind):
    A = W + ARM; H = R + ARM              # drawn upside down: the roof lies at the bottom, room above it
    roof = [(0, A, 0, OD, "grp"), (0, A, OD, OD + RC, "pvc"), (0, A, OD + RC, R, "grp")]
    b = [(-AIR, A, -AIR, H, OUT), (W, A, R, H, IN), *roof, *wall(R, H)]
    if kind == "aluminium": b += [(0, 40, OD, R - ID, "al"), (3, 37, OD + 3, R - ID - 3, "tape"), (OD, W - ID, R, R + 40, "al"), (OD + 3, W - ID - 3, R + 3, R + 37, "tape"), (-3, 0, -3, R + 60, "al")]
    else:
        b += [(-2, 0, -2, R + 60, "grp"), (-2, 60, -2, 0, "grp"), (W, W + 40, R, R + 2, "grp"), (W, W + 2, R, R + 40, "grp")]
        if kind == "channel": b += [(0, 3, OD, R - ID, "grp"), (OD, W - ID, R, R + 3, "grp")]
    return b, [(W, R)]


def corner(kind):
    """From above: the long wall runs through, the end wall butts against its inner skin."""
    A = W + ARM; b = [(-AIR, A, -AIR, A, OUT), (W, A, W, A, IN), (0, A, 0, OD, "grp"), (0, A, OD, OD + WC, "xps"), (0, A, OD + WC, W, "grp"), *wall(0, A), (0, W, 0, OD, "grp"), (OD, W - ID, OD, W, "xps"), (OD + WC, W, W, A, "grp")]
    if kind == "aluminium": b += [(OD, 41, OD, W - ID, "al"), (OD + 3, 38, OD + 3, W - ID - 3, "tape"), (OD, W - ID, W - 40, W, "al"), (OD + 3, W - ID - 3, W - 37, W - 3, "tape"), (-3, 0, -3, W + 60, "al"), (-3, W + 60, -3, 0, "al")]
    else:
        b += [(-2, 0, -2, W + 60, "grp"), (-2, W + 60, -2, 0, "grp"), (W, W + 40, W, W + 2, "grp"), (W, W + 2, W, W + 40, "grp")]
        if kind == "channel": b += [(OD, W - ID, W - 3, W, "grp"), (OD, 4.2, OD, W - ID, "grp")]
    return b, [(W, W)]


def glazing(x, y0, y1, order):
    """Pane pack, outside at the left. 'vac out': vacuum pane outside, laminated pane inside; 'vac in' the other way; 'vac only' one vacuum pane."""
    vac = lambda x: [(x, x + 3, y0, y1, "glass"), (x + 3, x + 3.2, y0, y1, "vac"), (x + 3, x + 3.2, y0, y0 + 10, "glass"), (x + 3.2, x + 6.2, y0, y1, "glass")]
    lam = lambda x: [(x, x + 4.4, y0, y1, "glass")]; gap = lambda x: [(x, x + 12, y0, y1, "gap"), (x, x + 12, y0, y0 + 10, "spacer")]
    if order == "vac only": return vac(x), 6.2
    return (vac(x) + gap(x + 6.2) + lam(x + 18.2) if order == "vac out" else lam(x) + gap(x + 4.4) + vac(x + 16.4)), 22.6


def frame(x0, y0, order, mat="grp", bite=18, deep=70, high=55, t=3):
    """Hollow glass-fibre frame filled with foam, its glass 'bite' mm deep in it. Glass starts at x0 + 24."""
    b = [(x0, x0 + deep, y0, y0 + high, mat), (x0 + t, x0 + deep - t, y0 + t, y0 + high - bite - t, "core_frame")]
    g, w = glazing(x0 + 24, y0 + high - bite, 860, order); gx = x0 + 24
    return b + [(gx - 4, gx + w + 4, y0 + high - bite - 3, y0 + high, "epdm"), (gx - 4, gx + w + 4, y0 + high - bite - 1, y0 + high - bite, "epdm")] + g


def window(kind, order="vac out", reveal=30, bite=18):
    """Side or sill of a window: wall below, frame and glass above. The frame sits 'reveal' mm behind the outer face."""
    top = 400; b = [(-AIR, W + 60, 0, top + 460, OUT), (W, W + 60, 0, top + 460, IN)]; mat = "al" if kind == "aluminium" else "grp"; x0, d = reveal, 70
    b += [(x0 + 28, W + 60, top, top + 460, IN), *wall(0, top)]
    b += [(0, W, top - 3, top, "grp")] if kind != "aluminium" else [(0, W, top - 3, top, "al")]
    if kind == "lined":                   # 12 mm firm foam and a thin skin line the opening from the frame inwards; the closing strip is cut under the frame
        b += [(x0 + d, W, top, top + 12, "pvc"), (x0 + d, W + 2, top + 12, top + 13.5, "grp"), (W, W + 2, top - 40, top + 12, "grp"), (x0 + 20, x0 + 50, top - 3, top, "pvc")]
    b += [(x0, x0 + d, top, top + 5, "tape")] + frame(x0, top + 5, order, mat, bite=bite, high=bite + 37 - 2 * (bite > 18))
    return [q for q in b], [(x0 + d, top + 5), (x0 + d, top + 5 + 55), (W, top)]


def skylight(kind, order="vac out", foam=40, collar=0):
    """Drawn on its side: roof as the wall, outdoors at the left. A raised frame (curb) stands 80 mm out of the roof with the glass on top."""
    top = 400; up = 80; b = [(-AIR - up, R + 60, 0, top + 460, OUT), (R, R + 60, 0, top + 460, IN), (-up + 15, R + 60, top, top + 460, IN)]
    b += [(0, OD, 0, top, "grp"), (OD, OD + RC, 0, top, "pvc"), (OD + RC, R, 0, top, "grp")]
    if kind == "aluminium": b += [(-up, R, top - 4, top, "al")]
    else:                                 # glass-fibre curb: 2 mm skins on 40 mm of firm foam, from the roof's inner skin to the glass
        lo = top - foam - collar
        if collar: b += [(-up - 24, 0, lo - 4, lo - 2, "grp"), (-up - 24, 0, lo - 2, top - 20, "pvc"), (-2, 0, lo - 64, lo - 4, "grp")]      # more foam outside, which also covers the side of the glass frame
        else: b += [(-up, 0, lo - 4, lo - 2, "grp"), (-2, 0, lo - 64, lo - 4, "grp")]
        b += [(-up, 0, top - foam - 2, top - 2, "pvc"), (-up, R, top - 2, top, "grp")]
    b += frame(-up - 24, top, order, "al" if kind == "aluminium" else "grp", high=40) if kind == "aluminium" else frame(-up - 24, top - 20, order, "grp", bite=30 if collar else 18, high=65 if collar else 50)
    return b, [(R, top)]


def wheel_cover(t_foam, foam="xps", cut=False, lap=0):
    """The wheel space reaches 230 mm into the room and 100 mm above the floor. Outdoors at the left and below. 'lap': extra foam strip on the room side at the foot and under the wall. 'cut': the wall's inner skin stops above the cover instead of running down to the cold side."""
    A = W + 230 + ARM; H = F + 100 + ARM; o = ID + t_foam + OD; b = [(-AIR, A, -AIR, H, OUT), (W, A, F, H, IN)]; xw = W + 230; zt = F + 100
    b += [(0, W, 0, zt, OUT), *floor(xw - o, A), (W, xw - o, 0, zt - o, OUT), (W, xw, F, zt, "grp"), *wall(zt - o, H)]
    b += [(OD + WC, xw, zt - o, zt, "grp"), (W, xw - ID, zt - o + OD, zt - ID, foam), (xw - o, xw, 0, zt, "grp"), (xw - o + OD, xw - ID, FB, zt - ID, foam), (0, xw - o, -AIR, zt - o, OUT), (OD, W, zt - o, zt - o + 2, "grp"), (xw - o, xw - o + OD, 0, zt - o + OD, "grp")]
    if cut: b += [(OD + WC, W, zt - o + 2, zt - ID, foam)]
    if lap: b += [(xw, xw + lap, F, F + 40, "pvc"), (W, W + 40, zt, zt + lap, "pvc"), (W, W + lap, zt, zt + 40, "pvc")]
    return b, [(xw, F), (xw, zt), (W, zt)]


def door_sill(kind):
    """Door closed on its threshold. Door leaf 45 mm foam with skins."""
    H = F + 400; b = [(-AIR, 550, -AIR, H, OUT), (60, 550, F, H, IN), *floor(0, 550), (-2, 0, -2, F, "grp"), (10, 11, F + 28, H, "grp"), (11, 55, F + 28, H, "pvc"), (55, 56, F + 28, H, "grp"), (56, 60, F, H, IN)]
    m = "al" if kind == "aluminium" else "grp"
    if kind == "two seals":               # hollow rubber seals at both faces of the leaf, still air between them
        return b + [(0, 80, F, F + 20, "grp"), (2, 78, F + 2, F + 18, "pvc"), (10, 56, F + 28, F + 30, "grp"), (22, 44, F + 20, F + 28, "tape"), (10, 22, F + 20, F + 28, "hollow"), (44, 56, F + 20, F + 28, "hollow"), (0, 10, F + 20, F + 28, OUT)], []
    b += [(0, 80, F, F + 20, m), (3, 77, F + 3, F + 17, "tape" if m == "al" else "pvc"), (15, 50, F + 20, F + 28, "epdm"), (10, 56, F + 28, F + 31, "grp"), (50, 56, F + 20, F + 28, IN), (0, 15, F + 20, F + 28, OUT)]
    return b, [(80, F), (56, F + 28)]


def bay_wall(t, better=False):
    """Inverter bay, vented to outdoors: its partition of t mm foam meets the outer wall. Seen from above, room at the right of the partition's top."""
    A = W + 400; b = [(-AIR, A, 0, 800 + t, OUT), (W, A, 0, 400, OUT), (W, A, 400 + t + 1.6, 800 + t, IN), *wall(0, 800 + t), (W, A, 400, 400 + t + 1.6, "grp"), (W, A, 400.8, 400.8 + t, "xps")]
    if better: b += [(OD + WC, W, 401, 400 + t, "xps"), (W, W + 25, 0, 400, "xps")]      # the wall's inner skin is cut under the partition; 25 mm of foam on the wall inside the bay
    return b, [(W, 400 + t + 1.6)]


def step(kind):
    """Gooseneck: underside of the deck over the truck meets the lower front wall. Room above the deck and behind the wall; outdoors below the deck. Concept."""
    A = W + ARM; b = [(-ARM, A, -ARM, F + ARM, IN), (-ARM, 0, -ARM, 0, OUT), *floor(-ARM, 0), *[(x0, x1, y0, y1, m) for x0, x1, y0, y1, m in wall(-ARM, 0)], (0, W, 0, FB, "xps"), (0, W, FB, F, "xps"), (0, OD + WC, 0, FB + WC, "xps"), (0, W, FB + WC, F, "grp"), (OD + WC, W, 0, F, "grp")]
    if kind == "beam": b += [(-ARM, 0, -12, 0, "steel"), (-12, 0, -ARM, 0, "steel")]
    return b, [(W, F)]


def bolt(kind):
    """Quarter of a frame bolt through or into the floor, 3D. Rail flange below is as cold as outdoors. Square bolt of equal area."""
    a = 160; s = 5.0; b = [(0, a, 0, a, -10, 0, "al"), (0, a, 0, a, -40, -10, OUT), (45, a, 0, a, -10, 0, OUT)]
    b += [(0, a, 0, a, z0, z1, m) for z0, z1, m in ((0, FB, "grp"), (FB, FB + FX, "xps"), (FB + FX, FB + WC, "pvc"), (FB + WC, F, "grp"), (F, F + 40, IN))]
    if kind == "through": b += [(0, s, 0, s, -14, F, "steel"), (0, 12, 0, 12, F - 2, F, "steel"), (0, 12, 0, 12, -14, -10, "steel")]
    else: b += [(0, 25, 0, 25, FB, FB + 35, "glue"), (0, s, 0, s, -14, FB + 30, "inox"), (0, 12, 0, 12, -14, -10, "steel")]
    return b, [(0, 0)]


def corner3d(top):
    """Three panels meeting: two walls and floor (or roof), the chosen joints, one eighth of a box in 3D. Room at the far corner."""
    A = W + 300; base = floor(0, A) if top == "floor" else [(0, A, 0, OD, "grp"), (0, A, OD, OD + RC, "pvc"), (0, A, OD + RC, R, "grp")]; Z = F if top == "floor" else R; Hz = Z + 300
    b = [(-AIR, A, -AIR, A, -AIR, Hz, OUT), (W, A, W, A, Z, Hz, IN)] + [(0, A, 0, A, z0, z1, m) for _, _, z0, z1, m in base]
    b += [(0, A, 0, OD, Z, Hz, "grp"), (OD, A, OD, OD + WC, Z, Hz, "xps"), (0, OD, 0, A, Z, Hz, "grp"), (OD, OD + WC, OD, A, Z, Hz, "xps"), (OD, A, OD + WC, W, Z, Hz, "grp"), (OD + WC, W, W, A, Z, Hz, "grp")]
    b += [(-2, 0, -2, A, -2, Hz, "grp"), (-2, A, -2, 0, -2, Hz, "grp"), (-2, 60, -2, A, -2, 0, "grp"), (-2, A, -2, 60, -2, 0, "grp")]
    b += [(W, W + 40, W, A, Z, Z + 2, "grp"), (W, A, W, W + 40, Z, Z + 2, "grp"), (W, W + 2, W, A, Z, Z + 40, "grp"), (W, A, W, W + 2, Z, Z + 40, "grp"), (W, W + 40, W, W + 2, Z, Hz, "grp"), (W, W + 2, W, W + 40, Z, Hz, "grp")]
    return b, [(W, W)]


def turned(b, lo=270, hi=640):
    """The same edge going round a corner of the opening, 3D: every layer of the drawing is bent through a right angle."""
    out = []
    for x0, x1, a, c, m in b:
        a, c = max(a, lo), min(c, hi)
        if a < c: out += [(x0, x1, a, c, a, hi, m), (x0, x1, a, hi, a, c, m)]
    return out


def window_corner(*a): return turned(window(*a)[0]), []
def skylight_corner(*a): return turned(skylight(*a)[0]), []


def bay_corner(t, better):
    """Where the inverter bay's partition meets the outer wall and the floor, 3D. No warmth from the inverter is counted."""
    A = W + 300; Y = 300 + t + 1.6; b = [(-AIR, A, 0, Y + 300, -AIR, F + 300, OUT), (W, A, Y, Y + 300, F, F + 300, IN)]
    b += [(x0, x1, 0, Y + 300, z0, z1, m) for x0, x1, z0, z1, m in floor(0, A)] + [(x0, x1, 0, Y + 300, F, F + 300, m) for x0, x1, _, _, m in wall(0, 1)]
    if better: b += [(OD + WC, W, 301, 300 + t, F, F + 300, "xps"), (W, A, 301, 300 + t, FB + WC, F, "xps")]
    b += [(W, A, 300, Y, F, F + 300, "grp"), (W, A, 300.8, 300.8 + t, F, F + 300, "xps")]
    if better: b += [(W, W + 25, 0, 300, F, F + 300, "xps"), (W, A, 0, 300, F, F + 25, "xps")]
    return b + [(W, W + 40, Y, Y + 300, F, F + 2, "grp"), (W, W + 2, Y, Y + 300, F, F + 40, "grp")], []


U = lambda layers: 1 / (.17 + sum(d / 1e3 / K[m] for d, m in layers))
UW = U([(OD + ID, "grp"), (WC, "xps")]); UR = U([(OD + ID, "grp"), (RC, "pvc")]); UF = U([(FB + FT, "grp"), (FX, "xps"), (FF, "pvc")])
# name: (builder, arguments, dimension, sum of U times inside length for the extra heat of the joint or None, chosen design?, length in the house m)
L, B, HT = v("body_length") / 1e3 - 2 * W / 1e3, v("body_width") / 1e3 - 2 * W / 1e3, 2.44
RIM = 2 * (L + B)
JOINTS = {
    "wall to floor": {k: (wall_floor, (k,), 2, (UW + UF) * ARM / 1e3, RIM) for k in ("aluminium", "channel", "foam to foam", "wall runs past the floor", "trim", "frame")},
    "wall to roof": {k: (wall_roof, (k,), 2, (UW + UR) * ARM / 1e3, RIM) for k in ("aluminium", "channel", "foam to foam")},
    "wall corner": {k: (corner, (k,), 2, 2 * UW * ARM / 1e3, 4 * HT) for k in ("aluminium", "channel", "foam to foam")},
    "window edge": {"aluminium frame": (window, ("aluminium",), 2, None, None), "glass-fibre frame": (window, ("plain",), 2, None, None), "glass-fibre frame, glass 30 mm deep": (window, ("plain", "vac out", 30, 30), 2, None, None), "lined opening": (window, ("lined",), 2, None, None),
                    "lined, frame flush outside": (window, ("lined", "vac out", 0), 2, None, None), "lined, frame 50 mm in": (window, ("lined", "vac out", 50), 2, None, None),
                    "lined, vacuum pane inside": (window, ("lined", "vac in"), 2, None, None), "lined, vacuum pane alone": (window, ("lined", "vac only"), 2, None, None)},
    "skylight edge": {"aluminium curb": (skylight, ("aluminium",), 2, None, None), "foam curb": (skylight, ("foam",), 2, None, None), "100 mm foam curb": (skylight, ("foam", "vac out", 60, 40), 2, None, None), "foam curb, vacuum pane inside": (skylight, ("foam", "vac in"), 2, None, None)},
    "wheel cover": {"20 mm XPS": (wheel_cover, (20,), 2, None, None), "30 mm XPS": (wheel_cover, (30,), 2, None, None), "40 mm PVC": (wheel_cover, (40, "pvc"), 2, None, None), "40 mm PVC, inner skin cut": (wheel_cover, (40, "pvc", True), 2, None, None), "50 mm PVC, inner skin cut": (wheel_cover, (50, "pvc", True), 2, None, None), "50 mm PVC, cut, foam strips in the corners": (wheel_cover, (50, "pvc", True, 20), 2, None, None)},
    "door sill": {k: (door_sill, (k,), 2, None, None) for k in ("aluminium", "glass fibre", "two seals")},
    "inverter bay wall": {f"{t} mm foam": (bay_wall, (t,), 2, None, None) for t in (30, 50)} | {"50 mm foam, skin cut, bay lined": (bay_wall, (50, True), 2, None, None)},
    "frame bolt": {k: (bolt, (k,), 3, None, None) for k in ("through", "blind insert")},
    "gooseneck step": {k: (step, (k,), 2, None, None) for k in ("plain", "beam")},
    "window corner": {"glass-fibre frame": (window_corner, ("plain",), 3, None, None), "glass-fibre frame, glass 30 mm deep": (window_corner, ("plain", "vac out", 30, 30), 3, None, None)},
    "skylight corner": {"foam curb": (skylight_corner, ("foam",), 3, None, None), "100 mm foam curb": (skylight_corner, ("foam", "vac out", 60, 40), 3, None, None)},
    "bay, wall and floor": {"50 mm foam": (bay_corner, (50, False), 3, None, None), "50 mm foam, skin cut, bay lined": (bay_corner, (50, True), 3, None, None)},
    "corner, two walls and floor": {"foam to foam": (corner3d, ("floor",), 3, None, None)},
    "corner, two walls and roof": {"foam to foam": (corner3d, ("roof",), 3, None, None)},
}
CHOSEN = {"wall to floor": "foam to foam", "wall to roof": "foam to foam", "wall corner": "foam to foam", "window edge": "glass-fibre frame, glass 30 mm deep", "skylight edge": "100 mm foam curb", "window corner": "glass-fibre frame, glass 30 mm deep", "skylight corner": "100 mm foam curb", "bay, wall and floor": "50 mm foam, skin cut, bay lined", "wheel cover": "40 mm PVC, inner skin cut", "door sill": "two seals", "inverter bay wall": "50 mm foam, skin cut, bay lined",
          "frame bolt": "blind insert", "gooseneck step": "beam", "corner, two walls and floor": "foam to foam", "corner, two walls and roof": "foam to foam"}


def run(job):
    group, name, rsi, h, fine, keep = job; f, a, dim, ul, _ = JOINTS[group][name]; boxes, _ = f(*a)
    r = solve(boxes, K, {IN: rsi, OUT: .04}, {IN: T_IN, OUT: T_OUT}, h, fine, dim=dim); i = r["air"][IN]; n = int(np.argmin(i["ts"])); t = float(i["ts"][n])
    o = dict(joint=group, build=name, rsi=rsi, t_min=t, f=(t - T_OUT) / (T_IN - T_OUT), at=[round(float(x)) for x in i["pos"][n]], heat_balance=float(r["balance"]), cells=int(r["n"]))
    if ul and rsi == .13: o["psi"] = i["q"] / (T_IN - T_OUT) - ul
    if keep: o["field"] = (r["ax"][0], r["ax"][1], r["T"][:, :, 0], i["pos"][n])
    return o


def draw(rows):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    keep = [r for r in rows if "field" in r]; fig, ax = plt.subplots(3, 3, figsize=(13, 12.5), layout="constrained")
    for a, r in zip(ax.flat, keep):
        x, y, t, p = r["field"]; m = a.pcolormesh(x, y, t.T, cmap="RdYlBu_r", vmin=T_OUT, vmax=T_IN); X, Y = np.meshgrid((x[1:] + x[:-1]) / 2, (y[1:] + y[:-1]) / 2)
        if np.nanmin(t) < 11.6 < np.nanmax(t): a.contour(X, Y, np.nan_to_num(t.T, nan=np.nan), [dew(T_IN, RH)], colors="k", linewidths=1.2)
        a.plot(p[0], p[1], "o", mfc="none", mec="k", ms=9); a.set_aspect("equal"); a.set_title(f"{r['joint']}, {r['build']}: coldest {r['t_min']:.1f} °C", fontsize=10); a.tick_params(labelsize=7)
        if r["joint"] == "wall to roof": a.invert_yaxis()
    for a in list(ax.flat)[len(keep):]: a.axis("off")
    fig.colorbar(m, ax=ax, shrink=.5, label="°C"); fig.suptitle("Room 21 °C and 55%, outdoors -10 °C, still air at the surface. Black line: dew point 11.6 °C. Circle: coldest inside surface. Sizes in mm. SIMULATED", fontsize=10)
    fig.savefig(HERE / "joints.png", dpi=110); plt.close(fig)


if __name__ == "__main__":
    t0 = time.time(); quick = "quick" in sys.argv; dp = dew(T_IN, RH); gd = dew(*GARDEN); need = (dp - T_OUT) / (T_IN - T_OUT); needg = (gd - T_OUT) / (GARDEN[0] - T_OUT)
    jobs = [(g, n, rs, *MESH[JOINTS[g][n][2]], CHOSEN[g] == n and rs == .25 and JOINTS[g][n][2] == 2) for g in JOINTS for n in JOINTS[g] for rs in RS.values()]
    if quick: jobs = [j for j in jobs if JOINTS[j[0]][j[1]][2] == 2]
    fine = [] if quick else [(g, CHOSEN[g], .25, *FINER[JOINTS[g][CHOSEN[g]][2]], False) for g in JOINTS]
    hidden = [] if quick else [(g, CHOSEN[g], .50, *MESH[JOINTS[g][CHOSEN[g]][2]], False) for g in ("wall to floor", "wall to roof", "wall corner", "wheel cover", "corner, two walls and floor", "corner, two walls and roof")]      # tight behind a cupboard, 0.50 ASSUMED, common practice from memory
    with ProcessPoolExecutor(3) as ex: res = list(ex.map(run, jobs + fine + hidden))
    rows, finer, hidden = res[:len(jobs)], res[len(jobs):len(jobs) + len(fine)], res[len(jobs) + len(fine):]
    print(f"dew point room {dp:.1f} C, garden {gd:.1f} C; share of the way from outdoors to indoors a surface must reach: room {need:.3f}, garden {needg:.3f}")
    print(f"U plain wall {UW:.3f} roof {UR:.3f} floor {UF:.3f}")
    table = []
    for g in JOINTS:
        for n in JOINTS[g]:
            a, m, b = ([r for r in rows if r["joint"] == g and r["build"] == n and r["rsi"] == rs] or [None] for rs in RS.values()); a, m, b = a[0], m[0], b[0]
            if a is None: continue
            use = a if g in GLASSY else b      # glass and frames are judged at 0.13, everything else at 0.25
            cold = lambda d, t: (d - use["f"] * t) / (1 - use["f"])                 # outdoor temperature at which the surface reaches the dew point
            table.append([g, n, "chosen" if CHOSEN[g] == n else "", round(a["t_min"], 1), round(m["t_min"], 1), round(b["t_min"], 1), "pass" if use["t_min"] >= dp else "FAIL", "pass" if (gd - T_OUT) / (GARDEN[0] - T_OUT) <= use["f"] else "WET", round(use["t_min"] - dp, 1), round(use["f"], 3), round(cold(dp, T_IN)), round(cold(gd, GARDEN[0])), round(a["psi"], 3) if "psi" in a else "", str(b["at"][:2])])
            print(" | ".join(map(str, table[-1])))
    for r in finer: c = next(q for q in rows if q["joint"] == r["joint"] and q["build"] == r["build"] and q["rsi"] == .25); r["change"] = r["t_min"] - c["t_min"]; print(f"finer grid: {r['joint']}: {c['t_min']:.2f} -> {r['t_min']:.2f} C, cells {c['cells']} -> {r['cells']}, heat balance {r['heat_balance']:.1e}")
    for r in hidden: print(f"tight behind a cupboard, 0.50: {r['joint']}: {r['t_min']:.1f} C, {'pass' if r['t_min'] >= dp else 'FAIL'}")
    if not quick:
        psi = {r["joint"]: r["psi"] for r in rows if "psi" in r and CHOSEN[r["joint"]] == r["build"]}; bad = {r["joint"]: r["psi"] for r in rows if "psi" in r and r["build"] == "aluminium"}
        loss = lambda p: {g: x * JOINTS[g][CHOSEN[g]][4] for g, x in p.items()}; print("extra heat of the panel joints W/K:", {k: round(float(x), 2) for k, x in loss(psi).items()}, "with aluminium edges:", {k: round(float(x), 2) for k, x in loss(bad).items()})
        with open(HERE / "joints.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(["joint", "build", "chosen", "coldest C, open surface 0.13", "coldest C, sheltered 0.20", "coldest C, still corner 0.25", "room air at -10 C", "garden air at -10 C", "degrees to spare", "temperature share", "stays dry down to C outdoors, room", "the same, garden air 22 C 70%", "extra heat W/mK", "coldest place mm"]); w.writerows(table)
        (HERE / "joints.json").write_text(json.dumps(dict(dew_room=dp, dew_garden=gd, need_room=need, need_garden=needg, extra_heat_W_K=loss(psi), extra_heat_aluminium_W_K=loss(bad), behind_a_cupboard={r["joint"]: r["t_min"] for r in hidden}, finer=[{k: x for k, x in r.items() if k != "field"} for r in finer], rows=[{k: x for k, x in r.items() if k != "field"} for r in rows]), indent=1, default=float) + "\n", encoding="utf-8", newline="\n")
        draw(rows)
    print(f"{time.time() - t0:.0f} s")
