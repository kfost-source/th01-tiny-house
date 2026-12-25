# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Steps at the rear glass door and at the front door, hung on holders at the trailer frame, in the plan's axes. Sizes and what is only chosen: cad/route/door_steps.yaml. Not built, not tried, not a proven way out."""
import math
from build123d import Cylinder, Location, Plane, Polyline, Pos, Rot, extrude, make_face
from spec import Model
from models import trailer
from models.shapes import Group, box, group, pipe, places, rod
D = group("door_steps"); F = trailer.F; X0, Y0, FLOOR = 2437, 1073, 845
C = D["chosen"]; T = D["tube"]; L = D["flight"]; SLOPE = math.atan2(L["rise"], L["deep"]); DROP = T["apart"] / math.cos(SLOPE)


def bx(u, v, z): return box(u[1] - u[0], v[1] - v[0], z[1] - z[0], (u[0], v[0], z[0]))
def middle(i): return L["begin"] + (i + .5) * L["deep"], L["first"] - i * L["rise"] + C["upper_over_tread"]      # upper pivot of tread i in u and z
def cut(s, d, u, z, v=(-500, 500)): return s - rod(d / 2, v[1] - v[0], (u, v[0], z), "y")
def outline(points, v): return extrude(Plane.XZ * make_face(Polyline(*points, close=True)), v[1] - v[0]).moved(Location((0, v[1], 0)))
def grating(u, v, t, bar, gap):
    """Plate with square openings, as wide a rim as is left."""
    s = box(u, v, t); step = bar + gap; n, m = int((u - 2 * bar - gap) // step) + 1, int((v - 2 * bar - gap) // step) + 1; a, b = (u - (n - 1) * step - gap) / 2, (v - (m - 1) * step - gap) / 2
    return s - [box(gap, gap, t + 2, (a + i * step, b + j * step, -1)) for i in range(n) for j in range(m)]


def tread():
    c = C["tread"]; w = L["wide"] / 2 - T["wide"] - .3; e = c["ear"]; h = L["deep"] / 2; up = C["upper_over_tread"]; s = grating(L["deep"] - 1, 2 * (w - e), c["t"], c["bar"], c["open"]).moved(Location((-h + .5, -w + e, -c["t"])))
    for v in ([-w, -w + e + 1], [w - e - 1, w]): s += bx([-c["ear_wide"] / 2, c["ear_wide"] / 2], v, [-c["below"], c["above"]])
    return cut(cut(s, C["pivot"] + .3, 0, up), C["pivot"] + .3, 0, up - DROP)      # own middle: tread's middle, top at z 0


def tubes():
    """Upper and lower side tube along their own x, middle of the first tread's pivot at 0."""
    pitch = math.hypot(L["deep"], L["rise"]); t, h, w = T["t"], T["high"], T["wide"]; lock = C["lock"]["at"]; out = []; s0 = -(L["begin"] + L["deep"] / 2 - C["head"]["u"][0]) / math.cos(SLOPE)
    for end, more in ((3 * pitch + 28, 0), (3 * pitch + 14, C["lock"]["lower_on"])):
        s = bx([s0, end], [0, w], [-h / 2, h / 2]) - bx([s0 - 1, end + 1], [t, w - t], [-h / 2 + t, h / 2 - t])
        for i in range(L["n"]): s = cut(s, C["pivot"] + .3, i * pitch, 0)
        out.append(cut(s, C["lock"]["d"] + .3, lock + more, 0))
    return out


def head(v):
    """Two cross tubes with a hook and a foot for each holder: hangs over the pin, presses on the holder below it."""
    q, h = C["head"], C["hook"]; w = L["wide"] / 2 - T["wide"] - .3; u = q["u"]; s = None; r = D["hook_pin"]["d"] / 2 + .5; f = D["foot_pad"]
    for z in (q["upper_z"], q["lower_z"]):
        t = bx(u, [-w, w], z) - bx([u[0] + q["t"], u[1] - q["t"]], [-w - 1, w + 1], [z[0] + q["t"], z[1] - q["t"]]); s = t if s is None else s + t
    lip = h["u"] - r - h["lip"]
    for y in v:
        k = bx([.3, u[0] + 1], [y - h["t"] / 2, y + h["t"] / 2], [f["z"][0], h["top"]]) - bx([-1, lip], [y - 9, y + 9], [f["z"][1] + 12, h["top"] + 1]) - bx([lip - 1, h["u"] + r], [y - 9, y + 9], [f["z"][1] + 12, D["hook_pin"]["z"] - 34]) - bx([h["u"] - r, h["u"] + r], [y - 9, y + 9], [f["z"][1] + 12, D["hook_pin"]["z"]]) - bx([L["begin"], u[0] + 2], [y - 9, y + 9], [L["first"] - C["tread"]["t"] - .5, L["first"] + .5])      # room for the uppermost tread
        s += cut(k, 2 * r, h["u"], D["hook_pin"]["z"], (y - 9, y + 9)) + bx([.3, 8], [y - f["wide"] / 2, y + f["wide"] / 2], f["z"])
    return s


def lugs(s, out=0):
    """Two lugs for the hook's pin on a face at u = out."""
    p, q = D["hook_pin"], C["lug"]
    for v in ([-p["apart"] / 2 - p["lug"], -p["apart"] / 2], [p["apart"] / 2, p["apart"] / 2 + p["lug"]]): s += bx([out - 1, out + q["out"]], v, q["z"])
    return cut(s, p["d"] + .3, out + C["hook"]["u"], p["z"], (-60, 60))


def model(p):
    B, _ = places(D); g = Group("INT"); G = F["steps_at_the_doors"]; b = F["rear_guard"]["bar"]["box"]; h = D["holder"]; (w, t), z = h["bar"], h["z"]; o = h["play"]; ax = [v - b[1] - o - t for v in h["arm_x"]]; gfrp = ("FIN-GFRP-GREY", "glass_fibre_profile"); zinc = ("FIN-STEEL-ZINC", "steel")
    face = b[1] + o + t - X0; ys = [Y0 + v for v in G["rear"]["holder_y"]]; mid = sum(ys) / 2; half = (ys[1] - ys[0]) / 2; fx = [v - X0 for v in G["front"]["holder_x"]]; fm = sum(fx) / 2; fy = Y0 + D["arm"]["y"][1]
    if abs((fx[1] - fx[0]) / 2 - half) > .01: raise ValueError("the two doors' holders stand differently far apart: not the same flight")
    rear = Location((face, mid, -FLOOR)); front = Location((fm, fy, -FLOOR), (0, 0, 90)); doors = (rear, front)
    def home(n, name, s, at, look, road=None, **k): g.add(f"STP-{n}", name, s, road or [None] * len(at), *look, **k); g.parts[-1].states["home"] = at
    def flight(n, name, s, own, look, **k): home(n, name, s, [d * a for d in doors for a in own], look, **k)

    # ---- holders at the rear, over the guard bar
    inner = -(b[1] - b[0]) - 2 * o - t; low = z[1] - h["arm"][1]; s = bx([-t, 0], [-w / 2, w / 2], [z[0], low]) + bx([inner - t, inner], [-w / 2, w / 2], [z[0], low]) + bx([inner - 1, -t + 1], [-h["web"] / 2, h["web"] / 2], [b[5] + o, low]) + bx(ax, [-h["arm"][0] / 2, h["arm"][0] / 2], [low, z[1]])
    s = lugs(s); q = D["pin"]; s -= rod(h["hole"] / 2, 200, (inner - t - 20, 0, q["z"]), "x"); top = B["top plate at the glass door"]
    lay = [Location((top[1] + 8 - ax[0], top[2] + 5 + i * 285 + z[1], top[4] + w / 2), (90, 0, 0)) for i in (0, 1)]      # on the road they lie beside the plate on the folded table
    home(4301, "Holder over the rear guard bar, for plate and steps", s, [rear * Location((0, v, 0)) for v in (-half, half)], zinc, lay)
    pin = rod(q["d"] / 2, -inner + t + 2 * q["past"], axis="x"); home(4302, "Pin under the guard bar, 25", pin, [rear * Location((inner - t - q["past"], v, q["z"])) for v in (-half, half)], zinc, [a * Location((inner - t - q["past"], 0, q["z"])) for a in lay], points={"middle": (0, 0, 0)})
    e = D["hook_pin"]; long = e["apart"] + 2 * e["lug"]; place = [Location((C["hook"]["u"], v - long / 2, e["z"])) for v in (-half, half)]
    home(4303, "Pin that the hook drops over, 16", rod(e["d"] / 2, long, axis="y"), [d * a for d in doors for a in place], zinc, [a * Location((C["hook"]["u"], -long / 2, e["z"])) for a in lay] + [None, None], points={"middle": (0, 0, 0)})

    # ---- arms at the front door, in the sleeves that stay on the frame
    a = D["arm"]; e, r = a["side"] / 2, a["y"][1] - a["y"][0]; pw, pt = a["plates"]; pad = a["pad"]; tz = a["z"]; s = bx([-r, -pad[2] + .5], [-e, e], [tz - e, tz + e]) - bx([-r - 1, -pad[2]], [-e + a["wall"], e - a["wall"]], [tz - e + a["wall"], tz + e - a["wall"]])
    for v in ([-e - pt, -e], [e, e + pt]): s += bx([-pw, 0], v, [tz - e, z[1] - h["arm"][1]])
    s += bx([-pad[2], 0], [-e - .5, e + .5], a["pad_z"]) + bx([-pad[2], 0], [-e - .5, e + .5], C["lug"]["z"]) + bx([-(fy - D["front"]["plate_from"]), ax[1]], [-e - pt, e + pt], [z[1] - h["arm"][1], z[1]])
    s = lugs(s); s -= rod(a["pin"][0] / 2 + .3, 200, (a["pin"][1] - Y0 - fy + Y0, -100, tz), "y"); u = Y0 + a["pin"][1] - fy; s -= rod(a["pin"][0] / 2 + .3, 200, (u, -100, tz), "y")
    home(4311, "Arm of the front steps, rides in the truck", s, [front * Location((0, v, 0)) for v in (-half, half)], zinc); home(4312, "Pin through sleeve and arm, 16", rod(a["pin"][0] / 2, 95, axis="y"), [front * Location((u, v - 47.5, tz)) for v in (-half, half)], zinc, points={"middle": (0, 0, 0)})

    # ---- plates
    q = D["plate"]; s = grating(q["in"] + q["out"], q["wide"], q["t"], q["bar"], q["open"]); kg = lambda s: round((q["in"] + q["out"]) * q["wide"] * 1e-6 * q["kg_m2"], 1); home(4321, "Plate at the glass door, open grating", s, [rear * Location((-q["in"], -q["wide"] / 2, q["top"] - q["t"]))], gfrp[:1], [Location((top[0], top[2], top[4]))], kg=kg(s), label="ASSUMED")
    r = fy - D["front"]["plate_from"]; s = grating(r + q["out"], q["wide"], q["t"], q["bar"], q["open"]); home(4322, "Plate at the front door, open grating, rides in the truck", s, [front * Location((-r, -q["wide"] / 2, q["top"] - q["t"]))], gfrp[:1], kg=round((r + q["out"]) * q["wide"] * 1e-6 * q["kg_m2"], 1), label="ASSUMED")

    # ---- the flight, the same at both doors
    W = L["wide"] / 2; flight(4331, "Tread of the hanging steps, open grating with two ears", tread(), [Location((middle(i)[0], 0, L["first"] - i * L["rise"])) for i in range(L["n"])], gfrp)
    up, lo = tubes(); u0, z0 = middle(0); tilt = (0, math.degrees(SLOPE), 0)
    for n, name, s, dz in ((4332, "Upper side tube of the steps", up, 0), (4333, "Lower side tube of the steps", lo, -DROP)): flight(n, name, s, [Location((u0, v, z0 + dz), tilt) for v in (-W, W - T["wide"])], gfrp)
    c = C["tread"]; own = [Location((middle(i)[0], v, middle(i)[1] + dz)) for i in range(L["n"]) for dz in (0, -DROP) for v in (-W - 0.1, W - T["wide"] - c["ear"] - 1)]; flight(4334, "Pivot pin of the steps, 12", rod(C["pivot"] / 2, T["wide"] + c["ear"] + 1.1, axis="y"), own, zinc, points={"middle": (0, 0, 0)})
    k = C["lock"]; on = lambda s: (u0 + s * math.cos(SLOPE), z0 - s * math.sin(SLOPE)); (ua, za), (ub, zb) = on(k["at"]), on(k["at"] + k["lower_on"]); zb -= DROP; far = math.hypot(ub - ua, zb - za); lean = (0, 90 - math.degrees(math.atan2(ub - ua, za - zb)), 0); wide, t = k["plate"]
    s = cut(cut(bx([-24, far + 24], [0, t], [-wide / 2, wide / 2]), k["d"] + .3, 0, 0), k["d"] + .3, far, 0); flight(4335, "Slanting lock plate that keeps the steps from folding", s, [Location((ua, v, za), lean) for v in (-W + T["wide"] + .2, W - T["wide"] - .2 - t)], zinc)
    flight(4336, "Lock pin of the steps, 16", rod(k["d"] / 2, T["wide"] + t, axis="y"), [Location((u, v, z)) for u, z in ((ua, za), (ub, zb)) for v in (-W, W - T["wide"] - t)], zinc, points={"middle": (0, 0, 0)})
    flight(4337, "Head of the steps: two cross tubes with hooks and feet", head((-half, half)), [Location()], zinc)
    q = C["skid"]; under = lambda u: z0 - DROP - (u - u0) * math.tan(SLOPE) - T["high"] / 2 / math.cos(SLOPE) - .3; (a, b2) = q["u"]; flight(4338, "Rubber skid under the steps", outline([(0, 0), (b2 - a, 0), (b2 - a, under(b2)), (0, under(a))], (0, q["wide"])), [Location((a, v, 0)) for v in (-W, W - q["wide"])], ("FIN-QO-SEAL", "rubber"))
    q = C["tail"]; s = bx([0, q["long"]], [0, q["bar"]], [0, q["bar"]]) + bx([0, q["long"]], [q["wide"] - q["bar"], q["wide"]], [0, q["bar"]])
    for i in (0, 1): s += rod(q["rung"] / 2 - .2, q["wide"] - 2 * q["bar"] + 2, (q["every"] * (i + .5), q["bar"] - 1, q["bar"] / 2), "y")
    flight(4339, "Half of the hinged tail, folded back under the steps, hinges not drawn", s, [Location((q["u"], -q["wide"] / 2, 1 + i * (q["bar"] + q["gap"]))) for i in (0, 1)], gfrp)
    q = D["rail"]; edge = lambda u: L["first"] + q["over"] - (u - L["begin"] - L["deep"]) * math.tan(SLOPE); d = q["d"]; e0 = q["from"] + d / 2; e1 = middle(3)[0] + 60; v = q["v"]; s = pipe([(e0, v, edge(e0)), (e1, v, edge(e1))], d, 4)
    for u in q["post_u"]:
        tube = z0 - (u - u0) * math.tan(SLOPE); s += rod(d / 2, edge(u) - (tube - DROP) - 6, (u, v, tube - DROP)) - rod(d / 2 - 4, 3000, (u, v, tube - DROP + 10))
        for zf in (tube, tube - DROP + 20): s += rod(12, v - W - .3 - d / 2 + 6, (u, W + .3, zf), "y")
    flight(4340, "Handrail with two posts, its feet only a first idea", s, [Location()], gfrp)
    q = B["rear steps"]; g.add("STP-4300", "Room kept for the folded steps on the road; they do not fit it as drawn", box(q[1] - q[0], q[3] - q[2], q[5] - q[4]), [(q[0], q[2], q[4])], "FIN-SPACE-CLIMATE", kg=24, label="ASSUMED", level="L1"); g.parts[-1].states["home"] = [None]
    return Model("door_steps", g.parts, ("travel", "home"))
