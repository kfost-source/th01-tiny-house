# SPDX-License-Identifier: GPL-3.0-or-later
"""Times from the finished FDS runs beside the hand sum.      python sim/fire-model/read.py        writes results.csv"""
import csv, math, sys
import fire_input as make
C = make.C
LEAF = C["door"]["leaf"][0] * C["door"]["leaf"][1]
sys.path.insert(0, str(make.ROOT / "sim/fire"))


def hand(fire, door, head):
    """Seconds left after the alarm by the formulas of sim/fire/options.py, with this model's fire height, alarm, door time, cracks and head height, so that only the method differs."""
    import options as H
    L = H.LV["middle"]; keep = dict(L); L.update(fire_height=1.0, lag_new=C["alarm"]["lag"], door_shuts=C["alarm"]["shuts_in"], head=min(max((head - 1.68) / (2.21 - 1.68), 0), 1)); clear = [f.cache_clear for f in vars(H).values() if hasattr(f, "cache_clear")]
    for c in clear: c()
    try:
        n = C["fires"][fire]["hand"]; area = C["cracks"][door]
        if area: t, a = H.held_open("gooseneck", n, "middle", L["lag_new"], "windows", leak=area)
        else: t, a = H.open_room("gooseneck", n, "middle", H.head("gooseneck", L, "windows")); a += L["lag_new"]
        return t - a
    finally:
        L.clear(); L.update(keep)
        for c in clear: c()


def table(f):
    """FDS writes units in the first line and names in the second."""
    with open(f, encoding="utf-8", newline="") as h: next(h); return [{k.strip(): float(v) for k, v in r.items()} for r in csv.DictReader(h)]


def first(rows, test): return next((r["Time"] for r in rows if test(r)), math.inf)


def starves(fire, heat):
    """When the heat of 5 s leaves its plan: under 80% because the air runs out, or over 120% because unburnt gas lights again. The first 30 s, under 11 kW, are not judged."""
    def share(t): five = [x for x in heat if 0 <= x["Time"] - t < 5]; return sum(x["HRR"] for x in five) / sum(make.planned(fire, x["Time"]) for x in five)
    low = [r["Time"] for r in heat if r["Time"] > 30 and not C["starved"] <= share(r["Time"]) <= 2 - C["starved"]]
    return low[0] if low else math.inf


def burnt(rows, key):
    """When bare skin that stays there from the start would burn: the parts of each second's burning time add up to 1."""
    B, dose, last = C["burn"], 0.0, rows[0]["Time"]
    for r in rows:
        dose += (r["Time"] - last) / 60 * max(r[key], 0) ** B["n"] / B["k"]; last = r["Time"]
        if dose >= 1: return r["Time"]
    return math.inf


def judge(rows, good=math.inf):
    """Seconds from the start: smoke at an alarm, alarm, and the first broken limit at every place and height. Door: greatest force of the pressure on the whole leaf while the run is good, and what it takes to slide it then."""
    A, L = C["alarm"], C["limits"]; out = dict(alarm=first(rows, lambda r: max(r["smoke room"], r["smoke over the bed"]) >= A["limit"]) + A["lag"], places={}, door=None)
    for n, q in C["places"].items():
        for z in q["heads"]:
            k = f"{n} {z}"; t = dict(sight=first(rows, lambda r: r[f"{k} sight"] < L["sight"]), heat=first(rows, lambda r: r[f"{k} T"] > L["temperature"]), CO=first(rows, lambda r: r[f"{k} CO"] > L["co"]), burn=burnt(rows, f"{k} heat") if f"{k} heat" in rows[0] else math.inf); w = min(t, key=t.get); out["places"][n, z] = (t[w], w if math.isfinite(t[w]) else "none", t)
    shut = [r for r in rows if r.get("door shut", 0) > 0 and r["Time"] < good]
    if shut:
        push = [(sum(r[f"pressure room {z}"] - r[f"pressure bed {z}"] for z in make.HEIGHTS) / len(make.HEIGHTS), r["Time"]) for r in shut]
        hi, lo = max(push), min(push); n = max(abs(hi[0]), abs(lo[0])) * LEAF; out["door"] = dict(shut=shut[0]["Time"], most=hi, least=lo, force=n, slide=[n * k for k in C["door"]["rub"]])
    return out


if __name__ == "__main__":
    res, num = [], lambda v: "none" if math.isinf(v) else round(v, 1)
    for n, (fire, door, *more) in C["cases"].items():
        d = make.OUT / make.slug(n); f = d / f"{make.slug(n)}_devc.csv"
        if not f.exists(): print(f"{n}: not run"); continue
        rows = table(f); good = starves(fire, table(d / f"{make.slug(n)}_hrr.csv")); r = judge(rows, good); a = r["alarm"]; p = r["door"]
        print(f"{n}: to {rows[-1]['Time']:.0f} s, alarm {num(a)}, fire leaves its plan at {num(good)}" + (f", door pressed {p['least'][0]:.0f} to {p['most'][0]:.0f} Pa, {p['force']:.0f} N on the leaf" if p else ""))
        for (k, z), (t, why, _) in r["places"].items():
            h = "" if k not in ("far bed window", "sun bed window") or more and more != ["fine"] else "{} ({} to {})".format(*(C["bed_hand"][door][i] for i in (1, 0, 2))) if fire == "bed" and z == 1.65 and door in C["bed_hand"] else round(hand(fire, door, z)) if not fire.startswith("bed") and z >= 1.65 else ""
            res.append([n, make.grid(n), round(rows[-1]["Time"]), num(a), k, z, num(t), num(t - a), why, "" if t < good or math.isinf(t) else "after the fire left its plan", h, *((num(x) for x in (p["most"][0], p["least"][0], p["force"], *p["slide"])) if p else ())])
    with open(make.HERE / "results.csv", "w", encoding="utf-8", newline="") as h: w = csv.writer(h, lineterminator="\n"); w.writerow(["case", "grid m", "run to s", "alarm s", "place", "head height m", "limit broken s", "seconds left after the alarm", "first limit", "doubt", "hand sum, seconds left", "most pressure from room Pa", "least Pa", "force on the leaf N", "to slide it, least N", "to slide it, most N"]); w.writerows(res)
    print(f"{len(res)} rows")
