# SPDX-License-Identifier: GPL-3.0-or-later
"""Hourly noise at the pillow while the climate units dry and warm at night, gas fans of the trays, garden fan with its flap. Report: reports/gate-3/drying-duct.md. python sim/moisture/night_noise.py   (about 1 minute; needs _scratch/weather)
Run time of the units SIMULATED (air_dryer.py), levels CALCULATED by hand from makers' sheets and ASSUMED losses; nothing measured."""
import math, multiprocessing
import numpy as np, pandas as pd
import air_dryer as D, short_house as S, leak_tray as L

db = lambda *v: 10 * math.log10(sum(10 ** (x / 10) for x in v))
SPEED = lambda full, s: full + 50 * math.log10(s)                                       # fan law, 50 log of the speed
G2 = dict(q=155.6 / 3600, p=2.56 * 9.81, dba=24.8, w=2.28, kg=.225)                      # Noctua NF-A14x25 G2 PWM, SOURCED
GARDEN = dict(q=182.5 / 3600, p=4.18 * 9.81, dba=31.5, w=2.4, kg=.21)                    # Noctua NF-A14 industrialPPC-24V-2000 IP67 PWM, SOURCED
OLD = dict(L.FAN); FAR, CAREFUL = 7, 5                                                  # dB lost to the pillow, night-noise.md
UNIT = {"high": 35, "medium": 31}                                                       # dBA, maker's sheet
QUIET = dict(exchanger=23, refrigerator=23, bed_fan=20, outdoor=9)                      # at the pillow, good case of night-noise.md
CAREFUL_CASE = dict(exchanger=28, refrigerator=34, bed_fan=25, outdoor=18)
NIGHT = [22, 23, 0, 1, 2, 3, 4, 5]


def tray(fan, n, s, loss=1.8):
    """L/s through the tray's gap (818 cm2) with n fans at speed s, and the level at 1 m."""
    keep, L.LOSS = dict(L.FAN), loss; L.FAN.update(q=fan["q"] * s, p=fan["p"] * s * s); q = 1000 * L.flow(n, .0818); L.FAN.update(keep); L.LOSS = 1.8; return q, SPEED(fan["dba"], s) + 10 * math.log10(n)


def garden_fan(l_s, n=3, blades=.0112, loss=2.8):
    """Speed, level at 1 m and watts of n fans that share l_s through one flap box. blades: free area per fan, m2, loss in velocity heads: ASSUMED. The leaves' slot adds 0.6 (v/0.6)^2 with 433 cm2 free."""
    q = l_s / 1000 / n; pa = loss * .6 * (q / blades) ** 2 + .6 * (l_s / 1000 / .0433 / .6) ** 2; lo, hi = .05, 2.0
    for _ in range(60): s = (lo + hi) / 2; have = GARDEN["p"] * s * s * (1 - q / (GARDEN["q"] * s)); lo, hi = (s, hi) if have < pa else (lo, s)
    return s, pa, SPEED(GARDEN["dba"], s) + 10 * math.log10(n), n * GARDEN["w"] * s ** 3


def share(site, r):
    """Share of each hour in which the units have to blow on "high": drying by the most that one unit catches at that hour, warming and cooling by the rated 1.9 and 2.3 kW."""
    rho = r.pressure / (287 * 294)
    es = lambda t: 610.94 * np.exp(17.625 * t / (t + 243.04)); hum = lambda t, rh: .622 * rh * es(t) / (r.pressure - rh * es(t))
    cap = np.minimum(.093 * rho * (hum(r.t_room, r.rh_room) - hum(10.0, 1.0)).clip(lower=1e-4), D.CATCH) * 3600
    heat = (r.machine_heat_w + r.evap_w).clip(lower=0) * (r.heat_w > 1)
    dry = (r.cond_room / cap).clip(upper=1).where(r.cond_room > 1e-3, 0); cool = (r.evap_w / 2300).clip(0, 1).where(r.cool_w > 1, 0)
    return np.maximum(dry, cool), (heat / 1900).clip(upper=1)


def one(site):
    d = S.forcing(site, "full"); out = []
    for name, cap in (("no limit", 1.0), ("24 minutes", .4), ("15 minutes", .25)):
        r = D.simulate(site, d=d, **(D.P | dict(rooms=True, hush=(cap, .5)))); dry, heat = share(site, r); n = r.hour.isin(NIGHT); damp = dry[n] > .05                          # damp hours: more than 3 minutes of drying or cooling
        for step in ("no units", "high"):
            for case, base, far in (("good", QUIET, FAR), ("good, refrigerator of 35 dBA", QUIET | dict(refrigerator=18), FAR), ("careful", CAREFUL_CASE, CAREFUL)):
                for trays, t in TRAYS.items():
                    fixed = db(*base.values(), t - far, NIGHT_GARDEN - far + 3); on = 10 ** ((UNIT["high"] - far) / 10) * (dry + heat) if step == "high" else 0 * dry
                    lv = 10 * np.log10(10 ** (fixed / 10) + on)[n]
                    out.append(dict(site=site, limit=name, units=step, case=case, trays=trays, dry_min=round(60 * dry[n].mean(), 1), dry_min_95=round(60 * dry[n].quantile(.95), 1), heat_min=round(60 * heat[n].mean(), 1), dba_median=round(lv.median(), 1), dba_95=round(lv.quantile(.95), 1), dba_max=round(lv.max(), 1), over30_pct=round(100 * (lv > 30).mean(), 1), damp_hours_pct=round(100 * damp.mean(), 1), damp_median=round(lv[damp].median(), 1), damp_over30_pct=round(100 * (lv[damp] > 30).mean(), 1)))
    return out


NIGHT_GARDEN = garden_fan(30)[2]
TRAYS = {"old fans": db(tray(OLD, 4, 1)[1], tray(OLD, 3, 1)[1]), "new, full speed": db(tray(G2, 4, 1)[1], tray(G2, 3, 1)[1]), "new, slower at night": db(tray(G2, 4, .85)[1], tray(G2, 3, .95)[1])}
if __name__ == "__main__":
    for n, f in (("old", OLD), ("G2", G2)):
        for k in (3, 4):
            for s in (1, .95, .9, .85, .8): print(n, k, "fans, speed", s, "L/s all / one dead / two dead", [round(tray(f, k - i, s)[0]) for i in (0, 1, 2)], "dBA", round(tray(f, k, s)[1], 1), "W", round(k * f["w"] * s ** 3, 1))
    for loss in (1.8, 2.5, 3.5): print("tray's losses", loss, "velocity heads: three new fans", round(tray(G2, 3, 1, loss)[0]), "L/s, four", round(tray(G2, 4, 1, loss)[0]))
    full = L.KG / (L.ROOM + L.GARDEN)
    for n, k, s in (("garden's unit", 3, 1), ("garden's unit, night", 3, .95), ("rooms' unit", 4, 1), ("rooms' unit, night", 4, .85)):
        for dead in (0, 1, 2): c = L.KG / 60 / tray(G2, k - dead, s)[0] * 1000; print(n, "dead", dead, "all gas in one minute, below the fans, % of the burnable limit", L.pct(c), "with the room filled", L.pct(c + full), "in the middle", L.pct(1.4 * c + full))
    for t in (30, 60): print("room gas at 57% drawn into the garden", t, "s:", {q: round(57 * (1 - math.exp(-q / 1000 * t / L.GARDEN))) for q in (30, 60)})
    for k in (2, 3):
      for q in (30, 45, 60, 90): print("garden fans", k, q, "L/s: speed %.2f, %.1f Pa, %.1f dBA, %.1f W" % garden_fan(q, k))
    print({k: round(v, 1) for k, v in TRAYS.items()})
    with multiprocessing.get_context("spawn").Pool() as p: T = pd.DataFrame(sum(p.map(one, S.H.SITES), []))
    T.to_csv(S.H.HERE / "night_noise.csv", index=False, lineterminator="\n"); print(T[(T.limit != "15 minutes") & (T.units == "high") & (T.trays != "old fans")].to_string())
