# SPDX-License-Identifier: GPL-3.0-or-later
"""Panels over the garden front and the sheets at its rear end: weight, fuel, locks, and the front's frame with them on it.   python interior/front/upper.py
Hand formulas and combined.py's frame. Nothing built. Writes upper.json."""
import copy
import json
from pathlib import Path

import numpy as np
import yaml

import combined as X
import front as F

HERE = Path(__file__).resolve().parent
U = yaml.safe_load((HERE / "upper.yaml").read_text(encoding="utf-8"))
C, G = F.C, F.G


def panel(kind=None):
    """Width, height, area of film in m2 (clear part, or the whole pane with its safety film) and kg of one panel."""
    p, r, kind = U["panels"], U["rail"], kind or U["chosen"]; f = C["film_frame"]
    w = (F.sizes()["span"] - (p["n"] + 1) * p["gap"]) / p["n"]; h = r["z"][0] - p["above"] - (C["place"]["beams_z"][1] + C["tube"]["a"]) - p["foot"]
    if kind == "glass": f = U["glass"]
    run, area = 2 * (w + h) / 1000, (w - 2 * f["wide"]) * (h - 2 * f["wide"]) / 1e6
    g = U["glass"]; pane = (w - 2 * f["wide"] + 2 * g["edge"]) * (h - 2 * f["wide"] + 2 * g["edge"]) / 1e6
    skin = {"film": area * C["panes"][C["chosen"]]["kg"] + run * C["film_frame"]["clamp_kg_m"], "glass": pane * (g["kg_m2"] + U["safety_film"]["kg_m2"]) + run * g["gasket_kg_m"], "polycarbonate": area * U["sheet"]["kg_m2"]}[kind]
    if kind == "glass": area = pane
    return w, h, area, run * f["kg_m"] + .1 + skin


def with_tops(kg_each, off):
    """The front with a weight at both posts' heads: blind, rail and what hangs on the rail."""
    class Front(X.Front):
        def masses(self, post):
            super().masses(post)
            for n in self.posts: self.m.append((n[-1], kg_each, np.array(off, float)))
    return Front


def main():
    p, s, e = U["panels"], U["strip"], U["rear"]; span = F.sizes()["span"] / 1000; q = C["panes"][s["film"]]
    w, h, area, kg = panel(); wide = (e["y"][1] - e["y"][0]) / 1000; tall = [(e["joint"] - e["z"][0]) / 1000, (e["z"][1] - e["joint"]) / 1000]
    strip_run = (s["x"][1] - s["x"][0] + s["rear_y"][1] - s["rear_y"][0]) / 1000; strip_area = strip_run * (s["top"] - U["rail"]["z"][1] + s["fold"]) / 1000
    rows = {"panels": p["n"] * kg, "two channels": span * sum(U["channel_kg_m"]), "strip in the skylight's well": strip_area * q["kg"] + 2 * strip_run * s["bar_kg_m"],
            "two sheets at the rear end": sum(wide * t * e["sheet_kg_m2"] + 2 * (wide + t) * e["edge_kg_m"] for t in tall), "small parts": sum(n * m for n, m in U["small"].values())}
    t = (e["z"][1] - U["entry"]["z"][0]) / 1000; rows["sheet at the entrance end"] = wide * t * e["sheet_kg_m2"] + 2 * (wide + t) * e["edge_kg_m"]
    rows["not listed"] = C["spare"] * sum(rows.values())
    total = sum(rows.values()); lf, sm, wd = F.sizes()["leaf"], F.sizes()["small"], C["film_frame"]["wide"]
    leaves = C["leaves"]["n"] * (lf[0] - 2 * wd) * (C["place"]["beams_z"][1] - C["slot"][1] - 3 * wd) / 1e6 + 2 * (sm[0] - 2 * wd) * (sm[1] - 2 * wd) / 1e6      # clear film of the three leaves and the two at the high shelves, m2
    film = dict(leaves=leaves * C["panes"][C["chosen"]]["kg"], strip=strip_area * q["kg"], panels=p["n"] * area * {"glass": U["safety_film"]["kg_m2"], "film": C["panes"][C["chosen"]]["kg"]}[U["chosen"]]); g = C["load"]; k = C["factor"]
    i, z = F.box(U["rail"]["a"], U["rail"]["a"], U["rail"]["t"]); on = span * U["rail"]["kg_m"] + rows["strip in the skylight's well"] + rows["two channels"] / 2
    m = [a * G * n * F.sizes()["span"] / 8 for a, n in ((g["up_down"], on), (g["sideways"], on + rows["panels"] / 2))]
    hang, off = C["hangs_on_upper_beam"], C["combined"]["offset"]; was, plain = copy.deepcopy((hang, off)), X.Front; tops = rows["strip in the skylight's well"] + span * U["channel_kg_m"][1]
    try:
        hang.pop("blind with tube"); X.Front = with_tops((U["blind"]["kg"] + tops) * (1 + C["spare"]) / 2, U["blind"]["offset"])
        hang["upper panels"], off["upper panels"] = total - tops - (rows["two sheets at the rear end"] + rows["sheet at the entrance end"]) / 2, [0, 0, 220]
        now = X.worst(C["tube"]); one = X.worst(C["tube"], [("bolt", a, b) for a in (0, 1) for b in (-1, 1)]); head = X.worst(C["tube"], [("ceiling", 0), ("ceiling", 1)])
    finally:
        X.Front = plain
        for d, old in zip((hang, off), was): d.clear(); d.update(old)      # combined.py holds the same dicts
    deep = (U["glass"] if U["chosen"] == "glass" else C["film_frame"])["deep"]; gasket = p["n"] * 2 * (w + h) / 1000 * U["glass"]["gasket_kg_m"] * U["glass"]["gasket_mj_kg"] * (U["chosen"] == "glass")
    out = dict(panel_mm=[round(w), round(h)], panel_kg={n: round(panel(n)[3], 2) for n in ("film", "glass", "polycarbonate")}, rows={n: round(v, 2) for n, v in rows.items()}, total_kg=round(total, 1),
               film_g={n: round(1000 * v) for n, v in film.items()} | {"all": round(1000 * sum(film.values()))}, film_mj=round(sum(film.values()) * q["mj_kg"], 1), etfe_was_g=round(1000 * leaves * C["panes"]["ETFE film 0.1 mm in frames"]["kg"]), fluoride_limit_g=round(U["air"]["rooms_m3"] * U["air"]["limit_g_m3"], 1),
               swing_needs_mm=round(deep + (p["held"] + 12) * deep / h, 1), gasket_mj=round(gasket, 1), moves_mm=head["moves_mm"]["value"],
               jump_n=round(k * g["up_down"] * G * kg), rail_reserve=round(U["rail"]["yield"] / (sum(m) / z), 1), rail_sag_mm=round(5 * on * G / F.sizes()["span"] * F.sizes()["span"] ** 4 / (384 * F.E * i), 1),
               frame={n: dict(reserve=r["reserve"], bolt_kn=round(k * r["floor_bolt_pull_n"]["value"] / 1000, 2), posts_kn=[round(k * r[f"{e}_post_pull_n"]["value"] / 1000, 2) for e in ("front", "rear")], floor_side_kn=round(k * r["floor_sideways_n"]["value"] / 1000, 2), foot_kn=round(k * r["middle_foot_n"]["value"] / 1000, 2), ceiling_kn=round(k * r["ceiling_sideways_n"]["value"] / 1000, 2), gap_mm=r["gap_closes_mm"]["value"], hz=r["slowest_swing_hz"]) for n, r in (("all bolts", now), ("one bolt gone", one), ("one head loose", head))})
    return out


if __name__ == "__main__":
    r = main(); (HERE / "upper.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); print(json.dumps(r, indent=1))
