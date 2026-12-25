# SPDX-License-Identifier: GPL-3.0-or-later
"""One table of every tank: true litres, walls, slope, drain, fill height, weight. Change the boxes in plumbing.yaml and run again.  python water/plumbing/tanks.py   writes tanks.md"""
import json
from pathlib import Path
import empties as C, supports as P
HERE = Path(__file__).parent; D = C.load(); W = D["water_tanks"]; PE = .95      # kg per m2 and mm


def dirty(n):
    t = D["used_tanks"][n]; x0, x1, y0, y1, z0, z1 = t["box"]; l = {k.split(", ")[1]: v for k, v in C.used_litres(D).items() if k.startswith(n)}; X, Y = (x1 - x0 - 60 - 2 * t["wall_mm"]) / 1000, (y1 - y0 - 60 - 2 * t["wall_mm"]) / 1000
    return dict(outside=f"{x1 - x0} x {y1 - y0} x {z1 - z0}", litres=sum(l.values()), parts=", ".join(f"{k} {v}" for k, v in l.items()), fill_mm=round(sum(l.values()) / X / Y), stop="90%", walls=f"2, at y {t['walls_y'][0]:,} and {t['walls_y'][1]:,}", fall="2% across, 1% along", drain=t["drain"], held_l=C.held_back(D)[n], kg=P.shell_kg(t))


def drinking():
    t = W["drinking"]; w, gap = t["wall_mm"], t["air_mm"]; x = t["x"][1] - t["x"][0]; low, step = t["y_low"][1] - t["y_low"][0], t["y_low"][0] - t["y_step"]; top = t["z"][2] - w - gap; round_off = .98      # corners, ASSUMED
    a, b = (x - 2 * w) * (low - w) / 1e6, (x - 2 * w) * (step - w) / 1e6; z0, z1 = t["z"][0] + w, t["z"][1] + w; most = (a * (top - z0) + b * (top - z1)) * round_off; wedge = t["fall"] * ((x - 2 * w) / 2 * (a + b) + low / 2 * a + step / 2 * b); most -= wedge * round_off; need = (200 / round_off + b * (z1 - z0) + wedge) / (a + b)      # wedge: litres the sloping floors take away; height of 200 L above the lowest point
    area = 2 * x * (low + step) + 2 * x * (t["z"][2] - t["z"][0]) + 2 * (low * (t["z"][2] - t["z"][0]) + step * (t["z"][2] - t["z"][1]))
    return dict(outside=f"{x} x {low} x {t['z'][2] - t['z'][0]}, and {x} x {step} x {t['z'][2] - t['z'][1]} over the wheel cover", litres=round(most), parts="200 wanted", fill_mm=round(need), stop="200 L", walls="none counted", fall="2% both ways to the drain corner", drain="38 mm, HV-101 and DV-101", held_l=json.loads((HERE / "run_dry.json").read_text(encoding="utf-8"))["stays_l"]["drinking"]["1 deg"], kg=round(area / 1e6 * w * PE + 1.0, 1), two_walls_kg=round(2 * x * (t["z"][2] - t["z"][0] - 20) / 1e6 * 4 * PE, 1))


def garden(foam=0):
    o = {}
    for n, b in W["garden"]["boxes"].items(): x, y, z = (b[1] - b[0], b[3] - b[2], b[5] - b[4]); w = W["garden"]["wall_mm"] + foam; o[n] = dict(outside=f"{x} x {y} x {z}", litres=round((x - 2 * w) * (y - 2 * w) * (z - 2 * w) * .9 / 1e6), kg=round((2 * (x * y + x * z + y * z)) / 1e6 * W["garden"]["wall_mm"] * PE, 1))
    return o


def main():
    rows = {"Front dirty tank": dirty("front"), "Rear dirty tank": dirty("rear"), "Drinking tank": drinking()}
    s = ["# Tanks of TH-01: sizes to fill in", "", "Made by `python water/plumbing/tanks.py` from `plumbing.yaml`; do not edit here. CALCULATED from ASSUMED walls and corners. Outside sizes in mm: along the road x across x high. Foam of 30 mm on sides and floor lies inside the outside size of the dirty tanks.", "", "| Tank | Outside | Litres to the stop | Of these | Water stands, mm | Stop | Lengthwise walls | Floor falls | Drain | Stays with 1° of lean, L | Empty tank, kg |", "| --- " * 11 + "|"]
    s += [f"| {n} | {r['outside']} | **{r['litres']}** | {r['parts']} | {r['fill_mm']} | {r['stop']} | {r['walls']} | {r['fall']} | {r['drain']} | {r['held_l']} | {r['kg']} |" for n, r in rows.items()]; a, f = garden(), garden(30)
    s += ["", f"- Two lengthwise walls in the drinking tank would weigh {rows['Drinking tank']['two_walls_kg']} kg; not counted, sway has not asked for them.", "- Dirty tanks, days: " + ", ".join(f"{k} {round(v / D['used_l_day'][k], 1)}" for k, v in C.used_litres(D).items()) + ". The drinking water lasts 2.8.", "", "## Garden tanks: shapes open", "", "Layout draws two boxes, the garden needs three tanks (12, 8 and 5 L stay in them for a move). To 90%, 4 mm walls:", "", "| Box | Outside | Litres, foam outside the box | Litres, 30 mm of foam inside it | Empty, kg |", "| --- | --- | --- | --- | --- |"]
    s += [f"| {n} | {a[n]['outside']} | {a[n]['litres']} | {f[n]['litres']} | {a[n]['kg']} |" for n in a] + [f"| Together | | **{sum(r['litres'] for r in a.values())}** | **{sum(r['litres'] for r in f.values())}** | |", "", "**So the frost foam has to fit outside these boxes,** or a third of the garden's water is lost. 155 L are wanted."]
    (HERE / "tanks.md").write_text("\n".join(s) + "\n", encoding="utf-8"); print("\n".join(s)); return rows, a, f


if __name__ == "__main__": main()
