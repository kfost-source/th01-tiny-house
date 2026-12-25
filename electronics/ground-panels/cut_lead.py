# SPDX-License-Identifier: GPL-3.0-or-later
"""What a cut ground lead does to a person, how fast it is noticed, how dry the ground must be, and what lighter panels weigh.
CALCULATED from cut_lead.yaml.   python3 electronics/ground-panels/cut_lead.py   (writes cut_lead.md)"""
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; I = yaml.safe_load((HERE / "cut_lead.yaml").read_text())


def cold(panel, s=1):
    """Highest voltage of s panels in a row on the coldest morning."""
    p = I["panels"][panel]; return s * p["voc"] * (1 + p["tc"] * I["cold"]["k"]) * I["cold"]["bad"]


def ma(v, soil=0): return 1000 * v / (I["body_ohm"] + I["foot"]["two"] * soil)


def cut_through(v, soil):
    """mA through a barefoot person who touches the plus end while the minus end of the same cut lead lies in the soil. Floating does not help."""
    return 1000 * v / (I["body_ohm"] + (I["foot"]["two"] + I["bare_end"]) * soil)


def cut_ms(current, set_ma):
    """Longest time until both contactors are open, or None if the sensor does not see the current."""
    for times, ms in I["sensor"]["steps"]:
        if current >= times * set_ma: return ms + I["relay_ms"] + I["contactor_ms"]
    return None


def may_ms(current):
    """Longest time the inverter rule allows for a sudden step of this size; None under 30 mA."""
    out = None
    for m, ms in I["allowed"]:
        if current >= m: out = ms
    return out


def dry_ohm(v):
    """Reading between two 16 cm discs above which a barefoot person gets no more than safe_ma from v volts."""
    return max(0, 1000 * v / I["safe_ma"] - I["body_ohm"]) / I["foot"]["two"] * I["disc_pair"]


def system_kg(key, panel, k=1):
    """kg against today's ground set, middle by default."""
    S, p = I["systems"][key], I["panels"][panel]; leads = S["leads"] * 2 * I["lead_m"] * I["wire_kg_m"] if S["leads"] else I["now_kg"]["leads"]
    return p["n"] * p["kg"][k] - 8 * I["panels"]["today"]["kg"][1] + S["kg"][k] + leads - I["now_kg"]["leads"] - (0 if S["controllers"] else I["now_kg"]["controllers"])


def report():
    o = ["# Loose ground panels: results", "", "Written by `cut_lead.py`. CALCULATED; body 500 ohm, bare feet, coldest morning. Nothing tested.", "", "## One damaged plus lead, today's wiring, by ground", ""]
    v = cold("today", 2); o += [f"{v:.0f} V. Time: ring sensor (longest of the maker), relay 10 ms, contactor 12 ms.", "", "| Ground | ohm-metre | mA through the person | open after, set at 10 mA | set at 30 mA | allowed for that step |", "|---|---|---|---|---|---|"]
    t = lambda x: "not seen" if x is None else f"{x} ms"
    for n, r in I["soil"].items(): i = ma(v, r); o.append(f"| {n} | {r:,} | {i:.0f} | {t(cut_ms(i, 10))} | {t(cut_ms(i, 30))} | {'no limit' if may_ms(i) is None else t(may_ms(i))} |")
    o += ["", "## Lead cut through: plus end touched, minus end in the soil, mA", "", "| Panels, volts | wet topsoil (10) | moist soil (100) | dry soil (1,000) |", "|---|---|---|---|"]
    o += [f"| {n}, {x:.0f} | " + " | ".join(f"{cut_through(x, r):.0f}" for r in (10, 100, 1000)) + " |" for n, x in (("today, two in a row", v), ("F, four folding panels in a row", cold("fold", 4)), ("G, one folding panel", cold("fold")))]
    o += ["", "## Steps of the inverter rule against this sensor", "", "| Step, mA | allowed, ms | set at 10 mA | set at 30 mA |", "|---|---|---|---|"] + [f"| {m} | {ms} | {cut_ms(m, 10)} | {cut_ms(m, 30)} |" for m, ms in I["allowed"]]
    o += ["", "## How dry is dry (standing only, soil the only way back)", "", f"For {I['safe_ma']} mA at most, two discs of 16 cm must read at least:", "", "| Volts | kilo-ohm between the discs | same as soil of, ohm-metre |", "|---|---|---|"]
    o += [f"| {x:.0f} ({n}) | {dry_ohm(x) / 1e3:.0f} | {dry_ohm(x) / I['disc_pair']:,.0f} |" for n, x in (("today, two in a row", v), ("folding panel, two in a row", cold("fold", 2)), ("folding panel alone", cold("fold")))]
    o += ["", "What those discs would read: " + ", ".join(f"{n} {r * I['disc_pair'] / 1e3:.1f} kilo-ohm" for n, r in I["soil"].items()) + ".", "", "## Panels", "", "| Panel | W | cold volts, one / two in a row | kg each | eight, kg against today (low, middle, high) | price each |", "|---|---|---|---|---|---|"]
    for k, p in I["panels"].items(): o.append(f"| {p['name']} | {p['w']} | " + (f"{cold(k):.0f} / {cold(k, 2):.0f}" if p["voc"] else "not read") + f" | {p['kg'][1]} | " + " / ".join(f"{8 * (x - 13.75):+.0f}" for x in p["kg"]) + f" | {'$' + str(p['usd']) if p['usd'] else 'not read'} |")
    o += ["", "## Systems with each panel", "", "| System | panel | volts across both cores | mA, both cores held | to earth after one failure | kg against today (low, middle, high) | parts, USD | lead loss, % |", "|---|---|---|---|---|---|---|---|"]
    for k, s in I["systems"].items():
        for q in ("today", "fold"):
            if k == "G" and q == "today": continue                       # 61 V is over the 60 V input
            p, x = I["panels"][q], cold(q, s["s"]); par = 8 / s["s"] / (s["leads"] or 2); ohm = I["wire_ohm_km"] if s["leads"] else I["wire_now_ohm_km"]
            loss = 100 * p["imp"] * par * 2 * I["lead_m"] * ohm / 1e3 / (p["vmp"] * s["s"])
            o.append(f"| {k}. {s['name']} | {p['name'].split(':')[0]} | {x:.0f} | {ma(x):.0f} | {'none' if s['floats'] else f'{x:.0f} V until the contactors open'} | " + " / ".join(f"{system_kg(k, q, j):+.0f}" for j in range(3)) + f" | {s['usd'][0]:,} to {s['usd'][2]:,} | {loss:.1f} |")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "cut_lead.md").write_text(text); print(text)
