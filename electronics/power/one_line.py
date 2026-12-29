# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Draw the one-line diagram from system.yaml.   python electronics/power/one_line.py   writes one-line.svg and one-line.png"""
from pathlib import Path
import matplotlib; matplotlib.use("Agg"); matplotlib.rcParams["svg.hashsalt"] = "th01"; matplotlib.rcParams["svg.fonttype"] = "none"
import matplotlib.pyplot as plt, yaml
HERE = Path(__file__).resolve().parent; C = yaml.safe_load(open(HERE / "system.yaml", encoding="utf-8")); F = {c["id"]: c for c in C["circuits"]}
w = lambda i: f"{i}  {F[i]['fuse']} A  " + (f"{F[i]['awg']} AWG" if F[i]["awg"] > 0 else f"{-F[i]['awg']}/0 AWG")
fig, ax = plt.subplots(figsize=(22, 15)); ax.set_xlim(0, 220); ax.set_ylim(0, 150); ax.axis("off")
COL = {"dc48": "#b3261e", "dc24": "#1b6e3c", "ac": "#1f4e9c", "pv": "#a86400", "pe": "#4d4d4d"}
def box(x, y, bw, h, text, c="#222", fill="white", fs=9.5, ls="-"): ax.add_patch(plt.Rectangle((x - bw / 2, y - h / 2), bw, h, fc=fill, ec=c, lw=1.5, ls=ls, zorder=3)); ax.text(x, y, text, ha="center", va="center", fontsize=fs, zorder=4)
def wire(pts, c, lw=1.8, ls="-"): ax.plot(*zip(*pts), color=COL[c], lw=lw, ls=ls, zorder=2, solid_capstyle="butt")
def tag(x, y, t, c="#222", ha="left", fs=8.3): ax.text(x, y, t, fontsize=fs, color=c, ha=ha, va="center", zorder=5, bbox=dict(fc="white", ec="none", pad=.8))
def fuse(x, y, c): ax.add_patch(plt.Rectangle((x - .8, y - 1.6), 1.6, 3.2, fc="white", ec=COL[c], lw=1.4, zorder=3)); ax.plot([x, x], [y - 1.6, y + 1.6], color=COL[c], lw=1.2, zorder=4)
ax.text(2, 147, "TH-01 one-line diagram, concept (DEC-024)", fontsize=17, weight="bold", va="center")
ax.text(2, 143.4, "Not for construction. An electrician must review it. Each line stands for all wires of a circuit. Numbers W.. are the wire schedule.\nProposed 2026-12-25, not drawn: lamps on 120 V, two fixed heaters, two shore contactors per half (electrical-safety.md). Solar panels are on the roof only (DEC-093). Controllers: the type that detects arcs is preferred, the weight list counts the small type, and W06 is sized for it.", fontsize=10.5, va="center")
for i, (k, t) in enumerate([("dc48", "48 V battery"), ("dc24", "24 V"), ("ac", "120 V"), ("pv", "solar, up to 122 V"), ("pe", "earth / frame")]):
    ax.plot([108 + 23 * i, 112 + 23 * i], [147, 147], color=COL[k], lw=3); ax.text(113 + 23 * i, 147, t, fontsize=9.5, va="center")
# battery box
ax.add_patch(plt.Rectangle((22, 107), 178, 33, fc="#fdf3f2", ec=COL["dc48"], lw=1.2, ls="--", zorder=0)); ax.text(111, 138, "Battery box under the floor: sealed, vented outdoors", fontsize=10, ha="center", va="center")
ax.text(111, 131, "Each half has two frost switches of two kinds,\neach with its own stop for every charger, 4 °C.\nBox held at 10 °C. A relay stops charging if\nthe bus voltage climbs, another opens the\ncontactor at about 5% charge.", fontsize=8.6, ha="center", va="center")
for h, x0, mx in (("A", 50, 66), ("B", 172, 156)):
    s = 1 if h == "A" else -1
    for j in range(3):
        x = x0 + (j - 1) * 14; box(x, 132, 11, 6, "pack\n5.12 kWh", COL["dc48"], fs=8.5); wire([(x, 129), (x, 122.5)], "dc48"); fuse(x, 126, "dc48")
    wire([(x0 - 14, 122.5), (x0 + 14, 122.5)], "dc48", 3); tag(x0 - 15.5 if h == "A" else x0 + 15.5, 125, "W01\n125 A each\n2 AWG", ha="right" if h == "A" else "left")
    wire([(x0, 122.5), (x0, 96)], "dc48", 2.4); fuse(x0, 119.6, "dc48"); tag(x0 + 2, 119.6, w("W02")); box(x0, 111.5, 24, 4.6, f"key switch {h}, contactor {h}", COL["dc48"], fs=8.8)
    lo, hi = (8, 101) if h == "A" else (119, 214); wire([(lo, 96), (hi, 96)], "dc48", 6); ax.text(lo, 98.4, f"48 V bus {h}", fontsize=12, weight="bold", ha="left", color=COL["dc48"])
wire([(101, 96), (119, 96)], "dc48", 2.4); fuse(104, 96, "dc48"); fuse(116, 96, "dc48"); box(110, 96, 8, 4, "tie", COL["dc48"], fs=9); tag(110, 102.6, w("W03") + "\nnormally OPEN, hand switch: its key comes free only when one half is locked off", ha="center")
# emergency button
box(110, 118, 32, 11, "RED SWITCH, OUTSIDE WALL\none separate loop per half. Opens both\ncontactors, shore and solar; stops all\nchargers and inverters. Start button beside it", "#b3261e", "#fff", 7.6); [ax.plot(p, (111.5, 111.5), color="#b3261e", lw=1, ls=":", zorder=1) for p in ((62, 160),)]; [ax.plot((110, 110), (111.5, 112.5), color="#b3261e", lw=1, ls=":")]
# solar: one controller per half; panels, two-pole switch, earth-fault breaker, contactors, controller, bus (reports/gate-1/solar-safety.md)
def solar(x, h, dx, rows):
    wire([(x, 96), (x, 85)], "dc48"); fuse(x, 91.5, "dc48"); tag(x, 88, w("W06"), ha="center", fs=7.8); box(x, 82, 30, 6, f"CONTROLLER {h}, 150 V, detects arcs\nheat rating and listing still open", COL["dc48"], fs=7.8)
    wire([(x, 79), (x, 60.4)], "pv"); box(x, 63.6, 30, 3.6, w("W07" + h) + ", 2-pole switch", COL["pv"], fs=7); box(x, 75.6, 30, 4.4, "two contactors, + and -: stop loop, thermostat,\nvoltage relay. \"Solar on\" by hand", COL["pv"], fs=6.7); box(x, 69.9, 30, 4, f"earth-fault device {h}: cuts + and - at 0.3 A", COL["pv"], fs=7.2); wire([(x + min(s for s, _ in rows), 60.4), (x + max(s for s, _ in rows), 60.4)], "pv")
    for s, lab in rows: wire([(x + s, 60.4), (x + s, 56)], "pv"); box(x + s, 54.5, 16.5, 9, lab, COL["pv"], "#fff8ec", 7.8)
    tag(x + dx, 48.6, "a shutdown unit at each panel" + ("; rows joined on the roof" if len(rows) > 1 else ""), ha="center", fs=6.4)
solar(23, "A", 1, ((-9, "ROOF A, row 1\n2 panels in a row\n116 V cold"), (9, "ROOF A, row 2\n2 panels in a row\n116 V cold")))
solar(199, "B", -1, ((0, "ROOF B\n2 panels in a row\n116 V cold"),))
# 24 V and lamps
for h, x, xl, ess, oth in (("A", 52, 70, "essentials A: sensors,\ncontrollers, water valves,\nescape lights, gas and\nbattery monitors", "drinking-water pump, server,\nStarlink, room lights"), ("B", 170, 152, "essentials B: bed fan,\ncontrollers, escape\nlights, gas and\nbattery monitors", "refrigerator W13, garden pumps,\nroom lights; own supply: dosing W12")):
    wire([(x, 96), (x, 85)], "dc48"); fuse(x, 91.5, "dc48"); tag(x, 88, w("W10"), ha="center", fs=7.8); box(x, 82, 15, 6, "48 to 24 V\n16 A", COL["dc24"], fs=8.8); wire([(x, 79), (x, 62.5)], "dc24", 2.4)
    tag(x, 75, "W11  5 A each", ha="center", fs=7.8); box(x, 65.5, 17, 9.5, ess, COL["dc24"], "#eef8f0", 7.6); e = x + (9.6 if h == "A" else -9.6); wire([(x, 73), (e, 73), (e, 54.5)], "dc24"); fuse(e, 58, "dc24"); box(x + (4 if h == "A" else -4), 51.5, 24, 6, oth, COL["dc24"], fs=7)
    wire([(xl, 96), (xl, 72)], "dc48"); fuse(xl, 91.5, "dc48"); tag(xl, 88, w("W09"), ha="center", fs=7.8); box(xl, 82, 15, 6, "voltage relay:\noff 49.6, on 53.0 V", COL["dc48"], fs=8); box(xl, 70.5, 15, 7, f"garden lamps,\nbank {h}", COL["dc48"], fs=8.5); xf = xl + (8.6 if h == "A" else -8.6); wire([(xf, 96), (xf, 64)], "dc48"); fuse(xf, 91.5, "dc48"); box(xf - (4 if h == "A" else -4), 63, 15, 4.4, "W14, 10 A\nfrost heaters", COL["dc48"], fs=7.4)
# inverters
for h, x in (("A", 90), ("B", 131)):
    wire([(x, 96), (x, 84)], "dc48", 2.4); fuse(x, 91.5, "dc48"); tag(x, 87.7, w("W04"), ha="center", fs=7.8); box(x, 79, 19, 9.5, f"INVERTER / CHARGER {h}\n3 kVA, 120 V\nbonds its own neutral\nwhen off shore", COL["ac"], "#eef3fc", 7.6)
    wire([(x, 74.2), (x, 36)], "ac", 2.4); tag(x, 48, w("W18"), ha="center"); box(x, 42.5, 20, 5, "own / other inverter switch, L + N\ncontacts: hob off, position signal", COL["ac"], fs=6.4); l, q = (76, 104) if h == "A" else (117, 155); wire([(l, 36), (q, 36)], "ac", 5); ax.text(l if h == "A" else q, 38.2, f"panel {h}", fontsize=11, weight="bold", color=COL["ac"], ha="left" if h == "A" else "right"); wire([(x + 10, 42.5), (x + 13, 42.5)], "ac"); tag(x + 13, 42.5, f"from inverter {'B' if h == 'A' else 'A'}", "#1f4e9c", fs=7.4)
for x, t in ((78, "room\nmini-split\nW19, 20 A"), (90, "water heater\n750 W\nW21, 15 A"), (102, "room sockets,\nair exchanger\nW22, 20 A"), (122, "garden\nmini-split\nW19, 20 A"), (132.5, "exchanger's\nfrost heater\nW21, 15 A"), (143, "hob\n1,800 W\nW20, 20 A"), (153.5, "kitchen\nsockets, hood\nW22, 20 A")):
    wire([(x, 36), (x, 31)], "ac"); box(x, 27.4, 10, 7.4, t, COL["ac"], fs=7.2)
tag(141, 20.8, "relays: the hob pauses the garden mini-split and the frost heater; the room unit holds off the water heater\na refrigerant leak cuts the garden mini-split and both lamp banks; a timer limits feed pump P-501", ha="center")
# shore
box(110.5, 57, 17, 6, "main breaker 30 A\nsurge, miswiring guard", COL["ac"], fs=7.2); wire([(102, 57), (96, 57), (96, 74.2)], "ac"); wire([(118, 57), (125, 57), (125, 74.2)], "ac"); box(110.5, 35, 9.6, 5, "contactor,\nred switch", COL["ac"], fs=7); tag(110.5, 63.5, w("W17") + " to each", ha="center", fs=7.8)
wire([(110.5, 54), (110.5, 16)], "ac", 1.8); box(110.5, 13, 38, 7, "ONE 30 A, 120 V INLET (W16)\nshore, or the truck's own outlet: never both,\nbecause there is only one plug", COL["ac"], "#eef3fc", 8.6)
# truck
wire([(42.6, 96), (42.6, 22)], "dc48"); fuse(42.6, 91.5, "dc48"); tag(43, 45, "15 A", ha="center", fs=7.8); box(43, 36, 17, 6, "isolated 12 to 48 V\ncharger, 360 W", COL["dc48"], fs=8.5); box(44.5, 21, 26, 7, "truck 12 V lead, W15, 60 A\nfuses at both ends; off with\nthe truck's ignition", COL["dc48"], fs=8.3)
box(15, 34, 26, 11, "BACKUP HEATER\nits own 12 V battery, 640 Wh,\nno link to the house battery\nexcept a charger on each half", "#222", fs=8.3)
box(15, 18.6, 30, 17, "ALARMS\nlinked smoke alarms, own batteries;\ntwo 12 V smoke relays stop all air fans\ncarbon monoxide: own battery\nheat, house air: 24 Ah alarm battery\nbed alarm: own battery, own sensor,\nown contact at the airflow switch", "#222", fs=7.2)
box(73, 14.5, 32, 8, "GAS DETECTOR\nin the battery box, wired to its own\nvent fan and an alarm, no software", "#222", fs=8)
# earth
wire([(8, 6), (212, 6)], "pe", 4); ax.text(8, 8.4, "Earth bar, bolted to the frame at ONE place. All metal parts join here. The frame never carries working current.", fontsize=10, color=COL["pe"], va="center")
wire([(184, 6), (184, 24)], "pe"); box(184, 28, 47, 10, "EARTH LINK\ntwo links side by side, watched by a relay.\nEach half's solar has its own earth-fault device", COL["pe"], fs=8.5); wire([(110.5, 9.5), (110.5, 6)], "pe")
tag(186, 39.5, "Both buses share one minus bar, a shunt for each half.\nEach 24 V minus is earthed at the earth bar", ha="center")
for e in ("svg", "png"): fig.savefig(HERE / f"one-line.{e}", bbox_inches="tight", dpi=110, metadata={"Date": None} if e == "svg" else None)
print("one-line.svg and one-line.png written")
