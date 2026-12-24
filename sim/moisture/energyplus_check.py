# SPDX-License-Identifier: GPL-3.0-or-later
"""Second opinion on house.py from EnergyPlus (25.2, inside OpenStudio 3.11).   python sim/moisture/energyplus_check.py

Question: for the same weather, gains and indoor temperature and humidity, does EnergyPlus need the same heating, cooling and drying? Pass: within 25% (brief 6.2).
What it tests: heat through the shell and glass, sun through the glass, outdoor air, moisture balance. What it cannot test: the crops, the heat pump's
efficiency and the control rules, which both runs share. For this comparison only, heat recovery and open windows are switched off and the two air zones are joined.
"""
import json, os, subprocess, sys
import numpy as np, pandas as pd
import house as H
from house import A, OPT, SITES, forcing, geometry, simulate, val, HERE, ROOT, HFG
EP = os.path.join(os.environ["ENERGYPLUS_DIR"], "energyplus.exe"); YEAR = 2023
C = next(k for k in OPT if k.startswith("C"))
X = A | dict(ervs=0.0, erv_moist=0.0, window_flow_l_s=0.0, garden_wall_w_k=600.0, garden_leak_l_s=60.0)


def epw(site, d, f):
    lat, lon = SITES[site]; tz = round(lon / 15); q = d[d.year == YEAR]; assert len(q) == 8760
    head = [f"LOCATION,{site},-,USA,NASA POWER {YEAR},0,{lat},{lon},{tz},{(1 - (q.pressure.mean() / 101325) ** .190263) * 44330.8:.0f}", "DESIGN CONDITIONS,0", "TYPICAL/EXTREME PERIODS,0", "GROUND TEMPERATURES,0", "HOLIDAYS/DAYLIGHT SAVINGS,No,0,0,0", "COMMENTS 1,", "COMMENTS 2,", "DATA PERIODS,1,1,Data,Sunday,1/1,12/31"]
    rows = []
    for i, (t, x) in enumerate(q.iterrows()):
        dp = 243.12 * (l := np.log(max(x.relative_humidity, 1) / 100) + 17.62 * x.temp_air / (243.12 + x.temp_air)) / (17.62 - l); D = x.day
        rows.append(f"{YEAR},{D.month},{D.day},{int(x.hour) + 1},60,-,{x.temp_air:.2f},{dp:.2f},{min(100, x.relative_humidity):.0f},{x.pressure:.0f},9999,9999,9999,{x.ghi:.1f},{x.dni:.1f},{x.dhi:.1f},999999,999999,999999,9999,180,3.0,5,5,9999,99999,9,999999999,999,.999,999,99,0.2,0.0,0.0")
    f.write_text("\n".join(head + rows) + "\n"); return q


def idf(site, r, f, csv):
    g = geometry(); u_floor = A["u_floor"] + (g["ua_wheel_covers"] + g["ua_power_bay"] + g["ua_door"]) / g["floor"]      # their loss is spread over the floor
    L, w, h = g["L"], g["W"], g["H"]
    res = lambda u: 1 / u - 0.17
    s = f"""Version,25.2;
Timestep,12;
Building,TH01,0,Country,0.04,0.4,FullExterior,25,6;
GlobalGeometryRules,UpperLeftCorner,CounterClockWise,Relative;
SimulationControl,No,No,No,No,Yes,No,1;
RunPeriod,Y,1,1,{YEAR},12,31,{YEAR},Sunday,No,No,No,Yes,Yes;
ZoneAirHeatBalanceAlgorithm,ThirdOrderBackwardDifference;
Site:GroundTemperature:BuildingSurface,18,18,18,18,18,18,18,18,18,18,18,18;
Zone,House,0,0,0,0,1,1,{h},{g['vol'] + g['garden_m3']:.2f};
ZoneCapacitanceMultiplier:ResearchSpecial,cap,House,20,6,1,1;
Material:NoMass,Rroof,Smooth,{res(A['u_roof']):.4f},0.9,0.3,0.3;
Material:NoMass,Rwall,Smooth,{res(A['u_wall']):.4f},0.9,0.3,0.3;
Material:NoMass,Rfloor,Smooth,{res(u_floor):.4f},0.9,0.3,0.3;
Material,Lining,Smooth,0.004,0.3,1900,1000,0.9,0.4,0.4;
Material,Store,Smooth,0.012,0.6,1000,4180,0.9,0.5,0.5;
Construction,Croof,Rroof,Lining; Construction,Cwall,Rwall,Lining; Construction,Cfloor,Rfloor,Lining; Construction,Cstore,Store;
InternalMass,Mass,Cstore,House,,50;
WindowMaterial:SimpleGlazingSystem,Glz,{val('sun', 'u_window')},{val('sun', 'shgc_south') * .95};
WindowMaterial:Shade,Blind,0.25,0.65,0.25,0.65,0.9,0.0,0.001,0.2,0.05,0.5,0.5,0.5,0.5,0.0;
Construction,Cwin,Glz; Construction,CwinSh,Blind,Glz;
"""
    P = {"S": [(0, 0, h), (0, 0, 0), (L, 0, 0), (L, 0, h)], "E": [(L, 0, h), (L, 0, 0), (L, w, 0), (L, w, h)], "N": [(L, w, h), (L, w, 0), (0, w, 0), (0, w, h)], "W": [(0, w, h), (0, w, 0), (0, 0, 0), (0, 0, h)],
         "R": [(0, w, h), (0, 0, h), (L, 0, h), (L, w, h)], "F": [(0, 0, 0), (0, w, 0), (L, w, 0), (L, 0, 0)]}
    pt = lambda q: ",".join(f"{c:.4f}" for v in q for c in v)
    for n, q in P.items():
        k, c = ("Roof", "Croof") if n == "R" else ("Floor", "Cfloor") if n == "F" else ("Wall", "Cwall")
        s += f"BuildingSurface:Detailed,{n},{k},{c},House,,Outdoors,,{'NoSun' if n == 'F' else 'SunExposed'},WindExposed,autocalculate,4,{pt(q)};\n"
    # glass of floor plan B, moved out by the wall thickness; window by window
    t = H.K.WALL / 1000; win = {}
    for i, (face, u0, u1, z0, z1) in enumerate(H.PLAN_B["glass"]):
        u0, u1, z0, z1 = (c / 1000 + t for c in (u0, u1, z0, z1))
        win[f"{face}{i}"] = {"south": ("S", [(u0, 0, z1), (u0, 0, z0), (u1, 0, z0), (u1, 0, z1)]), "rear": ("E", [(L, u0, z1), (L, u0, z0), (L, u1, z0), (L, u1, z1)]), "far": ("N", [(u1, w, z1), (u1, w, z0), (u0, w, z0), (u0, w, z1)])}[face]
    x0, x1, y0, y1 = (c + t for c in H.SKY); win["sky"] = ("R", [(x0, y1, h), (x0, y0, h), (x1, y0, h), (x1, y1, h)])
    for n, (wall, q) in win.items(): s += f"FenestrationSurface:Detailed,win{n},Window,Cwin,{wall},,autocalculate,,1,4,{pt(q)};\n"
    for n in (k for k, x in win.items() if x[0] in "SR"):
        s += f"WindowShadingControl,sh{n},House,1,ExteriorShade,CwinSh,OnIfHighOutdoorAirTempAndHighSolarOnWindow,,{A['shade_t']},No,No,,,,{A['shade_sun']},,Sequential,win{n};\n"
    s += "ScheduleTypeLimits,Any;\n"
    for i, n in enumerate(("Tset", "RHset", "Gain", "Lat"), 1): s += f"Schedule:File,{n},Any,{csv},{i},1,8760,Comma,No,60,No;\n"
    s += "Schedule:Constant,On,Any,1; Schedule:Constant,Dual,Any,4;\n"
    s += "OtherEquipment,g,None,House,Gain,EquipmentLevel,1,,,0,0.0,0;\nOtherEquipment,g2,None,House,On,EquipmentLevel,-3000,,,0,0.0,0;\nOtherEquipment,l,None,House,Lat,EquipmentLevel,1,,,1,0,0;\n"
    q = (val("air", "fresh_air") / 1000 + val("air", "leakage") * g["vol"] / 3600)
    s += f"ZoneInfiltration:DesignFlowRate,inf,House,On,Flow/Zone,{q:.6f},,,,1,0,0,0;\n"
    s += """ZoneControl:Thermostat,ts,House,Dual,ThermostatSetpoint:DualSetpoint,dsp; ThermostatSetpoint:DualSetpoint,dsp,Tset,Tset;
ZoneControl:Humidistat,hs,House,RHset,RHset;
ZoneHVAC:EquipmentConnections,House,eq,inl,,zn,ret; ZoneHVAC:EquipmentList,eq,SequentialLoad,ZoneHVAC:IdealLoadsAirSystem,ideal,1,1;
ZoneHVAC:IdealLoadsAirSystem,ideal,,inl,,,60,2,0.05,0.0005,NoLimit,,,NoLimit,,,,,Humidistat,,Humidistat;
Output:Variable,*,Zone Ideal Loads Zone Sensible Heating Energy,Hourly; Output:Variable,*,Zone Ideal Loads Zone Sensible Cooling Energy,Hourly;
Output:Variable,*,Zone Ideal Loads Zone Latent Heating Energy,Hourly; Output:Variable,*,Zone Ideal Loads Zone Latent Cooling Energy,Hourly;
Output:Variable,*,Enclosure Windows Total Transmitted Solar Radiation Energy,Hourly; Output:Variable,*,Zone Mean Air Temperature,Hourly; Output:Variable,*,Zone Air Relative Humidity,Hourly;
OutputControl:Files,Yes; Output:Diagnostics,DisplayExtraWarnings;
"""
    f.write_text(s)


def main():
    rows = []
    for site in ("Denver", "Minneapolis", "Atlanta"):
        w = ROOT / "_scratch/eplus" / f"{site}_plan_b"; w.mkdir(parents=True, exist_ok=True)
        d = forcing(site); q = epw(site, d, w / "w.epw"); r = simulate(site, "full", C, a=X, d=d); r = r[r.year == YEAR]
        lat = (r.vapor + r.people_vapor) / 3600 * HFG
        np.savetxt(w / "s.csv", np.c_[r.t_room, r.rh_room * 100, r.inside_gain_w + 3000, lat], delimiter=",", fmt="%.4f", header="T,RH,G,L", comments="")
        idf(site, r, w / "in.idf", (w / "s.csv").as_posix())
        p = subprocess.run([EP, "-w", str(w / "w.epw"), "-d", str(w), str(w / "in.idf")], capture_output=True, text=True)
        err = (w / "eplusout.err").read_text() if (w / "eplusout.err").exists() else p.stdout + p.stderr
        if "Completed Successfully" not in err: print(err[-3500:]); sys.exit(1)
        e = pd.read_csv(w / "eplusout.csv"); col = lambda k: e[[c for c in e if k in c][0]].values
        ep = pd.DataFrame(dict(heat=(col("Sensible Heating") - col("Sensible Cooling")) / 3.6e6, dry=(col("Latent Cooling") - col("Latent Heating")) / HFG, sun=col("Transmitted Solar") / 3.6e6, t=col("Mean Air Temp"), rh=col("Relative Humidity")))
        ep["month"] = r.month.values; me = pd.DataFrame(dict(heat=r.machine_heat_w.values / 1000, dry=(r.cond_garden + r.cond_room).values, sun=r.sun_w.values / 1000, month=r.month.values))
        days = r.groupby("month").size().values / 24
        a, b = ep.groupby("month")[["heat", "dry", "sun"]].sum().div(days, axis=0), me.groupby("month").sum().div(days, axis=0)
        for m in a.index: rows.append(dict(site=site, month=m, heat_net_eplus_kwh=a.heat[m], heat_net_ours_kwh=b.heat[m], dry_eplus_l=a.dry[m], dry_ours_l=b.dry[m], sun_eplus_kwh=a.sun[m], sun_ours_kwh=b.sun[m]))
        print(site, "severe errors:", err.count("** Severe"), " largest temperature gap", round(float(np.abs(ep.t - r.t_room.values).max()), 2))
    T = pd.DataFrame(rows).round(2); T.to_csv(HERE / "energyplus_check.csv", index=False); print(T.to_string(index=False))
    y = T.groupby("site").mean().drop(columns="month"); y["dry_gap_pct"] = 100 * (y.dry_ours_l / y.dry_eplus_l - 1); y["sun_gap_pct"] = 100 * (y.sun_ours_kwh / y.sun_eplus_kwh - 1); y["heat_gap_kwh_day"] = y.heat_net_ours_kwh - y.heat_net_eplus_kwh; print(y.round(2).to_string())


if __name__ == "__main__": main()
