# SPDX-License-Identifier: GPL-3.0-or-later
"""What runs around the clock off the grid, what may rest, and the days that wins.
    python electronics/standing-loads/standing.py <folder electronics/power of gate2/roof-only-power>   writes standing.csv and standing.md, about 1 minute
Watts from loads.yaml. Days SIMULATED with electronics/normal-days/levers.py: six panels, five habits, water kept hot all day. Heat that these machines give the rooms is left as it was."""
import csv, pathlib, sys
import numpy as np, yaml

HERE = pathlib.Path(__file__).resolve().parent; C = yaml.safe_load((HERE / "loads.yaml").read_text(encoding="utf-8"))
TWIN = (2.98, 3.20)      # normal days lost and hookup days gained by each 0.1 kWh a day: mean of five cities, small_loads.py of the twin, 28.6 kWh, today's plan without the habits
EFF = {"24 V": .89, "48 V": 1., "120 V": .93}; ON = C["on_all_day"]; WAY = .98


def kwh(load, w): return w * .024 / EFF[ON[load]["bus"]] / WAY      # a day, out of the battery


def steps(idle):
    """Name, load, W less than today (minus: more), by city where it differs. idle: share of hours in which the climate units have nothing to do."""
    out = [("not counted so far", n, {s: -x["w"] for s in idle}) for n, x in ON.items() if not x["counted"]]
    out += [("better figure", n, {s: ON[x["load"]]["w"] - x["w"] for s in idle}) for n, x in C["better_figure"].items()]
    out += [("if chosen", n, {s: ON[x["load"]]["w"] - x["w"] for s in idle}) for n, x in C["if_chosen"].items()]
    for n, x in C["rest"].items():
        w = ON[x["load"]]["w"]; out.append(("may rest" if x.get("worth", True) else "not worth it", n, {s: (w * v) if x["w"] is None else w - x["w"] for s, v in idle.items()}))      # climate units: off in the idle share of the hours they have power
    return out


def load_of(name): return name if name in ON else (C["better_figure"] | C["if_chosen"] | C["rest"])[name]["load"]


if __name__ == "__main__":
    folder = sys.argv[1]; sys.argv = [sys.argv[0], folder]; sys.path.insert(0, str(HERE.parent / "normal-days")); import levers as L
    old = L.loads; extra = {s: np.zeros(2) for s in L.S}
    def loads(*a): return {s: np.vstack([x[0] - extra[s][0], x[1] - extra[s][1], x[2]]) for s, x in old(*a).items()}
    L.loads = loads; m = L.model(25., 15.); _, _, rooms = L.O.loads(m, dict(m.A, heat_set=20.5, room_rh_set=.53, garden_max_t=30.), False, None, {})
    idle = {s: float(((r.heat_w.values <= 0) & (r.cool_w.values <= 0) & (r.temp_air.values > 5)).mean()) for s, r in rooms.items()}; base = L.days_many(L.HABITS); rows = []
    def run(todo):
        for s in L.S: extra[s][:] = 0
        for g, n, w in todo:
            x = ON[load_of(n)]
            for s in L.S: extra[s] += np.array([x["half"], 1 - x["half"]]) * kwh(load_of(n), w[s]) / 24
        return L.days_many(L.HABITS)
    def add(name, group, todo, b, before=0.):
        r = run(todo); k = np.mean([sum(kwh(load_of(n), w[s]) for g, n, w in todo) for s in L.S]); d = (r - b); line = [round((float(k) - before) * 10 * q, 1) for q in TWIN]
        rows.append(dict(group=group, change=name, kwh_day=round(float(k), 2), **{f"{c} {t}": round(r[i, j]) for i, c in enumerate(L.S) for j, t in enumerate(("normal", "saving", "hookup"))}, normal_mean=round(r[:, 0].mean()), hookup_mean=round(r[:, 2].mean()), normal_won=round(d[:, 0].mean(), 1), hookup_saved=round(-d[:, 2].mean(), 1), twin_normal=line[0], twin_hookup=line[1]))
        return r, float(k)
    S = steps(idle); add("five habits, as counted", "start", [], base)
    for x in S: add(x[1], x[0], [x], base)
    miss, better, rest = ([x for x in S if x[0] == g] for g in ("not counted so far", "better figure", "may rest"))
    honest, k0 = add("with the forgotten loads and the better figures", "sum", miss + better, base); add("the same with two MG battery boxes", "sum", miss + better + [x for x in S if x[0] == "if chosen"], base)
    for name, ok in (("and what is decided, provisional", ("decided",)), ("and the taps shut at night", ("decided", "agreed")), ("and frugal boards for the safety controllers", ("decided", "agreed", "later"))): add(name, "sum", miss + better + [x for x in rest if C["rest"][x[1]]["state"] in ok], honest, k0)
    with open(HERE / "standing.csv", "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)
    T = ["# Standing loads: results", "", "Written by `standing.py` from `loads.yaml`. kWh a day out of the battery. Days normal/saving/hookup a year, SIMULATED, five habits, water kept hot. Won and saved: mean of five cities; in the last three rows ('and ...') against the row 'with the forgotten loads', while their kWh stay against the first row. Twin's line: the same kWh times the twin's days for 0.1 kWh, counted without the habits.", "", f"Share of hours in which the rooms' climate unit has nothing to do and the air is over 5 °C: " + ", ".join(f"{s} {100 * v:.0f}%" for s, v in idle.items()) + ".", "", "| Load | W | kWh a day | Known from | Owner | Protects people | In the table before |", "|---|---|---|---|---|---|---|"]
    T += [f"| {n} | {x['w']:g} | {kwh(n, x['w']):.2f} | {dict(S='sheet', C='counted', A='ASSUMED')[x['src']]} | {x['owner']} | {'yes' if x['people'] is True else 'partly' if x['people'] else 'no'} | {'yes' if x['counted'] else 'no'} |" for n, x in sorted(ON.items(), key=lambda q: -kwh(q[0], q[1]["w"]))]
    T += ["", "| Step | kWh a day less | " + " | ".join(L.S) + " | normal days won | hookup days saved | twin's line, both |", "|---" * 10 + "|"] + [f"| {r['change']} | {r['kwh_day']} | " + " | ".join("/".join(str(r[f"{c} {t}"]) for t in ("normal", "saving", "hookup")) for c in L.S) + f" | {r['normal_won']} | {r['hookup_saved']} | {r['twin_normal']} / {r['twin_hookup']} |" for r in rows]
    (HERE / "standing.md").write_text("\n".join(T) + "\n", encoding="utf-8"); print("\n".join(T)); print(sum(kwh(n, x["w"]) for n, x in ON.items()), sum(x["w"] for x in ON.values()))
