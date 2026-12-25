# SPDX-License-Identifier: GPL-3.0-or-later
"""Front of the garden: weight, price and strength of four kinds of pane in one frame.   python interior/front/front.py
Hand formulas only. No CAD, no stress model, nothing built. Writes parts.csv, results.json and results.txt."""
import csv
import json
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
C = yaml.safe_load((HERE / "front.yaml").read_text(encoding="utf-8"))
G, E = 9.81, 69000.0


def box(b, d, t):
    """Bending values of a rectangular tube, bent over its depth d: I in mm4, Z in mm3."""
    i = (b * d ** 3 - (b - 2 * t) * (d - 2 * t) ** 3) / 12
    return i, 2 * i / d


def sizes():
    p, l, a = C["place"], C["leaves"], C["tube"]["a"]
    span = p["x"][1] - p["x"][0] - 2 * a
    high = p["high"]
    leaf = ((span + (l["n"] - 1) * l["overlap"]) / l["n"], p["beams_z"][1] - p["beams_z"][0] - a - l["play"])
    small = ((high["x"][1] - high["x"][0] - 2 * a + l["overlap"]) / 2, high["z"][1] - high["z"][0] - 2 * a - l["play"])
    tall = p["ceiling"] - p["beams_z"][0]
    slot = (C["slot"][1] - C["slot"][0]) * (span - 2 * l["n"] * C["film_frame"]["wide"]) / 100      # cm2 with all leaves shut; stiles taken off
    return dict(slot_cm2=slot, span=span, leaf=leaf, small=small, rear=(p["ends"]["rear"][1] - p["ends"]["rear"][0], tall), entry=(p["ends"]["entry"][1] - p["ends"]["entry"][0], tall), one_open=leaf[0] - 2 * l["overlap"], two_open=span - leaf[0], air_low_cm2=(C["free_floor"][1] - C["free_floor"][0] - C["free_floor"][2]) * C["skirt"]["z"][0] / 100,
                skirt=(span, C["skirt"]["z"][1] - C["skirt"]["z"][0]))


def film_pull(temperature, t, f=None):
    """N/mm along the edge, stretched in both directions."""
    f = f or C["film_pull"]
    return max(0.0, f["when_fitted"] + (f["fitted_at"] - temperature) * f["expansion_gap"] * f["modulus"] * t / (1 - f["poisson"]))


def leaf_mass(pane, w, h, slot=False):
    """kg and usd of one leaf with its edge parts."""
    q, area = C["panes"][pane], w * h / 1e6
    kg, usd = area * q["kg"], area * q["usd"] * 1.25      # a quarter of offcut
    if q.get("film"):
        f = C["film_frame"]; run = (2 * (w + h) + w) / 1000; kg += run * (f["kg_m"] + f["clamp_kg_m"]) + .1; usd += run * (f["usd_m"] + f["clamp_usd_m"])      # .1 for riveted corners
        if slot: kg += w / 1000 * f["kg_m"]; usd += w / 1000 * f["usd_m"]      # the bar above the slot; film and clamp only move up to it
    else:
        run = q["stiles"] * (w + h) / 1000; kg += run * C["stile"]["kg_m"]; usd += run * C["stile"]["usd_m"]      # a frame on all four sides, none for thick glass
    return kg, usd


def parts(pane):
    s, p, t = sizes(), C["place"], C["tube"]
    rows = []
    add = lambda name, n, kg, usd: rows.append((name, n, round(kg, 3), round(usd, 1)))
    add("post, floor to ceiling", 2, p["ceiling"] / 1000 * t["kg_m"], p["ceiling"] / 1000 * t["usd_m"])
    add("beam, lower and upper", 2, s["span"] / 1000 * C["beam"]["kg_m"], s["span"] / 1000 * C["beam"]["usd_m"])
    add("sliding leaf before the trays", C["leaves"]["n"], *leaf_mass(pane, *s["leaf"], slot=True))
    add("sliding leaf before the high shelves", 2, *leaf_mass(pane, *s["small"]))
    add("fixed pane at the rear end", 1, *leaf_mass(pane, *s["rear"]))
    for name, (w, h) in {"sheet at the entry end": s["entry"], "covers before the tanks": s["skirt"]}.items():
        add(name, 1, w * h / 1e6 * C["skirt"]["kg_m2"], w * h / 1e6 * C["skirt"]["usd_m2"])
    for name, (n, kg, usd, _) in C["other"].items():
        add(name, n, kg, usd)
    add("not listed", 1, C["spare"] * sum(r[1] * r[2] for r in rows), 0)
    return rows


def checks(pane):
    """Stress as built against yield, and forces on the house's inserts with the factor in them and one bolt of two open."""
    s, p, t, g, k = sizes(), C["place"], C["tube"], C["load"], C["factor"]
    b = C["beam"]; i, z = box(b["a"], b["a"], b["t"]); pz = box(t["a"], t["a"], t["t"])[1]
    rows = {r[0]: r[1] * r[2] for r in parts(pane)}
    leaves = rows["sliding leaf before the trays"]
    one = leaves / C["leaves"]["n"]
    low = leaves + rows["beam, lower and upper"] / 2 + rows["covers before the tanks"] + .8
    high = sum(C["hangs_on_upper_beam"].values()) + rows["beam, lower and upper"] / 2 + 1.5
    post = rows["post, floor to ceiling"] / 2
    ends = (rows["fixed pane at the rear end"] + rows["sheet at the entry end"]) / 2
    H, zl, zh = p["ceiling"], p["beams_z"][0] + t["a"] / 2, p["beams_z"][1] + t["a"] / 2
    beam = lambda kg, a: a * G * kg * s["span"] / 8 / z
    sag = lambda kg: 5 * kg * G / s["span"] * s["span"] ** 4 / (384 * E * i)
    side = lambda a: a * G * ((low / 2 + ends) * zl * (H - zl) + (high / 2 + ends) * zh * (H - zh)) / H / pz      # both peaks added, on the safe side
    total = low + high + 2 * post + 2 * ends
    out = dict(mass=dict(on_lower_beam=low, on_upper_beam=high, all=total), stress={
        "lower beam, 3 g, middle foot missing": beam(low, g["up_down"]), "lower beam, someone steps on it": C["step"] * s["span"] / 2 / 4 / z, "upper beam, 3 g": beam(high, g["up_down"]),
        "post, 0.5 g sideways": side(g["sideways"]), "one post alone, 0.8 g along the house": 2 * side(g["forward"])}, sag_mm=dict(lower=sag(low), upper=sag(high)))
    out["reserve"] = {n: t["yield"] / v for n, v in out["stress"].items()}
    share = low / 2 + high / 2 + post + ends
    top = lambda a: a * G * ((low / 2 + ends) * zl + (high / 2 + ends) * zh + post * H / 2) / H
    foot = lambda a: a * G * share - top(a)
    out["insert"] = {"floor, pulled up, ceiling not helping": k * g["up_down"] * G * share, "floor, along the house": k * 2 * foot(g["forward"]), "ceiling, along the house": k * 2 * top(g["forward"]), "ceiling, sideways": k * top(g["sideways"])}
    out["one_pin"] = {"up": k * g["up_down"] * G * one, "along": k * g["forward"] * G * one, "across": k * g["sideways"] * G * one}      # the other one open
    q, (w, h) = C["panes"][pane], s["leaf"]
    lever = w / 2 / C["pin_from_corner"]      # one pin gone: the leaf turns about its near corner
    out["one_pin_alone"] = k * G * one * ((g["up_down"] * w / 2 + g["forward"] * h / 2) / C["pin_from_corner"]); out["one_pin_alone_up"] = out["one_pin"]["up"] * lever
    if q.get("film"):
        f, n = C["film_frame"], q.get("pull") or C["film_pull"]; fi, fz = box(f["deep"], f["wide"], f["t"]); oi, oz = box(f["wide"], f["deep"], f["t"]); low_part = f["bar_z"] - p["beams_z"][0] - t["a"]; up = h - low_part
        pull = {k: film_pull(n[k], q["t"], n) for k in ("used", "parked")}; bend = lambda x: x * up ** 2 / 12 / fz; push = C["push"] * low_part * up / h / 2 / oz
        out["film_n_mm"] = pull; out["leaf"] = {"film alone, in use": bend(pull["used"]), "film alone, empty house": bend(pull["parked"]), "push alone": push, "push and film, in use": push + bend(pull["used"]), "bar alone, push": C["push"] * w / 4 / oz, "bow under the push, mm": C["push"] * low_part ** 2 * up ** 2 / (3 * E * 2 * oi * h)}
        out["leaf_reserve"] = t["yield"] / max(out["leaf"]["push and film, in use"], out["leaf"]["film alone, empty house"])
    else:
        si, sz = box(C["stile"]["wide"], C["stile"]["deep"], C["stile"]["t"]); ei = q["e"] * w * q["t"] ** 3 / 12 + q["stiles"] * E * si; m = C["push"] * h / 4
        out["push"] = dict(bow=C["push"] * h ** 3 / (48 * ei), stile=m * E * C["stile"]["deep"] / 2 / ei if q["stiles"] else 0, pane=m * q["e"] * q["t"] / 2 / ei)
    return out


def round_all(x):
    return {k: round_all(v) for k, v in x.items()} if isinstance(x, dict) else round(x, 2 if abs(x) < 2 else 1) if isinstance(x, float) else x


def main():
    s = sizes(); lines = []
    res = dict(sizes={k: [round(z) for z in v] if isinstance(v, tuple) else round(v) for k, v in s.items()}, panes={})
    lines.append(str(res["sizes"]))
    area = (C["leaves"]["n"] * s["leaf"][0] * s["leaf"][1] + 2 * s["small"][0] * s["small"][1] + s["rear"][0] * s["rear"][1]) / 1e6
    res["pane_m2"] = round(area, 2)
    for n, q in C["panes"].items():
        rows, c = parts(n), round_all(checks(n))
        r = res["panes"][n] = dict(kg=round(sum(a[1] * a[2] for a in rows), 1), usd=round(sum(a[1] * a[3] for a in rows), -1), heat_mj=round(area * q["kg"] * q["mj_kg"]), leaf_kg=[a[2] for a in rows if a[0] == "sliding leaf before the trays"][0], checks=c)
        lines.append(f"{n:28} {r['kg']:5.1f} kg, plan {C['budget']} | leaf {r['leaf_kg']:.1f} kg | burns {r['heat_mj']} MJ | ${r['usd']:,.0f} | " + str({k: v for k, v in c.items() if k in ('push', 'leaf', 'leaf_reserve')}))
    lines += ["", "chosen: " + C["chosen"]] + [f"   {k}: {v}" for k, v in res["panes"][C["chosen"]]["checks"].items()]
    with open(HERE / "parts.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["part", "number", "kg each", "usd each"]); w.writerows(parts(C["chosen"]))
    (HERE / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
    (HERE / "results.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return res


if __name__ == "__main__":
    main()
