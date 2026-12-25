# SPDX-License-Identifier: GPL-3.0-or-later
"""Order sheets for windows and doors, for a price only. None may be sent before the owner says yes. Form agreed with the build plan, 2026-12-25.
python sim/windows/order_sheets.py            writes manufacturing/order-sheets/07a to 07e
python sim/windows/order_sheets.py --check    says whether they are up to date"""
import sys
from pathlib import Path
import yaml
sys.path.insert(0, str(Path(__file__).parent))
import windows as W
HERE = Path(__file__).resolve().parent; OUT = HERE.parent.parent / "manufacturing/order-sheets"; D = yaml.safe_load((HERE / "order-sheets.yaml").read_text(encoding="utf-8"))
NAME = {"garden": "Garden window", "bed, sun": "Bed windows, each", "bath": "Bath window", "rear door": "Rear glass door", "front door": "Front door", "air flap": "Air flap"}
GLUE = 3      # mm of glue round our own frames, each side; taken from the outer edge of the fixed frame, so glass and clear way stay. ASSUMED
lst = lambda v: [f"- {x}" for x in v]
mm = lambda v: " x ".join(f"{x:,.0f}" for x in v) + " mm"
pa = lambda f: f"{round(W.wind_pa(None, f), -1):,.0f}"


def rows(n, s):
    """Lines of the table: what, value, how firm."""
    real = n in W.PICK; w = W.C["wind"]; out = w["out"][n] if real else s["factor"]; o = []
    if not s.get("only_glass"):
        h = W.HOLE[n] if real else s["size"]; kg = [sum(W.kg(W.PICK[n], i)) for i in range(3)] if real else s["kg"]; o.append(("finished hole", mm(h) + ", ± 2", "plan, not released"))
        if s.get("frame"): o.append(("frame, outside", mm([v - 2 * GLUE for v in h]) + ", ± 1", f"ASSUMED, {GLUE} mm of glue all round"))
        elif real: o += [("frame, outside", mm(W.outer(W.PICK[n])) + ", + 0 / - 3", "ASSUMED, 5 mm gap all round"), ("heat loss, whole window", f"at most {W.u(W.PICK[n]) + .02:.2f} W/m²K", "asked")]
        o.append(("weight, complete", f"{kg[1]:.0f} kg ({kg[0]:.0f} to {kg[2]:.0f}); most we accept {s['most'][n]}", "CALCULATED, parts of it ASSUMED" if real or n == "front door" else "ASSUMED"))
    if s.get("glass"):
        p = W.PICK[n]; g = W.C["glass"][p[2]]; two = len(g["inner"]) == 2; kg = W.kg(p)[0]
        o += [("glass unit", mm(W.pane(p)) + ", ± 2", "CALCULATED"), ("panes, outside to inside", f"{g['outer'][0]} toughened; {g['thin']} thin; " + (f"{g['inner'][0]} + {g['inner'][1]} toughened, laminated" if two else f"{g['inner'][0]} toughened") + " mm", "CALCULATED for the wind"), ("thickness of the unit", f"about {sum(g['outer']) + g['thin'] + sum(g['inner']) + g['gap'] + (W.C['interlayer']['mm'] if two else 0):.0f} mm", "CALCULATED"),
              ("weight of the unit", f"{kg:.0f} kg; most we accept {1.05 * kg:.0f}", "CALCULATED"), ("middle of the glass", f"heat loss at most {g['u'] + .01:.2f} W/m²K, sun let in at least {g['shgc'] - .03:.2f}", "a maker's published glass")]
    o += [("pull outwards", f"{pa(out)} Pa without harm, {pa(2 * out)} without breaking" + ("" if s.get("only_glass") else " or opening" if s.get("frame") else ""), f"factor {out}, " + ("from published pressures" if n == "garden" else "ASSUMED")), ("push inwards", f"{pa(w['in'])} Pa without harm, {pa(2 * w['in'])} without breaking", f"factor {w['in']}, ASSUMED")]
    if n in w["out_high"]: o.append(("pull, upper case, once", f"{pa(w['out_high'][n])} Pa without breaking", f"factor {w['out_high'][n]}, ASSUMED"))
    return [f"| {NAME[n]}: {a} | {b} | {c} |" for a, b, c in o]


def sheet(s):
    g, f = s.get("glass"), s.get("frame"); o = ["<!-- Written by sim/windows/order_sheets.py from order-sheets.yaml and windows.yaml. Do not edit here. -->", f"# {s['title']}", "", "**DO NOT SEND. For a price only, after the owner's yes. This is no order.**", "", D["before"]]
    for k in (s.get("not_ready"), D["escape"] if s.get("escape") else None):
        if k: o += ["", k]
    o += ["", "## What", "", s["what"], "", D["house"], "", "## Sizes and loads we have", "", "| | Value | How firm |", "| --- | --- | --- |"]
    for n in s["rows"]: o += rows(n, s)
    o += ["", *lst(D["loads"] if g else D["loads"][1:]), "", "**Must have:**", "", *lst(s["must"] + (D["glass_must"] if g else []) + (D["frame_must"] if f else [])), "", "## Still open", "", "| | Who settles it |", "| --- | --- |", *[f"| {a} | {b} |" for a, b in (D["fixing"] if x == "FIX" else x for x in s["open"])]]
    o += ["", "## Ask the shop", "", *lst(s["ask"] + (D["glass_ask"] if g else [])), "", "## Papers to ask for", "", *lst(D["papers"] + (D["glass_papers"] if g else []) + (D["frame_papers"] if f else [])), "", "## When it arrives", "", *lst(D["arrive"] + (D["glass_arrive"] if g else [])), "", f"Parts list: {s['lines']}. Build steps: S1 (in hand before the holes are cut), S2, S9, S10 (rain test)."]
    return "\n".join(o) + "\n"


def pages(): return {n + ".md": sheet(s) for n, s in D["sheets"].items()}


if __name__ == "__main__":
    new = pages()
    if "--check" in sys.argv: old = [n for n, t in new.items() if not (OUT / n).exists() or (OUT / n).read_text(encoding="utf-8") != t]; print("old: " + ", ".join(old) if old else "order sheets ok"); sys.exit(bool(old))
    OUT.mkdir(parents=True, exist_ok=True)
    for n, t in new.items(): (OUT / n).write_text(t, encoding="utf-8", newline="\n")
