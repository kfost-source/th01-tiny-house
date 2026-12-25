# SPDX-License-Identifier: GPL-3.0-or-later
"""Heat, damp and water in the shorter gooseneck, floor plan 5, with the windows of DEC-049 and the garden closed up to the ceiling. python sim/moisture/short_house.py   (about 1 minute; needs _scratch/weather)
The house model of DEC-007 (house.py) with another body. New here: no climate unit in the closed garden, both hang in the rooms; the two plant shelves stand OUTSIDE the closed garden, so their lamps and
their vapour go straight into the rooms. The garden trades air with the rooms through its slot and floor gap, and through a fan if there is one. SIMULATED from ASSUMED inputs, nothing measured."""
import multiprocessing
import numpy as np, pandas as pd
import house as H
import unit_lost as U

A = H.A | dict(moisture_buffer=4.0, room_rh_set=.44, hp_evap_w=4600.0, hp_heat_w=3800.0, garden_max_t=99.0)      # storage: middle case of wall_storage.py; drying starts at 44%; both units, 12% weaker than the sheet
# m2, whole-window U and share of sun let in: sim/windows/results.md on gate2/wind-on-glass (CALCULATED there); skylight as in th01.yaml, size of floor plan 5
WIN = dict(garden=(1.435 * 1.5, .78, .48), bath=(.66 * 1.16, 1.10, .41), bed_sun=(.95 * .8, 1.09, .41), bed_far=(.95 * .8, 1.09, .41), rear=(.76 * 1.93, 1.02, .44), sky=(1.824 * .941, H.val("sun", "u_window"), .50))
END = 3.170                                       # m: rear end of the closed garden, moved forward with the dosing machine (coordinator, 2026-12-25)
SKY_OVER = .78 * (END - 1.714) / 1.824             # share of the skylight over the garden: garden-front.md, cut at the new end
WINDOW_IN = 1.0                                    # frozen plan 5: the garden window ends at x 3,100, before the garden's end
L, W, Zf, IL, IW, IH = 4.95, 2.42, 2.7, 4.676, 2.146, 2.44      # m; outside, inside
UP = (2.65, 2.146, 1.291)                         # raised part, inside
U_UP = .51                                        # W/m2K, its floor: 65 mm PVC foam (shell, 2026-12-25), bed_floor.py 0.48 to 0.49, edges on top ASSUMED
GARDEN = (END - 1.562, .804, 2.44)                # closed garden, 3.15 m3
BAY, DOOR = (1.182, .61, 1.08), .906 * 2.05
TANKS = ((.66, 1.223, .15), (.64, 1.38, .24))     # the two dirty tanks under the floor. The battery hangs in an open frame outdoors: no heat from the house
AREA = dict(vines=1.56 * (END - 2.14) / 1.48, leaves=.40, trays=1.00 * (END - 1.64) / 1.98, shelf=1.34, shoots=.50)                          # garden/next-food-run.md; vines and trays end 40 mm before the new end
MOL = dict(vines=20., leaves=14., trays=25., shelf=14., shoots=10.)                              # mol/m2 and day, as in th01.yaml
SUN = {"Denver": (7.805, 6.762), "Seattle": (6.637, 5.409)}                                      # year's mean daylight on vines and trays, floor plan 5: interior/short/daylight.csv on gate2/interior-short (f9ed123d). Panels above the front not in it


def body(a=A):
    ug = sum(m * u for m, u, _ in WIN.values()); gl = sum(m for k, (m, _, _) in WIN.items() if k != "sky"); sky = WIN["sky"][0]
    wall = 2 * (L + W) * Zf - gl - DOOR + 2 * UP[0] * UP[2]; roof = L * W - sky + UP[0] * UP[1]; floor = L * W; under_bed = UP[0] * UP[1]
    w = H.K.C["wheel"]; n, d, h = (2 * w["half_length"] + sum(H.K.C["under_floor"]["adjust"])) / 1000, w["inward"] / 1000, w["top"] / 1000
    cover = 2 * ((n * d + n * h + 2 * d * h) * H.foam(a["cover_foam"]) - n * d * a["u_floor"]); x, y, z = BAY; bay = (2 * y * z + x * z + 2 * x * y) * H.foam(a["bay_foam"]) - x * z * a["u_wall"]
    ua = roof * a["u_roof"] + wall * a["u_wall"] + floor * a["u_floor"] + under_bed * U_UP + ug + cover + bay + DOOR * a["u_door"]
    gx, gy, gz = GARDEN; gs = sky * SKY_OVER; g = WIN["garden"]; gw = g[0] * WINDOW_IN; uag = (gx * gz - gw) * a["u_wall"] + gw * g[1] + (gx * gy - gs) * a["u_roof"] + gs * WIN["sky"][1]
    vol = IL * IW * IH - gx * gy * gz - x * y * z + UP[0] * UP[1] * UP[2]
    under = {f"tank {i}": ((q[0] * q[1] + 2 * (q[0] + q[1]) * q[2]) * H.foam(a["box_foam"]), q[0] * q[1] * a["u_floor"]) for i, q in enumerate(TANKS)}
    return dict(ua=ua, ua_garden=uag, vol=vol, garden_m3=gx * gy * gz, glass=gl + sky, under=under)


H.geometry = lambda a=A: body(a)


def sun_mol(site):
    """Monthly daylight on vines and trays: shape of the old plan's table, height of floor plan 5 (mean of Denver's and Seattle's ratio elsewhere)."""
    v, t = H.crop_sun(site); f = {s: tuple(new / float(x.mean()) for new, x in zip(SUN[s], H.crop_sun(s))) for s in SUN}; r = f.get(site) or tuple(np.mean([q[i] for q in f.values()]) for i in (0, 1)); return v * r[0], t * r[1]


def forcing(site, plan="full", steam=.30, lamps=1.0, a=A):
    """plan: full, shelves (only the open shelves grow), none. steam: share of shower and cooking steam that is not caught. lamps: share of the wanted lamp light really given."""
    d = H.weather(site, a); shade = np.where((d.temp_air > a["shade_t"]) & (d.south > a["shade_sun"]), a["shade_pass"], 1.0); q = a["glass_angle_dirt"]; g = {k: m * s * q for k, (m, _, s) in WIN.items()}; sky = d.flat * shade * g["sky"]
    d["sun_garden"] = d.south * shade * g["garden"] * WINDOW_IN * a["stay_window"] + sky * a["stay_sky"] * SKY_OVER / H.SKY_OVER
    d["sun_room"] = d.south * shade * g["garden"] + sky - d.sun_garden + d.south * shade * (g["bath"] + g["bed_sun"]) + d.north * g["bed_far"] + d.east * g["rear"]
    v, t = sun_mol(site); day = lambda x: pd.Series(np.asarray(x), index=d.index).groupby(d.day.values).transform("sum"); on = (d.hour >= a["lamp_on"]) & (d.hour < a["lamp_off"]); hrs = day(on.astype(float)).clip(lower=1)
    share = lambda x: x / d.assign(x=x).groupby([d.year, d.month]).x.transform("mean").clip(lower=1e-9) / 24
    full = plan == "full"; sv = share(d.south * shade) * d.month.map(v) * (AREA["vines"] + AREA["leaves"]) * full; st = share(d.flat * shade) * d.month.map(t) * AREA["trays"] * full
    want = lambda *k: sum(AREA[z] * MOL[z] for z in k); inside = (np.maximum(0, want("vines", "leaves") - day(sv)) + np.maximum(0, want("trays") - day(st))) * full * lamps; out = want("shelf", "shoots") * lamps * (plan != "none")
    lg, lr = inside * on / hrs, out * on / hrs; d["lamp"] = lg / H.MOLKWH * 1000; d["lamp_room"] = lr / H.MOLKWH * 1000; n24 = day(np.ones(len(d)))
    vap = lambda mol: a["vapor_l_mol"] * ((1 - a["night_vapor"]) * mol + a["night_vapor"] * day(mol) / n24); d["vapor_kg"] = vap(sv + st + lg); d["vapor_room"] = vap(lr)
    d["sun_room"] = d.sun_room + d.lamp_room - d.vapor_room / 3600 * H.HFG; pulse = np.select([d.hour == 7, d.hour == 18, d.hour == 21], [.25, .5, .25], 0.0)
    d["src"] = H.val("moisture", "people") / 24 + H.val("moisture", "shower_cooking") * pulse * steam + d.vapor_room; d["plan"] = plan; return d


NO_COIL = ((U.GHEAT, "q = 0.0"), ("if vent > 0 and left > 0 and wo < ws:", "if vent > 0 and left > 0 and wo < ws and to > 2.0:"))                                                                   # nothing heats the garden but lamps, sun and the rooms; damper shut under 2 C outdoors (machines.md)
FREE = "free * dpow * eff"
WAYS = {"both": NO_COIL,                                                                            # drying in the garden first, what is left over in the rooms: two dryers, or one that can draw from either side
        "garden": NO_COIL + ((FREE, "0.0"),),                                                       # one dryer inside the closed garden; the rooms dry only through the garden and while a climate unit cools
        "rooms": NO_COIL + (("cap = dpow * eff; c = min(left, cap)", "cap = dpow * eff; c = 0.0"),)}  # one dryer in the rooms; the garden dries only through the rooms
WAYS["below"] = WAYS["garden"] + (("qg += c * HFG + c / eff; free", "qr += c * HFG + c / eff; free"),)     # dryer in a box under the floor: draws garden air, blows it dried and warm into the rooms; its box loses nothing here (ASSUMED)
# No dryer: one climate unit cools and dries while the other heats. The coil throws all its heat outdoors; it cannot do so when it is colder than COOL_STOP outdoors (ASSUMED; the maker's lowest temperature for cooling was not read)
COOL_STOP = -10.0
WAYS["none"] = NO_COIL + (("if left > 0 and ws > w2 + 5e-4:", "if False:"), ("f_g = clip(22.0 - tg, 0.0, 1.0); f_r = (1 - f_g) * clip(22.0 - tr, 0.0, 1.0)", "f_g = 0.0; f_r = 0.0"), ("mdry = rdry / max(1e-4, wr - w2) if wr > w2 else 0.0", f"mdry = min(rdry / max(1e-4, wr - w2), 0.081 * rho) if wr > w2 and to > {COOL_STOP} else 0.0"))
H.OPT["Ns"] = dict(vent=0, split=2, cold=0, erv=1); ONE_HEATS = dict(hp_heat_w=1900.0)
_run = {}
def simulate(site, air, dryer="both", vent=False, d=None, a=A, dt=150.0, **ch):
    """air: L/s traded between garden and rooms. dryer: a key of WAYS. vent: the garden's damper to outdoors."""
    if dryer not in _run: _run[dryer] = U.patched(*WAYS[dryer])
    H.run = _run[dryer]; d = forcing(site) if d is None else d
    r = H.simulate(site, "full", "Ns" if dryer == "none" else "Bd" if vent else "Bs", a | dict(garden_leak_l_s=air) | (ONE_HEATS if dryer == "none" else {}) | ch, dt=dt, d=d); r["lamp_room"] = d.lamp_room.values; r["total_w"] += r.lamp_room * (1 + H.val("energy_common", "loss_fraction")); r["vapor_room"] = d.vapor_room.values; return r


H.OPT["Bs"] = dict(vent=0, split=0, cold=0, erv=1)


def swap(d_k, gap=.0255, slot=.1145, high=.578):
    """L/s that warmth alone moves in at the floor gap and out at the slot. Half of the gap's 510 cm2 is free (garden-front.md)."""
    return 1000 * .6 * (1 / (1 / gap ** 2 + 1 / slot ** 2)) ** .5 * (2 * 9.81 * high * max(d_k, 0) / 295) ** .5


def row(r, **k):
    r = r.iloc[48:]                               # the first two days are the model settling down
    occ = r.rh_room.between(.4, .6); return k | dict(in_band_pct=100 * occ.mean(), over60_pct=100 * (r.rh_room > .6).mean(), over70_pct=100 * (r.rh_room > .7).mean(), under40_pct=100 * (r.rh_room < .4).mean(), room_over26_pct=100 * (r.t_room > 26).mean(), room_max_c=r.t_max.max(), room_under18_pct=100 * (r.t_room < 18).mean(), room_min_c=r.t_room.min(),
        garden_mean_c=r.t_garden.mean(), garden_over28_pct=100 * (r.t_garden > 28).mean(), garden_over32_pct=100 * (r.t_garden > 32).mean(), garden_max_c=r.t_garden.max(), garden_min_c=r.t_garden.min(), garden_over80_pct=100 * (r.rh_garden > .8).mean(), garden_over90_pct=100 * (r.rh_garden > .9).mean(),
        lamps_kwh=(r.lamp + r.lamp_room).mean() * .024, dry_kwh=r.dry_w.mean() * .024, cool_kwh=r.cool_w.mean() * .024, heat_kwh=r.heat_w.mean() * .024, frost_kwh=r.frost_w.mean() * .024, total_kwh=r.total_w.mean() * .024, plant_water_l=(r.vapor + r.vapor_room).mean() * 24, caught_l=(r.cond_garden + r.cond_room).mean() * 24)


B = ("full", 30, "both", True, 1.0)
CASES = [("full", a, "both", v, 1.0, {}) for v in (False, True) for a in (10, 30, 50, 110)] + [("full", 30, w, True, 1.0, {}) for w in ("garden", "rooms")] + [("full", 30, "rooms", False, 1.0, {}), ("full", 30, "both", True, .6, {})]
CASES += [(*B, dict(moisture_buffer=3.0)), (*B, dict(moisture_buffer=6.0)), (*B, dict(room_rh_set=.47)), (*B, dict(dt=75.0)), ("full", 30, "none", False, 1.0, {}), ("full", 50, "none", False, 1.0, {}), ("full", 30, "none", False, .6, {}), ("full", 30, "none", False, 1.0, dict(moisture_buffer=3.0)), ("full", 30, "both", False, 1.0, dict(dehum_w=300.0)), ("full", 30, "rooms", False, 1.0, dict(dehum_w=300.0)), *[("full", q, "garden", False, 1.0, dict(garden_rh=rh, dehum_w=w)) for q, rh, w in ((50, .45, 470.0), (80, .45, 470.0), (80, .47, 470.0), (80, .50, 470.0), (110, .50, 470.0), (80, .45, 300.0), (110, .50, 300.0))], *[("full", q, "below", False, 1.0, dict(garden_rh=rh, dehum_w=w)) for q, rh, w in ((60, .50, 480.0), (90, .50, 480.0), (60, .47, 480.0), (90, .47, 480.0), (60, .47, 300.0))], ("full", 2.5, "both", False, 1.0, {}), ("shelves", 10, "rooms", False, 1.0, {}), ("none", 10, "rooms", False, 1.0, {})]
def one(s):
    F = {}; out = []
    for p, air, dry, vent, l, ch in CASES:
        if (p, l) not in F: F[p, l] = forcing(s, p, lamps=l)
        out.append(row(simulate(s, air, dry, vent, F[p, l], **ch), site=s, plan=p, air_l_s=air, dryer=dry, damper=vent, lamps=l, other=" ".join(f"{k} {v}" for k, v in ch.items()) or "-"))
    return out


if __name__ == "__main__":
    pd.set_option("display.width", 260, "display.max_columns", 50, "display.max_rows", 400); b = body(); print({k: v if isinstance(v, dict) else round(v, 2) for k, v in b.items()}); print("warmth alone, L/s through gap and slot at 1, 3, 6, 10 K:", [round(swap(k), 1) for k in (1, 3, 6, 10)])
    with multiprocessing.get_context("spawn").Pool() as pool: rows = sum(pool.map(one, H.SITES), [])
    T = pd.DataFrame(rows).round(2); T.to_csv(H.HERE / "short_house.csv", index=False, lineterminator="\n")
    for c in ("in_band_pct", "over60_pct", "over70_pct", "under40_pct", "garden_max_c", "garden_over28_pct", "garden_min_c", "garden_over90_pct", "room_max_c", "room_min_c", "total_kwh", "dry_kwh", "cool_kwh", "heat_kwh", "plant_water_l", "caught_l"): print(c); print(T.pivot_table(index=["plan", "air_l_s", "dryer", "damper", "lamps", "other"], columns="site", values=c).round(1).to_string())
