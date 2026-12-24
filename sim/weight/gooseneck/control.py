# SPDX-License-Identifier: GPL-3.0-or-later
"""Mass control sheet: every weight with its owner, range, how it is known, and what knowing it would do to the odds. CALCULATED from mostly ASSUMED weights.
Run:  python sim/weight/gooseneck/control.py [interior folder]       writes mass_control.csv and mass_control.txt here"""
from trailers import BASE_ROWS, CAP, D, ends
import csv, math, yaml
from weigh import GOAL, HERE, MASS, items, kg, line, ranges
X = yaml.safe_load((HERE / "control.yaml").read_text(encoding="utf-8")); CH = D["reviewed"]["gooseneck as drawn, 8.4 m"]; Q = ranges(BASE_ROWS, ends(*CH)); TOTAL = kg(items(BASE_ROWS)) - D["targets"]["chassis"] + CH[1]
var = lambda a, m, b: (a * a + m * m + b * b - a * m - a * b - m * b) / 18; lean = lambda a, m, b: (a + b - 2 * m) / 3             # a triangle's variance, and its mean less its likely value
rows = []; used = set(X["settled"])
for n, (own, m, how, act, where, keys) in X["items"].items():
    used |= set(keys); q = [Q[k] for k in keys]; one = lambda i: math.sqrt(sum((v[i] - v[1]) ** 2 for v in q)); rows.append(dict(item=n, owner=own, low_kg=m - one(0), likely_kg=m, high_kg=m + one(2), known=how, settles_it=act, holds_for=where, var=sum(var(*v) for v in q), lean=sum(lean(*v) for v in q)))
PARTS = {}
for n, (own, how, act, where) in X["blocks"].items():
    used.add(n); a, m, b = Q[n]; rows.append(dict(item=n, owner=own, low_kg=a, likely_kg=m, high_kg=b, known=how, settles_it=act, holds_for=where, var=var(a, m, b), lean=lean(a, m, b)))
    PARTS[n] = [dict(item=r["item"], owner=own, low_kg=float(r["kg"]) * a / m, likely_kg=float(r["kg"]), high_kg=float(r["kg"]) * b / m, known=how, settles_it=act, holds_for=where) for r in MASS if r["budget_line"] == n.replace(" ", "_")]; assert abs(sum(r["likely_kg"] for r in PARTS[n]) - m) < .1
assert used == set(Q), used ^ set(Q); s = sum(r["likely_kg"] for r in rows); assert abs(s - TOTAL) < 1, (s, TOTAL)
SHARED = (D["shared"] * TOTAL) ** 2; V = sum(r["var"] for r in rows) + SHARED; Z = 2 * 1.2816; width = lambda v: Z * math.sqrt(v)
for r in rows: r["narrows_kg"] = width(V) - width(V - r["var"]); r["share"] = r["var"] / V
rows.sort(key=lambda r: -r["var"]); c = next(r for r in rows if r["item"] == "chassis"); c["low_kg"], c["high_kg"] = CH[0], CH[2]      # stated as 5% and 95% points, the triangle behind them is wider


def main():
    out = []; say = out.append; n = 10
    say(f"{len(rows)} items, likely {TOTAL:.0f} kg, mean {TOTAL + sum(r['lean'] for r in rows):.0f}, 10 to 90% about {width(V):.0f} kg wide; goal {GOAL:.0f}, limit {CAP:.0f}")
    say(f"share of the spread: chassis {rows[0]['share']:.0%}, one error common to all weights ({D['shared']:.1%}, ASSUMED) {SHARED / V:.0%}, the other {len(rows) - 1} items {1 - rows[0]['share'] - SHARED / V:.0%}"); assert rows[0]["item"] == "chassis"
    say(f"{'':3}{'item':50}{'owner':20}{'low':>6}{'likely':>8}{'high':>6}{'share':>7}{'narrows':>9}{'leans':>7}")
    for i, r in enumerate(rows, 1): say(f"{i:2} {r['item']:50}{r['owner']:20}{r['low_kg']:6.0f}{r['likely_kg']:8.0f}{r['high_kg']:6.0f}{r['share']:7.1%}{r['narrows_kg']:6.1f} kg{r['lean']:+7.1f}"); [say(f"     {q['item']:48}{q['owner']:20}{q['low_kg']:6.0f}{q['likely_kg']:8.0f}{q['high_kg']:6.0f}   one guess with the row above") for q in PARTS.get(r["item"], [])]
    t = rows[:n]; say(f"the first {n} together: range {width(V):.0f} to {width(V - sum(r['var'] for r in t)):.0f} kg wide; without the chassis among them {width(V - sum(r['var'] for r in t[1:])):.0f}. Lean of the {n}: {sum(r['lean'] for r in t):+.0f} kg")
    say(f"everything known, the common error gone too: 0; only the common error left: {width(SHARED):.0f} kg wide")
    for k in ("SOURCED", "CALCULATED", "ASSUMED", "a rule"): say(f"known as {k}: {sum(r['likely_kg'] for r in rows if r['known'].startswith(k)):.0f} kg")
    print("\n".join(out)); (HERE / "mass_control.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    with (HERE / "mass_control.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["rank", "item", "owner", "low_kg", "likely_kg", "high_kg", "how_known", "what_settles_it", "holds_for", "share_of_spread", "narrows_range_kg", "mean_above_likely_kg"])
        for i, r in enumerate(rows, 1): w.writerow([i, r["item"], r["owner"], *(round(r[k], 1) for k in ("low_kg", "likely_kg", "high_kg")), r["known"], r["settles_it"], r["holds_for"], round(r["share"], 4), round(r["narrows_kg"], 1), round(r["lean"], 1)]); [w.writerow(["", f"{r['item']}: {q['item']}", q["owner"], *(round(q[k], 1) for k in ("low_kg", "likely_kg", "high_kg")), q["known"], q["settles_it"], q["holds_for"], "", "", ""]) for q in PARTS.get(r["item"], [])]


if __name__ == "__main__": main()
