# SPDX-License-Identifier: GPL-3.0-or-later
"""Weight of the chosen gooseneck: middle, odds of really being under 12,500 lb, odds of passing the departure check at 12,250 lb. CALCULATED from mostly ASSUMED weights.
Run:  python sim/weight/chosen/weights.py       writes results.txt and control.csv here"""
import csv, sys, zlib
from pathlib import Path
import numpy as np, yaml
from scipy.stats import triang

HERE = Path(__file__).resolve().parent; D = yaml.safe_load((HERE / "items.yaml").read_text(encoding="utf-8")); I = D["items"]; N = 200_000; LB = 2.20462
own = lambda name: np.random.default_rng(zlib.crc32(name.encode()))      # each thing keeps its own luck from row to row


def tri(name, a, m, b): return np.full(N, float(m)) if a == b else triang.ppf(own(name).random(N), (m - a) / (b - a), a, b - a)


def frame(lo, mid, hi): z = own("chassis").standard_normal(N); return mid + z / 1.6449 * np.where(z > 0, hi - mid, mid - lo)


def out(name, kg): return -tri(name, kg[2], kg[1], kg[0])


def draws(row):
    rest = {n: v for n, v in I.items() if n != "chassis"}; y = sum(tri(n, *v[1:4]) for n, v in rest.items()); y = y + own("common").standard_normal(N) * D["common_error"] * sum(v[2] for v in rest.values())
    if row == "none": return y + frame(*I["chassis"][1:4])
    steps, known = row; y = y + frame(*(D["known_frame"] if known else I["chassis"][1:4])) + sum(out(n, v["kg"]) for n, v in D["plan"].items())
    for s in steps: hit = [(n, v) for n, v in D["steps"].items() if n.startswith(s)]; assert len(hit) == 1, s; y = y + out(hit[0][0], hit[0][1]["kg"])
    return y


def judge(y):
    shown = y * (1 + own("scale").standard_normal(N) * D["scale_error"]); ok = shown <= D["check"]
    tick = y * (1 + own("ticket").standard_normal(N) * D["ticket_error"])
    return dict(ticket=float((tick <= D["ticket"]).mean()), missing_ticket=float(np.quantile(tick, .95) - D["ticket"]), middle=float(np.median(y)), under=float((y <= D["cap"]).mean()), passes=float(ok.mean()), missing=float(np.quantile(shown, .95) - D["check"]), slips=float((ok & (y > D["cap"])).mean()))


def truck(): t = D["truck"]; return t["people"] + t["hitch kit"] + t["load"] + D["hitch"]["limit"]


def main():
    like = sum(v[2] for v in I.values()); plan = sum(v["kg"][1] for v in D["plan"].values())
    o = [f"Sum of the likely weights {like:.0f} kg, {like - plan:.0f} after the owner's plan. The middle lies higher because most ranges reach further up than down.", "",
         f"{'':52}{'middle':>8}{'margin':>8}{'under 12,500 lb':>17}{'passes 12,250 lb':>18}{'kg missing for 95%':>20}{'by certified ticket':>21}{'kg missing for 95%':>20}"]
    for n, row in D["rows"].items(): j = judge(draws(row)); o.append(f"{n:52}{j['middle']:8.0f}{1 - j['middle'] / D['cap']:8.1%}{j['under']:17.0%}{j['passes']:18.0%}{max(0, j['missing']):20.0f}{j['ticket']:21.0%}{max(0, j['missing_ticket']):20.0f}")
    y = draws([[], False]); a = judge(y); o += ["", "what kilograms are worth on the check, points: " + ", ".join(f"{k} kg {100 * (judge(y - k)['passes'] - a['passes']):.0f}" for k in (10, 20, 30, 50, 100, 150, 200, 250)), f"passes but really too heavy: {a['slips']:.2%}"]
    t = truck(); o += ["", f"truck: people, hitch kit, load and the hitch at its limit: {t:.0f} kg = {t * LB:.0f} lb; a sticker of {D['truck']['sticker_lb']} lb leaves {D['truck']['sticker_lb'] / LB - t:.0f} kg"]
    var = lambda v: (v[1] ** 2 + v[2] ** 2 + v[3] ** 2 - v[1] * v[2] - v[1] * v[3] - v[2] * v[3]) / 18
    with (HERE / "control.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow("item,owner,low_kg,likely_kg,high_kg,how_known,what_settles_it".split(",")); [w.writerow([n, *v]) for n, v in sorted(I.items(), key=lambda q: -var(q[1]))]
    (HERE / "results.txt").write_text("\n".join(o) + "\n", encoding="utf-8", newline="\n"); print("\n".join(o))


if __name__ == "__main__": main()
