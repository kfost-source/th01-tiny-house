# SPDX-License-Identifier: GPL-3.0-or-later
"""Climate's sums after house draft 12, on the places of draft 13: electric boxes and cables beside the indoor units, the foot's stud, the boot's open end, the lower tray's sump, bends of the refrigerant pipes, the rooms unit's funnel.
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
CHANGE = load("cad/route/climate_draft12.yaml")              # what this page asked CAD to draw; house draft 13 draws it, its model reads this list itself
DRAFT12 = dict(boot=dict(z=(325, 885), up_to=352, slide=20, collar=14), cord_start=(4843, 1880), rooms=[(4676, 600, 2100), (4838, 600, 2090), (4838, 640, 2020), (4838, 2179, 1996), (4838, 2179, 665), (4866, 2312, 575), (4915, 2312, 500), (4949, 2312, 500)])      # the older drawing, kept to show why it changed

# 1. boxes and cables -------------------------------------------------------------------------------------------------
SPARK = dict(kva_one_phase=6.89, opening_mm=3.70)           # R-454B, IEC 60335-2-40 clauses 22.116 b and c as tabled by the Austrian trade chamber, for 230 V one phase: SOURCED, read through a summary


def boxes():
    b, h = BOX["boxes"], BOX["house"]; j = CHANGE["joint"]; hole = BOX["holes"]["rooms"]["hole"]
    v = (b["x"][1] - b["x"][0]) * (b["y"]["rooms"][1] - b["y"]["rooms"][0]) * (b["z"][1] - b["z"][0]) / 1e6
    return dict(hole_to_box=b["y"]["rooms"][0] - hole[1], joint_to_box=b["y"]["rooms"][0] - j["rooms_y_at_most"], garden_joint_to_door=j["garden_outdoors"]["y"] - BOX["house"]["door_y"][1], garden_joint_to_box=j["garden_y"][0] - b["y"]["garden"][1], litres=v, breath=v * 10 / 295, box_behind_the_units_front=b["x"][0] - LT.UNIT["x"][0])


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
    nut = As * 350; return dict(preload=pre, nut_proof=nut, nut_factor=nut / (pre[1] + max(up, down)), stud=pre[1] / As, stud_loose=m / W + up / As, sleeve=pre[1] / sleeve, moment=m / 1000, opens_at=closed / 1000, washer=wash, rubber=rubber, moment_it_holds=(pre[0] - up) * so / 2 / 1000, with_friction_030={"opens at": round((t * 1000 / 2.4 - up) * (so ** 2 + si ** 2) / (8 * so) / 1000, 1), "holds": round((t * 1000 / 2.4 - up) * so / 2 / 1000, 1)})


def stack():
    """Rubber as house draft 13 draws it, already squeezed. z over the post's top: tip of stud and the room under the housing for the nut to come off."""
    j, f = OUTDOOR["joint"], OUTDOOR["unit"]["foot"]; g = CHANGE["foot"]; low = 2 * j["rubber"] + f["t"] + j["washer"]; tip = low + g["under_nut"] + j["nut"] + g["stud_over_nut"]; housing = j["rubber"] + f["high"]
    return dict(tip=tip, housing=housing, free=housing - tip, spare_over_the_nut=housing - tip - j["nut"])


# 3. boot -----------------------------------------------------------------------------------------------------------------
TRAY_AT = {}


def tray_at_spout(out, h):
    """Mean of the wet upper tray's sheet round its spout, C (tray_fit.py's plane model): the warm end of collar and pipe."""
    if (out, h) not in TRAY_AT:
        X, Y, _ = TF.grid("upper"); T = TF.heat("upper", out, h, wet=1.)["T"]; x, y = OUTDOOR["tray"]["spout"]["upper"]; TRAY_AT[out, h] = float(np.nanmean(T[np.hypot(X - x, Y - y) < 14]))
    return TRAY_AT[out, h]


def boot(kind, out=-5., h=25., draught=0., tail=True):
    """Upper tray's drain from its open end (z 298) to the sheet (924), C: a rod along z in 1 mm cells, warmed by the thin cable and at its upper end by the tray, cooled through foam or bare. Water brings nothing.
    draught: m/s of outdoor air inside the open pipe, + rises, - falls; it takes heat from the wall and warms on its way (laminar, with the entrance's higher figure).
    kind: "draft 12" as that one had it; "first" as this page had it before the second reader; "new" as house draft 13 draws it. tail: False for a dead cable."""
    b, c, o = OUTDOOR["boot"], CHANGE["boot"], DRAFT12["boot"]; end_z = c["sleeve"]["from"]; top = OUTDOOR["levels"][1] + OUTDOOR["tray"]["under"] - 1; z = np.arange(end_z, top, 1.) + .5; N = z.size; half = b["side"] / 2 * 1.08      # square boot as a round one
    if kind == "draft 12": warm, foam, metal, collar = (o["up_to"] + o["slide"] + 2, top), (z > o["z"][0]) & ((z < o["z"][1]) | (z > OUTDOOR["levels"][1])), 0, top - o["collar"]
    else: warm, foam, metal, collar = (c["cable"]["z"] if kind == "new" else [c["cable"]["z"][0], 870]), z > c["z"][0], c["sleeve"]["to"], c["collar_to"] if kind == "new" else top - o["collar"]
    low = z < (metal or o["up_to"]); r = np.where(low, 18., 16.); kA = .4 * math.pi * 28.5e-3 * 3.5e-3 * np.ones(N)
    if metal: r = np.where(z < metal, 17.5, r)
    kA = kA + np.where(z > collar, 160 * math.pi * 24.6e-3 * .6e-3, 0)
    loss = np.where(foam, 1 / (np.log(half / r) / (2 * math.pi * .035) + 1 / (h * 2 * math.pi * half / 1000)), h * 2 * math.pi * r / 1000); q = np.where((z > warm[0]) & (z < warm[1]), TF.TAIL_W, 0.)
    if kind != "draft 12": a, b_ = c["turns"]["z"]; on = (z > a) & (z < b_); q = q + on * TF.TAIL_W * c["turns"]["n"] * 2 * math.pi * c["cable_middle"] / 1000 / (on.sum() / 1000)
    if kind == "new": q = np.where((z > c["slot"]["z"][0]) & (z < c["slot"]["z"][1]), 0., q)
    q = q * tail; dz = 1e-3; n_s = int((z < metal).sum()); loss_s, q_s = loss[:n_s].copy(), q[:n_s].copy()      # the loose sleeve is a body of its own: cable and foam touch it, a ring of still air parts it from the pipe
    if n_s: loss, q = np.where(z < metal, 0., loss), np.where(z < metal, 0., q)
    A = np.zeros((N, N)); g = 2 * kA[:-1] * kA[1:] / (kA[:-1] + kA[1:]) / dz; i = np.arange(N - 1); A[i, i + 1] = A[i + 1, i] = -g; d = loss * dz; d[:-1] += g; d[1:] += g; d[0] += h * (math.pi * (r[0] ** 2 - 12.5 ** 2)) * 1e-6
    rhs = q * dz; end = 2 * kA[-1] / dz; d[-1] += end; rhs[-1] += end * (tray_at_spout(out, h) - out)
    if n_s:
        s_ = c["sleeve"]; G = 2 * math.pi * .024 / math.log(s_["inside"] / 32) * dz; S = np.diag(loss_s * dz + G); ks = 160 * math.pi * (s_["inside"] + s_["wall"]) / 1000 * s_["wall"] / 1000 / dz; j = np.arange(n_s - 1)
        S[j, j] += ks; S[j + 1, j + 1] += ks; S[j, j + 1] -= ks; S[j + 1, j] -= ks; back = np.linalg.inv(S); A[:n_s, :n_s] -= G * G * back; d[:n_s] += G; rhs[:n_s] += G * back @ (q_s * dz)
    if draught:
        D = .025; k_air, nu, v = .024, 1.33e-5, abs(draught); order = np.arange(N) if draught > 0 else np.arange(N)[::-1]; x = (np.arange(N) + .5) / 1000; Nu = np.maximum(3.66, 1.08 * (D / x * v * D / nu * .71) ** (1 / 3)); hb = np.minimum(Nu, 60) * k_air / D * math.pi * D * dz; cap = 1.32 * 1005 * v * math.pi / 4 * D ** 2      # W/K of each cell; W/K the air carries
        e = 1 - np.exp(-hb / cap); d[order] += cap * e; keep = np.concatenate([[1.], np.cumprod(1 - e)])      # air arrives at a cell with what the cells before gave it
        for n in range(1, N): j = np.arange(n); A[order[n], order[j]] -= cap * e[n] * e[j] * keep[n] / keep[j + 1]
    A[np.arange(N), np.arange(N)] += d; t = out + np.linalg.solve(A, rhs); up = z > 700
    return dict(z=z, t=t, tip=t[0], coldest=t.min(), lower=t[~up].min(), upper=t[up].min(), upper_at=float(z[up][t[up].argmin()]), bare=int((~foam).sum()), unheated=warm[0] - end_z)


def chimney(warm=10., high=.6):
    """m/s of air that rises by its own warmth through the open pipe, laminar friction and 1.5 velocity heads."""
    dp = 1.32 * 9.81 * high * warm / 270; a, b = .75 * 1.32, 32 * 1.75e-5 * high / .025 ** 2; return (-b + math.sqrt(b * b + 4 * a * dp)) / 2 / a


DRAUGHTS = (-1., -.4, 0., .4, 1.)


def boot_limit(kind, h, part="coldest", draughts=DRAUGHTS):
    """Coldest outdoor air at which this part of the drain stays at 0 C, worst of the draughts. The tray's own end follows the outdoor air."""
    a, b = -30., 0.
    for _ in range(8): m = (a + b) / 2; a, b = (m, b) if min(boot(kind, m, h, v)[part] for v in draughts) < 0 else (a, m)
    return b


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


def legs(way, n):
    """Straight pipe left on each leg of one pipe (n: -1 liquid, 1 gas) between bends of its own bender; first and last leg run on."""
    w = CHANGE["ways"][way]; R = CHANGE["bend"]["gas" if n > 0 else "liquid"]; p = [(x, y + n * 14 * v, z + n * 14 * u) for (x, y, z), (v, u) in zip(w["points"], w["beside"])]
    t = [0.] + [R * math.tan(math.radians(a) / 2) for a in turns(p)] + [0.]; return [math.dist(a, b) - t[i] - t[i + 1] for i, (a, b) in enumerate(zip(p, p[1:]))]


def pipes():
    out = {}
    for w, q in CHANGE["ways"].items():
        if w == "coil": out[w] = dict(length=(1.5 * math.pi * q["radius"] + 2 * q["straight"]) / 1000, to_door=q["middle"][0] - q["straight"] - q["radius"] - 14 - 9.52 / 2 - 9 - BOX["house"]["door_y"][1]); continue
        p = q["points"]; out[w] = dict(bends=[round(a) for a in turns(p)], liquid=[round(v) for v in legs(w, -1)], gas=[round(v) for v in legs(w, 1)], length=sum(math.dist(a, b) for a, b in zip(p, p[1:])) / 1000)
    p = [tuple(q) for q in DRAFT12["rooms"]]; a = turns(p); out["with bends of 100, rooms as in draft 12"] = min(math.dist(p[i + 1], p[i + 2]) - 100 * (math.tan(math.radians(a[i]) / 2) + math.tan(math.radians(a[i + 1]) / 2)) for i in range(len(a) - 1))
    return out


# 5b. garden's feed tank under the first leak fan ------------------------------------------------------------------------
def lid():
    """Feed tank's lid (garden/feed_tank.py) under a leak fan of the rooms unit. Loss: a plate this far ahead of a round outlet, 0.1 to 0.3 velocity heads, ASSUMED."""
    top, under = 1613, LT.BOX_Z; d = .14; h = (under - top) / 1000; v = LT.FAN["q"] / (math.pi / 4 * d ** 2); one, all_ = LT.FAN["q"], LT.flow(4, gap_loss()["gap_cm2"] / 1e4); LFL, GAS = LT.LFL, LT.GAS
    back = lambda share: 1 / (1 - share / 4)                                                  # this share of one fan's stream goes straight back into the tray
    return dict(high_mm=under - top, diameters=h / d, ring_against_outlet=4 * h / d, v=v, loss_pa=[k * .5 * 1.2 * v * v for k in (.1, .3)], fan_pa=LT.FAN["p"], push_n=1.2 * v * v * math.pi / 4 * d ** 2, middle_all_fans=41 * back(.5), middle_one_dead=56 * 1 / (1 - .5 / 3),
                dead_on_lid=100 * LT.plume(h, LT.KG / 4, 1.), dead_at_pump_below=100 * LT.plume(.87, LT.KG, 1.), pure=100 * GAS / LFL)


# 6. funnel --------------------------------------------------------------------------------------------------------------
def funnel(l_h=(.33, 1.06), ohm_m=(20., 5.)):
    f = CHANGE["funnel"]; v = math.pi / 4 * f["bore"] ** 2 * f["stub"] / 1e6 + f["cup_l"]; return dict(litres=v, minutes=[60 * v / q for q in l_h], push_mbar=f["push_mbar"], hose_mohm=[r * 1.2 / (math.pi / 4 * .01 ** 2) / 1e6 for r in ohm_m])      # a hose of 10 mm bore, 1.2 m, quite full: tap water, dirty water


# 7. weight --------------------------------------------------------------------------------------------------------------
def weight(): return CHANGE["kg"], round(sum(CHANGE["kg"].values()), 2)


if __name__ == "__main__":
    r = lambda d: {k: ([round(float(x), 2) for x in v] if isinstance(v, (list, tuple)) else round(float(v), 2) if isinstance(v, (int, float, np.floating)) else v) for k, v in d.items()}
    print("boxes", r(boxes())); print("tray's air, L/s", r(gap_loss())); print("foot", r(foot())); print("over the post", r(stack()))
    for h, out in ((12., -5.), (25., -3.), (12., -8.4)):
        for k in ("draft 12", "first", "new"): print(f"upper tray's drain, {k}, {h:.0f} W/m2K, {out} C, tray at its spout {tray_at_spout(out, h):.1f}: " + "; ".join(f"{v:+.1f} m/s inside: lower end {q['lower']:.1f}, upper part {q['upper']:.1f} at z {q['upper_at']:.0f}" for v in DRAUGHTS for q in [boot(k, out, h, v)]))
    for h in (12., 25.): print(f"0 C held down to, {h:.0f} W/m2K, worst draught:", {k: [round(boot_limit(k, h, p), 1) for p in ("lower", "upper")] for k in ("draft 12", "first", "new")})
    print("new, tail dead, -5 C, 12 W/m2K, coldest of the upper part:", [round(float(boot("new", -5., 12., v, tail=False)["upper"]), 1) for v in DRAUGHTS])
    print("air that rises in the pipe by itself, 5 and 15 K warmer:", round(chimney(5), 2), round(chimney(15), 2), "m/s")
    way = [tuple(p) for p in OUTDOOR["cord"]["lower"]]; old = [DRAFT12["cord_start"]] + way[3:]
    for n, c, touch in (("page", TF.CABLE["lower"], 0), ("draft 12", old, 0), ("draft 13", way, 60)):
        for out, air in ((-5., 12.), (-3., 25.)): q = sump(c, out, air); print(f"sump, {n}, {out:.0f} C, {air:.0f}: edge {q['edge']:.1f}, bottom {sump_bottom(q['mean'], touch, out, air):.1f}, coldest floor {q['floor']:.1f}, {q['m']:.2f} m, {q['watts']:.0f} W")
    for u, p in pipes().items(): print("pipes", u, p)
    print("feed tank's lid under a leak fan", r(lid())); print("funnel", funnel()); print("weight", weight())
