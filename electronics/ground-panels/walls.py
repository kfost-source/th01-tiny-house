# SPDX-License-Identifier: GPL-3.0-or-later
"""Thin panels glued to the sun wall: room, width, yield, weight, heat, shock. CALCULATED from walls.yaml and the files of hinged.py.
Run: python3 electronics/ground-panels/walls.py   (writes walls.md beside it)"""
import math, pathlib
import numpy as np
import yaml
import dry_grass as D
import hinged as L
import tray as T

HERE = pathlib.Path(__file__).parent
I = yaml.safe_load((HERE / "walls.yaml").read_text()); P = I["panel"]


def boxes():
    """x and height of every place: x0, x1, z0, z1."""
    out = {}
    for k, (x, z, way) in I["places"].items(): a, b = (P["long"], P["wide"]) if way == "lying" else (P["wide"], P["long"]); out[k] = (x, x + a, z, z + b)
    return out


def width(): return [L.I["width_mm"]["body"] + g + P["mm"] + b for g, b in zip(I["glue_mm"], P["box_mm"])]     # one side only; the box stands on the front


def weigh(unsure=1.0):
    k, n = I["kg"], len(I["used"]); return n * P["kg"] + (n * (k["glue"] + k["shutdown"]) + k["pipe_and_leads"] + k["controller"]) * unsure


def volts(): return len(I["used"]) * P["voc"] * (1 + .0028 * 59)


def sun(city, turn=0):
    """kWh a month, nothing in front of the wall."""
    N = D.load(city); g = L.plane(N, 90, turn); return np.array([g[N["month"] == m].sum() for m in range(1, 13)]) / (len(g) / 8766) * L.I["label_share"] * len(I["used"]) * P["w"] / 1e6


def hottest(city, loss):
    """Hottest panel back, C, hour by hour, and hours a year over the foam's limit."""
    N, h = D.load(city), I["heat"]; t = N["T"] + (h["absorb"] - h["electric"]) * L.plane(N, 90) / loss
    return t.max(), (t > I["foam_limit"]).sum() / (len(t) / 8766)


def report():
    a, lo, hi = weigh(), weigh(I["unsure"][0]), weigh(I["unsure"][1]); w = width(); W = {c: dict(T.weather(c), city=c) for c in D.PLACE}; V = L.I["versions"]; kg4 = L.weigh(V["W4"])[0]
    o = ["# Thin panels on the sun wall: results", "", "Written by `walls.py`. CALCULATED; many inputs ASSUMED. Nothing tested.", "", f"{len(I['used'])} of {P['w']} W ({', '.join(I['used'])}), {len(I['used']) * P['w']} W. {a:.0f} kg ({lo:.0f} to {hi:.0f}). Width with the box on the front: {w[0]} to {w[1]} mm, limit {L.I['width_mm']['limit']}. {volts():.0f} V on the coldest morning, {1000 * volts() / 500:.0f} mA through wet hands.", "",
         "Places, x and height above the road, m: " + "; ".join(f"{k} {x0:.2f} to {x1:.2f}, {z0:.2f} to {z1:.2f}" for k, (x0, x1, z0, z1) in boxes().items()) + ".", "",
         "| City | kWh a year, wall south / turned 45 / 90 / north | December, kWh a day, south / 90 / north | per kg a year | W4, wind from 10: extra kWh a year | December, extra a day | per kg a year | both, extra a year / December a day |", "|---|---|---|---|---|---|---|---|"]
    for c in W:
        s = {t: sun(c, t) for t in (0, 45, 90, 180)}; e = L.sun(V["W4"], W[c], 20) - L.sun(V["R6"], W[c], 20)
        o.append(f"| {c} | " + " / ".join(f"{x.sum():.0f}" for x in s.values()) + " | " + " / ".join(f"{s[t][11] / 31:.1f}" for t in (0, 90, 180)) + f" | {s[0].sum() / a:.0f} | {e.sum():.0f} | {e[11] / 31:.1f} | {e.sum() / kg4:.0f} | {e.sum() + s[0].sum():.0f} / {(e[11] + s[0][11]) / 31:.1f} |")
    o += ["", "## Heat behind the panel", "", "| City | " + " | ".join(f"hottest, C (hours a year over {I['foam_limit']}), {h} W/m2K" for h in I["heat"]["loss"]) + " |", "|---|---|---|---|"]
    for c in W: o.append(f"| {c} | " + " | ".join("{:.0f} ({:.0f})".format(*hottest(c, h)) for h in I["heat"]["loss"]) + " |")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "walls.md").write_text(text); print(text)
