# SPDX-License-Identifier: GPL-3.0-or-later
"""What voltage can a person on wet grass meet, and what current does it drive?   python electronics/ground-panels/touch.py
Hand sums only: Ohm's law with a fixed body resistance, cold panels at full voltage, battery minus tied to earth. Writes results.md."""
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; I = yaml.safe_load((HERE / "inputs.yaml").read_text())
LIM = I["limit_v"]["wet"]


def voc(name, bad=False, tc=None):
    """Open-circuit voltage of one panel on the coldest morning."""
    return I["panels"][name]["voc"] * (1 + (tc or I["tc_voc"]) * (25 - I["cold_c"])) * (1 + (I["tol"] if bad else 0))


def ma(v, body="worst"): return 1000 * v / I["body_ohm"][body]


def band(i, ac=False):
    """Bands are for direct current. Alternating current is dangerous far lower, so it gets no direct-current band."""
    b = I["band_ma"]; return "deadly (AC)" if ac else "electrocution" if i > b["electrocution"] else "cannot let go" if i > b["lock_on"] else "felt" if i > b["perceived"] else "not felt"


def faults():
    """(option, fault, faults needed, volts to earth, volts across two bared parts, what must act, volts that stay). Worst cold voltages.
    Which fault leads to which voltage is JUDGED and typed in here; only the voltages are calculated."""
    P, S, bus, ac = voc("today", True), voc("small", True), I["bus_v"], I["ac_v"]; A, B = "6a. Small panels, booster not isolated", "6b. Small panels, isolated converter at the house"
    return [
        ("Today", "lead or plug bared", 1, 2 * P, 2 * P, "nothing acts", 2 * P), ("Today", "panel cut", 1, 2 * P, P, "nothing acts", 2 * P), ("Today", "metal backing live, its earth wire broken", 2, 2 * P, 0, "nothing acts", 2 * P),
        ("1. Screened lead", "lead cut", 1, 2 * P, 2 * P, "the screen trips the house end; the panel end stays live", 2 * P), ("1. Screened lead", "panel cut", 1, 2 * P, P, "nothing acts", 2 * P),
        ("2. Shutdown at the panel", "lead cut", 1, 2 * P, 2 * P, "shutdown units, up to 30 s", 1.2), ("2. Shutdown at the panel", "panel cut", 1, 2 * P, P, "shutdown unit cannot reach the panel", P),
        ("3. Stands or mats", "lead cut", 1, 2 * P, 2 * P, "nothing acts", 2 * P), ("4. Mount off the ground", "lead cut", 1, 2 * P, 2 * P, "nothing acts", 2 * P),
        ("5. Converter at the panel, 120 V AC lead", "lead bared", 1, ac, ac, "ground-fault breaker, then the converter stops itself", 0), ("5. Converter at the panel, 120 V AC lead", "lead bared, breaker dead", 2, ac, ac, "nothing acts", ac),
        ("5. Converter at the panel, 120 V AC lead", "panel cut", 1, 0, P, "no path to earth", P),
        (A, "lead, plug or panel bared", 1, S, S, "nothing has to act", S), (A, "booster shorted, plug out", 1, bus, bus, "contacts in the box, not designed; the inlet is touch-proof", bus),
        (A, "booster shorted, panel connected", 1, bus, bus, "10 A fuse, time unknown", 0), (A, "booster shorted, lead bared", 2, bus, bus, "contacts in the box, not designed", bus),
        (A, "shared minus wire loose in the box", 1, bus + S, S, "nothing acts; true value unknown", bus + S), (A, "campsite post miswired, lead bared", 2, ac, S, "shore guard, not chosen", ac),
        (B, "lead, plug or panel bared", 1, 0, S, "no path to earth, nothing has to act", S), (B, "converter's isolation broken, lead whole", 1, bus, bus, "insulation check, not designed; the lead is insulated", bus),
        (B, "converter's isolation broken, lead bared", 2, bus, bus, "insulation check, not designed", bus), ("6a and 6b", "two panels plugged in a row by mistake", 1, 2 * S, 2 * S, "plugs that cannot fit each other", 2 * S)]


def cable(name, wire, series=1, parallel=1, runs=None):
    """Loss in % and mass in kg of the leads. runs = number of two-core leads."""
    p, w = I["panels"][name], I["wire"][wire]; loop = 2 * I["lead_m"]
    return dict(loss=100 * p["imp"] * parallel * loop * w["ohm_km"] / 1000 / (p["vmp"] * series), kg=runs * loop * w["kg_m"])


def power():
    a, b, e = I["panels"]["today"], I["panels"]["small"], I["eff"]; ca, cb = cable("today", "awg8", 2, 2, 2), cable("small", "mm2_4", 1, 1, 16)
    kw = {"Today": a["n"] * a["w"] / 1000, "Small panels": b["n"] * b["w"] / 1000}
    net = {"Today": kw["Today"] * (1 - ca["loss"] / 100) * e["controller"], "Isolated converter": kw["Today"] * e["micro"] * e["charger"], "6a, boosters": kw["Small panels"] * (1 - cb["loss"] / 100) * e["booster"], "6b, isolated": kw["Small panels"] * (1 - cb["loss"] / 100) * I["isolated"]["eff"]}
    return kw, net, ca, cb


def small_kg(isolated=False):
    a, b = I["panels"]["today"], I["panels"]["small"]; _, _, ca, cb = power(); conv = I["isolated"]["n"] * I["isolated"]["kg"] if isolated else b["n"] * I["booster_kg"]; base = conv + b["n"] * b["kg"] - a["n"] * a["kg"] + cb["kg"] - ca["kg"]
    return [base + x for x in I["small_box_kg"]]


def report():
    o = ["# Ground panels on wet grass: results", "", "Made by `touch.py`. CALCULATED from `inputs.yaml`. Voltages are the worst cold morning, battery minus earthed. Currents use 500 ohm, a worst case.", "",
         "Which fault gives which voltage was judged by hand, not simulated. Zero volts to earth means no intended path back.", "",
         "| Option | What fails | Faults | Volts to earth | Volts between two bared parts | mA through a person, worst | Band | What must act | Volts that stay |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for n, f, k, e, x, act, left in faults(): v = max(e, x); o.append(f"| {n} | {f} | {k} | {e:.0f} | {x:.0f} | {ma(v):.0f} | {band(ma(v), n[0] == '5' and e > 0 or 'miswired' in f)} | {act} | {left:.0f}{' over 30' if left > LIM else ''} |")
    o += ["", "## One panel, coldest morning", "", "| Panel | Normal V | Worst V | Worst V with the harsher temperature figure |", "| --- | --- | --- | --- |"]
    for n in ("today", "small"): o.append(f"| {I['panels'][n]['w']} W | {voc(n):.1f} | {voc(n, True):.1f} | {voc(n, True, I['tc_voc_bad']):.1f} |")
    kw, net, ca, cb = power(); o += ["", "## Power and leads", "", f"- Panels: today {kw['Today']:.2f} kW, small {kw['Small panels']:.2f} kW.", "- Reaching the battery in full sun: " + ", ".join(f"{k} {v:.2f} kW ({100 * v / net['Today']:.0f}%)" for k, v in net.items()) + ".",
                                     f"- Leads, {I['lead_m']} m: today {ca['loss']:.1f}% loss, {ca['kg']:.0f} kg; small {cb['loss']:.1f}% loss, {cb['kg']:.0f} kg.", "", "## Added weight, price and set-up time (low / likely / high)", "", "| Option | kg | USD | Minutes, one person |", "| --- | --- | --- | --- |"]
    for n, x in I["options"].items(): o.append(f"| {n} | " + " / ".join(f"{k:.0f}" for k in x.get("kg", small_kg())) + " | " + " / ".join(f"{k:,}" for k in x["usd"]) + " | " + " / ".join(map(str, x["min"])) + " |")
    o.append("| 6b, isolated | " + " / ".join(f"{k:.0f}" for k in small_kg(True)) + " | " + " / ".join(f"{a + b:,}" for a, b in zip(I["options"]["small"]["usd"], I["isolated"]["usd_more"])) + " | 0 / 3 / 8 |")
    o += ["", "Small and 6b are at least these figures: boards, feet, hold-downs, contacts and the fused 57 V cable to the box are not counted."]
    return "\n".join(o) + "\n"


if __name__ == "__main__": (HERE / "results.md").write_text(report()); print(report())
