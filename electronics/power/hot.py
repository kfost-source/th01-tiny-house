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
    return dict(A=HEAT_W + e["A"] + Z.EXCHANGER_W + k["controllers_asleep"] / 2 + k["server_and_radio"] + k["valves_fans"] + k["lights_devices"] / 2 + Z.INV["zero_w"] + cool * m, B=HEAT_W + e["B"] + k["controllers_asleep"] / 2 + k["pumps"] + k["lights_devices"] / 2 + k["cooking"] + Z.INV["zero_w"] + second * m + (second > 0) * Z.EXCHANGER_W)


def summer(city):
    import pandas as pd
    d = pd.read_csv(Path(__file__).resolve().parent / "cooling_hours.csv"); d[list(CASES)] += DUCT_W * (d[list(CASES)] > 0); return d[d.site == city].reset_index(drop=True)


CTRL_LOSS, COP = .04, 3.0                                  # the solar controllers' box is cooled by the rooms: their loss adds to the cooling. Both ASSUMED


def both_pv(d, R, eff, roof, ground, half):
    """Solar of both halves, kWh at 51.2 V an hour: one room unit cools the controllers of both."""
    n = sum(ROOF.values()) + (roof - ROOF[half] if roof else 0); return R(eff * Z.PV["w"] / 1000 * (n * d.sun_flat + ground * sum(GROUND.values()) * d.sun_ground) / 1000 * .98)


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
    q = summer(city)[case].values.reshape(3, -1) / .93; b0 = load_w(0); xB = b0["B"] + Z.EXCHANGER_W; a = hours(cap(use), q + b0["A"]); b = hours(cap(use), q + xB); half = hours(cap(use) * (.5 - .2) / .8, q + b0["A"]); warn = hours(cap(use) * .25, q + b0["A"]); moved = []
    for y in range(3):
        for s in range(0, a.shape[1] - 48, 3):
            t = a[y, s]; left = max(cap(use) - b0["B"] * t, 0); k = int(s + t); r = q[y, k:k + 120] + xB; z = np.concatenate([[0], np.cumsum(r)]); j = min(np.searchsorted(z, left) - 1, len(r) - 1) if left > 0 else 0; moved.append(t + (j + (left - z[j]) / r[j] if left > 0 else 0))
    return dict(on_a_h=a.min(), on_a_typical_h=np.median(a[in_summer(city, a.shape[1])]), on_b_h=b.min(), moved_h=min(moved), half_full_h=half.min(), warning_h=warn.min())


def dry(city, d):
    m = Z.dry_days(city); m = {k.strftime("%Y-%m-%d"): v for k, v in m.items()}; return d.day.map(m).fillna(False).values.astype(float)


def sunny(city, case, use, half="A", ground=True, roof=None, eff=None):
    """One half hour by hour for 72 hours, from full, from every hour of April to October in three years. Hours until 20% charge; the share counts starts in June to August only."""
    import numpy as np
    d = summer(city); g = dry(city, d) if ground == "dry days" else ground; eff = eff or Z.P["power"]["solar_efficiency"]["value"]; full = Z.B["packs"] / 2 * Z.B["pack_kwh"] * use; R = lambda x: np.asarray(x, float).reshape(3, -1)
    pv = R(eff * Z.PV["w"] / 1000 * ((roof or ROOF[half]) * d.sun_flat + g * GROUND[half] * d.sun_ground) / 1000 * .98); ld = R((d[case] / .93 + load_w(0)[half] + (half == "B") * Z.EXCHANGER_W) / 980) + both_pv(d, R, eff, roof, g, half) * CTRL_LOSS / COP / .93; n = pv.shape[1] - 72; x = np.full((3, n), full); dead = np.full((3, n), 999.)
    for h in range(72): x = np.minimum(full, x + pv[:, h:h + n] - ld[:, h:h + n]); dead = np.where((x <= 0) & (dead > 900), h + 1, dead)
    return dict(worst_h=min(dead.min(), 72), hold_pct=100 * (dead > 900)[in_summer(city, n)].mean(), worst_start=summer(city).day.values.reshape(3, -1)[np.unravel_index(dead.argmin(), dead.shape)])


def whole_summer(city, case, use, half="B", back=.125):
    """June to August without a break, not from full each time: hours without cooling, mean of three years. The unit stops at 20% and comes back when `back` of the usable charge is there again (ASSUMED). While it is off its load is gone."""
    import numpy as np
    d = summer(city); s = in_summer(city, 5136); full = Z.B["packs"] / 2 * Z.B["pack_kwh"] * use; R = lambda x: np.asarray(x, float).reshape(3, -1)
    pv = R(Z.P["power"]["solar_efficiency"]["value"] * Z.PV["w"] / 1000 * (ROOF[half] * d.sun_flat + GROUND[half] * d.sun_ground) / 1000 * .98); base = (load_w(0)[half] + (half == "B") * Z.EXCHANGER_W) / 980; cool = R(d[case] / .93 / 980); heat = both_pv(d, R, Z.P["power"]["solar_efficiency"]["value"], None, 1, half) * CTRL_LOSS / COP / .93; off_h = days = 0
    for y in range(3):
        x, on, hit = full, True, set()
        for h in range(pv.shape[1]):
            x = min(full, x + pv[y, h] - heat[y, h] * on - base - cool[y, h] * on); x = max(x, -.12 / .8 * full)
            if on and x <= 0: on = False
            elif not on and x >= back * full: on = True
            if not on and s[y, h] and cool[y, h] > 0: off_h += 1; hit.add(h // 24)
        days += len(hit)
    return dict(hours=off_h / 3, days=days / 3)


def alarm():
    need = (ALARM["watch_w"] + ALARM_CO2_W + ALARM_AIR_W) * ALARM["hours"] + ALARM["siren_w"] * ALARM["siren_h"]
    return dict(need_wh=need, usable_wh=ALARM["wh"] * ALARM["usable"], kg=ALARM["kg"], ok=need <= ALARM["wh"] * ALARM["usable"])


def bay(outdoor=48, heat=380, flow=71):
    """Power bay, C. One of two equal fans is half the flow. Without a fan: 25 mm foam lining, 4 W/K all round, and 29 kJ/K of metal; both ASSUMED."""
    dt = lambda l_s: heat / (l_s * 1.1); t1 = outdoor + dt(flow / 2)
    return dict(both_fans_c=outdoor + dt(flow), one_fan_c=t1, one_fan_inverter_w=2200 - (t1 - 40) * 20, no_fan_minutes_to_65c=(65 - outdoor - dt(flow)) * 29000 / heat / 60, no_fan_strict_mode_c=outdoor + 60 / 4)


def people_only():
    """Winter's last step: only what keeps people alive, coldest three Minneapolis days. The diesel heater's battery is charged from both halves; half B also has the bed-space fan and ends first."""
    import numpy as np
    H, _ = Z.house(); t = H.weather("Minneapolis").temp_air.values; worst = lambda **k: float(max((lambda z: z[72:] - z[:-72])(np.concatenate([[0], np.cumsum(Z.frost_w(t, **k))]))) / 72)
    e = PEOPLE; both = sum(v for k, v in e.items() if k not in ("diesel_heater", "bed_fan")); full = Z.B["packs"] / 2 * Z.B["pack_kwh"] * 980; out = dict(loads_w=sum(e.values()))
    for n, fr in (("all_electric_tanks_too", worst(hold=10.)), ("tanks_drained_box_10C", worst(tanks=0., hold=10.)), ("tanks_by_room_air_box_10C", worst(tanks=.05, hold=10.) + 8 / .89)):
        b = (both + e["diesel_heater"] + fr) / 2 + e["bed_fan"]; out[n] = dict(frost_w=fr, w=2 * b - e["bed_fan"], w_b=b, **{u: full * k / b for u, k in USE.items()}, charge_needed_for_72h_pct={u: 100 * (.2 + 72 * b / (full * k / .8)) for u, k in USE.items()})
    fr = worst(tanks=0., hold=10.)      # diesel heater dead: 1 kW of electric heat on one inverter; when that half is at 20% a person turns the own/other switch
    for q in (1000, 1250):
        r = {}; h = q / .93 + Z.INV["zero_w"]; a = (both + fr) / 2; b = a + e["bed_fan"]
        for u, k in USE.items(): t1 = cap(k) / (a + h); r[u] = dict(until_switch_h=t1, in_all_h=t1 + max(cap(k) - b * t1, 0) / (b + h))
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
            x["whole_summer"] = {h: {u: whole_summer(c, case, k, h) for u, k in USE.items()} for h in "AB"}
            for lab, half, kw in (("on_a", "A", {}), ("on_b", "B", {}), ("on_b_ground_away", "B", dict(ground=False)), ("on_b_ground_on_dry_days", "B", dict(ground="dry days")), ("on_b_sixth_panel", "B", dict(roof=4)), ("on_b_eff_070", "B", dict(eff=.70))): x[lab] = {u: sunny(c, case, k, half, **kw) for u, k in USE.items()}
    R = f(R); (Path(__file__).resolve().parent / "hot.json").write_text(json.dumps(R, indent=1) + "\n", encoding="utf-8", newline="\n")
    for k, v in R.items(): print(k); [print("   ", a, b) for a, b in v.items()]
