# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Daily electricity of the house without the garden, item by item, before and after real products. CALCULATED from loads.yaml.
Run: python3 electronics/daily-power/daily.py   (writes daily.md; weather files as in ../ground-panels/tray.py)"""
import pathlib, sys
import yaml

HERE = pathlib.Path(__file__).parent; I = yaml.safe_load((HERE / "loads.yaml").read_text())
DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def at_battery(x, bus): return (x["kwh"] if "kwh" in x else x["w"] * x["h"] / 1000) / I["bus"][bus]


def lines(guess=False, changes=()):
    """kWh a day taken from the battery, line by line."""
    out = {k: at_battery(v, v["bus"]) for k, v in I["loads"].items()}
    for c in (list(I["better_guess"].values()) if guess else []) + [I["changes"][k] for k in changes]: out[c["line"]] = at_battery(c["after"], I["loads"][c["line"]]["bus"])
    return out


def saved(name): line = I["changes"][name]["line"]; return lines(True)[line] - lines(True, [name])[line]


def climate(city): return {k: v / I["bus"]["48 V" if k == "frost" else "120 V"] for k, v in I["climate_kwh"][city].items()}


def counted(): return [k for k, c in I["changes"].items() if c["state"] != "not yet"]


def total(city, guess=False, changes=()): return sum(lines(guess, changes).values()) + sum(climate(city).values())


def on_a(city, guess=False, changes=()):
    """The part on battery half A; the halves run apart."""
    return sum(v * I["loads"][k]["a"] for k, v in lines(guess, changes).items()) + sum(v * I["climate_a"][k] for k, v in climate(city).items())


def roof(city): return I["roof_kwh"][city] * I["battery_way"]


def roof_by_month(city):
    """kWh a day from six fixed panels in a typical year, 75% of the label after losses."""
    sys.path.insert(0, str(HERE.parent / "ground-panels")); import hinged as L
    x = L.sun(L.I["versions"]["R6"], dict(L.T.weather(city), city=city), 20); return [float(a) / d for a, d in zip(x, DAYS)]


def write(months):
    C = counted(); T, G, N = lines(), lines(True), lines(True, C); add = lambda x: sum(x.values()); out = I["changes"]
    L = ["# Daily electricity without the garden", "", "Written by `daily.py` from `loads.yaml`. CALCULATED, kWh a day taken from the battery. Most watts are ASSUMED.", "",
         "| Line | Load list today | With better guesses | After changes |", "| --- | --- | --- | --- |"]
    L += [f"| {k} | {T[k]:.2f} | {G[k]:.2f} | {N[k]:.2f} |" for k in T] + [f"| **Sum before heating, cooling, drying, frost** | **{add(T):.1f}** | **{add(G):.1f}** | **{add(N):.1f}** |", ""]
    L += ["| Change | Saves | Extra kg | Extra $ | kWh a day per kg | kWh a day per $100 | State |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for k in sorted(out, key=lambda k: -saved(k)):
        c = out[k]; s = saved(k); kg = "no weight" if c["kg"] == 0 else "lighter" if c["kg"] < 0 else f"{s / c['kg']:.2f}"; d = "no price" if c["usd"] is None else "no cost" if c["usd"] == 0 else f"{100 * s / c['usd']:.2f}"
        L.append(f"| {k} | {s:.2f} | {c['kg']} | {'?' if c['usd'] is None else c['usd']} | {kg} | {d} | {c['state']} |")
    L += [f"| **All but the exchanger** | **{add(G) - add(N):.2f}** | {sum(out[k]['kg'] for k in C):.1f} | {sum(out[k]['usd'] for k in C)} | | | |", "",
          "Yearly average, kWh a day. Roof after 4% lost in and out of the battery. The halves share the roof equally and run apart.", "",
          "| City | Roof | Load list today | With better guesses | After changes | Short | Half A short | Half B short | Short, also with the exchanger |", "| --- " * 9 + "|"]
    for c in I["cities"]:
        r, t, a = roof(c), total(c, True, C), on_a(c, True, C); L.append(f"| {c} | {r:.1f} | {total(c):.1f} | {total(c, True):.1f} | {t:.1f} | {t - r:.1f} | {a - r / 2:.1f} | {t - a - r / 2:.1f} | {total(c, True, out) - r:.1f} |")
    if months:
        need = add(N) / I["battery_way"]
        L += ["", f"Roof by month, kWh a day, typical year, 75% of the label (electrical counts 78%). Bold: less than the {need:.1f} needed BEFORE any heating, cooling or drying.", "", "| City | " + " | ".join("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()) + " | Months short |", "| --- " * 14 + "|"]
        L += [f"| {c} | " + " | ".join(f"**{x:.1f}**" if x < need else f"{x:.1f}" for x in m) + f" | {sum(x < need for x in m)} |" for c, m in months.items()]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    text = write({c: roof_by_month(c) for c in I["cities"]}); (HERE / "daily.md").write_text(text); print(text)
