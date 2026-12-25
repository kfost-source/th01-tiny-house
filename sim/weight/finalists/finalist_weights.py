# SPDX-License-Identifier: GPL-3.0-or-later
"""The two trailers still compared: likely weight, odds, mass control sheets and savings plan, each from its own parts list. CALCULATED from mostly ASSUMED weights.
Run:  python sim/weight/finalists/finalist_weights.py       writes table.txt, sets.txt, packages.txt, control short.csv, control tongue.csv and plan.txt here"""
import csv, math, zlib
from pathlib import Path
import numpy as np, yaml
from scipy.optimize import fsolve
from scipy.stats import triang

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]; D = yaml.safe_load((HERE / "items.yaml").read_text(encoding="utf-8")); CAP = 5670.; GOAL = .9 * CAP; AIM = (1 - D["aim"]) * CAP; N = 200_000; T = list(D["trailers"])


def ends(lo, m, hi):
    """Ends of the triangle whose 5th and 95th percentile are lo and hi."""
    f = lambda q: [triang.ppf(p, (m - q[0]) / (q[1] - q[0]), q[0], q[1] - q[0]) - v for p, v in ((.05, lo), (.95, hi))]; a, b = fsolve(f, [lo - .3 * (m - lo), hi + .3 * (hi - m)]); return [float(a), m, float(b)]


def rows(t):
    """The list's budget lines plus corrections, split into items: every kilogram once."""
    i = T.index(t); tr = D["trailers"][t]; L = {}
    for r in csv.DictReader((ROOT / tr["list"]).open(encoding="utf-8")): L[r["budget_line"]] = L.get(r["budget_line"], 0) + float(r["kg"])
    listed = sum(L.values()); L["chassis"] = tr["chassis"][1]
    for c in D["corrections"].values(): L[c[0]] += c[1 + i]
    out = [dict(item="chassis", owner="trailer", tri=ends(*tr["chassis"]), low=tr["chassis"][0], kg=tr["chassis"][1], high=tr["chassis"][2], known="CALCULATED from sections and an ASSUMED parts list", settles="axle maker's sheet, then the frame in CAD with every weld and bolt")]
    for n, q in D["items"].items():
        kg = q[2 + i]; kg = L[q[0]] - sum(p[2 + i] for p in D["items"].values() if p[0] == q[0] and p[2 + i] != "rest") if kg == "rest" else kg; assert kg >= -q[4] or kg == 0, (t, n, kg)
        if kg: out.append(dict(item=n, owner=q[1], tri=[kg + q[4], kg, kg + q[5]], low=kg + q[4], kg=kg, high=kg + q[5], known=q[6], settles=q[7]))
    assert abs(sum(r["kg"] for r in out) - sum(L.values())) < .01; return out, listed


draw = lambda r, t: np.full(N, float(t[1])) if t[0] == t[2] else triang.ppf(r.random(N), (t[1] - t[0]) / (t[2] - t[0]), t[0], t[2] - t[0])
def says(like, tot): m = np.median(tot); return f"{like:7.0f}{1 - like / CAP:7.1%}{m:8.0f}{1 - m / CAP:7.1%}{np.quantile(tot, .1):7.0f}{np.quantile(tot, .9):6.0f}{(tot <= GOAL).mean():6.0%}{(tot <= AIM).mean():6.0%}{(tot <= CAP).mean():6.0%}"
HEAD = f"{'likely':>7}{'margin':>7}{'middle':>8}{'margin':>7}{'10%':>7}{'90%':>6}{'10%r':>6}{'7%r':>6}{'cap':>6}"


def house(t):
    R, listed = rows(t); like = sum(q["kg"] for q in R); own = lambda n: np.random.default_rng(zlib.crc32(n.encode())); tot = sum(draw(own(q["item"]), q["tri"]) for q in R if q["item"] != "chassis")      # the same thing is as heavy on both trailers; each chassis errs on its own
    tr = D["trailers"][t]; lo, light, hi = tr["chassis"]; md = tr["chassis_middle"]; z = own("chassis" + t).standard_normal(N); tot = tot + md + z / 1.6449 * np.where(z > 0, hi - md, md - lo)      # meets the trailer study's 5, 50 and 95% points
    return R, listed, like, tot + own("common error").standard_normal(N) * D["common_error"] * (like - light), np.random.default_rng(1)


def sheet(t, R, like):
    var = lambda a, m, b: (a * a + m * m + b * b - a * m - a * b - m * b) / 18; V = sum(var(*q["tri"]) for q in R) + (D["common_error"] * (like - D["trailers"][t]["chassis"][1])) ** 2; w = lambda v: 2.563 * math.sqrt(v); R.sort(key=lambda q: -var(*q["tri"]))
    with (HERE / f"control {t}.csv").open("w", encoding="utf-8", newline="") as f:
        o = csv.writer(f, lineterminator="\n"); o.writerow("rank,item,owner,low_kg,likely_kg,high_kg,how_known,what_settles_it,share_of_spread,narrows_range_kg".split(","))
        for i, q in enumerate(R, 1): v = var(*q["tri"]); o.writerow([i, q["item"], q["owner"], *(round(q[k], 1) for k in ("low", "kg", "high")), q["known"], q["settles"], round(v / V, 4), round(w(V) - w(V - v), 1)])
    return [f"  {i:2} {q['item'][:60]:61}{q['owner']:12}{q['low']:6.0f}{q['kg']:7.0f}{q['high']:6.0f}" for i, q in enumerate(R[:10], 1)] + ["  known as " + ", ".join(f"{k} {sum(q['kg'] for q in R if q['known'].startswith(k)):.0f} kg" for k in ("SOURCED", "CALCULATED", "ASSUMED", "a rule", "part"))]


def packages(t="short"):
    """The packages for the chosen trailer, with what they do to the hitch and the truck."""
    H, K = D["hitch"], D["truck"]; _, _, like, _, _ = house(t); rows_ = sets(t, D["packages"][t]); o = []
    for line, (n, pick) in zip(rows_, D["packages"][t].items()):
        d = m = 0; bal = np.zeros(2)
        for w in pick:
            v = next(v for k, v in {**D["savings"], **D["bigger"]}.items() if k.startswith(w)); at = v if "m" in v else D["of_the_others"][w]
            d += v[t][1] * at["h"]; m += v.get("truck", 0); bal += at["m"]
        assert bal[0] <= H["ahead"] and bal[1] <= H["behind"], (n, bal); use = H["usual"] * like + d; load = K["people"] + K["always"] + K[t]["hitch"] + m
        o.append(f"{line[:56 + len(HEAD)]}{m:7}{bal[0]:9.0f} /{bal[1]:4.0f}{use:8.0f}{(load + use) * 2.20462:9.0f} to {(load + H['limit']) * 2.20462:.0f} lb")
    return o


def sets(t, wanted=None):
    """Each set of savings drawn as a whole, and what then rests on the truck."""
    R, _, like, tot, _ = house(t); K = D["truck"]; o = []
    for n, pick in ({"as it stands": [], **D["sets"]} if wanted is None else wanted).items():
        S = []
        for w in pick: hit = [s for k, s in {**D["savings"], **D["bigger"]}.items() if k.startswith(w)]; assert len(hit) == 1, (n, w); S += hit
        r = np.random.default_rng(7); y = tot + sum(draw(r, s[t]) for s in S); l = like + sum(s[t][1] for s in S); m = sum(s.get("truck", 0) for s in S); a, b = K[t]["share"]; load = [K["people"] + K["always"] + K[t]["hitch"] + m + q for q in (a * l, b * CAP)]
        o.append(f"  {n:54}{says(l, y)}{m:8}{load[0]:7.0f} to {load[1]:.0f} kg = {load[0] * 2.20462:.0f} to {load[1] * 2.20462:.0f} lb")
    return o


def main():
    tab, plan = [f"{'':36}{HEAD}"], [f"aim {AIM:.0f} kg on the middle of the draws, 7% under {CAP:.0f}; the 10% rule is {GOAL:.0f}"]
    for t in T:
        n = D["trailers"][t]["name"]; R, listed, like, tot, r = house(t); tab += [f"{n:36}{says(like, tot)}   from a list of {listed:.0f}"]; top = sheet(t, R, like); tab += ["", *top, ""]
        plan += ["", f"{n:62}{'':10}{'saves':>6}{HEAD}", f"  {'as it stands':60}{'':10}{0:6}{says(like, tot)}"]; g = 0; truck = 0
        for k, s in D["savings"].items():
            if not s[t][1]: continue
            if s["group"] != g: g = s["group"]; plan.append("  " + {1: "1. little or no loss", 2: "2. only Kurt can decide, most kilograms per loss first", 3: "3. ideas, nobody has shown them"}[g])
            tot = tot + draw(r, s[t]); like += s[t][1]; truck += s.get("truck", 0); plan.append(f"    {k:58}{s['state']:10}{s[t][1]:6}{says(like, tot)}")
        plan.append(f"    into the truck: {truck} kg")
    comp = ["Sets run as a whole. Last columns: kg that move into the truck, and everything on the truck: hitch load at the usual share and likely weight, and at the largest share and the full limit, with hitch, two people, spare wheel, house anchors and what moved in."]
    for t in T: comp += ["", f"{D['trailers'][t]['name']:56}{HEAD}   moved   on the truck", *sets(t)]
    pack = [f"The gooseneck's way back. Hand estimates. balance: kg m taken out ahead / behind, limits {D['hitch']['ahead']} and {D['hitch']['behind']}. hitch: usual load, kg. truck: everything on it at the usual hitch load and at the limit of {D['hitch']['limit']} kg", "", f"{D['trailers']['short']['name']:56}{HEAD}  moved   balance    hitch   truck", *packages()]
    a, b = (house(t)[3] for t in T); tab += [f"the bumper-pull is lighter in {(b < a).mean():.0%} of the draws, by {np.median(a - b):.0f} kg in the middle", "low and high: 5 and 95% points for the chassis, outermost ends for every other item"]
    for f, o in (("table.txt", tab), ("plan.txt", plan), ("sets.txt", comp), ("packages.txt", pack)): (HERE / f).write_text("\n".join(o) + "\n", encoding="utf-8", newline="\n"); print("\n".join(o), "\n")


if __name__ == "__main__": main()
