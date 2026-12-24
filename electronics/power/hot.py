# SPDX-License-Identifier: GPL-3.0-or-later
"""Strict saver mode in hot weather: how long does the battery keep one room unit and the fresh-air fan running?   python electronics/power/hot.py
Sun and cooling come from the climate study's frozen files (SIMULATED there, not reviewed). Everything else as in size.py."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import size as Z

CASES = ("screens", "no_shades")      # hourly cooling from cooling_hours.py: the climate study's frozen model on every hour of April to October in three years
ALARM = dict(watch_w=1.0, siren_w=6.0, siren_h=4, hours=72, wh=256, usable=.64, kg=2.6)      # ASSUMED: heat and carbon dioxide sensors, radio, siren and a 12.8 V 20 Ah lithium iron phosphate pack
ALARM_CO2_W, ALARM_AIR_W = .5, .2                           # ASSUMED: infrared carbon dioxide sensor; air-flow switch for the no-air alarm
ROOF = {"A": 2, "B": 3}; GROUND = {"A": 4, "B": 4}         # panels, system.yaml. A sixth roof panel on B is only proposed
DUCT_W = 15                                                # W more fan for a ducted room unit while it runs, climate study, ASSUMED
HEAT_W = 15 / .89                                          # W for each half in hot weather only, ASSUMED: a power bay fan 10, a fan for the controllers' box 5
USE = {"new": .8, "aged": .64}                             # share of nominal down to 20% charge; aged = 80% of the capacity left


def load_w(cool, second=0.0):      # load_w(0, q) is the room unit moved to half B
    """W from the battery: strict mode, both fans, room unit on half A, and the garden unit on half B if it runs too."""
    e = Z.ess_half(); k = {a: v * 1000 / 24 / .93 for a, v in Z.SAVER_W["strict"].items()}; m = 1000 / 24 / .93
    return dict(A=HEAT_W + e["A"] + Z.EXCHANGER_W + k["controllers_asleep"] / 2 + k["server_and_radio"] + k["valves_fans"] + k["lights_devices"] / 2 + Z.INV["zero_w"] + cool * m, B=HEAT_W + e["B"] + k["controllers_asleep"] / 2 + k["pumps"] + k["lights_devices"] / 2 + k["cooking"] + Z.INV["zero_w"] + second * m)


def summer(city):
    import pandas as pd
    d = pd.read_csv(Path(__file__).resolve().parent / "cooling_hours.csv"); d[list(CASES)] += DUCT_W * (d[list(CASES)] > 0); return d[d.site == city].reset_index(drop=True)


def in_summer(city, n):
    """Which start hours lie in June to August. Mild months would flatter a share or a median."""
    return summer(city).day.str[5:7].isin(("06", "07", "08")).values.reshape(3, -1)[:, :n]


def cap(use): return Z.B["packs"] / 2 * Z.B["pack_kwh"] * .98 * use * 1000


def hours(wh, w):
    """How long wh lasts from every start hour. w: W in each hour, one row for each year, so that no run crosses a winter."""
    import numpy as np
    out = []
    for r in w:
        z = np.concatenate([[0], np.cumsum(r)]); i = np.arange(len(r) - 96); j = np.minimum(np.searchsorted(z, z[i] + wh) - 1, len(r) - 1); out.append(j - i + (z[i] + wh - z[j]) / r[j])
    return np.array(out)


def no_sun(city, case, use):
    """No solar, from every hour of April to October in three years; typical: median of June to August. moved: the unit is moved by hand to half B when half A is at 20%."""
    import numpy as np
    q = summer(city)[case].values.reshape(3, -1) / .93; b0 = load_w(0); a = hours(cap(use), q + b0["A"]); b = hours(cap(use), q + b0["B"]); half = hours(cap(use) * (.5 - .2) / .8, q + b0["A"]); warn = hours(cap(use) * .25, q + b0["A"]); moved = []
    for y in range(3):
        for s in range(0, a.shape[1] - 48, 3):
            t = a[y, s]; left = max(cap(use) - b0["B"] * t, 0); k = int(s + t); r = q[y, k:k + 120] + b0["B"]; z = np.concatenate([[0], np.cumsum(r)]); j = min(np.searchsorted(z, left) - 1, len(r) - 1) if left > 0 else 0; moved.append(t + (j + (left - z[j]) / r[j] if left > 0 else 0))
    return dict(on_a_h=a.min(), on_a_typical_h=np.median(a[in_summer(city, a.shape[1])]), on_b_h=b.min(), moved_h=min(moved), half_full_h=half.min(), warning_h=warn.min())


def sunny(city, case, use, half="A", ground=True, roof=None, eff=None):
    """One half hour by hour for 72 hours, from full, from every hour of April to October in three years. Hours until 20% charge; the share counts starts in June to August only."""
    import numpy as np
    d = summer(city); eff = eff or Z.P["power"]["solar_efficiency"]["value"]; full = Z.B["packs"] / 2 * Z.B["pack_kwh"] * use; R = lambda x: np.asarray(x, float).reshape(3, -1)
    pv = R(eff * Z.PV["w"] / 1000 * ((roof or ROOF[half]) * d.sun_flat + ground * GROUND[half] * d.sun_ground) / 1000 * .98); ld = R((d[case] / .93 + load_w(0)[half]) / 980); n = pv.shape[1] - 72; x = np.full((3, n), full); dead = np.full((3, n), 999.)
    for h in range(72): x = np.minimum(full, x + pv[:, h:h + n] - ld[:, h:h + n]); dead = np.where((x <= 0) & (dead > 900), h + 1, dead)
    return dict(worst_h=min(dead.min(), 72), hold_pct=100 * (dead > 900)[in_summer(city, n)].mean(), worst_start=summer(city).day.values.reshape(3, -1)[np.unravel_index(dead.argmin(), dead.shape)])


def alarm():
    need = (ALARM["watch_w"] + ALARM_CO2_W + ALARM_AIR_W) * ALARM["hours"] + ALARM["siren_w"] * ALARM["siren_h"]
    return dict(need_wh=need, usable_wh=ALARM["wh"] * ALARM["usable"], kg=ALARM["kg"], ok=need <= ALARM["wh"] * ALARM["usable"])


def bay(outdoor=48, heat=380, flow=71):
    """Power bay, C. One of two equal fans is half the flow. Without a fan: 25 mm foam lining, 4 W/K all round, and 29 kJ/K of metal; both ASSUMED."""
    dt = lambda l_s: heat / (l_s * 1.1); t1 = outdoor + dt(flow / 2)
    return dict(both_fans_c=outdoor + dt(flow), one_fan_c=t1, one_fan_inverter_w=2200 - (t1 - 40) * 20, no_fan_minutes_to_65c=(65 - outdoor - dt(flow)) * 29000 / heat / 60, no_fan_strict_mode_c=outdoor + 60 / 4)


def people_only():
    """Winter's last step: only what keeps people alive, coldest three Minneapolis days, frost heaters at FROST_3DAY. The halves are not joined, so the half with the diesel heater's charger (B) ends first."""
    import numpy as np
    H, _ = Z.house(); g = H.geometry(H.A)["under"]; t = np.convolve(H.weather("Minneapolis").temp_air.values, np.ones(24) / 24, "full"); t = t[:len(t) - 23]
    def box(names): return sum(np.maximum(0, g[k][0] * ((H.A["battery_hold"] if k == "battery box" else H.A["tank_hold"]) - t) - g[k][1] * (18 - (H.A["battery_hold"] if k == "battery box" else H.A["tank_hold"]))) for k in names)      # a resting battery makes no heat; rooms at 18 C
    s = lambda x: (lambda z: z[72:] - z[:-72])(np.concatenate([[0], np.cumsum(x)])); i = s(box(g)).argmax(); share = s(box(["battery box"]))[i] / s(box(g))[i]
    e = PEOPLE; both = sum(v for k, v in e.items() if k not in ("diesel_heater", "bed_fan")); w = lambda fr: dict(A=both / 2 + e["bed_fan"] + fr / 2, B=both / 2 + e["diesel_heater"] + fr / 2); F = Z.FROST_3DAY * 1000 / 24; full = Z.B["packs"] / 2 * Z.B["pack_kwh"] * 980
    out = dict(loads_w=sum(e.values()), battery_box_share=share, battery_box_w=share * F)
    for n, fr in (("tanks_kept_warm", F), ("tanks_drained", share * F)):
        x = w(fr); out[n] = dict(w=sum(x.values()), w_b=x["B"], **{u: full * k / x["B"] for u, k in USE.items()}, aged_charge_needed_for_72h_pct=100 * (.2 + 72 * x["B"] / (full * .8)))
    x = sum(w(share * F).values()) / 2; out["tanks_drained_heater_fed_by_both_halves"] = dict(w_each=x, **{u: full * k / x for u, k in USE.items()}, aged_charge_needed_for_72h_pct=100 * (.2 + 72 * x / (full * .8)))      # proposed: a charger on each half
    for q in (500, 1000, 1500):      # diesel heater dead: electric heat on one inverter; when that half is at 20% a person turns the own/other switch
        r = {}
        for u, k in USE.items():
            x = w(share * F); b0 = x["B"] - e["diesel_heater"]; h = q / .93 + 11; t1 = cap(k) / (x["A"] + h); r[u] = dict(until_switch_h=t1, in_all_h=t1 + max(cap(k) - b0 * t1, 0) / (b0 + h))
        out[f"no_diesel_{q}W"] = r
    return out


# W at the battery, ASSUMED unless noted: loads at 24 V over the converter's 0.89. No inverter, server, refrigerator, water valve or pump
PEOPLE = dict(diesel_heater=Z.DIESEL_W, fresh_air_fans=15 / .89, bed_fan=5 / .89, gas_sensor=2 / .89, small_controllers=17 / .89, alarm_charger_and_sensors=3.5 / .89, escape_lights_radio=6 / .89, monitors=8 / .89, contactor_coils=16.0, standby=15.0)


if __name__ == "__main__":
    f = lambda x: {k: f(v) for k, v in x.items()} if isinstance(x, dict) else (x if isinstance(x, (bool, str)) else round(float(x), 1))
    R = {"alarm battery": alarm(), "bay": bay(), "winter, people only": people_only()}
    for c in ("Phoenix", "Atlanta"):
        for case in CASES:
            x = R[f"{c}, {case}"] = dict(cooling_kwh_worst_3_days=float(summer(c)[case].rolling(72).sum().max() / 3000), no_sun={u: no_sun(c, case, k) for u, k in USE.items()})
            for lab, half, kw in (("on_a", "A", {}), ("on_b", "B", {}), ("on_b_ground_away", "B", dict(ground=False)), ("on_b_sixth_panel", "B", dict(roof=4)), ("on_b_eff_070", "B", dict(eff=.70))): x[lab] = {u: sunny(c, case, k, half, **kw) for u, k in USE.items()}
    R = f(R); (Path(__file__).resolve().parent / "hot.json").write_text(json.dumps(R, indent=1) + "\n", encoding="utf-8", newline="\n")
    for k, v in R.items(): print(k); [print("   ", a, b) for a, b in v.items()]
