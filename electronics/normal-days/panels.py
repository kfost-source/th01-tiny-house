# SPDX-License-Identifier: GPL-3.0-or-later
"""Can a stronger panel go on the six roof places? Fit, hold (SAF-08), kilos, wiring and normal days for each product of panels.csv.
    python electronics/normal-days/panels.py <folder electronics/power of gate2/roof-only-power>   writes panel-results.csv and panel-results.md, about 1 minute
Wind, glue, strips and wires come from the roof mounts study (sim/roof-mounts/mounts.py, not changed). CALCULATED; days SIMULATED; nothing measured."""
import csv, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / "sim/roof-mounts"))
import mounts as M      # noqa: E402

P = [{k: (float(v) if k in ("w", "l_mm", "w_mm", "h_mm", "kg", "glass_mm", "rear_pa", "voc", "isc", "tc_pmax", "tc_voc", "gap_mm") and v else v) for k, v in r.items()} for r in csv.DictReader(open(HERE / "panels.csv", encoding="utf-8"))]
TODAY = P[0]; PULL = {"1.7": M.pull_pa(M.WORST, 1.7), "2.5": M.pull_pa(M.WORST, 2.5)}; MARGIN = 1.5      # a test load holds 1.5 over a design load, SOURCED for REC, ZKFN and a sister of today's panel; ASSUMED for the rest
ROOF = dict(length=7400, width=2420, edge=70, edge_frame=140, far_from=1267)      # mm, version 3 of the layout. far_from: outer face of the sun wall to the skylight's upstand; edge: what the code wants, twice the height, 35 mm glued and 70 on rails
LIMIT = dict(voc_most=58, voc_better=50, isc=12)      # electrical, 2026-12-25, judgment under review; each panel at 25 C, two in a row
FRAME = dict(rails_kg_m=.8, rails=3, clamps_kg=.6, feet_kg=.5)      # A  three light rails, six clamps, glued feet
TOP_M = 3.44; HOUSE = dict(kg=5480, centre_m=1.5)      # m over the road: floor 0.837 and roof 2.6; centre height A


def lines_needed(p, aim=2.0, most=40):
    """Fewest glued strips that give the aim at 1.7 with the margin taken off, the two double ends of the mounts study kept."""
    return next(n for n in range(8, most) if hold(p, n)["1.7"] / MARGIN >= aim)
def pitch(p): return 350. if p["rear_how"].startswith("6 lines") else (p["l_mm"] - 80) / 4      # mm between the maker's lines; five lines where the sheet is silent, A
def gap(p, n): return (p["l_mm"] - 2 * 1000 * M.ENDS[1]) / (n - 3)
def hold(p, n=15):
    """Factor on the wind of SAF-08. Glued sheet: same load per metre of glue line as in the maker's test. Frame: the maker's highest test load from behind, whatever the clamps."""
    q = p["rear_pa"] * (1 if p["made_as"] == "frame" else pitch(p) / gap(p, n)); return {c: q / x for c, x in PULL.items()}
def one_open(p, n):
    """Factor at 1.7 and 2.5 with one inner line open, margin taken off."""
    return {c: x / 2 / MARGIN for c, x in hold(p, n).items()}
def glass_mpa(p, n, cp="1.7"): return .1 * PULL[cp] * (gap(p, n) / 1000) ** 2 * 6 / (p["glass_mm"] / 1000) ** 2 / 1e6 if p["glass_mm"] and p["made_as"] == "sheet" else None      # the glass alone over its strips, the rest of the sheet left out
def mount_kg(p, n=15):
    if p["made_as"] == "frame": return FRAME["rails"] * 1.2 * FRAME["rails_kg_m"] + FRAME["clamps_kg"] + FRAME["feet_kg"]
    old = M.P["width"], M.P["length"]; M.P["width"], M.P["length"] = p["w_mm"] / 1000, p["l_mm"] / 1000; k = M.mount_kg(n); M.P["width"], M.P["length"] = old; return k
def fit(p):
    """mm left over (minus: missing) with the code's distance to every edge: along the house, three lengthwise and one crosswise; across it beside the skylight as drawn; and between the two rows where there is no skylight, where the wires of both rows need about 90."""
    e = ROOF["edge_frame" if p["made_as"] == "frame" else "edge"]; g = p["gap_mm"]; return dict(along=ROOF["length"] - 2 * e - 3 * p["l_mm"] - 3 * g - p["w_mm"], skylight=ROOF["width"] - e - ROOF["far_from"] - 10 - p["w_mm"], between=ROOF["width"] - 2 * e - 2 * p["w_mm"])


def table(days):
    out = []
    for p in P:
        n = 15 if p is TODAY else lines_needed(p) if p["made_as"] == "sheet" else 0; h = hold(p, n or 15); m = mount_kg(p, n); f = fit(p); six = 6 * (p["kg"] + m); t = 6 * (TODAY["kg"] + mount_kg(TODAY)); s = glass_mpa(p, n)
        d = days(p); out.append(dict(panel=p["name"], watts=round(p["w"]), strips=n, factor_17=round(h["1.7"], 2), factor_25=round(h["2.5"], 2), if_test_17=round(h["1.7"] / MARGIN, 2), if_test_25=round(h["2.5"] / MARGIN, 2), one_open_17=round(one_open(p, n)["1.7"], 2) if n else "", one_open_25=round(one_open(p, n)["2.5"], 2) if n else "", glass_mpa=round(s) if s else "", mount_kg=round(m, 1), six_kg=round(six), more_kg=round(six - t), centre_up_mm=round((six - t) * (TOP_M - HOUSE["centre_m"]) / HOUSE["kg"] * 1000),
            left_along=round(f["along"]), left_skylight=round(f["skylight"]), between_rows=round(f["between"]), voc=p["voc"], pair_v=round(2 * p["voc"], 1) if p["voc"] else "", isc=p["isc"], price=p["price"], **d))
    return out


def day_counter(folder):
    sys.argv = [sys.argv[0], folder]; sys.path.insert(0, str(HERE)); import levers as L
    zero = {k: L.days_many(x) for k, x in (("", []), ("habits_", L.HABITS))}
    def days(p):
        if not p["tc_pmax"]: return {}
        L.PANEL["x"] = dict(w=p["w"], tc=p["tc_pmax"], kg=p["kg"]); L.CHANGE["x"] = dict(panel="x"); o = {}
        for k, x in (("", []), ("habits_", L.HABITS)): r = L.days_many([*x, "x"]); o |= {k + "normal": round(r[:, 0].mean()), k + "hookup": round(r[:, 2].mean()), k + "won": round((r - zero[k])[:, 0].mean()), k + "saved": round((zero[k] - r)[:, 2].mean())}
        return o
    return days


if __name__ == "__main__":
    rows = table(day_counter(sys.argv[1])); keys = list(rows[0])
    with open(HERE / "panel-results.csv", "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, keys, lineterminator="\n"); w.writeheader(); w.writerows(rows)
    T = ["# Stronger panels on the six roof places: results", "", "Written by `panels.py` from `panels.csv`. Factors CALCULATED for SAF-08 (2.0 asked), days SIMULATED, mean of five cities, water kept hot all day.", "", "| " + " | ".join(keys) + " |", "|---" * len(keys) + "|"] + ["| " + " | ".join(str(r.get(k, "")) for k in keys) + " |" for r in rows]
    (HERE / "panel-results.md").write_text("\n".join(T) + "\n", encoding="utf-8"); print("\n".join(T[4:]))
