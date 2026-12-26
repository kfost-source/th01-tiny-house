#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""One parts list for the whole house, and what is missing in it.

    python bom/whole_house.py            write whole-house.csv and whole-house.md
    python bom/whole_house.py --check    fail if they are out of date

Joins parts.csv with whole-house.yaml. Chooses nothing.
"""
import csv
import io
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
DATA = yaml.load((HERE / "whole-house.yaml").read_text(encoding="utf-8"), Loader=yaml.BaseLoader)  # all text: part numbers keep their zeros
OFFERS = yaml.load((HERE / "candidates.yaml").read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
RISK = yaml.load((HERE / "at-risk.yaml").read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
RISKS = {"gone": "Ended, or the end has a date", "going": "May go soon", "hard": "No US seller found", "builders": "Sold only to trailer or RV builders"}
HURTS = {"1": "**much**", "2": "one field", "3": "a swap"}
NOTES, OFFERS = OFFERS["notes"], OFFERS["offers"]
FITS = {"near": "meets what was read, a point open", "partly": "misses something", "miss": "does not do it"}
FIELDS = ["id", "group", "function", "part", "part_number", "quantity", "state", "owner", "mass_kg", "mass_label", "counted_kg", "price", "currency",
          "price_label", "link", "read", "on_sale", "from", "note"]
STATES = {"chosen": "chosen", "candidate": "candidate", "none": "no product found", "out": "ruled out"}
GROUPS = {"electrical": "power", "automation": "controls"}
SIGN = {"": "currency unstated, ", "USD": "$", "GBP": "£", "EUR": "€", "AUD": "AUD ", "USD/m2": "$"}


def rows():
    """Every line, parts.csv first, in the order of the group names."""
    out = []
    with (HERE / "parts.csv").open(encoding="utf-8") as f:
        for p in csv.DictReader(f):
            k = DATA["known"][p["id"]]
            own_price = "price" in k
            out.append({
                "id": p["id"], "group": GROUPS.get(p["group"], p["group"]), "function": p["function"], "part": p["part"],
                "part_number": p["part_number"], "quantity": k.get("n", p["quantity"]), "state": k["state"], "owner": k["owner"],
                "mass_kg": k.get("kg", p["mass_kg"]), "mass_label": k.get("kg_label", p["mass_label"] or ("SOURCED" if "kg" in k else "")),
                "counted_kg": k.get("counted", ""), "price": k.get("price", p["price"]), "currency": k.get("currency", p["currency"]),
                "price_label": "SOURCED" if own_price else p["price_label"], "link": k.get("link", p["link"]), "read": k.get("read", p["read"]),
                "on_sale": k.get("gone", ""), "from": k.get("from", "bom/parts.csv"), "note": k.get("note", "")})
    for n in DATA["new"]:
        out.append({
            "id": n["id"], "group": n["group"], "function": n["function"], "part": n["part"], "part_number": n.get("number", ""),
            "quantity": n["n"], "state": n["state"], "owner": n["owner"], "mass_kg": n.get("kg", ""), "mass_label": n.get("kg_label", ""),
            "counted_kg": n.get("counted", ""), "price": n.get("price", ""), "currency": n.get("currency", ""),
            "price_label": n.get("price_label", "SOURCED" if "price" in n else ""), "link": n.get("link", ""), "read": n.get("read", ""),
            "on_sale": n.get("gone", ""), "from": n["from"], "note": n.get("note", "")})
    order = list(dict.fromkeys(r["group"] for r in out))
    return sorted(out, key=lambda r: order.index(r["group"]))


def off_sale(r):
    """'gone' when a page says the maker or shop dropped it, 'stock' when it was only sold out."""
    if not r["on_sale"]:
        return ""
    return "gone" if re.search(r"no longer|discontinued|not currently sold|opens the category", r["on_sale"]) else "stock"


def money(r):
    if not r["price"]:
        return "still to be found" if r["state"] != "none" else ""
    text = f"{SIGN[r['currency']]}{float(r['price']):,.2f}".removesuffix(".00") + (" a m²" if r["currency"] == "USD/m2" else "")
    text += "" if r["price_label"] == "SOURCED" else f" {r['price_label']}"
    return f"[{text}]({r['link']})" if r["link"] else text


def product(r):
    if not r["part"]:
        return "none"
    name = r["part"] if r["price"] or not r["link"] else f"[{r['part']}]({r['link']})"
    return name + (f", {r['part_number']}" if r["part_number"] and r["part_number"] not in r["part"] else "")


def mass(r):
    return f"{r['mass_kg']} {r['mass_label']}" if r["mass_kg"] else ("still to be found" if r["state"] != "none" else "")


def totals(all_rows):
    use = [r for r in all_rows if r["state"] in ("chosen", "candidate")]
    return {"lines": len(all_rows), "states": Counter(r["state"] for r in all_rows),
            "no_price": sum(not r["price"] for r in use), "no_mass": sum(not r["mass_kg"] for r in use),
            "gone": sum(off_sale(r) == "gone" and r["state"] != "none" for r in all_rows),
            "stock": sum(off_sale(r) == "stock" for r in all_rows)}


def page():
    all_rows, names = rows(), DATA["owners"]
    t = totals(all_rows)
    s = t["states"]
    o = ["# Parts list for the whole house", "",
         "Made by `python bom/whole_house.py` from `parts.csv` and `whole-house.yaml`. The same table for a spreadsheet: `whole-house.csv`.", "",
         f"**{t['lines']} lines: {s['chosen']} chosen, {s['candidate']} candidates, {s['none']} without a product, {s['out']} ruled out.** "
         f"Everything is still to be bought, nobody was asked for a quote, and every choice is provisional. {t['no_price']} products have no price and {t['no_mass']} no weight.", "",
         "Read on 2026-12-25 from the merged reports and all open branches. It holds what is bought as a product, and gaps where a bought part has no product. "
         "It does not hold the frame, body, tanks' shapes and other things made for this house: their material is in `manufacturing/cost.yaml`. Links and prices were not all read again.", "",
         "- **chosen:** the owner's newest report picks it. **candidate:** an example, a preferred one or one to study; two candidates for one job are not both needed. **ruled out:** named, but the project's own files say no.",
         "- **Weight** is for one piece. SOURCED is a page's figure, often packed weight. **Counted** is the whole line in the newest weight list.", "",
         "**No total is given.** Alternatives stand side by side and too many prices are missing. The cost range is in `manufacturing/cost.yaml`.", "",
         "## 1. Parts without a product", "",
         "Products found since then, for the owner to judge: [candidates.md](candidates.md). A line leaves this list only when its owner says yes. Products that may be gone when the house is ordered: [at-risk.md](at-risk.md).", "",
         "| Line | Needed for | Pieces | What is known | Found | Owner |", "| --- | --- | --- | --- | --- | --- |"]
    o += [f"| {r['id']} | {r['function']} | {r['quantity']} | {r['note'] or 'nothing yet'}{'. ' + r['on_sale'][0].upper() + r['on_sale'][1:] if r['on_sale'] else ''} | {sum(x['line'] == r['id'] and x['fits'] != 'miss' for x in OFFERS) or ''} | {names[r['owner']]} |"
          for r in all_rows if r["state"] == "none"]
    o += ["", "The safety list counts 43 of 67 protections without a part (`safety/protections.md`). Most are grouped in the lines above; for nine a candidate stands in the whole list, and a few are only a check, not a part.", "",
          "## 2. Parts that are no longer sold, or were sold out", "", "**Dropped by the maker or a shop, or doubtful:**", "",
          "| Line | Part | What the page said | State | Owner |", "| --- | --- | --- | --- | --- |"]
    line = lambda r: f"| {r['id']} | {r['part'] or r['function']} | {r['on_sale']} | {STATES[r['state']]} | {names[r['owner']]} |"
    o += [line(r) for r in all_rows if off_sale(r) == "gone"]
    o += ["", "**Sold out, back order or late at the shop read.** That says nothing about the maker:", "",
          "| Line | Part | What the page said | State | Owner |", "| --- | --- | --- | --- | --- |"]
    o += [line(r) for r in all_rows if off_sale(r) == "stock"]
    d = DATA["differ"]
    known = [float(x["kg"]) for x in d["weight"] if x["kg"] != "null"]
    o += ["", "## 3. Weights and prices that differ from the lists", "",
          "Weights against the weight list of 2026-12-24, 19:07 (branch `gate1/weight-gooseneck`, commit dab620b), prices against `manufacturing/cost.yaml` (branch `gate4/gooseneck-plan`).", "",
          "| Lines | What | Found | Weight list has | Difference, kg | What to do | Owner |", "| --- | --- | --- | --- | --- | --- | --- |"]
    o += [f"| {', '.join(x['ids'])} | {x['what']} | {x['found']} | {x['listed']} | {'open' if x['kg'] == 'null' else format(float(x['kg']), '+g')} | {x['todo']} | {names[x['owner']]} |"
          for x in d["weight"]]
    o += ["", f"The settled rows add up to {sum(known):+.0f} kg (CALCULATED). **This is not a change to the house's weight.** "
          "The weight study has taken most of these changes in since that version; it finds about +2 kg left where this list first had -20. With six packs under the floor, barrier and cooling alone bring 56 to 86 kg back; with two outdoor units the battery brings 35 to 57.", "",
          "| Lines | What | Found | Cost file has | What to do | Owner |", "| --- | --- | --- | --- | --- | --- |"]
    o += [f"| {', '.join(x['ids'])} | {x['what']} | {x['found']} | {x['listed']} | {x['todo']} | {names[x['owner']]} |" for x in d["price"]]
    o += ["", "## 4. The whole list", ""]
    for g in dict.fromkeys(r["group"] for r in all_rows):
        o += [f"### {g[0].upper() + g[1:]}", "", "| Line | For | Maker and model | Pieces | Weight, kg | Counted, kg | Price each | State | Owner | Notes |", "| --- |" + " --- |" * 9]
        for r in (r for r in all_rows if r["group"] == g):
            notes = f"{r['note']} ({r['from']})" if r["note"] else f"From {r['from']}"
            sale = f"{r['on_sale'][0].upper() + r['on_sale'][1:]}. " if r["on_sale"] else ""
            o.append(f"| {r['id']} | {r['function']} | {product(r)} | {r['quantity']} | {mass(r)} | {r['counted_kg']} | {money(r)} | {STATES[r['state']]} | {names[r['owner']]} | {sale}{notes} |")
        o.append("")
    return "\n".join(o).rstrip() + "\n"


def offers():
    """The page with products found for empty or sold-out lines."""
    names, by_id = DATA["owners"], {r["id"]: r for r in rows()}
    lines = list(dict.fromkeys(x["line"] for x in OFFERS))
    good = [i for i in lines if any(x["line"] == i and x["fits"] == "near" for x in OFFERS)]
    o = ["# Products to say yes or no to", "", "Made by `python bom/whole_house.py` from `candidates.yaml`. Read on public pages on 2026-12-25, some of them stored copies. Nobody was contacted, everything is still to be chosen and ordered. "
         "Weights and prices are the page's (SOURCED) unless marked; where a weight is missing, it is still to be found.", "",
         f"**{len(OFFERS)} products for {len(lines)} lines. For {len(good)} of them at least one meets what was read, always with a point open.** No page was found that shows any of them for the vibration of a trailer.", "",
         "**The owner of a line** picks one, or says no with the reason, and moves it into `whole-house.yaml`.", ""]
    for owner in dict.fromkeys(by_id[i]["owner"] for i in lines):
        o += [f"## {names[owner]}", ""] + [f"- {x}" for x in NOTES.get(owner, [])] + ([""] if owner in NOTES else []) + ["| Line | Needed for | Product | What was read | Weight, kg | Price | Stock | Fits? | Doubt |", "| --- |" + " --- |" * 8]
        for x in (x for i in lines if by_id[i]["owner"] == owner for x in OFFERS if x["line"] == i):
            name = f"[{x['part']}]({x['link']})" if x["link"] else x["part"]
            o.append(f"| {x['line']} | {by_id[x['line']]['function']} | {name} | {x['values']} | {x.get('kg', '')} | {x['price']} | {x.get('stock', 'still to be read')} | {FITS[x['fits']]} | {x['but']} |")
        o.append("")
    return "\n".join(o).rstrip() + "\n"


def at_risk():
    """The page of named products that may be gone when the house is ordered."""
    R = RISK["rows"]
    none = [x for x in R if x["second"].startswith("none")]
    o = ["# Parts that may disappear", "", "Made by `python bom/whole_house.py` from `at-risk.yaml`. Read on public pages on 2026-12-25, some of them stored copies. Nobody was asked, everything is still to be bought.", "",
         f"**The house will not be ordered for a long time. {len(R)} named products are gone, going, hard to get in the US or sold only to builders. For {len(none)} of them no second product was found.**", "",
         "The ones that would change the design most: " + "; ".join(x["part"] for x in R if x["hurts"] == "1") + ".", "",
         "**Rule for the drawings:** leave room for the second choice, and look at this page again before every order. A price or a stock figure here is worth nothing in a year."]
    for k, title in RISKS.items():
        o += ["", f"## {title}", "", "| Line | Product | What was read | Second choice | What changes in the design | How much |", "| --- |" + " --- |" * 5]
        o += [f"| {x['line'] or 'not in the list'} | {x['part']} | " + (f"[{x['found']}]({x['link']})" if "link" in x else x["found"]) + f" | {x['second']} | {x['change']} | {HURTS[x['hurts']]} |" for x in sorted((x for x in R if x["risk"] == k), key=lambda x: x["hurts"])]
    o += ["", "## The rest", "", RISK["ok"], "", RISK["unknown"], "", "What each thing is for, and its weight and price: [whole-house.md](whole-house.md). Products for empty lines: [candidates.md](candidates.md). A sealed lead battery: [lead-battery.md](lead-battery.md)."]
    return "\n".join(o) + "\n"


def table():
    f = io.StringIO()
    w = csv.DictWriter(f, FIELDS, lineterminator="\n")
    w.writeheader()
    w.writerows({**r, "state": STATES[r["state"]], "owner": DATA["owners"][r["owner"]]} for r in rows())
    return f.getvalue()


def main():
    files = {HERE / "whole-house.md": page(), HERE / "candidates.md": offers(), HERE / "at-risk.md": at_risk(), HERE / "whole-house.csv": table()}
    if "--check" in sys.argv:
        old = [p.name for p, text in files.items() if not p.exists() or p.read_text(encoding="utf-8") != text]
        sys.exit(f"out of date: {', '.join(old)}; run python bom/whole_house.py" if old else 0)
    for p, text in files.items():
        p.write_text(text, encoding="utf-8", newline="\n")
    print(totals(rows()))


if __name__ == "__main__":
    main()
