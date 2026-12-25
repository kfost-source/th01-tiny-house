# SPDX-License-Identifier: GPL-3.0-or-later
"""Draw the alarms that must sound with the house power out: two batteries, their charging, the sensors and the two sirens.   python electronics/power/alarm_supply.py"""
from pathlib import Path
import matplotlib; matplotlib.use("Agg"); matplotlib.rcParams["svg.hashsalt"] = "th01"; matplotlib.rcParams["svg.fonttype"] = "none"
import matplotlib.pyplot as plt
HERE = Path(__file__).resolve().parent; A, B, S, K = "#6a3d9a", "#00798c", "#8c2d62", "#333333"
fig, ax = plt.subplots(figsize=(20, 13)); ax.set_xlim(0, 200); ax.set_ylim(0, 130); ax.axis("off")


def box(x, y, w, h, t, c=K, fs=9.5, fc="white"): ax.add_patch(plt.Rectangle((x, y), w, h, fc=fc, ec=c, lw=2)); ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=fs, linespacing=1.25)
def wire(pts, c=K, arrow=True):
    ax.plot(*zip(*pts), color=c, lw=1.8, solid_capstyle="butt")
    if arrow: ax.annotate("", pts[-1], pts[-2], arrowprops=dict(arrowstyle="-|>", color=c, lw=1.8))


ax.text(0, 127, "TH-01: alarms that still sound with the house power out", fontsize=17, weight="bold", va="center")
ax.text(0, 122.5, "Concept, not for construction. Two batteries and two sirens that share nothing but the sensors' cause. No controller and no program lies in any line drawn here.", fontsize=11, va="center")
for x, t in ((0, "CHARGING"), (52, "BATTERY"), (96, "WHAT SETS IT OFF"), (160, "WHAT SOUNDS")): ax.text(x, 117, t, fontsize=11, weight="bold")
box(0, 98, 38, 12, "24 V of half A\nfuse 2 A, diode"); box(0, 82, 38, 12, "24 V of half B\nfuse 2 A, diode"); box(0, 44, 38, 12, "24 V of half A\nfuse 1 A, diode"); box(0, 28, 38, 12, "24 V of half B\nfuse 1 A, diode")
box(52, 84, 32, 24, "ALARM BATTERY\n12.8 V, 24 Ah\ncharger behind 2 frost switches\nfuse 5 A at its plus post\nlow-battery buzzer 11.8 V", A); box(52, 30, 32, 24, "BED ALARM'S BATTERY\n12.8 V, 6 Ah\ncharger behind 2 frost switches\nfuse 3 A at its plus post\nlow-battery buzzer 11.8 V", B)
for y in (104, 88): wire([(38, y), (52, y)], A)
for y in (50, 34): wire([(38, y), (52, y)], B)
left = [(103, "KS1, 120 V relay behind the house's main breaker.\nShore lost or breaker tripped: rest contact closes", A), (91, "15 °C switch in the rooms, closes when cold.\nNo cancelling: sounds until warm", A), (79, "Heat 28 °C, house air sensors", A), (67, "BATTERY GAS detector: own contact, own lamp, held closed\nwhile well. Open = gas, fault or no supply", A)]
right = [(49, "KS2, a second one at the same place, own wires.\nShore lost or breaker tripped: rest contact closes", B), (37, "15 °C switch at the bed, closes when cold.\nNo cancelling", B), (25, "Carbon dioxide over 2,000 ppm, or no air flow", B), (13, "REFRIGERANT sensor: own contact, own lamp, held closed\nwhile well. Open = gas, fault or no supply", B)]
for (y, t, c) in left + right: box(96, y, 52, 10, t, c, 8.6)
wire([(84, 96), (90, 96)], A, False); wire([(90, 72), (90, 108)], A, False); wire([(84, 42), (90, 42)], B, False); wire([(90, 18), (90, 54)], B, False)
for y, _, c in left + right: wire([(90, y + 5), (96, y + 5)], c); wire([(148, y + 5), (154, y + 5)], c, False)
wire([(154, 72), (154, 108)], A, False); wire([(154, 18), (154, 54)], B, False); wire([(154, 94), (160, 94)], A); wire([(154, 36), (160, 36)], B)
box(160, 82, 40, 24, "SIREN 1, in the rooms\n85 dB at the bed, ASSUMED\none lamp for each cause\nphone unit", A); box(160, 24, 40, 24, "SIREN 2, at the bed\none lamp for each cause\nbed light on", B)
ax.text(0, 74, "A second contact on each shore heater's switch arms KS1 and KS2.\nHeaters off: unplugging by day makes no noise.\nEach battery holds in a relay that sounds the OTHER siren\nwhen this battery or its fuse fails.", fontsize=9.5, va="top"); ax.text(0, 20, "Test before every night on shore power:\nheaters on, then open the main shore breaker.\nBoth sirens must sound.\nThat also proves both batteries.", fontsize=9.5, va="top")
ax.text(96, 5, "A button on each siren silences it for 10 minutes, for shore loss only.\nThe 15 °C switches then sound again by themselves, whatever was pressed before.", fontsize=9.5, va="center")
for e in ("svg", "png"): fig.savefig(HERE / f"alarm-supply.{e}", bbox_inches="tight", dpi=95, metadata={"Date": None} if e == "svg" else None)
print("alarm-supply.svg and .png written")
