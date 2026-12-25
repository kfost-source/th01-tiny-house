# SPDX-License-Identifier: GPL-3.0-or-later
"""The two-zone heat and moisture model of sim/moisture/house.py, one time step at a time.

That model decides for itself when to heat, cool and dry. Here the real control code decides, so the same source is patched in memory: it starts from a given state,
does one step, and uses only the machines that are switched on. Every line that is swapped must be found exactly once, so a change in the original is noticed at once."""
import re
import numpy as np
import sources as S  # noqa: F401
import ground as G
import house as H
import unit_lost as U

SWAPS = (
    ("uag, gheat, cold_loss, hset) = a", "uag, gheat, cold_loss, hset, cset, qroom, qlimit, qdry, qburn, tr0, tm0, tg0, wr0) = a"),
    ("N = int(3600 / dt); out = np.zeros((n, 26))", "N = 1; out = np.zeros((n, 26))"),
    ("tr, tm, tg = 21.0, 21.0, 22.0; wr = wrh(21.0, 0.5, Pa[0])", "tr, tm, tg, wr = tr0, tm0, tg0, wr0"),
    ("e_dry = 0.0; e_cool = 0.0; e_heat = 0.0; e_fan = 0.0; qev = 0.0", "e_dry = 0.0; e_cool = 0.0; e_heat = 0.0; e_fan = 0.0; qev = 0.0; e_b = 0.0; q_r = 0.0; e_gd = 0.0"),
    ("qcool = clip(tr - 25.0, 0.0, 1.0) * qmax", "qcool = clip(tr - cset, 0.0, 1.0) * qroom"),                       # room unit, only when it is on
    ("s = min(1.0, max(0.0, qmax - qev) / q)", "s = min(1.0, qlimit / q); q_r = s * q"),                              # the room's own machine: unit, or dehumidifier
    ("s = min(1.0, qmax / q)", "s = min(1.0, qdry / q)"),                                                            # drying the garden
    U.BOTH[2],                                                                                                       # the garden unit may give all it has to the garden
    ("e_dry += w_; qr += f_r * s * q * (1 + 1 / copi); qg += f_g * s * q * (1 + 1 / copi); left -= s * left", "e_dry += w_; e_gd += w_; qr += f_r * s * q * (1 + 1 / copi); qg += f_g * s * q * (1 + 1 / copi); left -= s * left"),      # drying the garden
    ("if q > 0: qev += q; qg -= q; e_cool += q / copo", "if q > 0: qev += q; qg -= q; e_cool += q / copo; e_b += q / copo"),
    (U.QHEAT, "* qheat"), ("q = clip(18.5 - tg, 0.0, 1.0) * min(gheat, qheat); qg += q; e_heat += q / clip(0.40 * 318.0 / (45.0 - to + 8.0), 1.3, 4.5)", "q = clip(18.5 - tg, 0.0, 1.0) * gheat; q_ = q / clip(0.40 * 318.0 / (45.0 - to + 8.0), 1.3, 4.5); qg += q; e_heat += q_; e_b += q_"),
    ("            # heating from outdoors\n", "            qr += qburn\n"),
    ("            b = out[h]; k = dt / 3600\n", "            b = out[h]; k = 1.0\n"),                                      # means of this step, not shares of an hour
)
_end = "\n    return out\n"


def compile_step():
    body = U.body; assert body.rstrip().endswith("return out")
    for a, b in SWAPS: assert body.count(a) == 1, f"the house model has changed, look at: {a}"; body = body.replace(a, b)
    body = body.rstrip()[:-len("return out")] + "return out, tr, tm, tg, wr, e_b, e_gd\n"; ns = dict(vars(H)); exec(body, ns); return ns["run"]


ORDER = [x.strip() for x in re.search(r"\((ua, vol.*?)\) = a", U.body, re.S).group(1).replace("\n", " ").split(",")]
FIXED = dict(leakach=H.val("air", "leakage"), ervm=H.A["erv_moist"], grh=H.A["garden_rh"], gleak=H.A["garden_leak_l_s"], gwall=H.A["garden_wall_w_k"], gmaxt=H.A["garden_max_t"], bshare=H.A["base_heat_share"], lshare=H.A["loss_heat_share"], cr=H.A["c_room"], cm=H.A["c_mass"], hm=H.A["h_mass"], cg=H.A["c_garden"],
             buf=H.A["moisture_buffer"], eo=H.A["hp_eta_out"], ei=H.A["hp_eta_in"], tcoil=H.A["coil_c"], rec=H.A["recup"], mo=H.A["cold_air_kg_s"], ceff=H.A["cold_eff"], crec=H.A["cold_recup"], mg=H.A["cold_garden_kg_s"], cfan=H.A["cold_fan_w"], dpow=H.A["dehum_w"], lf=H.val("energy_common", "loss_fraction"), rset=H.A["room_rh_set"],
             cofan=H.A["coil_fan_w"], derate=H.A["hot_derate"], cold_loss=0.0)
_one = np.zeros(1)


def step(run, dt, state, wx, use, body):
    """One step. state: room, mass and garden temperature and room humidity ratio. wx: weather, sun, lamps, vapour. use: what the machines and people do. Returns state and means of the step."""
    v = FIXED | dict(ua=body["ua"], uag=body["ua_garden"], vol=body["vol"]) | use
    a = tuple(float(v[k]) for k in ORDER) + tuple(float(v[k]) for k in ("cset", "qroom", "qlimit", "qdry", "qburn")) + tuple(state)
    x = lambda k: np.array([float(wx[k])]); out, tr, tm, tg, wr, e_b, e_gd = run(x("to"), x("wo"), x("p"), x("sun_room"), x("sun_garden"), x("lamp"), x("vapor"), x("src"), float(wx["base"]), a, (3, 2, 0, 1), float(dt))
    r = dict(zip(H.COLS, out[0].tolist())); r["garden_side_w"] = e_b; r["garden_dry_w"] = e_gd; return (tr, tm, tg, wr), r


def make_body(b):
    """Heat loss, volumes and glass of one body, with the formulas of the house model. Changes the house model in this process."""
    H.P["shell"]["body_length"]["value"] = b["outer_length_mm"]; H.K.L = b["inner_length_mm"]; g = b["glass_m2"]
    H.glass = lambda face, garden=None: g["garden"] if garden else g[face]
    r = H.geometry(); up = b.get("raised")
    if up:
        L, W, Z = up["length_m"], up["width_m"], up["height_m"]; A = H.A
        r["ua"] += L * W * (A["u_floor"] + A["u_roof"]) + 2 * L * Z * A["u_wall"]; r["vol"] += L * W * Z      # its front wall replaces the piece of lower front wall that is open to the rooms
    r["under"]["battery box"] = (S.I["box"]["out_w_k"], S.I["box"]["rooms_w_k"])
    return r


def sun_and_plants(site, plan, a):
    """Hourly sun behind open glass, and the light the plants get from the sun and are owed by the lamps."""
    open_ = H.forcing(site, plan, H.A | dict(shade_pass=1.0)); d = H.forcing(site, plan); w = H.weather(site)
    d["shade"] = np.where((w.temp_air > H.A["shade_t"]) & (w.south > H.A["shade_sun"]), H.A["shade_pass"], 1.0)
    d["g_room"], d["g_garden"] = open_.sun_room, open_.sun_garden; d["other"] = H.val("sun", "shgc_south") * H.A["glass_angle_dirt"] * (w.east * H.glass("rear") + w.north * H.glass("far"))     # other glass has no inside shade
    d["sun_mol"] = d.mol - d.lamp * H.MOLKWH / 1000; d["dry_day"], d["dry_hour"] = dry_ground(site); return d


_true = {}; _dry = {}      # _dry: hours in which the ground panels may be used, by site
def dry_ground(site):
    """Hours with usable ground panels, from the measured weather, whatever weather_as() put in front of it."""
    if site not in _dry: w = _true[site][0] if site in _true else H.weather(site); _dry[site] = tuple(G.usable(w, how) for how in ("day", "hour"))
    return _dry[site]
def weather_as(site, turn=0, clear=None, hold=None):
    """Puts one weather frame in front of the house model. turn: degrees clockwise that the garden glass is turned away from south, the panels on the ground stay south.
    clear: latitude of a cloudless year instead of the measured sun. hold: (temperature, relative humidity) outdoors, the same all year."""
    if site not in _true: _true[site] = H.weather(site).copy(), H.crop_sun
    d, plants = _true[site][0].copy(), _true[site][1]; base = d.south.copy(); lat, lon = H.SITES[site]; mid = d.index + H.pd.Timedelta("30min")
    if clear is not None or turn:
        P = H.pvlib; at = clear if clear is not None else lat; sp = P.solarposition.get_solarposition(mid, at, lon); sp.index = d.index
        if clear is not None:
            am = P.atmosphere.get_absolute_airmass(P.atmosphere.get_relative_airmass(sp.apparent_zenith)); sky = P.clearsky.ineichen(sp.apparent_zenith, am, 3.0)      # Linke turbidity 3, a clear day, ASSUMED
            for c in ("ghi", "dni", "dhi"): d[c] = sky[c].fillna(0).values
        f = lambda tilt, az: P.irradiance.get_total_irradiance(tilt, az % 360, sp.apparent_zenith, sp.azimuth, d.dni, d.ghi, d.dhi, albedo=0.2, model="isotropic").poa_global.fillna(0).clip(lower=0).values
        d["south"], d["east"], d["north"], d["tilt50"], d["flat"] = f(90, 180 + turn), f(90, 90 + turn), f(90, turn), f(50, 180), f(0, 180)
    if hold:
        d["temp_air"] = hold[0]; d["relative_humidity"] = 100 * hold[1]; e = hold[1] * 611.2 * np.exp(17.62 * hold[0] / (243.12 + hold[0])); d["wo"] = 0.622 * e / (d.pressure - e)
    H._wx[site] = d; share = (d.south.groupby(d.month).sum() / base.groupby(d.month).sum())      # daylight on the vines follows the sun on their window; the skylight does not care

    def crop(s, a=H.A):
        v, t = plants(s, a); return (v * share, t) if s == site else (v, t)
    H.crop_sun = crop if (turn or clear is not None) else plants
