# SPDX-License-Identifier: GPL-3.0-or-later
"""How fast do the axle hangers carry a fire below into the rail and the floor's glue, and what slows it? One rail with its hangers every 900 mm as two flat layers, 25 mm squares, half a pitch; the axle tube as a rod; glue strip, floor skin and foam as a column on the rail's top.
  python3 sim/floor-pack/rail_heat.py      writes rail_heat.txt. CALCULATED from partly ASSUMED inputs, for comparing cures. No gas flow, joints, melting boards or wet wool; nothing burned."""
from functools import lru_cache
from pathlib import Path
import numpy as np, yaml

HERE = Path(__file__).resolve().parent; D = yaml.safe_load((HERE / "dec-055.yaml").read_text(encoding="utf-8")); SB = 5.67e-8; A = .0255
STEEL, ALU = (40., 7850 * 550), (170., 2700 * 950)      # W/mK, J/m3K, round figures; steel hot
WOOL = ([20, 260, 538, 816, 982], [.035, .06, .11, .18, .25]); MICRO = ([20, 200, 400, 600, 800], [.021, .023, .026, .030, .036])      # sim/fire/barrier.yaml
PLATE, WEB, FLANGE, WIDE = .010, .0074 + .016, .0119, .102      # hanger; rail's web with the plate at the axles; flanges, outward
HALF = [120, 137, 153, 170, 173, 175, 178, 180]      # half width of the hanger from z 195 to 394, mm (axle_hanger.yaml)
LIMITS = {"rail's top 75 C": ("top", 75), "glue 150 C": ("top", 150), "floor skin 75 C": ("skin", 75), "rail's web 250 C": ("web", 250)}


def cover(t, fire, mm, k):
    """W/m2 into a surface at t: bare, or behind a cover of mm that takes no heat itself (careful)."""
    q = lambda s: 25 * (fire - s) + .8 * SB * ((fire + 273) ** 4 - (s + 273) ** 4)
    if np.ndim(mm) == 0 and not mm: return q(t)
    s = np.full_like(t, fire - 30.)
    for _ in range(3): p = np.interp((s + t) / 2, *k) / (mm / 1e3) * (s - t); s = fire - p / 200
    return p


@lru_cache(None)
def run(fire=800, board=10, low=0, tube=(0, 0), paint=0., layer=0., under=0, knee_bar=70, ends=0, wool=25, outside=True, minutes=60, bare_part=0., contact_=2000., start=35., outer="closed", lip=True, web=WEB):
    """Per half minute: rail's top (the glue's face), floor skin over the glue, hottest place of the rail's web, C.
    board: mm of microporous board on the inner face of rail and hanger; low: mm of wool round the hanger below the rail, from z 230 up (the trailer's limit, the lowest edge stays bare); tube: mm of the axle tube wrapped outside and inside the plate; paint: m2K/W of a swollen fire paint on hanger and tube, or, with wool, only on the tube inboard of it: weld edges, lowest edge and swinging arm stay bare;
    layer: W/m2K through an insulating layer between hanger and rail, 0 is steel on shims; under: mm of calcium silicate board between rail and glue; knee_bar: mm of the knee's bar inside its jacket; ends: mm of the battery's cross tube wrapped with its angles and shoe; wool: mm of all jackets; outside: fire at the rail's outer face too, behind 25 mm; web: m, thickness of the rail's web with its plate; outer: closed, 25 mm of board close the rail's channel from flange to flange; web, the 25 mm lie on the web alone and all flange faces are bare; none, the rail is bare outside; lip: the closed board covers the upper flange's edge too, the lower edge stays bare; bare_part: share of every covered surface that a bolt head, gap or tear leaves open."""
    nx, nr, nh, nl = 18, 12, 11, 8; x = (np.arange(nx) + .5) * A * 1e3; R = np.full((nr, nx), start); H = np.full((nl + nh, nx), start); on = np.array([[v < w for v in x] for w in HALF + [225] * nh]); z = 195 + (np.arange(nl + nh) + .5) * A * 1e3; hole = (z[:, None] > 230) & (z[:, None] < 382) & (x < 51); on &= ~hole
    ring = on & ~np.pad(~hole, 1, constant_values=True)[1:-1, 1:-1] | on & (np.pad(hole, ((1, 0), (0, 0)))[:-1] | np.pad(hole, ((0, 1), (0, 0)))[1:] | np.pad(hole, ((0, 0), (1, 0)))[:, :-1])
    CR = np.full(nr, A * web * ALU[1]); CR[[0, -1]] += WIDE * FLANGE * ALU[1]; gx = np.full(nr, web * ALU[0] / A * A); gx[[0, -1]] += WIDE * FLANGE * ALU[0] / A; CR *= A
    nt = 24; dy = .025; T = np.full((2, nt), start); per = .508; wall = .0095; dt = 1.; n_u = 3 if under else 0
    parts = ([(under / 3e3, .22, 880 * 920)] * 3 if under else []) + [(.00125, .2, 1200 * 1500)] * 4 + [(.0012, .3, 1900 * 1200)] + [(.004, .034, 35 * 1400)] * 6; d, k, c = map(np.array, zip(*parts)); col = np.full((len(parts), nx), start); r = np.concatenate(([d[0] / 2 / k[0]], (d[:-1] / k[:-1] + d[1:] / k[1:]) / 2)); skin = n_u + 4; out = [(start,) * 3]
    def bare(t, painted=True):
        q = cover(t, fire, 0, None)
        return (fire - t) / (paint + (fire - t) / np.maximum(q, 1)) if paint and painted else q
    open_low = np.array([1., .4] + [0.] * (nl - 2))[:, None] if low else 1.; w = (np.arange(nt) + .5) * dy * 1e3 < np.array(tube)[:, None]
    def cov(t, mm, k): return (1 - bare_part) * cover(t, fire, mm, k) + (bare_part * cover(t, fire, 0, None) if bare_part else 0)
    contact = layer or contact_; bar = 40 * .045 * .012 / (knee_bar / 1e3) / 2      # W/K, half of the bar, its bare end at the fire's heat
    # battery's cross tube 80 x 80 x 4 with two angles of 8 and a shoe, on the hanger's inner face; half of it, as a rod inward from there
    ne = 20; E = np.full(ne, start); legs = np.zeros_like(H[nl:]); legs[7:11, 1:3] = 1 / 8; rod = STEEL[0] * 6.1e-4 / dy; area = np.full(ne, .16 * dy); area[:4] += .016 / 4; mass = np.full(ne, 6.1e-4 * dy); mass[:4] += 1.16e-4 / 4; leg = start; tied = np.arange(ne) * 25 < ends
    knee_area = (.047 + .114 * (knee_bar - 70) / 1e3) / 2; thin = (np.arange(nx) < 2) * 1.      # half the jacketed foot, ears and bar; 12.5 between axle tube and rail: 6 for each
    by = np.where(394 + (np.arange(nr) + 1) * A * 1e3 > 660, 40., board)[:, None]      # from z 648.5 up the fire floor's 40 mm lie before the inner face; the last three rows
    inner = lambda t, mm: np.where(mm > 0, cov(t, np.maximum(mm, 1.), MICRO), cover(t, fire, 0, None))
    for i in range(int(minutes * 60 / dt)):
        qR, qH = np.zeros_like(R), np.zeros_like(H); f = np.diff(R, axis=1) * gx[:, None]; qR[:, :-1] += f; qR[:, 1:] -= f; f = np.diff(R, axis=0) * web * ALU[0]; qR[:-1] += f; qR[1:] -= f
        g = PLATE * STEEL[0]; f = np.diff(H, axis=1) * g * (on[:, 1:] & on[:, :-1]); qH[:, :-1] += f; qH[:, 1:] -= f; f = np.diff(H, axis=0) * g * (on[1:] & on[:-1]); qH[:-1] += f; qH[1:] -= f
        up = H[nl:]; m = on[nl:]; f = contact * A * A * (up - R[:nh]) * m; qH[nl:] -= f; qR[:nh] += f
        qH[nl:] += inner(up, by[:nh]) * A * A * m; qR[:nh] += inner(R[:nh], by[:nh]) * A * A * ~m; qR[nh:] += inner(R[nh:], by[nh:]) * A * A; qR[0] += ((1 - thin) * cov(R[0], board, MICRO) + thin * cov(R[0], 6, MICRO) if board and outer == "closed" else cover(R[0], fire, 0, None)) * WIDE * A      # lower flange's underside behind the same board, ASSUMED
        if outside:
            qR += (cover(R, fire, 0, None) if outer == "none" else cov(R, 25, MICRO)) * A * A
            if outer == "closed": qR[-1] += 0 if lip else cover(R[-1], fire, 0, None) * FLANGE * A; qR[0] += cover(R[0], fire, 0, None) * FLANGE * A
            else: qR[-1] += cover(R[-1], fire, 0, None) * WIDE * A; qR[0] += cover(R[0], fire, 0, None) * WIDE * A
        qH[:nl] += 2 * (open_low * bare(H[:nl], not low) + ((1 - open_low) * cov(H[:nl], wool, WOOL) if low else 0)) * A * A * on[:nl]
        qH[nl + 7:nl + 11, :3] += bar * (fire - H[nl + 7:nl + 11, :3]) / 12 + cov(H[nl + 7:nl + 11, :3], wool, WOOL) * knee_area / 12
        f = 2000 * .05 * .112 * legs * (leg - up); qH[nl:] += f; Q = -f.sum(); l = np.array([leg]); Q += float((cov(l, wool, WOOL) if ends else cover(l, fire, 0, None))[0]) * .058 * .0705; f = 1.2 * (E[0] - leg); Q += f; leg += Q * dt / (.05 * .112 * .008 * STEEL[1])
        q = np.where(tied, cov(E, wool, WOOL), cover(E, fire, 0, None)) * area; q[0] -= f; f = np.diff(E) * rod; q[:-1] += f; q[1:] -= f; E += q * dt / (mass * STEEL[1])
        qT = np.zeros_like(T)      # one half of the plate meets a half of each side's tube
        for j in (0, 1): f = 2000 * .01 * A * (T[j, 0] - H) * ring; qH += f; qT[j, 0] -= 2 * f.sum()
        F = np.diff(T) * per * wall * STEEL[0] / dy; qT[:, :-1] += F; qT[:, 1:] -= F; qT += np.where(w, .75 * cov(T, wool, WOOL) + .25 * cov(T, np.array([[6.], [wool]]), WOOL), np.stack((bare(T[0], not low), bare(T[1])))) * per * dy
        t = np.vstack((R[-1], col)); f = (t[:-1] - t[1:]) / r[:, None] * .05 * A; qR[-1] -= f[0]; qc = f.copy(); qc[:-1] -= f[1:]; col += qc * dt / (d * c)[:, None] / (.05 * A)
        R += qR * dt / CR[:, None]; H += np.where(on, qH * dt / (A * A * PLATE * STEEL[1]), 0); T += qT * dt / (per * wall * dy * STEEL[1])
        if (i + 1) % int(30 / dt) == 0: out.append((R[-1].max(), col[skin].max(), R.max()))
    return out


PAINT = .065      # m2K/W, fitted: a plate of 10 with fire on both faces reaches about 550 C after 30 minutes at 800, the usual mark for such paints. ASSUMED, and kind: it insulates here from the first second, real paint swells only near 200 to 250 C
TWO = dict(low=25, tube=(69, 150)); FULL = dict(TWO, board=25, knee_bar=200, ends=200); THREE = "3. wool on hangers, axle tube, knee bars and the battery's tube ends, inner board 25"
ENDS = dict(ends=100); CURES = {"N. as CAD draws it, no board on the rail": dict(board=0, outer="none"), "W. boards 25 on the web's outer face and 10 inside, flanges bare": dict(outer="web"), "0. the outer board closes the channel; jackets and caps": {}, "E. the battery's tube ends alone, 100 long": ENDS, "E2. the same, hangers and knee bars": dict(ENDS, low=25, knee_bar=200), "1. wool 25 on the hangers below the rail": dict(low=25), "2. the same and the axle tube, 69 outside, 150 inside": TWO, "2b. as 2 and the battery's tube ends, 200 long": dict(TWO, ends=200), "2c. as 3 without the tube ends": dict(FULL, ends=0), THREE: FULL, "3b. as 3, and swelling paint on the axle tube between the covers": dict(FULL, paint=PAINT), "3c. as 3, wool 50 and board 40": dict(FULL, wool=50, board=40),
         "4. insulating layer 3 mm between hanger and rail, alone": dict(layer=120), "5. swelling paint on hangers and axle tube, alone": dict(paint=PAINT), "6. carrying fire board 10 under the glue, alone": dict(under=10), "7. 3 and 6 together": dict(FULL, under=10)}
def when(name, r): i, v = {"top": 0, "skin": 1, "web": 2}[LIMITS[name][0]], LIMITS[name][1]; return next((m / 2 for m, q in enumerate(r) if q[i] > v), None)      # half minutes, rounded up: 7.5 means it was passed between 7 and 7.5
def painted(r=PAINT, minutes=30, fire=800):
    t = 35.
    for _ in range(minutes * 60): q = float(cover(np.array([t]), fire, 0, None)[0]); t += 2 * (fire - t) / (r + (fire - t) / q) / (PLATE * STEEL[1])
    return t


def report():
    o = ["Heat from the axle hangers into the rail and the floor's glue. CALCULATED, inputs partly ASSUMED, no test. Steady fire below, from the first second; minutes until each limit, 'over 60' means it stays under for the hour", f"(swelling paint: {PAINT} m2K/W, a 10 mm plate with fire on both faces then has {painted():.0f} C after 30 minutes)"]
    for fire in (600, 800, 1000):
        o += ["", f"{fire} C | " + " | ".join(LIMITS)]
        for n, k in CURES.items(): r = run(fire, **k); o.append(f"  {n} | " + " | ".join(str(when(l, r) or "over 60") for l in LIMITS) + f" | after 30: top {r[60][0]:.0f}, skin {r[60][1]:.0f}, web {r[60][2]:.0f}")
    o += ["", "Rail with and without its boards, floor skin 75 C | rail's web 250 C | web 580 C, near melting; 800 // 1,000 C"]; t = lambda r, i, v: next((str(m / 2) for m, q in enumerate(r) if q[i] > v), "over 30")
    for n, k in {"bare, fire below and beside": dict(board=0, outer="none"), "bare, only 7.4 of web, behind x 3,803": dict(board=0, outer="none", web=.0074), "both boards, channel closed": {}, "both boards, only 7.4 of web": dict(web=.0074), "fire between the rails only: bare": dict(board=0, outside=False, outer="none"), "the same, inner board 10 alone": dict(outside=False), "the same, inner board and the battery's tube ends": dict(ENDS, outside=False), "the same, 3 of 100 of the covers open": dict(ENDS, outside=False, bare_part=.03)}.items(): r = [run(f, minutes=30, **k) for f in (800, 1000)]; o.append(f"  {n} | " + " // ".join(f"{t(q, 1, 75)} | {t(q, 2, 250)} | {t(q, 2, 580)}" for q in r))
    for fire in (800, 1000):
        o += ["", f"How firm at {fire} C? now | E | cure 3, each as: " + " | ".join(LIMITS)]
        for n, k in {"3 of 100 of every cover open": dict(bare_part=.03), "10 of 100 open": dict(bare_part=.1), "rail's outer face cool": dict(outside=False), "steel pressed on aluminium without any resistance (20,000 W/m2K)": dict(contact_=20000.), "started at 50 C, a hot day": dict(start=50.), "outer board on the web only, flanges bare": dict(outer="web"), "no board outside": dict(outer="none"), "upper flange's edge bare too": dict(lip=False), "hot day and 3 of 100 open": dict(start=50., bare_part=.03)}.items(): o.append(f"  {n} | " + " || ".join(" | ".join(str(when(l, r) or "over 60") for l in LIMITS) for r in (run(fire, **k), run(fire, **{**ENDS, **k}), run(fire, **{**FULL, **k}))))
    o += ["", "Weight more, kg, all four hangers, ESTIMATED: " + ", ".join(f"{n} {v:.0f}" for n, v in kilos().items())]
    return "\n".join(o) + "\n"


def kilos():
    """kg for all four hangers, rounded sizes. ESTIMATED: ceramic wool 128 kg/m3, stainless 0.5 outside and 0.1 inside, 20 of 100 for laps and fasteners; microporous board 280 kg/m3 in 0.1 foil on both faces, 2.0 m long on both rails and under both lower flanges."""
    skin = (25e-3 * 128 + .6e-3 * 7900) * 1.2; low = 2 * .164 * .34; tube = .508 * .219; board = lambda mm: (mm * .28 + 1.6) * 2 * 2.0 * (.254 + .102)
    a = 4 * low * skin; b = a + 4 * tube * skin; end = lambda long: 4 * (.0112 + .32 * long + .032) * skin; ends = end(.2); bars = 4 * .13 * 2 * (.045 + .012 + .1) * skin; boards = 1.2 * (board(25) - board(10) + 4.0 * .102 * (10 * .28 + 1.6)); full = b + ends + bars + boards + 1      # 1: caps on bolt heads
    outer = (.025 * 280 + .6e-3 * 7900) * 1.15 * 2 * 2.0 * (.281 + .05)      # 281 high between the flanges, lip of 25 x 25 counted as 50 wide, steel case 0.5 and 0.1, 15 of 100 for holders
    return {"outer board": outer, "E": end(.1) + .3, "E2": end(.1) + a + bars + 1, "1": a, "2": b, "2b": b + ends, "2c": full - ends, "3": full, "3b": full + 2.8 * 2 * .508 * 1.12, "3c": full + 3.2 * 1.2 * (4 * (low + tube) + ends / skin + bars / skin) + 1.2 * (board(40) - board(25)), "4": 4 * .13 * 3e-3 * 1900, "5": 2.8 * (4 * low + 2 * .508 * 1.42 + 4 * .508 * .069), "6": 4 * .102 * 10e-3 * 880, "7": full + 4 * .102 * 10e-3 * 880}


if __name__ == "__main__":
    (HERE / "rail_heat.txt").write_text(report(), encoding="utf-8", newline="\n"); print(report())
