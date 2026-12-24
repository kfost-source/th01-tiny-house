# SPDX-License-Identifier: GPL-3.0-or-later
"""TH-01 heat, moisture and water: hour-by-hour weather, 5-minute steps, two air zones (room, closed garden). Gate 1 job 2, on floor plan B (DEC-013).

Library used by run_all.py. CALCULATED from ASSUMED equipment and crops. Inputs that belong to the whole house come from params/th01.yaml.
Sign rule: heat into a zone is positive. Moisture in kg, humidity ratio w in kg/kg, power in W.
"""
import json, sys
from functools import reduce
from pathlib import Path
import numpy as np, pandas as pd, pvlib
from numba import njit

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent; sys.path[:0] = [str(ROOT / "params"), str(ROOT / "layout")]
from check_params import load_bumper_pull as load  # noqa: E402
import check_layout as K  # noqa: E402
P = load(); val = lambda *k: reduce(lambda d, x: d[x], k, P)["value"]
SITES = {"Denver": (39.74, -104.99), "Minneapolis": (44.98, -93.27), "Seattle": (47.61, -122.33), "Phoenix": (33.45, -112.07), "Atlanta": (33.75, -84.39)}
PLAN_B = K.C["plans"][K.CHOSEN]; BOX = {k: [c / 1000 for c in x["box"]] for k, x in K.boxes(K.CHOSEN).items()}      # m, inside the finished walls
glass = lambda face, garden=None: sum((g[2] - g[1]) * (g[4] - g[3]) / 1e6 for g in PLAN_B["glass"] if g[0] == face and garden in (None, BOX["root trays, vines above"][0] < g[1] / 1000 < BOX["root trays, vines above"][1]))
size = lambda b: (b[1] - b[0], b[3] - b[2], b[5] - b[4])
TRAYS, SHELVES = size(BOX["root trays, vines above"]), size(BOX["stacked shelves"]); GARDEN_M3 = TRAYS[0] * TRAYS[1] * TRAYS[2] + SHELVES[0] * SHELVES[1] * SHELVES[2]
SKY = [c / 1000 for c in PLAN_B["skylight"]]; SKY_M2 = (SKY[1] - SKY[0]) * (SKY[3] - SKY[2]); SKY_OVER = (BOX["root trays, vines above"][3] - SKY[2]) / (SKY[3] - SKY[2])
foam = lambda mm: 1 / (0.17 + mm / 1000 / 0.034)     # W/m2K of a plain foam sheet
HFG, CP = 2.45e6, 1006.0

# ---- inputs that are not in the shared file ------------------------------------------------------------------------
A = dict(
    u_roof=0.27, u_wall=0.29, u_floor=0.29,          # wall study, joints counted inside, DEC-005
    cover_foam=20.0, bay_foam=30.0, box_foam=20.0, u_door=1.2,   # mm of foam in the wheel covers, around the power bay, and around battery and tanks under the floor, where the boxes leave little room
    battery_hold=5.0, tank_hold=3.0, battery_own_w=30.0,         # frost protection under the floor: temperatures held, and heat the battery makes itself
    glass_angle_dirt=0.80,                           # angle and dirt on top of the solar heat gain coefficient
    shade_pass=0.25, shade_t=18.0, shade_sun=200.0,  # as in the daylight study
    stay_window=0.70, stay_sky=0.25,                 # sun that stays in the garden. Visible light: 0.88 and 0.30 (sun_in_garden.py); less here: some is reflected out again, and leaves let near-infrared through
    crop_light="layout",                             # sun on the crops with the real furniture and garden glass; "first" is the earlier open layout
    vapor_l_mol=0.17,                                # range 0.10 to 0.20, see the report
    night_vapor=0.10, lamp_on=6, lamp_off=22,
    garden_rh=0.70, garden_leak_l_s=15.0, garden_wall_w_k=33.0, garden_max_t=27.0,
    people_heat_w=83.0, base_heat_share=0.80, loss_heat_share=0.30,      # the power bay is sealed from the rooms and vented outdoors, so most conversion losses leave the house
    c_room=1.0e6, c_mass=2.5e6, h_mass=150.0, c_garden=0.6e6, moisture_buffer=6.0,
    window_flow_l_s=80.0, coil_fan_w=50.0, hot_derate=0.015,      # garden exchange of 15 L/s brings carbon dioxide to the plants
    ervs=0.75, erv_moist=0.50,                       # FV-10VEC2 sheet: at least 84% heat at 0 C, 60% total at 35 C; moisture share ASSUMED
    hp_evap_w=2800.0, hp_eta_out=0.45, hp_eta_in=0.40, hp_heat_w=2800.0, garden_heat_w=1500.0, heat_cold_loss=1 / 40, heat_set=20.5,   # share of heating output lost per degree below -20 C
    coil_c=8.0, recup=0.50,
    cold_air_kg_s=0.13, cold_eff=0.65, cold_recup=0.60, cold_garden_kg_s=0.045, cold_fan_w=70.0,
    dehum_w=580.0,                                   # Santa Fe Compact70 sheet: 2.6 L/kWh at 26.7 C / 60 %, 1.96 at 18.3 C / 60 %
    garden_vent_l_s=30.0, room_rh_set=0.53,
)
OPT = {  # vent: 0 none, 1 plain exhaust, 2 exhaust with 70% heat recovery, 3 plain exhaust used only while the house has heat to spare | split: 1 one heat pump, heat in or out; 2 the same job from two catalog machines (no recuperator on the mini-split) | cold: outdoor-air cold plate | erv
    "A vent first, plain dehumidifier": dict(vent=1, split=0, cold=0, erv=1),
    "B sealed, plain dehumidifier": dict(vent=0, split=0, cold=0, erv=1),
    "C sealed, one split heat pump": dict(vent=0, split=1, cold=0, erv=1),
    "D as C plus outdoor-air cold plate": dict(vent=0, split=1, cold=1, erv=1),
    "E vent with heat recovery, split heat pump": dict(vent=2, split=1, cold=0, erv=1),
    "F sealed, plain dehumidifier when cool, mini-split when warm": dict(vent=0, split=2, cold=0, erv=1),
    "G as F plus an exhaust damper": dict(vent=3, split=2, cold=0, erv=1),
}
Z = P["garden"]["zones"]; zone = lambda z: (Z[z]["area"]["value"], Z[z]["light"]["value"])
PLAN = {  # mol/day: vines, trays, lamp-only shelves and microgreens
    "full": (2.0 * 20, 1.5 * 25, 2.0 * 14 + 0.5 * 10),
    "half": (1.0 * 20, 0.75 * 25, 2.0 * 14 + 0.5 * 10),             # half of the vines and root crops
    "largest harvest": (2.0 * 28, 1.5 * 35, 2.0 * 14 + 0.5 * 10),   # 141.5 mol/day, the crop plan's Denver April mix
    "rest": (0.0, 0.0, 2.0 * 14 + 0.5 * 10),                        # vines and root crops rest
    "winter": (0.0, 0.0, 1.0 * 14 + 0.5 * 10),
}
assert abs(sum(PLAN["full"]) - sum(a * l for a, l in map(zone, ("sun_wall", "shelves", "root_trays", "microgreens")))) < 1e-9
CLIMATE_LINES = ("garden_lights", "dehumidify", "heat_cool", "frost")          # worked out by this model, so never part of the steady household load
MOLKWH = val("garden", "led_efficacy") * val("garden", "led_on_canopy") * 3.6


@njit(cache=True)
def wsat(t, p):
    e = 611.2 * np.exp(17.62 * t / (243.12 + t)) if t >= 0 else 611.2 * np.exp(22.46 * t / (272.62 + t))
    return 0.622 * e / (p - e)


@njit(cache=True)
def wrh(t, rh, p):
    e = rh * 611.2 * np.exp(17.62 * t / (243.12 + t)); return 0.622 * e / (p - e)


@njit(cache=True)
def rhw(t, w, p): return w * p / (0.622 + w) / (611.2 * np.exp(17.62 * t / (243.12 + t)))


@njit(cache=True)
def dewpoint(w, p):
    x = np.log(w * p / (0.622 + w) / 611.2); return 243.12 * x / (17.62 - x)


@njit(cache=True)
def clip(x, a, b): return min(max(x, a), b)


@njit(cache=True)
def cold_plate(tg, wg, to, p, mg, mo, eff, r):
    """Garden air against a plate cooled by outdoor air; outdoor air never mixes in. Returns water kg/s, heat taken from garden air W."""
    lo, hi = max(to, 2.0), tg                      # the outdoor fan slows down so the plate stays above 2 C
    if hi <= lo: return 0.0, 0.0
    for _ in range(40):
        t2 = 0.5 * (lo + hi); d = max(0.0, wg - wsat(t2, p)); q = mg * ((1 - r) * CP * (tg - t2) + HFG * d)
        if q > mo * CP * eff * (t2 - to): lo = t2
        else: hi = t2
    d = max(0.0, wg - wsat(t2, p)); return mg * d, mg * (1 - r) * CP * (tg - t2)


@njit(cache=True)
def run(To, Wo, Pa, Sr, Sg, Lamp, E, Src, base_w, a, o, dt):
    """All inputs hourly. a: numbers in the order of ORDER. Returns hourly table."""
    (ua, vol, fresh, leakach, ervs, ervm, grh, gleak, gwall, gmaxt, people, bshare, lshare, cr, cm, hm, cg, buf, winflow, qmax0, eo, ei, qheat,
     tcoil, rec, mo, ceff, crec, mg, cfan, dpow, gvent, lf, rset, cofan, derate, uag, gheat, cold_loss, hset) = a
    vent, split, cold, erv = o; n = len(To); N = int(3600 / dt); out = np.zeros((n, 26))
    tr, tm, tg = 21.0, 21.0, 22.0; wr = wrh(21.0, 0.5, Pa[0]); rho = 1.2
    for h in range(n):
        to, wo, p = To[h], Wo[h], Pa[h]; rho = p / (287.0 * 294.0); mf = fresh * 1e-3 * rho; minf = leakach * vol / 3600 * rho; ml = gleak * 1e-3 * rho
        qmax = qmax0 * (1 - derate * max(0.0, to - 35.0))
        for _ in range(N):
            e = E[h] / 3600; rhr = rhw(tr, wr, p); elec = 0.0; qr = 0.0; qg = 0.0; cond_g = 0.0; cond_r = 0.0; lost_g = 0.0
            e_dry = 0.0; e_cool = 0.0; e_heat = 0.0; e_fan = 0.0; qev = 0.0
            f_g = clip(22.0 - tg, 0.0, 1.0); f_r = (1 - f_g) * clip(22.0 - tr, 0.0, 1.0); f_in = f_g + f_r   # share of the waste heat wanted: garden first, then room
            hum = clip((0.45 - rhr) / 0.03, 0.0, 1.0) * 20e-3 * rho  # moist garden air let into a dry room
            G = ml + hum; ws = wrh(tg, grh, p); need = e - G * (ws - wr)   # water to take out of the garden to hold its limit
            wg = ws if need > 0 else max(wr + e / G, 1e-4); need = max(0.0, need); left = need
            hot = tg > gmaxt - 1.0
            # 1. exhaust to outdoors when outdoor air is drier
            if vent > 0 and left > 0 and wo < ws:
                m = min(gvent * 1e-3 * rho, left / (ws - wo)) * (1 - f_in if vent == 3 else 1.0); r_ = 0.7 if (vent == 2 and not hot) else 0.0
                left -= m * (ws - wo); lost_g += m * (ws - wo); qg += m * CP * (1 - r_) * (to - tg); e_fan += m / (gvent * 1e-3 * rho) * 20.0
            # 2. cold plate, unless the room wants the heat
            if cold and left > 0 and to < 16.0 and f_in < 1:
                c, q = cold_plate(tg, ws, to, p, mg, mo, ceff, 0.0 if hot else crec)
                if c > 1e-7:
                    s = min(1.0, left / c) * (1 - f_in); left -= s * c; cond_g += s * c; qg -= s * q; e_fan += s * cfan
            tco = max(to + 11.0, 25.0) + 273.15; te = tcoil - 3 + 273.15; copo = clip(eo * te / (tco - te), 1.5, 6.0); copi = ei * te / (318.15 - te)
            w2 = wsat(tcoil, p)
            # room drying need, one air change of the room store per half hour
            rdry = max(0.0, (wr - wrh(tr, rset, p)) * vol * rho * buf / 1800.0)
            # 3. windows and fans when outdoor air is cool and dry enough
            mw = 0.0
            if tr > 24.0 and to < tr - 1 and wo < wrh(tr, 0.57, p): mw = clip(tr - 24.0, 0.0, 1.0) * winflow * 1e-3 * rho * max(clip((rhr - 0.40) / 0.05, 0.0, 1.0), clip(tr - 25.5, 0.0, 1.0))   # barely open when the room is dry
            qcool = clip(tr - 25.0, 0.0, 1.0) * qmax
            if split:
                # one machine: garden first, then the room; coil air leaves saturated at tcoil
                r_ = 0.0 if hot else rec * (f_in if split == 2 else 1.0)
                if left > 0 and ws > w2 + 5e-4:
                    m = left / (ws - w2); q = m * ((1 - r_) * CP * (tg - tcoil) + HFG * (ws - w2)); s = min(1.0, qmax / q)
                    qev += s * q; qg -= s * m * (1 - r_) * CP * (tg - tcoil); cond_g += s * left; w_ = s * q * (f_in / copi + (1 - f_in) / copo)
                    e_dry += w_; qr += f_r * s * q * (1 + 1 / copi); qg += f_g * s * q * (1 + 1 / copi); left -= s * left
                gc = clip(tg - gmaxt, 0.0, 1.0) * qmax * 0.6
                q = min(gc, qmax - qev)
                if q > 0: qev += q; qg -= q; e_cool += q / copo
                mdry = rdry / max(1e-4, wr - w2) if wr > w2 else 0.0; mcool = qcool / (CP * (tr - tcoil)) if qcool > 0 else 0.0
                m = max(mdry, mcool); r_ = 0.0 if tr > 23.5 else rec * (f_in if split == 2 else 1.0); wet = 0.0 if (rhr < 0.46 and mdry <= 0) else 1.0   # a warmer coil cools without drying
                if m > 0:
                    lat = wet * m * HFG * max(0.0, wr - w2); sen = m * CP * (tr - tcoil) * (1 - r_); q = lat + sen; s = min(1.0, max(0.0, qmax - qev) / q)
                    qev += s * q; qr -= s * sen; cond_r += s * lat / HFG; w_ = s * q * (f_in / copi + (1 - f_in) / copo); qr += f_r * s * q * (1 + 1 / copi); qg += f_g * s * q * (1 + 1 / copi)
                    if mcool >= mdry: e_cool += w_
                    else: e_dry += w_
            else:
                dp = dewpoint(ws, p); eff = clip(1.96 + 0.64 * (dp - 10.4) / 7.9, 1.0, 3.0) / 3.6e6; cap = dpow * eff; c = min(left, cap)
                left -= c; cond_g += c; e_dry += c / eff; qg += c * HFG + c / eff; free = 1 - c / cap
                dp = dewpoint(wr, p); eff = clip(1.96 + 0.64 * (dp - 10.4) / 7.9, 1.0, 3.0) / 3.6e6
                gc = clip(tg - gmaxt, 0.0, 1.0) * qmax * 0.6; qev += gc; qg -= gc; e_cool += gc / copo
                mcool = min(qcool, max(0.0, qmax - qev)) / (CP * (tr - tcoil)) if qcool > 0 else 0.0
                lat = (0.0 if rhr < 0.46 else 1.0) * mcool * max(0.0, wr - w2); cond_r += lat; sen = mcool * CP * (tr - tcoil); qev += sen + lat * HFG
                qr -= sen; e_cool += (sen + lat * HFG) / copo
                c = min(max(0.0, rdry - lat), free * dpow * eff); cond_r += c; e_dry += c / eff; qr += c * HFG + c / eff
            e_fan += cofan * min(1.0, 1.5 * qev / qmax0)
            # what no machine removed stays in the garden air, which gets wetter until it leaks into the room or the plants stop
            stop = 0.0
            if left > 1e-9:
                wg = ws + left / G; wmax = wrh(tg, 0.97, p)
                if wg > wmax: stop = (wg - wmax) * G; wg = wmax
            e_real = e - stop
            # heating from outdoors
            if tr < hset:
                q = clip((hset - tr) / 0.7, 0.0, 1.0) * qheat * clip(1 - (-20.0 - to) * cold_loss if to < -20 else 1.0, 0.0, 1.0); cop = clip(0.40 * 318.0 / (45.0 - to + 8.0), 1.3, 4.5)
                qr += q; e_heat += q / cop
            if tg < 18.5:                                          # the garden is kept above 18 C
                q = clip(18.5 - tg, 0.0, 1.0) * min(gheat, qheat); qg += q; e_heat += q / clip(0.40 * 318.0 / (45.0 - to + 8.0), 1.3, 4.5)
            em = ervm if erv else 0.0; es = ervs
            if tr > 23.5 and to < tr: es = 0.0                      # bypass
            if (rhr > 0.52 and wo < wr) or (rhr < 0.45 and wo > wr): em = 0.0
            clim = e_dry + e_cool + e_heat + e_fan; loss = (lf) * (base_w + Lamp[h] + clim)
            qm = qr + qg; gi = people + bshare * base_w + lshare * loss + e_fan + Lamp[h] - e_real * HFG       # for the EnergyPlus comparison
            mix = G * CP * (tg - tr) + gwall * (tg - tr)
            qr += Sr[h] + people + bshare * base_w + lshare * loss + e_fan + (ua - uag) * (to - tr) + (mf * (1 - es) + minf + mw) * CP * (to - tr) + mix + hm * (tm - tr)
            qg += Sg[h] + Lamp[h] - e_real * HFG - mix + uag * (to - tg)
            tm += dt * hm * (tr - tm) / cm; tr += dt * qr / cr; tg += dt * qg / cg
            vin = (mf * (1 - em) + minf + mw) * (wo - wr)
            wr += dt * (Src[h] / 3600 + G * (wg - wr) + vin - cond_r) / (vol * rho * buf); wr = max(wr, 1e-4)
            b = out[h]; k = dt / 3600
            b[0] += tr * k; b[1] += rhw(tr, wr, p) * k; b[2] += tg * k; b[3] += rhw(tg, wg, p) * k
            b[4] += e_dry * k; b[5] += e_cool * k; b[6] += e_heat * k; b[7] += e_fan * k; b[8] += cond_g * dt; b[9] += cond_r * dt
            b[10] += lost_g * dt; b[11] += -vin * dt; b[12] += stop * dt; b[13] += e_real * dt; b[14] += loss * k; b[15] += left * dt; b[16] += qev * k
            b[17] += Src[h] / 3600 * dt; b[18] = wr * vol * rho * buf; b[19] += (Sr[h] + Sg[h]) * k; b[20] += G * (wg - wr) * dt; b[21] += f_in * k; b[22] += mw * k; b[23] = max(b[23], tr); b[24] += qm * k; b[25] += gi * k
    return out


COLS = ["t_room", "rh_room", "t_garden", "rh_garden", "dry_w", "cool_w", "heat_w", "fan_w", "cond_garden", "cond_room", "lost_garden", "lost_vent", "plants_stopped",
        "vapor", "loss_w", "not_removed", "evap_w", "people_vapor", "store", "sun_w", "to_room", "wants_heat", "window", "t_max", "machine_heat_w", "inside_gain_w"]


def geometry(a=A):
    L, W, H = val("shell", "body_length") / 1000, val("shell", "body_width") / 1000, val("shell", "wall_height") / 1000
    gl = sum(glass(f) for f in ("south", "rear", "far")); uw = val("sun", "u_window")
    wall = 2 * (L + W) * H - gl; roof = L * W - SKY_M2; floor = L * W
    w = K.C["wheel"]; n, d, h = (2 * w["half_length"] + sum(K.C["under_floor"]["adjust"])) / 1000, w["inward"] / 1000, w["top"] / 1000
    cover = 2 * ((n * d + n * h + 2 * d * h) * foam(a["cover_foam"]) - n * d * a["u_floor"])                 # both wheel covers, over what the floor there would lose
    x, y, z = size(BOX["power bay"]); bay = (2 * y * z + x * z + 2 * x * y) * foam(a["bay_foam"]) - x * z * a["u_wall"]  # the bay is open to outdoor air
    door = K.openings(K.CHOSEN)[-1][4] * (a["u_door"] - a["u_wall"])
    ua = roof * a["u_roof"] + wall * a["u_wall"] + floor * a["u_floor"] + (gl + SKY_M2) * uw + cover + bay + door
    t = (TRAYS[0] * TRAYS[2] + SHELVES[0] * SHELVES[2], TRAYS[0] * TRAYS[1] + SHELVES[0] * SHELVES[1]); gw = glass("south", True); gs = SKY_M2 * SKY_OVER
    uag = (t[0] - gw) * a["u_wall"] + gw * uw + (t[1] - gs) * a["u_roof"] + gs * uw                             # the garden's own outside wall, window and roof
    vol = (K.L * K.W * K.H) / 1e9 - GARDEN_M3 - x * y * z
    under = {k: ((q[0] * q[1] + 2 * (q[0] + q[1]) * q[2]) * foam(a["box_foam"]), q[0] * q[1] * a["u_floor"]) for k in ("battery box", "treated greywater", "waste tank") for q in (size(BOX[k]),)}
    return dict(ua=ua, ua_garden=uag, ua_wheel_covers=cover, ua_power_bay=bay, ua_door=door, vol=vol, garden_m3=GARDEN_M3, wall=wall, roof=roof, floor=floor, glass=gl + SKY_M2, sky=SKY_M2, L=L, W=W, H=H, under=under)


def frost_w(t_out, a=A):
    """Heaters for the battery and the two tanks under the floor, W. Follows the day's average: the contents are heavy. Heat also comes down from the room."""
    t = pd.Series(np.asarray(t_out)).rolling(24, min_periods=1).mean().values; u = geometry(a)["under"]; out = 0.0
    for k, (ua, top) in u.items():
        hold, own = (a["battery_hold"], a["battery_own_w"]) if k == "battery box" else (a["tank_hold"], 0.0); out = out + np.maximum(0, ua * (hold - t) - top * (21 - hold) - own)
    return out


_wx = {}
def weather(site, a=A):
    if site in _wx: return _wx[site].copy()
    lat, lon = SITES[site]; d = pd.read_csv(ROOT / "_scratch/weather" / f"{site}.csv", index_col=0); d.index = pd.DatetimeIndex(pd.to_datetime(d.index, utc=True))
    d = d.interpolate(limit_direction="both"); mid = d.index + pd.Timedelta("30min")
    sp = pvlib.solarposition.get_solarposition(mid, lat, lon); sp.index = d.index
    f = lambda tilt, az: pvlib.irradiance.get_total_irradiance(tilt, az, sp.apparent_zenith, sp.azimuth, d.dni, d.ghi, d.dhi, albedo=0.2, model="isotropic").poa_global.fillna(0).clip(lower=0).values
    d["south"], d["east"], d["north"], d["tilt50"], d["flat"] = f(90, 180), f(90, 90), f(90, 0), f(50, 180), f(0, 180)
    loc = d.index + pd.Timedelta(hours=round(lon / 15)); d["day"] = loc.normalize().tz_localize(None); d["hour"] = loc.hour; d["month"] = loc.month; d["year"] = loc.year
    pw = d.relative_humidity / 100 * 611.2 * np.exp(17.62 * d.temp_air / (243.12 + d.temp_air)); d["wo"] = 0.622 * pw / (d.pressure - pw)
    _wx[site] = d; return d.copy()


LIGHT = {"layout": ("layout_crop_light.csv", K.CHOSEN), "first": ("crop_light.csv", "A block of vines")}
def crop_sun(site, a=A):
    f, name = LIGHT[a["crop_light"]]; D = pd.read_csv(ROOT / "sim/daylight" / f)
    D = D[(D.site == site) & (D.layout == name) & (D.shades == "managed shades")].set_index("month"); assert len(D) == 12; return D.vines_mol, D.trays_mol


def forcing(site, plan="full", a=A):
    """Hourly sun, lamps, plant vapor and household moisture. plan: one name, or a dict month -> name."""
    d = weather(site, a); sh = np.where((d.temp_air > a["shade_t"]) & (d.south > a["shade_sun"]), a["shade_pass"], 1.0)
    k = val("sun", "shgc_south") * a["glass_angle_dirt"]; s, sky = d.south * sh * k * glass("south"), d.flat * sh * k * SKY_M2
    d["sun_garden"] = s * glass("south", True) / glass("south") * a["stay_window"] + sky * a["stay_sky"]; d["sun_room"] = s + sky - d.sun_garden + k * (d.east * glass("rear") + d.north * glass("far"))   # truck end to the west, rear window to the east
    v, t = crop_sun(site, a); names = d.month.map(lambda m: plan if isinstance(plan, str) else plan[m])
    q = np.array([PLAN[n] for n in names]); d["plan"] = names; planted = np.minimum(1, q / np.array(PLAN["full"]))
    share = lambda x: x / d.assign(x=x).groupby([d.year, d.month]).x.transform("mean").clip(lower=1e-9) / 24    # month mean mol/day -> mol/h, follows the sun
    m2 = (zone("sun_wall")[0], zone("root_trays")[0])
    sv, st = share(d.south * sh) * d.month.map(v) * m2[0] * planted[:, 0], share(d.flat * sh) * d.month.map(t) * m2[1] * planted[:, 1]
    day = lambda x: pd.Series(np.asarray(x), index=d.index).groupby(d.day.values).transform("sum")
    lamp = np.maximum(0, q[:, 0] - day(sv)) + np.maximum(0, q[:, 1] - day(st)) + q[:, 2]                         # mol/day still owed
    on = (d.hour >= a["lamp_on"]) & (d.hour < a["lamp_off"]); hrs = day(on.astype(float)).clip(lower=1); lm = lamp * on / hrs
    d["lamp"] = lm / MOLKWH * 1000; mol = sv + st + lm; d["mol"] = mol
    n24 = day(np.ones(len(d))); d["vapor_kg"] = a["vapor_l_mol"] * ((1 - a["night_vapor"]) * mol + a["night_vapor"] * day(mol) / n24)
    sc = val("moisture", "shower_cooking"); pulse = np.select([d.hour == 7, d.hour == 18, d.hour == 21], [0.25, 0.5, 0.25], 0.0)
    d["src"] = val("moisture", "people") / 24 + sc * pulse; return d


def simulate(site, plan="full", opt="F sealed, plain dehumidifier when cool, mini-split when warm", a=A, dt=300.0, d=None, winter_base=False, base_w=None):
    d = forcing(site, plan, a) if d is None else d; g = geometry(a); o = OPT[opt]
    e = P["energy_full"]; base = sum(x["value"] for k, x in e.items() if k not in CLIMATE_LINES) * 1000 / 24
    if winter_base: base = sum(x["value"] for k, x in P["energy_winter"].items() if k not in CLIMATE_LINES) * 1000 / 24
    if base_w is not None: base = base_w
    lf = val("energy_common", "loss_fraction")
    arr = np.array([g["ua"], g["vol"], val("air", "fresh_air"), val("air", "leakage"), a["ervs"], a["erv_moist"], a["garden_rh"], a["garden_leak_l_s"], a["garden_wall_w_k"], a["garden_max_t"],
        a["people_heat_w"], a["base_heat_share"], a["loss_heat_share"], a["c_room"], a["c_mass"], a["h_mass"], a["c_garden"], a["moisture_buffer"], a["window_flow_l_s"], a["hp_evap_w"], a["hp_eta_out"],
        a["hp_eta_in"], a["hp_heat_w"], a["coil_c"], a["recup"], a["cold_air_kg_s"], a["cold_eff"], a["cold_recup"], a["cold_garden_kg_s"], a["cold_fan_w"], a["dehum_w"], a["garden_vent_l_s"], lf, a["room_rh_set"], a["coil_fan_w"], a["hot_derate"], g["ua_garden"], a["garden_heat_w"], a["heat_cold_loss"], a["heat_set"]])
    c = lambda s: np.ascontiguousarray(d[s].values, dtype=float)
    r = run(c("temp_air"), c("wo"), c("pressure"), c("sun_room"), c("sun_garden"), c("lamp"), c("vapor_kg"), c("src"), base, tuple(arr), (o["vent"], o["split"], o["cold"], o["erv"]), dt)
    r = pd.DataFrame(r, columns=COLS, index=d.index)
    for k in ("month", "year", "day", "hour", "temp_air", "wo", "lamp", "flat", "tilt50", "pressure", "plan"): r[k] = d[k].values
    r["base_w"] = base; r["frost_w"] = frost_w(d.temp_air, a); r["total_w"] = r.base_w + r.lamp + r.dry_w + r.cool_w + r.heat_w + r.fan_w + r.loss_w + r.frost_w * (1 + lf)
    return r


ROOF_KW = json.load(open(ROOT / "sim/roof/roof_results.json"))["foldouts"]["F1 loose panels on ground frames, sun side"]["kw"]
PV = pd.read_csv(ROOT / "sim/roof/roof_monthly.csv"); PV = PV[PV.layout_r.str.startswith("R1")].set_index(["site", "month"]).roof_kwh
HOUSE_WATER = sum(val("water", k) for k in ("shower", "sinks", "drinking", "toilet", "cleaning")); HARVEST_WATER, RINSE = 0.7, 1.0   # L/day in food, dosing machine rinse: ASSUMED


def monthly(r, site):
    g = r.groupby("month"); days = g.size() / 24; s = lambda c: g[c].sum() / days; kwh = lambda c: s(c) / 1000
    inband = ((r.rh_room >= .40) & (r.rh_room <= .60)).groupby(r.month).mean() * 100
    m = pd.DataFrame(dict(t_out=g.temp_air.mean(), plant_vapor_l=s("vapor"), caught_l=s("cond_garden") + s("cond_room"), caught_garden_l=s("cond_garden"), vented_garden_l=s("lost_garden"), plants_stopped_l=s("plants_stopped"),
        lamps_kwh=kwh("lamp"), dry_kwh=kwh("dry_w"), cool_kwh=kwh("cool_w"), heat_kwh=kwh("heat_w"), fan_kwh=kwh("fan_w"), frost_kwh=kwh("frost_w"), total_kwh=kwh("total_w"), room_rh_ok_pct=inband,
        rh_over60_pct=(r.rh_room > .60).groupby(r.month).mean() * 100, rh_under40_pct=(r.rh_room < .40).groupby(r.month).mean() * 100, garden_over80_pct=(r.rh_garden > .80).groupby(r.month).mean() * 100,
        over26_pct=(r.t_room > 26).groupby(r.month).mean() * 100, under19_pct=(r.t_room < 19).groupby(r.month).mean() * 100, garden_over28_pct=(r.t_garden > 28).groupby(r.month).mean() * 100, garden_peak_c=g.t_garden.max()))
    m["solar_kwh"] = [PV[site, k] + val("power", "solar_efficiency") * ROOF_KW * kwh("tilt50")[k] for k in m.index]
    m["short_kwh"] = m.total_kwh - m.solar_kwh
    m["plant_fill_l"] = (m.plant_vapor_l + HARVEST_WATER - m.caught_l).clip(lower=0); m["spare_caught_l"] = (m.caught_l - m.plant_vapor_l - HARVEST_WATER).clip(lower=0)
    m["fresh_l"] = HOUSE_WATER + RINSE + m.plant_fill_l; m["days_on_200l"] = val("water", "tank_fresh") / m.fresh_l
    return m
