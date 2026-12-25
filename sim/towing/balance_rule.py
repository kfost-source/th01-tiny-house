# SPDX-License-Identifier: GPL-3.0-or-later
"""Balance rule of the shorter gooseneck, axles 5.67 m behind the pin, battery behind the wheels: the hitch share in every water and belongings case, and what taking out, adding or moving a part does to it. CALCULATED from the parts list; tank sizes from params/th01.yaml.
Run with the toolset loaded:  python sim/towing/balance_rule.py     writes results/balance_rule.{txt,json}"""
import json
import layout_final as A, run_all as R
from loads import P, props
LOW, MOST, CAP = .18, 1250, 5670; W = P["water"]; full = lambda k: W[k]["value"]


def room(r): return float(r[3]) / 1e3 + A.PIN


def cases():
    A.use("short"); x = {r[1]: (room(r), r[2], r[4], r[5]) for r in A.B if r[0] in ("water", "water_system") and r[3] != "axle"}
    find = lambda s: next(v for k, v in x.items() if k.lower().startswith(s)); d, g, w, t = (find(s) for s in ("drinking water on the road", "garden tanks on the road", "waste tank", "treated greywater")); put = lambda q, kg: (kg, q[0], q[2], q[3])
    fresh = [put(d, full("tank_fresh") - d[1]), put(g, full("garden_water") - g[1])]; used = [put(w, full("tank_waste")), put(t, full("tank_grey"))]; dry = [put(d, -d[1]), put(g, -g[1])]; none = [(-r[2], room(r), r[4], r[5]) for r in A.B if r[0] == "cargo"]; out = {}
    for n, tot in (("own weight", None), ("filled to 5,670 kg", CAP)):
        out |= {f"{n}, as planned": A.load(tot), f"{n}, all belongings at the rear wall": A.load(tot, cargo_rear=1), f"{n}, all belongings at the front wall": A.load(tot, cargo_front=1)}
    return out | {"no belongings, no water": A.load() + none + dry, "no belongings": A.load() + none, "no water": A.load() + dry, "fresh and garden tanks full": A.load() + fresh, "waste and grey tanks forgotten full": A.load() + used,
                  "no water, belongings at the rear wall": A.load(cargo_rear=1) + dry, "fresh and garden full, belongings at the rear wall": A.load(cargo_rear=1) + fresh, "waste and grey full, belongings at the front wall": A.load(cargo_front=1) + used}


def rule(a):
    """Where the centre of mass of the house as planned may lie with the axles at a: 'free' lets all belongings go to the rear or front wall, 'half' lets half of them, 'planned' keeps them in their places. Room in cm and in kg x m of moved or removed weight."""
    A.use("short"); A.BATTERY = a + .924; out = {}
    for n, tot in (("own weight", None), ("5,670 kg", CAP)):
        p, r, f = (props(A.load(tot, **k), a) for k in ({}, dict(cargo_rear=1), dict(cargo_front=1))); m = p["m"]; back, front = (1 - LOW) * a, a * (1 - MOST / m)
        out[n] = dict(kg=m, x=p["x"], share=p["frac"], hitch_kg=p["tongue"], planned=(front, back), free=(front + p["x"] - f["x"], back + p["x"] - r["x"]), half=(front + (p["x"] - f["x"]) / 2, back + (p["x"] - r["x"]) / 2), belongings=(p["x"] - f["x"], r["x"] - p["x"])); A.BATTERY = a + .924
    return out



def cost(kg, x, a):
    """What a part changes, kg (minus: taken out) at x m behind the pin: kg m used of the share budget (never under 18%) and of the load budget (never over MOST). Exact: both limits are straight lines in kg and kg x m. Below zero gives room back."""
    return kg * (x - (1 - LOW) * a), kg * (a - x)


def main():
    A.use("short"); a0 = A.AX; out, res = [], dict(cases={}, rule={}); say = lambda s: (print(s), out.append(s)); say(f"Shorter gooseneck, battery behind the wheels. Limits: at least 18% on the hitch, never over {MOST:,} kg on it (planning figure, not proven), at most 5,670 kg in all. Axles {a0:.2f} m behind the pin")
    for k, it in cases().items():
        p = props(it, a0); bad = [t for t, q in (("under 18%", p["frac"] < LOW), (f"hitch over {MOST:,} kg", p["tongue"] > MOST), ("too heavy", p["m"] > CAP + 1)) if q]; res["cases"][k] = dict(kg=p["m"], share=p["frac"], hitch_kg=p["tongue"], bad=bad); say(f"{k:54} {p['m']:.0f} kg, {p['frac']:.1%} = {p['tongue']:.0f} kg{'  ' + ', '.join(bad).upper() if bad else ''}")
    say("Where the centre of mass of the house as planned may lie, m behind the pin, and how far it is from the two ends, cm forward / back")
    for a in (5.60, 5.64, 5.66, 5.67, 5.70):
        res["rule"][f"{a:.2f}"] = r = rule(a)
        for n, q in r.items(): say(f"axles {a:.2f} m, {n:11} {q['share']:.1%} = {q['hitch_kg']:.0f} kg, centre {q['x']:.3f} m; " + "; ".join(f"{t}: {q[k][0]:.3f} to {q[k][1]:.3f}, room {100 * (q['x'] - q[k][0]):+.1f} / {100 * (q[k][1] - q['x']):+.1f} cm = {q['kg'] * (q['x'] - q[k][0]):+.0f} / {q['kg'] * (q[k][1] - q['x']):+.0f} kg m" for t, k in (("belongings in their places", "planned"), ("at most half the belongings at one end wall", "half"), ("belongings anywhere", "free"))))
    (R.OUT / "balance_rule.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (R.OUT / "balance_rule.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
