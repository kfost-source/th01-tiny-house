# SPDX-License-Identifier: GPL-3.0-or-later
"""Inspection plan: python manufacturing/inspection.py writes inspection.md from inspection.yaml and plan.yaml; --check compares."""
import importlib.util, sys
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("th01_plan", HERE / "plan.py"); plan = importlib.util.module_from_spec(spec); spec.loader.exec_module(plan)
D = yaml.safe_load((HERE / "inspection.yaml").read_text(encoding="utf-8")); STEPS = plan.STEPS
WHO = {"second": "A second person who did not do the work", "owner": "The owner, on the papers", "weld_inspector": "Outside weld inspector, not the welder"} | {k: v["name"] for k, v in plan.P["trades"].items()}
must = [i for i, s in STEPS.items() if s["check"]["kind"] in ("hold", "witness")]; rows = [r for g in D["groups"] for r in g["rows"]]; first = {r[0] for r in rows}

def check():
    bad = [f"{i}: hold or witness point without a plan" for i in must if i not in first | set(D["rest"])]
    bad += [f"{i}: unknown step" for i in first | set(D["rest"]) if i not in STEPS]
    bad += [f"{r[0]}: row has {len(r)} cells" for r in rows if len(r) != 8] + [f"{i}: rest has {len(v)} cells" for i, v in D["rest"].items() if len(v) != 4]
    bad += [f"{i}: unknown signer {w}" for i, w in [(r[0], r[6]) for r in rows] + [(i, v[2]) for i, v in D["rest"].items()] if w not in WHO]
    lic = {i: set(s.get("licensed") or []) for i, s in STEPS.items()}                     # licensed work is not signed off by a stranger to the trade
    bad += [f"{i}: signed by {w}, who is not on the step" for i, w in [(r[0], r[6]) for r in rows] + [(i, v[2]) for i, v in D["rest"].items()] if w not in ("second", "owner", "weld_inspector") and w not in lic[i]]
    return bad

def page():
    n = len(rows) + len(D["rest"]); o = ["# Inspection plan", "", "> **DRAFT, FOR READING ONLY. BUILDING FROM THIS IS FORBIDDEN.** Made by `python manufacturing/inspection.py`. The house exists only on paper. Nothing here has been measured, and a pass would not mean safe, certified or road legal.", "",
         f"**{n} checks for {len(must)} points where work must stop** (hold) or an outside inspector should look (witness), in the {len(STEPS)} steps of the [build plan](README.md). The five groups that can hurt people first come first. The {len(STEPS) - len(must)} lighter record points are in [results.md](results.md).", "",
         "## Rules for every point", "", "1. The person who did the work never signs for it. If the house has only two builders, the other one signs, and a professional where the table says so.", "2. Write down the figure, not only \"passed\": date, tool and its number, who measured, a photograph.", "3. Measuring tools have a valid calibration paper or are checked against something known on the same day.", "4. **A failed point stops every step that needs it,** also in the evening before a holiday. Repair, then the whole check again, not only the bad place.", "5. The same failure twice: stop, and ask the designer. Change a limit only in the study it comes from.", "6. Limits marked ASSUMED are our guesses. The professional who signs may make them stricter. A softer one goes back to the study.", ""]
    head = "| Step | What is measured | Tool | How many | Limit | Source of the limit | Who signs | If it fails |"
    for g in D["groups"]:
        o += [f"## {g['title']}", "", g["intro"], "", head, "| --- | --- | --- | --- | --- | --- | --- | --- |"] + [f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {WHO[r[6]]} | {r[7]} |" for r in g["rows"]] + [""]
    o += ["## Every stop, with its limit from the build plan", "", "Steps with rows above need those rows **and** the limit here.", "", "| Step | What | Limit | Source | Tool | How many | Who signs | If it fails |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for i in must:
        c, r = STEPS[i]["check"], [x for x in rows if x[0] == i]
        v = D["rest"].get(i) or ["see above", "see above", None, "see above"]
        o.append(f"| {i} | {c['what']} | {c['limit']} | {c['source']} | {v[0]} | {v[1]} | {WHO[v[2]] if v[2] else '; '.join(dict.fromkeys(WHO[x[6]] for x in r))} | {v[3]} |")
    o += ["", "**Checked:** by a separate reviewer, 12 findings, acted on. The corrected plan still needs a second review.", "", "## Not known", "", "- No glue, anti-lock set or solar earth-fault device is chosen; the refrigerant sleeve exists only on paper, so their limits are missing or borrowed.", "- The RV electrical and plumbing codes and the ASTM standards are UNREAD; figures come from summaries, a guide of one label scheme and the federal rule for factory-built homes.",
          "- How long each check takes is only roughly inside the hours of the plan.", "- A stop from 55 mph in a bend needs a test ground and a trained driver. It has no cost line."]
    return "\n".join(o) + "\n"

if __name__ == "__main__":
    bad = check(); [print("FAIL", b) for b in bad]
    if bad: sys.exit(1)
    f = HERE / "inspection.md"; t = page()
    if "--check" in sys.argv: ok = f.exists() and f.read_text(encoding="utf-8") == t; print(f"inspection plan: {len(must)} stops covered, page up to date" if ok else "out of date"); sys.exit(not ok)
    f.write_text(t, encoding="utf-8", newline="\n"); print(f"{len(rows)} detailed rows, {len(D['rest'])} others, {len(must)} stops")
