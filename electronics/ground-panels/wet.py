# SPDX-License-Identifier: GPL-3.0-or-later
"""Ground panels on wet grass, compared by what a person can touch. Hand sums, CALCULATED from wet.yaml.   python3 electronics/ground-panels/wet.py   (writes wet.md)"""
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; I = yaml.safe_load((HERE / "wet.yaml").read_text())
P, M, B = I["panels"], I["micro"], I["boards"]


def cold(k): p = P[k]; return p["voc"] * (1 + p["tc"] * I["cold_k"]) * I["volt_tol"]
def hot_voc(k, cell=65): p = P[k]; return p["voc"] * (1 - p["tc"] * (cell - 25))
def both(v): return 1000 * v / I["body_ohm"]                                           # mA, one hand on each wire
def soil_end(v): return 1000 * v / (I["body_ohm"] + (I["foot"] + I["bare_end"]) * I["soil"])      # mA, plus end touched, minus end in wet soil
def standing(v): return 1000 * v / (I["body_ohm"] + I["foot"] * I["soil"])             # mA, one wire touched, the other joined to earth
def trip_ms(ma): return 1000 * (20 / ma) ** 1.43                                       # longest time UL 943 gives a class A device; formula from memory, gives the 28.6 ms at 240 mA that UL quotes
def fits(k): p = P[k]; return cold(k) <= M["vmax"] and p["isc"] <= M["iscmax"]


def dc_in(k):
    """W a converter takes from one board: the current limit moves the panel up its curve; straight line from best point to open circuit, a careful figure."""
    p = P[k]; a = min(p["imp"], M["amax"]); v = p["vmp"] + (p["voc"] - p["vmp"]) * (p["imp"] - a) / p["imp"]; return min(p["w"], a * v), a, v


def way(k, where):
    """where: 'board' or 'house', the place of the converters. Power reaching the house's 120 V side in full sun, kg against today, volts."""
    w, a, v = dc_in(k)
    if where == "board":
        ac = min(M["w"], w * I["eff"]["micro"]); amps = B / 2 * ac / 120; loss = 2 * I["lead_m"] * I["wire"]["ac12"]["ohm_km"] / 1000 * amps / 120; kw = B * ac * (1 - loss) / 1000
        lead = 2 * I["lead_m"] * I["wire"]["ac12"]["kg_m"] + I["drops_kg"]; box = I["box_kg"]["ac"]
    else:
        c = "dc6" if k.startswith("two") else "dc4"; loss = 2 * I["lead_m"] * I["wire"][c]["ohm_km"] / 1000 * a / v; kw = B * min(M["w"], w * (1 - loss) * I["eff"]["micro"]) / 1000
        lead = B * I["lead_m"] * I["wire"][c]["kg_m"]; box = I["box_kg"]["dc"]
    kg = B * (P[k]["kg"] + M["kg"]) + lead + box - sum(I["now"].values())
    return dict(kw=kw, loss=loss, lead=lead, kg=kg, half_w=B / 2 * min(M["w"], w * I["eff"]["micro"]))


def bus_after(watts):
    """V on the 48 V bus when the battery drops out and the converters run on for a moment."""
    b = I["bus"]; return (b["volts"] ** 2 + 2 * watts * b["ms"] / 1000 / b["c_f"]) ** .5


def today_kw(): p = P["today"]; return B * p["w"] * (1 - 2 * I["lead_m"] * 2.36 / 1000 * 2 * p["imp"] / (2 * p["vmp"])) * I["eff"]["controller"] * I["eff"]["inverter"] / 1000


def report():
    o = ["# Ground panels on wet grass, ways compared: results", "", "Written by `wet.py`. CALCULATED; body 500 ohm, bare feet on wet topsoil, coldest morning. Nothing tested.", "", "## Panels and the small converter", "",
         f"{M['name']}: at most {M['vmax']} V, starts at {M['start']} V, {M['amax']} A.", "", "| One board | V, coldest | V open, cell at 65 C | fits | W taken in full sun | mA, both wires held | mA, plus end touched, minus end in wet soil |", "| --- " * 7 + "|"]
    for k, p in P.items(): o.append(f"| {p['name']} | {cold(k):.0f} | {hot_voc(k):.0f}{', under the start' if hot_voc(k) < M['start'] else ''} | {'yes' if fits(k) else 'NO'} | {dc_in(k)[0]:.0f} of {p['w']} | {both(cold(k)):.0f} | {soil_end(cold(k)):.0f} |")
    i = standing(120); o += ["", "## The 120 V lead", "", f"- Live wire touched, bare feet in wet soil: {i:.0f} mA of alternating current until the earth-fault device opens, at most {trip_ms(i):.0f} ms.", f"- Live wire and earth wire or house held: {both(120):.0f} mA, at most {trip_ms(both(120)):.0f} ms.",
                             f"- Live and neutral wire held, one in each hand: {both(120):.0f} mA, **no device sees it.**", f"- After the trip, when one core of a cut lead lies in wet soil: the other core still gives {soil_end(120):.0f} mA until the converters stop, 1 to 2 s.",
                             "- Longest trip time by resistance in the way: " + ", ".join(f"{r:,} ohm {trip_ms(120000 / r):,.0f} ms" for r in I["mw_ohm"]) + ".", f"- Leak that trips it: 120 V over {120 / I['trip_ma']:.0f} kilo-ohm.", "",
                             "## Ways", "", "| Converters | board | kW on the 120 V side | kW into the battery | W on each house inverter | lead loss | leads, kg | kg against today |", "| --- " * 8 + "|", f"| today, for comparison | {P['today']['name']} | {today_kw():.2f} | {today_kw() / I['eff']['inverter']:.2f} | | | 7 | 0 |"]
    for w in ("board", "house"):
        for k in P: r = way(k, w); o.append(f"| at the {w} | {P[k]['name']} | {r['kw']:.2f} | {r['kw'] * I['eff']['inverter']:.2f} | {r['half_w']:.0f} | {r['loss']:.1%} | {r['lead']:.0f} | {r['kg']:+.0f} |")
    o += ["", f"Converters for eight boards: ${B * M['usd']:,}. Box: ${I['box_usd']['ac'][0]:,} to {I['box_usd']['ac'][2]:,} with 120 V leads, ${I['box_usd']['dc'][0]:,} to {I['box_usd']['dc'][2]:,} with low-voltage leads (ASSUMED). Eight folding panels: ${B * P['fold']['usd']:,}; sixteen Renogy 200 W: ${B * P['two200']['usd']:,}.", "",
          f"Battery gone in full sun, four boards still feeding, {I['bus']['ms']} ms until they are cut off: the 48 V bus rises from {I['bus']['volts']} to about {bus_after(way('two200', 'house')['half_w']):.0f} V."]
    return "\n".join(o) + "\n"


if __name__ == "__main__": (HERE / "wet.md").write_text(report()); print(report())
