# SPDX-License-Identifier: GPL-3.0-or-later
"""Fresh-air exchanger in frost: air left, heat needed, hours of deep cold. CALCULATED; inputs are labelled below.
Run: python3 sim/air-exchanger/exchanger.py   (writes exchanger.md beside it)"""
import csv, gzip, math, pathlib

ROOT = pathlib.Path(__file__).parents[2]; HERE = pathlib.Path(__file__).parent
FLOW, HALF, BED = 15.0, 7.5, 10.0      # L/s: whole house, least at the bed after one failure, bed in normal running. S  SAF-14
ROOM = 20.0
RHO_CP = 1.2 * 1.006                   # kJ/m3K, flow counted at room density
HEAT_BACK = 0.80                       # A  RenewAire EV Premium S: 0.74 at 24 L/s for the whole unit (S, HVI), 0.83 to 0.86 for the core alone at its lowest speed (S)
HEAT_BACK_HALF = 0.95                  # A  with half the outdoor air against all of the used air
PREHEAT = -10.0                        # A  outdoor air is warmed to this before the core. S  Mitsubishi's manual for a paper core: 40% at -10 C; a test of another core: 50% at -14 C


def supply_temp(out, share=HEAT_BACK): return out + share * (ROOM - out)


def used_air_leaves(out, supply=FLOW, share=HEAT_BACK):
    """Mean temperature of the used air behind the core, without the heat that condensing moisture gives. The cold corner is colder, so this proves nothing about ice."""
    return ROOM - supply / FLOW * share * (ROOM - out)


def heat_w(flow, frm, to): return max(0.0, flow * RHO_CP * (to - frm))


def sound_at_pillow(power_dba, absorb_m2=4.0):
    """dBA in a small room from the sound power that enters it, evenly spread. absorb_m2 ASSUMED: bed space with mattress and curtain, 4 to 8."""
    return power_dba + 10 * math.log10(4 / absorb_m2)


def cold(city):
    """Hours a year below -10, -14, -23 C, kWh a year for the preheater, coldest hour."""
    t = [float(r["temp_air"]) for r in csv.DictReader(gzip.open(ROOT / f"data/weather/{city}.csv.gz", "rt"))]; years = len(t) / 8766
    return [sum(x < k for x in t) / years for k in (-10, -14, -23)], sum(heat_w(FLOW, x, PREHEAT) for x in t) / 1000 / years, min(t)


def write():
    L = ["# Fresh-air exchanger in frost", "", "Written by `exchanger.py`. CALCULATED; the shares of heat brought back are ASSUMED.", "",
         "| Outdoors, C | Preheater to -10 C, 15 L/s | Air into the rooms with preheater | Then to 16 C, 15 L/s | Other way, outdoor air at half: used air leaves at | and 7.5 L/s to warm to 16 C |", "| --- " * 6 + "|"]
    for t in (-10, -14, -20, -23, -30, -34):
        s = supply_temp(max(t, PREHEAT)); L.append(f"| {t} | {heat_w(FLOW, t, PREHEAT):.0f} W | {s:.0f} | {heat_w(FLOW, s, 16):.0f} W | {used_air_leaves(t, HALF, HEAT_BACK_HALF):+.1f} | {heat_w(HALF, t, 16):.0f} W |")
    L += ["", "| City | Coldest hour 2023 to 2025 | Hours a year below -10 C | below -14 C | below -23 C | Preheater, kWh a year |", "| --- " * 6 + "|"]
    for c in ("Denver", "Minneapolis", "Seattle", "Phoenix", "Atlanta"):
        h, k, low = cold(c); L.append(f"| {c} | {low:.0f} | " + " | ".join(f"{x:.0f}" for x in h) + f" | {k:.0f} |")
    L += ["", f"Sound at the pillow from the duct with 1.5 m of insulated flexible duct and no silencer, 43 dBA of sound power: {sound_at_pillow(43, 8):.0f} to {sound_at_pillow(43):.0f} dBA."]
    return "\n".join(L) + "\n"


if __name__ == "__main__": (HERE / "exchanger.md").write_text(write()); print(write())
