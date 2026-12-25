# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Gate 1 job 1c: how do panels, skylight, Starlink, vents and hatch share the roof? (gaps C-02 and C-16)

Run:  python sim/roof/roof_plan.py     (after sim/daylight/daylight.py, whose crop light it uses)
Real module sizes, placed one by one and checked for overlap. Energy from NASA POWER weather, 2023 to 2025. CALCULATED.
Roof axes: x from the front, y from the sun side. Millimeters.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd, pvlib

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "params"))
from check_params import load_bumper_pull as load  # noqa: E402
P = load(); RL = P["shell"]["body_length"]["value"]
RW = float(sys.argv[sys.argv.index("--width") + 1]) if "--width" in sys.argv else 2420.0     # outside width, mm, owner choice DEC-004
SUF = "" if RW == 2420 else f"_{RW:.0f}"
EDGE, GAP = 30, 10
# SOURCED from maker datasheets opened 2026-12-24
MOD = {"light": dict(name="Sunman SMF430F-12X12UW, frameless", l=2054, w=1093, watt=430, kg=7.3, load_pa=2400),
       "glass": dict(name="Trina NEG9R.28, 440 W, dual glass", l=1762, w=1134, watt=440, kg=21.1, load_pa=4000)}
DISH = (384, 306)                             # Starlink V5, SOURCED
FAN, HATCH = (450, 450), (0, 0)               # vent fan ASSUMED; the escape route is a window, not the roof
RACK = {"light": 3.0, "glass": 2.5}           # kg/m2 for bonded edge strips or rails, ASSUMED
CURB = 55                                     # skylight frame each side, ASSUMED
EFF = P["power"]["solar_efficiency"]["value"]; MOLKWH = P["garden"]["led_efficacy"]["value"] * P["garden"]["led_on_canopy"]["value"] * 3.6
Z = P["garden"]["zones"]


def grid(kind, cols, rows, x0=EDGE, y0=EDGE, skip=()):
    m = MOD[kind]; return [(kind, x0 + i * (m["l"] + GAP), y0 + j * (m["w"] + GAP), m["l"], m["w"]) for i in range(cols) for j in range(rows) if (i, j) not in skip]


def sky(x, y, gl, gw): return ("skylight", x, y, gl + 2 * CURB, gw + 2 * CURB)


g, lt = MOD["glass"], MOD["light"]
xe = EDGE + 3 * (g["l"] + GAP)                 # where the turned glass module starts
xl = EDGE + 3 * (lt["l"] + GAP)                # free end strip with light modules
LAYOUTS = {
    "R1 light panels, 2 m2 skylight": grid("light", 3, 2, skip={(1, 1)}) + [sky(EDGE + lt["l"] + GAP, EDGE + lt["w"] + GAP, 1930, 1036),
        ("fan", xl, 1900, 440, 450), ("dish", xl + 20, 100, 384, 306)],
    "R2 glass panels, 2 m2 skylight": grid("glass", 3, 2, skip={(1, 1)}) + [("glass", xe, EDGE, g["w"], g["l"]), sky(EDGE + g["l"] + GAP, EDGE + g["w"] + GAP, 1650, min(1212, RW - 2 * EDGE - g["w"] - GAP - 2 * CURB)),
        ("fan", xe, 1830, 450, 450), ("dish", xe + 500, 1830, 384, 306)],
    "R5 light panels, no skylight": grid("light", 3, 2) + [("fan", xl, 1770, 440, 450), ("dish", xl + 20, 100, 384, 306)],
    "R4 glass panels, no skylight": grid("glass", 3, 2) + [("glass", xe, EDGE, g["w"], g["l"]), ("fan", xe, 1830, 450, 450), ("dish", xe + 500, 1830, 384, 306)],
}
# R6 lays the light panels across the roof, which leaves a strip along the far edge for glass, fan and dish
yS = EDGE + lt["l"] + GAP; hS = RW - EDGE - yS; END_ROOM = RW >= 2540
LAYOUTS["R6 light panels crosswise, strip skylight"] = [("light", EDGE + i * (lt["w"] + GAP), EDGE, lt["w"], lt["l"]) for i in range(6)] + [("skylight", EDGE, yS, 5270, hS)] + \
    ([("fan", 5320, yS, 400, 400), ("dish", 5740, yS + 20, 384, 306)] if END_ROOM else [])    # narrower body: fan and dish must move to a wall
A_, M_, NS_ = "A block of vines", "managed shades", "managed shades, no skylight"
LIGHT_CASE = {"R1": (A_, M_), "R2": (A_, M_), "R4": (A_, NS_), "R5": (A_, NS_), "R6": ("C block of vines, roof strip", M_)}


def check(rects):
    for r in rects:
        assert r[1] >= EDGE - 1e-6 and r[2] >= EDGE - 1e-6 and r[1] + r[3] <= RL - EDGE + 1e-6 and r[2] + r[4] <= RW - EDGE + 1e-6, ("off the roof", r)
    for i, a in enumerate(rects):
        for b in rects[i + 1:]:
            assert a[1] + a[3] <= b[1] + 1e-6 or b[1] + b[3] <= a[1] + 1e-6 or a[2] + a[4] <= b[2] + 1e-6 or b[2] + b[4] <= a[2] + 1e-6, ("overlap", a, b)


SITES = {"Denver": (39.74, -104.99), "Minneapolis": (44.98, -93.27), "Seattle": (47.61, -122.33), "Phoenix": (33.45, -112.07), "Atlanta": (33.75, -84.39)}


def sun():
    out = []
    for s, (lat, lon) in SITES.items():
        d = pd.read_csv(ROOT / "_scratch/weather" / f"{s}.csv", index_col=0); d.index = pd.DatetimeIndex(pd.to_datetime(d.index, utc=True)); d = d.dropna()
        sp = pvlib.solarposition.get_solarposition(d.index + pd.Timedelta("30min"), lat, lon); sp.index = d.index
        poa = lambda tilt: pvlib.irradiance.get_total_irradiance(tilt, 180, sp.apparent_zenith, sp.azimuth, d.dni, d.ghi, d.dhi, albedo=.2, model="isotropic").poa_global.fillna(0) / 1000
        m = (d.index + pd.Timedelta(hours=round(lon / 15))).month; n = pd.Series(1, d.index).groupby(m).sum() / 24
        for k in range(1, 13): out.append(dict(site=s, month=k, t=d.temp_air[m == k].mean(), **{f"tilt{a}": poa(a)[m == k].sum() / n[k] for a in (0, 20, 50)}))
    return pd.DataFrame(out)


def main():
    S = sun(); C = pd.read_csv(ROOT / "sim/daylight" / f"crop_light{SUF}.csv"); rows, mon = [], []
    for name, rects in LAYOUTS.items():
        check(rects); mods = [r for r in rects if r[0] in MOD]; k = mods[0][0]; area = sum(r[3] * r[4] for r in mods) / 1e6
        kw = len(mods) * MOD[k]["watt"] / 1000; kg = len(mods) * MOD[k]["kg"] + RACK[k] * area
        sk = [r for r in rects if r[0] == "skylight"]; ga = sum((r[3] - 2 * CURB) * (r[4] - 2 * CURB) for r in sk) / 1e6
        if name[:2] == "R6": ga = 5.1 * (min(RW / 1000 - 0.185, RW / 1000 - 0.225) - 2.049)      # only the part of the glass inside the wall line, as simulated
        case, sh = LIGHT_CASE[name[:2]]; q = C[(C.layout == case) & (C.shades == sh)].merge(S, on=["site", "month"])
        lamp = lambda col, z: np.maximum(0, Z[z]["light"]["value"] - q[col]) * Z[z]["area"]["value"]
        q["lamps"] = (lamp("vines_mol", "sun_wall") + lamp("trays_mol", "root_trays") + sum(Z[z]["area"]["value"] * Z[z]["light"]["value"] for z in ("shelves", "microgreens"))) / MOLKWH
        q["roof_kwh"] = EFF * kw * q.tilt0
        q["extra_heat_kwh"] = ga * (0.9 - 0.3) * np.maximum(0, 21 - q.t) * 24 / 1000 / 2.5
        q["net"] = q.roof_kwh - q.lamps - q.extra_heat_kwh; q["layout_r"] = name; mon.append(q)
        w = q[q.month.isin([12, 1, 2])]
        rows.append(dict(layout=name, modules=len(mods), roof_kw=kw, total_kw_with_8=kw + 8 * .43, solar_kg_with_8=round(kg + 130), panel_kg=round(kg, 1), skylight_m2=round(ga, 2), roof_kwh_year_avg=q.roof_kwh.mean(), lamps_kwh_year_avg=q.lamps.mean(),
            net_year_avg=q.net.mean(), net_winter=w.net.mean(), net_worst_month=q.groupby(["site", "month"]).net.mean().min()))
    R = pd.DataFrame(rows).round(2); R.to_csv(HERE / f"roof_layouts{SUF}.csv", index=False); print(R.to_string(index=False))
    pd.concat(mon)[["layout_r", "site", "month", "roof_kwh", "lamps", "extra_heat_kwh", "net"]].round(2).to_csv(HERE / f"roof_monthly{SUF}.csv", index=False)

    # ---- fold-out panels: three ways to reach about 7 kW ----
    q45 = 0.613 * 45**2; grav = 9.81
    house_kg, half = 4400, 1.2                 # parked mass from Gate 0, half the jack spacing (ASSUMED)
    side = RL / 1000 * 3.3; cf, arm = 1.3, 0.6 + 3.3 / 2     # wall height with floor, wind force coefficient, height of its center: ASSUMED
    v_tip = np.sqrt(house_kg * grav * half / (0.613 * cf * side * arm))
    empty, lift = 3660, 0.7                    # dry mass from the brief, roof uplift coefficient ASSUMED
    v_low = np.sqrt(empty * grav * half / (0.613 * (cf * side * arm + lift * RL * RW / 1e6 * half)))
    F = {}
    for n, cnt, tilt, setup, height in (("F1 loose panels on ground frames, sun side", 8, 50, 20, 0.8), ("F2 far-edge roof wing, tilted to the sun", 6, 50, 5, 4.2), ("F3 sun-side awning, flat", 3, 0, 3, 3.3)):
        a = cnt * lt["l"] * lt["w"] / 1e6; stiff = 4.0                      # kg/m2 of honeycomb backing and hinges, ASSUMED
        e = S[f"tilt{tilt}"] * EFF * cnt * lt["watt"] / 1000
        f20 = 0.613 * 20**2 * 1.4 * a
        F[n] = dict(modules=cnt, kw=cnt * .43, area_m2=round(a, 1), kg=round(cnt * lt["kg"] + stiff * a), kwh_year=round(e.mean(), 1), kwh_winter=round(e[S.month.isin([12, 1, 2])].mean(), 1),
            setup_min=setup, wind_force_20ms_kN=round(f20 / 1000, 1), wind_force_45ms_kN=round(f20 / 1000 * (45 / 20)**2, 1),
            house_tips_with_panels_ms=None if n[:2] == "F1" else round(float(np.sqrt(empty * grav * half / (0.613 * (cf * side * arm + lift * RL * RW / 1e6 * half + 1.4 * a * height)))), 1),
            ballast_kg_for_20ms=round(f20 / grav * (np.sin(np.radians(50)) / 0.5 + np.cos(np.radians(50))) - cnt * lt["kg"] - stiff * a) if n[:2] == "F1" else None)
    # winter shadow of a flat awning on the glass at solar noon, 21 December
    F["F3 sun-side awning, flat"]["glass_shaded_noon_21dec"] = {f"{la} N": round(max(0, 1.123 * np.tan(np.radians(90 - la - 23.44)) - 0.25) / 1.5, 2) for la in (33, 40, 48)}
    print(json.dumps(F, indent=1)); print("parked house alone tips at m/s: full, no uplift", round(float(v_tip), 1), " empty, with uplift", round(float(v_low), 1), " design wind 45 m/s; pressure Pa", round(q45))
    each = lt["kg"] + 4.0 * lt["l"] * lt["w"] / 1e6; r5 = next(r for r in rows if r["layout"][:2] == "R6")
    cnts = {n: (round(r5["roof_kw"] + n * .43, 2), round(r5["panel_kg"] + n * each)) for n in (4, 6, 8, 9, 10, 11)}; print("R6 with n ground panels: kW, kg", cnts)
    tot = {f"{r['layout'][:2]}+{f[:2]}": round(r["roof_kw"] + F[f]["kw"], 2) for r in rows for f in F}; print(tot)
    # which gives plants more light: a square meter of skylight or a panel plus lamps
    y = C[(C.layout == "A block of vines")].pivot_table(index=["site", "month"], columns="shades", values="trays_mol"); s0 = S.set_index(["site", "month"]).tilt0
    per_sky = (y["managed shades"] - y["managed shades, no skylight"]) * Z["root_trays"]["area"]["value"] / ((1.65 + 2 * CURB / 1000) * (1.21 + 2 * CURB / 1000)); per_pv = s0 * EFF * lt["watt"] / 1000 / (lt["l"] * lt["w"] / 1e6) * MOLKWH * 0.91
    print("mol/day on the root trays per m2 of roof: skylight %.1f, light panel and lamps %.1f, glass panel and lamps %.1f" % (per_sky.mean(), per_pv.mean(), (0.91 * s0 * EFF * g["watt"] / 1000 / (g["l"] * g["w"] / 1e6) * MOLKWH).mean()))
    json.dump(dict(modules=MOD, foldouts=F, ground_panel_count=cnts, house_tips_ms=dict(full_no_uplift=round(float(v_tip), 1), empty_with_uplift=round(float(v_low), 1)), totals_kw=tot, plant_light_per_roof_m2=dict(skylight=round(per_sky.mean(), 2), light_panel=round(per_pv.mean(), 2))), open(HERE / f"roof_results{SUF}.json", "w"), indent=1)
    draw()


def draw():
    col = dict(light="#3d5a80", glass="#26415e", skylight="#f2c14e", fan="#b8b8b8", dish="#e07a5f"); s = ""; y = 0; k = .1
    for n, rects in LAYOUTS.items():
        s += f'<text x="10" y="{y + 18}" font-size="14" font-weight="600">{n}</text><g transform="translate(10,{y + 26})"><rect width="{RL * k}" height="{RW * k}" fill="#f4f4f0" stroke="#444"/>'
        for r in rects: s += f'<rect x="{r[1] * k:.1f}" y="{(RW - r[2] - r[4]) * k:.1f}" width="{r[3] * k:.1f}" height="{r[4] * k:.1f}" fill="{col[r[0]]}"/>'
        s += "</g>"; y += 300
    s += "".join(f'<rect x="{10 + i * 130}" y="{y}" width="14" height="14" fill="{c}"/><text x="{30 + i * 130}" y="{y + 12}" font-size="12">{t}</text>' for i, (t, c) in enumerate((("light panel", col["light"]), ("glass panel", col["glass"]), ("skylight", col["skylight"]), ("fan", col["fan"]), ("Starlink", col["dish"]))))
    s += f'<text x="10" y="{y + 34}" font-size="12">Seen from above, front of the house on the left, sun side at the bottom. Concept only.</text>'
    (HERE / f"roof_layouts{SUF}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 690 {y + 45}" font-family="sans-serif">{s}</svg>', encoding="utf-8")


if __name__ == "__main__": main()
