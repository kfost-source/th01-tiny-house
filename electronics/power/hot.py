# SPDX-License-Identifier: GPL-3.0-or-later
"""Strict saver mode in hot weather: how long does the battery keep one room unit and the fresh-air fan running?   python electronics/power/hot.py
Sun and cooling come from the climate thread (SIMULATED there; the second review is not finished). Everything else as in size.py."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import size as Z

#          stretch                            city      sun, flat   cooling and its fan, kWh/day at the machine, room unit on above 27 C; climate thread's final July loads, SIMULATED there, hard case
STRETCH = {"Phoenix, darkest": ("Phoenix", 5.9, {"screens": 6.4, "no shades": 9.3}), "Phoenix, most need for its sun": ("Phoenix", 7.7, {"screens": 9.2, "no shades": 12.5}),
           "Phoenix, most cooling": ("Phoenix", 8.2, {"screens": 10.5, "no shades": 14.2}), "Atlanta, darkest": ("Atlanta", 3.3, {"screens": 3.4, "no shades": 5.3}), "Atlanta, most cooling": ("Atlanta", 7.2, {"screens": 6.9, "no shades": 10.3})}
SHAPE = json.load(open(Path(__file__).resolve().parent / "cooling_shape.json", encoding="utf-8"))      # cooling in each hour of the day over the day's average, from cooling_shape.py
ALARM = dict(watch_w=1.0, siren_w=6.0, siren_h=4, hours=72, wh=256, usable=.64, kg=2.6)      # ASSUMED: heat and carbon dioxide sensors, radio, siren and a 12.8 V 20 Ah lithium iron phosphate pack
ALARM_CO2_W, ALARM_AIR_W = .5, .2                           # ASSUMED: infrared carbon dioxide sensor; air-flow switch for the no-air alarm
ROOF = {"A": 2, "B": 3}; GROUND = {"A": 4, "B": 4}         # panels, system.yaml. A sixth roof panel on B is only proposed
USE = {"new": .8, "aged": .64}                             # share of nominal down to 20% charge; aged = 80% of the capacity left


def load_w(cool, second=0.0):      # load_w(0, q) is the room unit moved to half B
    """W from the battery: strict mode, both fans, room unit on half A, and the garden unit on half B if it runs too."""
    e = Z.ess_half(); k = {a: v * 1000 / 24 / .93 for a, v in Z.SAVER_W["strict"].items()}; m = 1000 / 24 / .93
    return dict(A=e["A"] + k["server_and_radio"] + k["lights_devices"] / 2 + Z.INV["zero_w"] / 2 + cool * m, B=e["B"] + k["pumps"] + k["lights_devices"] / 2 + k["cooking"] + Z.INV["zero_w"] / 2 + second * m)


def hourly(cool, shape, half="A", extra=0.0):
    """W from the half that carries the room unit, for each hour of the day."""
    import numpy as np
    base = load_w(0)[half] + extra; return base + cool * 1000 / 24 / .93 * np.array(shape)


def cap(use): return Z.B["packs"] / 2 * Z.B["pack_kwh"] * .98 * use * 1000


def last(wh, w):
    """Hours that wh lasts, for each hour of the day it can start."""
    import numpy as np
    out = []
    for s in range(24):
        x, h = wh, 0
        while x > w[(s + h) % 24]: x -= w[(s + h) % 24]; h += 1
        out.append(h + x / w[(s + h) % 24])
    return np.array(out)


def dark(cool, shape, use):
    """No solar at all, worst hour to start. moved: the unit is moved by hand once, when its first half is at 20%."""
    import numpy as np
    a = last(cap(use), hourly(cool, shape)); b = last(cap(use), hourly(cool, shape, "B")); m = []
    for s in range(24):
        left = max(cap(use) - load_w(0)["B"] * a[s], 0); m.append(a[s] + last(left, hourly(cool, shape, "B"))[int(s + a[s]) % 24])
    return dict(on_a_h=a.min(), on_b_h=b.min(), best_start_a_h=a.max(), moved_h=min(m), half_full_a_h=last(cap(use) * (.5 - .2) / .8, hourly(cool, shape)).min(), warning_a_h=last(cap(use) * .25, hourly(cool, shape)).min(), warning_b_h=last(cap(use) * .25, hourly(cool, shape, "B")).min())


def sunny(city, sun, w, use, half="A", ground=True, roof=None, eff=None):
    """One half alone, hour by hour, through every 72-hour summer stretch of three years within 5% of this sun, from full. w: W in each hour of the day. Hours until 20% charge."""
    import numpy as np
    H, Y = Z.house(); f = Y[city, "full"]; eff = eff or Z.P["power"]["solar_efficiency"]["value"]; mon = f.month.values
    pv = eff * Z.PV["w"] / 1000 * ((roof or ROOF[half]) * f.flat.values + ground * GROUND[half] * f.tilt50.values) / 1000 * .98; full = Z.B["packs"] / 2 * Z.B["pack_kwh"] * use; ld = np.asarray(w)[f.hour.values.astype(int)] / 1000 / .98
    st = np.array([i for i in range(len(f) - 72) if 6 <= mon[i] <= 8 and 6 <= mon[i + 72] <= 8]); z = np.concatenate([[0], np.cumsum(f.flat.values)]); day = (z[st + 72] - z[st]) / 3000; st = st[abs(day / sun - 1) < .05]
    x = np.full(len(st), full); low = x.copy(); dead = np.full(len(st), 999.)
    for h in range(72):
        x = np.minimum(full, x + pv[st + h] - ld[st + h]); low = np.minimum(low, x); dead = np.where((x <= 0) & (dead > 900), h + 1, dead)
    return dict(stretches=len(st), shortest_h=min(dead.min(), 72), pass_pct=100 * (dead > 900).mean(), lowest_left_pct=100 * max(low.min(), 0) / full)


def alarm():
    need = (ALARM["watch_w"] + ALARM_CO2_W + ALARM_AIR_W) * ALARM["hours"] + ALARM["siren_w"] * ALARM["siren_h"]
    return dict(need_wh=need, usable_wh=ALARM["wh"] * ALARM["usable"], kg=ALARM["kg"], ok=need <= ALARM["wh"] * ALARM["usable"])


def bay(outdoor=48, heat=380, flow=71):
    """Power bay, C. One of two equal fans is half the flow. Without a fan: 25 mm foam lining, 4 W/K all round, and 29 kJ/K of metal; both ASSUMED."""
    dt = lambda l_s: heat / (l_s * 1.1); t1 = outdoor + dt(flow / 2)
    return dict(both_fans_c=outdoor + dt(flow), one_fan_c=t1, one_fan_inverter_w=2200 - (t1 - 40) * 20, no_fan_minutes_to_65c=(65 - outdoor - dt(flow)) * 29000 / heat / 60, no_fan_strict_mode_c=outdoor + 60 / 4)


def people_only():
    """Winter's last step: only what keeps people alive. Cold as in the coldest three Minneapolis days, frost heaters at FROST_3DAY. W from the battery, both halves; each half must carry its own share."""
    import numpy as np
    H, _ = Z.house(); d = H.weather("Minneapolis"); d = d.temp_air.values if hasattr(d, "temp_air") else d["temp_air"].values
    def box(names):
        u = H.geometry(H.A)["under"]; t = np.convolve(d, np.ones(24) / 24, "full")[:len(d)]; o = 0.
        for k in names:
            ua, top = u[k]; hold, own = (H.A["battery_hold"], H.A["battery_own_w"]) if k == "battery box" else (H.A["tank_hold"], 0.); o = o + np.maximum(0, ua * (hold - t) - top * (21 - hold) - own)
        return o
    allb = box(H.geometry(H.A)["under"]); s = lambda x: (lambda z: z[72:] - z[:-72])(np.concatenate([[0], np.cumsum(x)])); i = s(allb).argmax(); share = s(box(["battery box"]))[i] / s(allb)[i]
    e = dict(PEOPLE); w0 = sum(e.values()); out = dict(loads_w=w0, frost_all_w=Z.FROST_3DAY * 1000 / 24, battery_box_share=share)
    for n, fr in (("tanks_kept_warm", 1.0), ("tanks_drained", share), ("no_frost_heat", 0.0)):
        w = w0 + fr * Z.FROST_3DAY * 1000 / 24; out[n] = dict(w=w, **{f"{u}_to_{fl}pct_h": 2 * Z.B["packs"] / 2 * Z.B["pack_kwh"] * 1000 * .98 * (c * (1 - fl / 100)) / w for u, c in (("new", 1.), ("aged", .8)) for fl in (20, 10)})
    # diesel heater dead: electric heat through one inverter, tanks drained. The room unit is off below about -30 C
    g = H.geometry(H.A); need = {f"{t}C": g["ua"] * (t + 30) for t in (10, 21)}; out["house_needs_w_at_-30"] = need
    for q in (300, 500, 1000, 1500): out[f"no_diesel_{q}W_electric"] = {u: 2 * cap(k) / (w0 - PEOPLE["diesel_heater"] + share * Z.FROST_3DAY * 1000 / 24 + Z.INV["zero_w"] + q / .93) for u, k in USE.items()}
    out["share_of_charge_needed_for_72h_aged_to_10pct"] = 100 * (.1 + out["tanks_drained"]["w"] * 72 / (Z.B["packs"] * Z.B["pack_kwh"] * 1000 * .98 * .8))
    return out


# W at the battery, ASSUMED unless noted: loads at 24 V over the converter's 0.89. No inverter, server, refrigerator, water valve or pump
PEOPLE = dict(diesel_heater=30.0, fresh_air_fans=15 / .89, bed_fan=5 / .89, small_controllers=12 / .89, escape_lights_radio=6 / .89, monitors=8 / .89, contactor_coils=8.0, standby=15.0)


if __name__ == "__main__":
    R = {"alarm battery": alarm(), "bay": bay(), "winter, people only": people_only()}; print(R)
    for n, (c, s, q) in STRETCH.items():
        for case, kwh in q.items():
            sh = SHAPE[n][case]; x = R[f"{n}, {case}"] = dict(cooling_kwh_day=kwh, house_w=sum(load_w(kwh).values()), no_sun={u: dark(kwh, sh, k) for u, k in USE.items()})
            for lab, half, kw in (("on_a", "A", {}), ("on_b", "B", {}), ("on_b_ground_away", "B", dict(ground=False)), ("on_b_sixth_panel", "B", dict(roof=4)), ("on_b_eff_070", "B", dict(eff=.70))): x[lab] = {u: sunny(c, s, hourly(kwh, sh, half), k, half, **kw) for u, k in USE.items()}
            f = lambda d: {u: (int(v["shortest_h"]), round(v["pass_pct"], 1)) for u, v in d.items()}
            print(f"\n{n}, {case} {kwh}: no sun", {u: {a: round(float(b), 1) for a, b in v.items()} for u, v in x["no_sun"].items()}, "\n  ", {l: f(x[l]) for l in x if l.startswith("on_")})
    for share in (.75, .5, .35): R[f"Phoenix, most cooling, screens, only {share:.0%} of the cooling"] = x = {u: dark(10.5 * share, SHAPE["Phoenix, most cooling"]["screens"], k) for u, k in USE.items()}; print(share, {u: (round(v["on_a_h"], 1), round(v["on_b_h"], 1)) for u, v in x.items()})
    for n in ("Phoenix, most need for its sun", "Phoenix, most cooling"):
        c, s, q = STRETCH[n]; sh = SHAPE[n]["no shades"]; x = R[f"{n}, both units all day"] = {h + " " + u: sunny(c, s, hourly(q["no shades"], sh, h), k, h) for h in "AB" for u, k in USE.items()}
        print(n, "both units, no shades", {k: (int(v["shortest_h"]), round(v["pass_pct"])) for k, v in x.items()})
    (Path(__file__).resolve().parent / "hot.json").write_text(json.dumps(R, indent=1, default=lambda x: round(float(x), 2)) + "\n", encoding="utf-8", newline="\n")
