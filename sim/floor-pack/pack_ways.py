# SPDX-License-Identifier: GPL-3.0-or-later
"""Three ways to carry the floor battery: two halves apart, both MG RS230 in one place, one battery only. CALCULATED from pack.yaml by hand formulas.
  python sim/floor-pack/pack_ways.py"""
import math
import pack as K
B, F = K.B, K.F; L = "one between, one behind"; Q = B["arms"]; D = B["duct"]
ONE = {"room": [2584, 3732], "battery": [2763, 3416], "gap": 100}      # both MG with the long side along the road, side by side, between the axle tubes; 80 ahead for the plugs. Rear cross tube in the place of the frame's cross-member at 3,703, behind the axle tube, so that the gas pipes can fall under it (DEC-055)
# Road thread, "High or low", 9f4d846, hand sums, not reviewed. Low tubes carry RoyPow, the MG only fits under high ones: kg for two halves
LOW = {"hanging": 53.4 + 16.6 + 5.5 + 24 + 4 + 13, "guard": 34.2}; NO_PADS = -19. + 16.6; MEMBER = 11.      # road thread fa28179: 13 for two struts at the rails' top, 16.6 for a second steel angle at each end of high tubes (680c82a). 5.5: angles 8 instead of 6 thick (anchor thread's review). Steel angles fitted tight in place of pads; the frame's own cross-member at 3,703, needed unless a high tube of the rear half replaces it
TUBE_WIDE = 80                                                        # cross tubes 80 x 80 x 4 in the one place, for 30 Hz (anchor thread's reading of 2f59110)
BARS, BAR_I = 12.7, (50 * 68 ** 3 - 42 * 60 ** 3) / 12               # kg; two crossbars 68 along x 50 high x 4 behind the end plates, from side beam to side beam 960 apart, mm4
PIPE_EXTRA = 10.                                                       # kg; shield ESTIMATE by this thread, guard 7 with three bars, hooks and post. Only counted for the way that was decided
ANGLES = 5.5                                                          # kg, rail angles 8 instead of 6 thick
JOINTS = 5.                                                           # kg, end plates and bolts of pack_joints.py beyond the 4 kg already in the frame, ESTIMATE
CRADLES = 10.7                                                       # more than the 21 kg first counted for bearers and stops: two cradles of 14.7 (CAD's 13.6 as drawn plus cross pieces); strip feet and corner plates 3, front crossbar gone 4; rear crossbar's wall 5 instead of 4 mm 1.7; ribs, gussets, thicker rear plates 1
SIDE_BEAMS, SPLASH = 14., 5.                                          # two beams 80 x 40 x 4 from tube to tube beside the batteries, 7 kg/m; cover on four sides, ESTIMATE
GUARD_ONE = 29.                                                        # road thread: the longer bay needs runners 35 deep, 25 kg, and rims 4, for a jack
FRAME_ONE, GUARD_WIDTH = 40., 926                                      # kg of the one larger frame, scaled from half a frame by the anchor thread's review, ESTIMATE; guard as wide as frame


def pipes(starts):
    """Weight of the pipes with brackets, one for each battery, starting at the given room x at half A's outlet place."""
    r, t = D["pipe"]["outside"], D["pipe"]; skin = lambda w: math.pi * (r - w) * w * t["rho"] / 1e6; riser = D["panel_top"] + D["end_above_panels"] - D["run_z"]
    low = [D["rise"]["x"][0] - x + D["pass_y"] - D["leave_y"][0] + D["pass_y"] - D["rise"]["y"] for x in starts]; return (len(starts) * riser * skin(t["wall"]) + sum(low) * skin(t["low_wall"])) / 1000 + D["brackets_kg"] * len(starts) / 2


def lines(name, way):
    """As mounts() plus the splash cover that the MG needs."""
    w = mounts(name, way); w["splash cover, open below"] = 0. if name.startswith("RoyPow") else SPLASH * (.5 if way == "single" else 1); w["shield under the dirty tank 3, guard under the pipes 7"] = PIPE_EXTRA if way == "together" else 0.; return w


def mounts(name, way):
    """As before() with the road thread's mounts put in."""
    w = before(name, way); hang, guard = list(w)[1:3]; part = 1 if way == "apart" else .5
    if name.startswith("RoyPow"): w[hang], w[guard] = LOW["hanging"] * part + MEMBER, LOW["guard"] * part
    else: w[hang] += NO_PADS * part + (0 if way == "apart" else MEMBER)
    if way == "together": w[hang] += CRADLES + SIDE_BEAMS - MEMBER + BARS + JOINTS + ANGLES + 3.8
    if way == "together": w[guard] += GUARD_ONE - K.weight(name, L)["guard, slotted steel plate with rims"] / 2 * GUARD_WIDTH / B["road"]["guard"][0]
    return w


def before(name, way):
    """Ten plain lines, kg. apart: as drawn. together: one frame, guard, fire floor. single: the front half alone."""
    g = K.grouped(name, L)
    if way == "apart": return g
    w = K.weight(name, L); f = B["fire_floor"]; floor = f["wide"] * (1148e-6 if way == "together" else 798e-6) * f["kg_m2"] + f["edges"]["kg"] / 2 + f["hold_down"] / 2; n = 2 if way == "together" else 1; wide = GUARD_WIDTH / B["road"]["guard"][0] if n == 2 else 1
    box, lead, fuse = w["contactors, control boxes and measuring in the power bay"], 2 * 3 * B["cable"]["kg_m"] * n, B["power"]["clamps"] / 2 * n
    hang = (w["cross tubes from rail to rail"] + w["angles on the rail webs"] + w["pad plates, second holds, steel angles, post heads"]) / 2 + (FRAME_ONE if n == 2 else B["open_frame"]["kg"])
    guard = w["guard, slotted steel plate with rims"] / 2 * wide + w["posts from the cross tubes to the guard, five a tube"] / 2
    x = [ONE["battery"][1]] * 2 if n == 2 else [3308]; old = list(g); return dict(zip(old, [g["batteries"] / 2 * n, hang, guard, floor, g["fire shields on the rails"], pipes(x) + 2. * n, g["jackets on the pipes"] / 2 * n, box / 2 * n + lead + fuse, 1. * n, 2.]))


def middle(way): return sum(ONE["battery"]) / 2 if way == "together" else K.middles("MG RS230", L)[0]


def hitch(name, way):
    """House weight and hitch share; pipes at their own place, everything else at the batteries."""
    w = lines(name, way); kg = sum(w.values())
    if way == "apart": return K.balance(kg, [K.centre(name, L)])[:2]
    p = w["gas pipes with second mouths"] + w["jackets on the pipes"]; return K.balance(kg, [((kg - p) * middle(way) + p * 4850) / kg])[:2]


def one_place_tubes():
    """Both MG on two cross tubes, one end loose, 20 g along the road: N/mm2, and Hz along the road."""
    w = lines("MG RS230", "together"); kg = w["batteries"] + FRAME_ONE + CRADLES + SIDE_BEAMS + BARS + JOINTS + SPLASH + w["guard with its hangers"] + w["heater pads"]; h, b, t = Q["high"], TUBE_WIDE, Q["wall"]; span = 2 * F["rail_web"]; a = (span - GUARD_WIDTH) / 2
    iw = (h * b ** 3 - (h - 2 * t) * (b - 2 * t) ** 3) / 12; iu = (b * h ** 3 - (b - 2 * t) * (h - 2 * t) ** 3) / 12; W = kg * K.G; share = 2 * (ONE["room"][1] - b / 2 - middle("together")) / (ONE["room"][1] - ONE["room"][0] - b); pitch = W * B["loads"]["along_g"] * (Q["z"] - (633 - 144)) / (ONE["room"][1] - ONE["room"][0] - b)
    tubes = W / 4 * a ** 2 * (3 * span - 4 * a) / 6 / Q["E"] / iw; c = 960 / 2 - 244.5; bars = W / 4 * c ** 2 * (3 * 960 - 4 * c) / 6 / Q["E"] / BAR_I
    return {"kg": kg, "bar alone": w["batteries"] * K.G * B["loads"]["along_g"] / 2 * c * 34 / BAR_I, "along": share * W / 2 * B["loads"]["along_g"] * a * b / 2 / iw + pitch * a * h / 2 / iu, "hertz along": math.sqrt(1000 * K.G / (tubes + bars)) / 2 / math.pi}


PIPE = [(3421, 528), (3570, 500), (3775, 431), (4450, 427), (4890, 505)]      # middle of both gas pipes, room x and z (gas thread fdaaee7c)


def pipe_z(x):
    a, b = next((p, q) for p, q in zip(PIPE, PIPE[1:]) if p[0] <= x <= q[0]); return a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0])


def pipe_heights():
    """MG's gas outlet and power sockets, mm over the road (axle tubes z 230 to 382 since 2026-12-25), by the maker's drawing MG2000151A rev. A as read by the sway thread, and the pipe's room. Socket housings 44 high: from the manual's picture."""
    top = F["rail_z"][1] - 10 - 41 - 6; low = top - 288; out = low + 173.5; half = 41
    return {"battery": [low, top], "outlet": out, "outlet flange": [out - 55, out + 55], "plugs": [low + 195, low + 239], "over axle tube": pipe_z(3570) - half - 382, "under rear tube": Q["z"] - Q["high"] / 2 - (pipe_z(3652) + half)}


def report():
    out = []
    for n, way in (("MG RS230", "apart"), ("RoyPow MBmax14.3H", "apart"), ("MG RS230", "together"), ("MG RS230", "single"), ("RoyPow MBmax14.3H", "single")):
        w = lines(n, way); m, s = hitch(n, way); kwh = B["packs"][n]["kwh"] * (1 if way == "single" else 2); out += [f"{n}, {way}: {kwh:.1f} kWh, {sum(w.values()):.0f} kg; house {m:.0f}, {m - K.H['cap']:+.0f}; hitch {s:.1%}", "  " + "; ".join(f"{k} {v:.1f}" for k, v in w.items())]
    q = one_place_tubes(); return "\n".join(out + [f"both MG together, one crossbar alone {q['bar alone']:.0f} N/mm2, one end loose: {q['kg']:.0f} kg hung, {q['along']:.0f} of {Q['yield']} N/mm2, {q['hertz along']:.0f} Hz of {B['loads']['hertz']}", str({k: v if isinstance(v, list) else round(v, 1) for k, v in pipe_heights().items()})]) + "\n"


if __name__ == "__main__": print(report(), end="")
