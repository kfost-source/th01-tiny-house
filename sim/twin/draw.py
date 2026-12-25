# SPDX-License-Identifier: GPL-3.0-or-later
"""The figure of reports/gate-5/digital-twin.md from series/*.csv.    python sim/twin/draw.py"""
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, pandas as pd
HERE = Path(__file__).resolve().parent; INK, SOFT, GRID, A, B, BAD = "#191919", "#666666", "#e4e4e4", "#257de0", "#f47230", "#dc3c3d"
plt.rcParams.update({"svg.hashsalt": "twin", "font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": GRID, "axes.spines.top": False, "axes.spines.right": False})
COLUMNS = [("Plain weekday, Atlanta, April", "weekday_plain_weekday_Atlanta_15_to_17_April", 3), ("Coldest week, Minneapolis, snow on the panels", "coldest_coldest_week_snow_stays_on_the_panels_people_stay", 7), ("Heat wave, Phoenix, nobody home", "heatwave_heat_wave_nobody_home_everything_works", 7)]
fig, ax = plt.subplots(2, 3, figsize=(12.5, 6.2), sharex="col", gridspec_kw=dict(hspace=.28, wspace=.2, left=.05, right=.985, top=.83, bottom=.09))
for i, (title, f, days) in enumerate(COLUMNS):
    q = pd.read_csv(HERE / "series" / f"{f}_gooseneck-short.csv"); t = q.t / 24; u, v = ax[0, i], ax[1, i]; u.set_title(title, loc="left", fontsize=10.5, fontweight="bold", pad=20)
    u.plot(t, 100 * q.soc_a, color=A, lw=2, label="half A: room unit, hot water, 40% of the lamps"); u.plot(t, 100 * q.soc_b, color=B, lw=2, label="half B: dryer, garden unit, hob, 60% of the lamps"); u.axhline(20, color=BAD, lw=1, ls="--"); u.set_ylim(0, 105)
    u.text(0, 1.03, "Charge of each battery half, %", transform=u.transAxes, color=SOFT)
    if i == 0: v.plot(t, 100 * q.rh_room, color=INK, lw=2); v.axhspan(40, 60, color="#efefef", zorder=0); v.set_ylim(30, 90); v.text(.03, 41.5, "allowed 40 to 60%", color=SOFT); label = "Humidity in the rooms, %"; v.annotate("half B at 35%: dryer off", (2.2, 63), (.75, 77), color=INK, arrowprops=dict(arrowstyle="-", color=SOFT, lw=.8))
    else:
        v.plot(t, q.t_room, color=INK, lw=2); v.plot(t, q.t_out, color="#9c9c9c", lw=1.2); label = "Rooms (black) and outdoors (grey), °C"; lim, words = ((18, "18 °C asked for on the diesel heater"), (28, "28 °C first alarm"))[i - 1]; v.axhline(lim, color=BAD, lw=1, ls="--"); v.text((6.95, .1)[i - 1], lim + 1, words, color=SOFT, ha=("right", "left")[i - 1])
        if i == 1: v.annotate("no power at all", (1.97, 12), (2.6, -6), color=INK, arrowprops=dict(arrowstyle="-", color=SOFT, lw=.8))
    v.text(0, 1.03, label, transform=v.transAxes, color=SOFT); v.set_xlabel("days since midnight"); v.set_xlim(0, days); v.set_xticks(range(days + 1))
    for x in (u, v): x.grid(axis="y", color=GRID, lw=.7); x.set_axisbelow(True); x.tick_params(length=0)
ax[0, 0].text(.05, 13, "20%: battery maker's floor", color=SOFT, va="center"); h, l = ax[0, 0].get_legend_handles_labels(); fig.legend(h, l, loc="upper left", bbox_to_anchor=(.043, .985), ncol=2, frameon=False)
fig.text(.985, .955, "SIMULATED from assumed inputs, provisional. Shorter gooseneck.", ha="right", color=SOFT); fig.savefig(HERE / "twin.svg", metadata={"Date": None})
