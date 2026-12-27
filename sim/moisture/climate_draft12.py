# SPDX-License-Identifier: GPL-3.0-or-later
"""Climate's sums after house draft 12: electric boxes and cables beside the indoor units, the foot's stud, the boot's open end, the lower tray's sump, bends of the refrigerant pipes, the rooms unit's funnel.
Report: reports/gate-3/climate-draft12.md. python sim/moisture/climate_draft12.py (2 seconds). CALCULATED from mostly ASSUMED inputs; nothing measured. mm, plan axes."""
import math
import sys
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import leak_tray as LT  # noqa: E402
import tray_fit as TF  # noqa: E402

load = lambda p: yaml.safe_load((ROOT / p).read_text(encoding="utf-8"))
BOX, OUTDOOR = load("electronics/power/rear_boxes.yaml"), load("cad/route/outdoor_units.yaml")
CHANGE = load("cad/route/climate_draft12.yaml")              # what this page asks CAD to draw

# 1. boxes and cables -------------------------------------------------------------------------------------------------
SPARK = dict(kva_one_phase=6.89, opening_mm=3.70)           # R-454B, IEC 60335-2-40 clauses 22.116 b and c as tabled by the Austrian trade chamber, for 230 V one phase: SOURCED, read through a summary


def boxes():
    b, h = BOX["boxes"], BOX["house"]; j = CHANGE["joint"]; hole = BOX["holes"]["rooms"]["hole"]
    v = (b["x"][1] - b["x"][0]) * (b["y"]["rooms"][1] - b["y"]["rooms"][0]) * (b["z"][1] - b["z"][0]) / 1e6
    return dict(hole_to_box=b["y"]["rooms"][0] - hole[1], joint_to_box=b["y"]["rooms"][0] - j["rooms_y_at_most"], garden_joint_to_box=j["garden_y"][0] - b["y"]["garden"][1], litres=v, breath=v * 10 / 295, box_behind_the_units_front=b["x"][0] - LT.UNIT["x"][0])


def gap_loss():
    """Share of the tray's air that the four cables on the wall strip take away at the tray's end, and what the box beside it takes."""
    t = LT.TRAY["rooms' unit"]; c = BOX["cables"]; end = math.hypot(LT.END, LT.UNIT["z"] - LT.PAN_Z) / 1000 * .26; front = LT.UNIT["length"] / 1000 * math.hypot(LT.LIP, LT.UNIT["z"] - LT.PAN_Z) / 1000; all_ = front + end + .26 * .03
    cables = max(v["d"] for v in c.values()) / 1000 / .26 * end; box = 105 / 260 * end; f = lambda gap: LT.flow(t["fans"], gap)      # worst case: the box shuts the tray's end wherever it stands beside it, although 70 are free
    return dict(gap_cm2=all_ * 1e4, now=f(all_) * 1000, cables=f(all_ - cables) * 1000, cables_and_box=f(all_ - cables - box) * 1000)


# 2. foot -----------------------------------------------------------------------------------------------------------------
def foot(up=1060., side=690., down=1400.):
    """One foot, N. up and side: one post open (unit_feet.py); down: shell's page. Stud A4-70 M8, low nut A4-035 4 high (proof stress 350, SOURCED), sleeve 11/8.4."""
    As, d3, d2 = 36.6, 6.47, 7.19; t = CHANGE["foot"]["torque_nm"]; k = CHANGE["foot"]["k"]; pre = [t * 1000 / (x * 8) for x in (k[1], k[0])]; so, si = OUTDOOR["joint"]["sleeve"]; sleeve = math.pi / 4 * (so ** 2 - si ** 2)
    arm = OUTDOOR["joint"]["rubber"] + OUTDOOR["unit"]["foot"]["t"] / 2; m = side * arm; ds = (d2 + d3) / 2; W = math.pi * ds ** 3 / 32; I = math.pi / 64 * (so ** 4 - si ** 4); Ws = I / (so / 2)
    closed = (pre[0] - up) * (so ** 2 + si ** 2) / (8 * so)      # moment at which one side of the sleeve comes off: N x W / A
    r_in, r_out = 6.5, 14.; wash = 6 * max(up, down) * (r_out - r_in) / (2 * math.pi * r_in) / OUTDOOR["joint"]["washer"] ** 2
    r = OUTDOOR["joint"]["plate"][0] / 2; rubber = down / (math.pi * (r ** 2 - (so / 2 + .2) ** 2))
    nut = As * 350; return dict(preload=pre, nut_proof=nut, nut_factor=nut / (pre[1] + max(up, down)), stud=pre[1] / As, stud_loose=m / W + up / As, sleeve=pre[1] / sleeve, moment=m / 1000, opens_at=closed / 1000, washer=wash, rubber=rubber, moment_it_holds=(pre[0] - up) * so / 2 / 1000)


def stack():
    """z over the post's top: tip of stud and the room under the housing for the nut to come off."""
    j, f = OUTDOOR["joint"], OUTDOOR["unit"]["foot"]; g = CHANGE["foot"]; low = 2 * (j["rubber"] - g["squeeze"]) + f["t"] + j["washer"]; tip = low + g["under_nut"] + j["nut"] + g["stud_over_nut"]; housing = j["rubber"] - g["squeeze"] + f["high"]
    return dict(tip=tip, housing=housing, free=housing - tip, spare_over_the_nut=housing - tip - j["nut"])


# 3. boot -----------------------------------------------------------------------------------------------------------------
def boot(kind, out=-5., h=25., draught=0.):
    """Coldest spot of the boot's lower end, C: a rod along z in 1 mm cells, warmed by the thin cable, cooled through foam or bare. Water brings nothing.
    draught: m/s of outdoor air that rises through the open pipe; it enters at the lower end, takes heat from the wall and warms on its way (laminar, with the entrance's higher figure)."""
    b = OUTDOOR["boot"]; c = CHANGE["boot"]; z = np.arange(b["to"], 700, 1.) + .5; now = kind == "drawn"
    end, foam_from, metal = (b["sleeve"]["up_to"] + b["sleeve"]["slide"] + 2, b["z"][0], None) if now else (c["cable_to"], c["z"][0], c["sleeve"]) if kind == "new" else (c["cable_to"], c["z"][0], None)
    kA = np.where(z < b["sleeve"]["up_to"], .4 * math.pi * 35.5e-3 * 5e-3, .4 * math.pi * 28.5e-3 * 3.5e-3); r = np.where(z < b["sleeve"]["up_to"], 18., 16.)
    if metal: on = z < metal["to"]; kA = np.where(on, kA * 0 + 160 * math.pi * 33e-3 * metal["wall"] / 1000 + .4 * math.pi * 28.5e-3 * 3.5e-3, kA); r = np.where(on, 17., r)
    foam = z > foam_from; half = b["side"] / 2 * 1.08                                      # square boot as a round one
    loss = np.where(foam, 1 / (np.log(half / r) / (2 * math.pi * .035) + 1 / (h * 2 * math.pi * half / 1000)), h * 2 * math.pi * r / 1000); q = np.where(z > end, TF.TAIL_W, 0.)
    if kind.startswith("new"): a, b_ = c["turns"]["z"]; on = (z > a) & (z < b_); q = q + on * TF.TAIL_W * c["turns"]["n"] * 2 * math.pi * c["cable_middle"] / 1000 / (on.sum() / 1000)
    dz = 1e-3; N = z.size; A = np.zeros((N, N)); g = 2 * kA[:-1] * kA[1:] / (kA[:-1] + kA[1:]) / dz; i = np.arange(N - 1); A[i, i + 1] = A[i + 1, i] = -g; d = loss * dz; d[:-1] += g; d[1:] += g; d[0] += h * (math.pi * (r[0] ** 2 - 12.5 ** 2)) * 1e-6
    if draught:
        D = .025; k_air, nu = .024, 1.33e-5; x = (z - z[0] + .5) / 1000; Nu = np.maximum(3.66, 1.08 * (D / x * draught * D / nu * .71) ** (1 / 3)); hb = np.minimum(Nu, 60) * k_air / D * math.pi * D * dz; c = 1.32 * 1005 * draught * math.pi / 4 * D ** 2      # W/K of each cell; W/K the air carries
        e = 1 - np.exp(-hb / c); d += c * e; keep = np.concatenate([[1.], np.cumprod(1 - e)])      # air arrives at cell i with what the cells below gave it
        for i_ in range(1, N): j = np.arange(i_); A[i_, j] -= c * e[i_] * e[j] * keep[i_] / keep[j + 1]
    A[np.arange(N), np.arange(N)] += d
    t = out + np.linalg.solve(A, q * dz); return dict(z=z, t=t, tip=t[0], coldest=t.min(), bare=int((~foam).sum()), unheated=end - b["to"])


def chimney(warm=10., high=.6):
    """m/s of air that rises by its own warmth through the open pipe, laminar friction and 1.5 velocity heads."""
    dp = 1.32 * 9.81 * high * warm / 270; a, b = .75 * 1.32, 32 * 1.75e-5 * high / .025 ** 2; return (-b + math.sqrt(b * b + 4 * a * dp)) / 2 / a


def boot_limit(kind, h, draught=0.):
    a = boot(kind, 0., h, draught)["coldest"]; return -a                                             # straight line: rise over the air is the same at every temperature


# 4. sump ----------------------------------------------------------------------------------------------------------------
def sump(cable, out=-5., air=12., wet=1.):
    """Lower tray, C at the sump's edge, read off the plane model of tray_fit.py. The sump's own loss, 0.2 to 0.3 W, is told apart and left out of that model."""
    keep = TF.CABLE["lower"]; TF.CABLE["lower"] = cable
    try: h = TF.heat("lower", out, air, wet=wet)
    finally: TF.CABLE["lower"] = keep
    X, Y, M = TF.grid("lower"); x0, x1, y0, y1 = OUTDOOR["tray"]["sump"]["box"]; edge = M & (X > x0) & (X < x1) & (Y > y0) & (Y < y1); t = h["T"][edge]
    deep = 28e-3; A = 2 * (x1 - x0 + y1 - y0) * 1e-3 * deep + (x1 - x0) * (y1 - y0) * 1e-6; u = 1 / (.006 / .035 + 1 / air); loss = A * u                      # W/K through 6 of foam
    length = sum(math.dist(a, b) for a, b in zip(cable, cable[1:])) / 1000
    return dict(edge=float(t.min()), mean=float(t.mean()), loss_w=loss * (t.mean() - out), floor=h["floor"], watts=length * TF.W_M, m=length)


def sump_bottom(edge_c, touch_mm, out=-5., air=12.):
    """Bottom of the sump: walls as fins from the floor's edge, plus the cord where it touches them."""
    x0, x1, y0, y1 = OUTDOOR["tray"]["sump"]["box"]; p = 2 * (x1 - x0 + y1 - y0) / 1000; kt = 160 * .0006; u = 1 / (.006 / .035 + 1 / air); L = .028; Aw, Ab = p * L, (x1 - x0) * (y1 - y0) * 1e-6; g = kt * p / L
    q = touch_mm / 1000 * TF.W_M * .5                                                       # half of the cord's heat goes into the wall, the other half into the floor over it: ASSUMED
    return (g * edge_c + (Aw / 2 + Ab) * u * out + q) / (g + (Aw / 2 + Ab) * u)


# 5. pipes ---------------------------------------------------------------------------------------------------------------
BENDER = {"gas": 15 / 16 * 25.4, "liquid": 9 / 16 * 25.4}   # middle line, lever benders for 3/8 and 1/4 in: SOURCED


def turns(points):
    out = []
    for a, b, c in zip(points, points[1:], points[2:]):
        u, v = np.subtract(b, a), np.subtract(c, b); out.append(math.degrees(math.acos(np.clip(u @ v / np.linalg.norm(u) / np.linalg.norm(v), -1, 1))))
    return out


def straight_left(points, R):
    """Straight pipe left between bends of radius R, the least of a way; negative: they run into each other."""
    t = [0.] + [R * math.tan(math.radians(a) / 2) for a in turns(points)] + [0.]; return min(math.dist(a, b) - t[i] - t[i + 1] for i, (a, b) in list(enumerate(zip(points, points[1:])))[1:-1])      # the first leg goes on indoors, the last one inside the valve cover


def pipes():
    out = {}
    for u in ("garden", "rooms"):
        p = [tuple(q) for q in OUTDOOR["pipes"][u]]; a = turns(p); out[u] = dict(bends=[round(x) for x in a], sum=sum(a), left={R: straight_left(p, R) for R in (24, 30, 40, 100)}, length=sum(math.dist(x, y) for x, y in zip(p, p[1:])) / 1000)
    return out


# 6. funnel --------------------------------------------------------------------------------------------------------------
def funnel(l_h=(.33, 1.06), ohm_m=(20., 5.)):
    f = CHANGE["funnel"]; v = math.pi / 4 * f["bore"] ** 2 * f["stub"] / 1e6 + f["cup_l"]; return dict(litres=v, minutes=[60 * v / q for q in l_h], push_mbar=f["push_mbar"], hose_mohm=[r * 1.2 / (math.pi / 4 * .01 ** 2) / 1e6 for r in ohm_m])      # a hose of 10 mm bore, 1.2 m, quite full: tap water, dirty water


# 7. weight --------------------------------------------------------------------------------------------------------------
def weight(): return CHANGE["kg"], round(sum(CHANGE["kg"].values()), 2)


if __name__ == "__main__":
    r = lambda d: {k: ([round(float(x), 2) for x in v] if isinstance(v, (list, tuple)) else round(float(v), 2) if isinstance(v, (int, float, np.floating)) else v) for k, v in d.items()}
    print("boxes", r(boxes())); print("tray's air, L/s", r(gap_loss())); print("foot", r(foot())); print("over the post", r(stack()))
    for h in (12., 25.):
        for k in ("drawn", "new", "new, plastic sleeve"):
            for v in (0., .4, 1.): q = boot(k, -5., h, v); print(f"boot, {k}, {h:.0f} W/m2K, {v} m/s inside, -5 C: end {q['tip']:.1f}, coldest {q['coldest']:.1f}; bare {q['bare']}, unheated {q['unheated']}; 0 C held down to {boot_limit(k, h, v):.1f}")
    print("air that rises in the pipe by itself, 5 and 15 K warmer:", round(chimney(5), 2), round(chimney(15), 2), "m/s")
    way = [tuple(p) for p in OUTDOOR["cord"]["lower"]]; new = [tuple(p) for p in CHANGE["cord_lower_start"]] + way[2:]
    for n, c, touch in (("page", TF.CABLE["lower"], 0), ("drawn", way, 0), ("new", new, 60)):
        for out, air in ((-5., 12.), (-3., 25.)): q = sump(c, out, air); print(f"sump, {n}, {out:.0f} C, {air:.0f}: edge {q['edge']:.1f}, bottom {sump_bottom(q['mean'], touch, out, air):.1f}, coldest floor {q['floor']:.1f}, {q['m']:.2f} m, {q['watts']:.0f} W")
    for u, p in pipes().items(): print("pipes", u, p)
    print("funnel", funnel()); print("weight", weight())
