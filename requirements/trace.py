# SPDX-License-Identifier: GPL-3.0-or-later
"""One line per requirement: design, virtual test, real test, hazard. Links are read from the files that hold them; nothing is judged here.

python requirements/trace.py            check only; ends with 1 when a link points nowhere or a gap is not listed; also says what is out of date
python requirements/trace.py --write    the same, and renews traceability.md
python requirements/trace.py --gaps     prints every gap found, to compare with trace-gaps.yaml"""
import csv
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "requirements/traceability.md"
REQ, VT, IT, DEC, HZ = r"\b(?:SYS-\d{3}|(?:SAF|LEG)-\d\d)\b", r"\bVT-\d\d\b", r"\bIT-\d\d\b", r"\bDEC-\d{3}\b", r"\bHZ-\d\d\b"
FAMILY = r"\b(SYS|SAF|LEG|VT|IT|PT|DEC|HZ)-(\d+)\b"
DIGITS = dict(SYS=3, DEC=3)  # all others have two
SHORT = r"\b(?:SYS|SAF|LEG|VT|IT|PT|HZ)-\d+\s*(?:,|;|/|to|and)\s*\d{2,3}\b(?!\s*%)"  # "SAF-37, 38": the 38 would be lost
STATES = ("misses", "part", "part, already misses", "still to be started", "passed")
SYSTEM_HARM = {"SYS-006": 5, "SYS-007": 5, "SYS-008": 4, "SYS-009": 4, "SYS-011": 5}  # as in interfaces/coverage.py
OVERVIEW = {"closing.md", "combined.md", "failure-analysis.md", "virtual-tests.md", "physical-tests.md", "clean-rebuild.md", "concept-0.1-gaps.md", "which-tests-can-run.md", "before-people.md"}  # name many rules, design none
MAY_BE_READ = {"LEG-02": {"virtual"}, "LEG-03": {"virtual"}, "SYS-012": {"virtual", "real"}}  # only these may do without a numbered test; anybody who adds one has to change this line in sight of the reviewer
WALK = "IT-26"  # reading through the handbook; proves no limit
KINDS = {"test": "no test of any kind", "virtual": "no numbered virtual test", "real": "no real test", "design": "nothing designed, or no file names it", "loose": "test tied to no requirement", "decision": "decision not in this repository version"}
text = lambda p: p.read_text(encoding="utf-8")


def read():
    """Everything the table is made of, as plain data, so that a test can plant faults in it."""
    d = dict(req={}, vt={}, it={}, pt={}, hz={}, fmea={}, named={}, steps={}, dec={p.stem for p in (ROOT / "decisions").glob("DEC-*.md")})
    for f in ("system.sdoc", "safety-and-legal.sdoc"):
        for block in text(ROOT / "requirements" / f).split("\n[REQUIREMENT]\n")[1:]:
            r = dict(re.findall(r"^([A-Z_]+): (.+)$", block, re.M)); assert r["UID"] not in d["req"], r["UID"] + " appears twice"
            d["req"][r["UID"]] = r
    for num, name, state in re.findall(r"^\| \*\*(VT-\d\d)\*\* ([^|]+) \| ([^|]+) \|", text(ROOT / "reports/gate-4/virtual-tests.md"), re.M): d["vt"][num] = (name.strip(), state.replace("*", "").strip().lower())
    for f in sorted((ROOT / "interfaces").glob("test-plan*.md")):
        for num, about in re.findall(r"^\| \*\*(IT-\d\d)\*\* \| ([^|]+) \|", text(f), re.M): assert num not in d["it"], num + " appears twice in the test plans"; d["it"][num] = about
    for r in csv.DictReader(open(ROOT / "tests/physical/tests.csv", encoding="utf-8")): d["pt"][r["id"]] = r["proves"]
    for l in text(ROOT / "safety/hazard-list.md").splitlines():
        if l.startswith("| HZ-"): c = [x.strip() for x in l.strip("| ").split("|")]; d["hz"][c[0]] = c[5]
    for r in csv.DictReader(open(ROOT / "safety/fmea.csv", encoding="utf-8")): d["fmea"][r["id"]] = (r["requirement_id"], r["hazard_id"])
    for p in sorted([*(ROOT / "decisions").glob("DEC-*.md"), *(ROOT / "reports").glob("gate-[1-4]/*.md")]):
        if p.name not in OVERVIEW: d["named"][p.relative_to(ROOT).as_posix()] = set(re.findall(REQ, text(p)))
    for s in yaml.safe_load(text(ROOT / "manufacturing/plan.yaml"))["steps"]: d["steps"][s["id"]] = str(s)
    d["all"] = {f.relative_to(ROOT).as_posix(): text(f) for f in sorted([*(ROOT / "requirements").glob("*.sdoc"), *(ROOT / "decisions").glob("DEC-*.md"), *(ROOT / "reports").glob("gate-[1-4]/*.md"),
                *(ROOT / "interfaces").glob("test-plan*.md"), *(ROOT / x for x in ("interfaces/safety-coverage.yaml", "tests/physical/tests.csv", "safety/hazard-list.md", "safety/fmea.csv", "manufacturing/plan.yaml"))])}
    d["also"] = {}  # rows of the list of 25 that name a requirement themselves
    for l in text(ROOT / "reports/gate-4/virtual-tests.md").splitlines():
        if m := re.match(r"\| \**(VT-\d\d)\b", l): d["also"].setdefault(m[1], set()).update(re.findall(REQ, l))
    d["kept"] = {h for m in re.findall(r"((?:HZ-\d\d(?:, | and )?)+) (?:are|is) (?:kept for|used on another branch)", text(ROOT / "safety/hazard-list.md")) for h in re.findall(HZ, m)}  # numbers promised to a thread
    d["harm"] = {h: int(n) for h, n in re.findall(r"^\| (HZ-\d\d) \|[^|]*\|[^|]*\| (\d) \|", text(ROOT / "safety/hazard-list.md"), re.M)}
    m = re.search(r"Run so far, all in part: (.+?)\. See", text(ROOT / "interfaces/test-plan.md")); assert m, "test-plan.md no longer says which tests were run"
    d["run"] = set(re.findall(IT, m[1]))
    d["cover"] = yaml.safe_load(text(ROOT / "interfaces/safety-coverage.yaml"))
    d["gaps"] = {k: v or {} for k, v in (yaml.safe_load(text(ROOT / "requirements/trace-gaps.yaml")) or {}).items()}
    return d


def link(d):
    """Rows of the table, and the gaps found in them."""
    rows, gaps, used = {}, {k: set() for k in KINDS}, set()
    for i, r in d["req"].items():
        own = " ".join(v for k, v in r.items() if k != "PROOF"); c = d["cover"].get(i, {})
        dec = {x.split("/")[1][:-3] for x, ids in d["named"].items() if x.startswith("decisions") and i in ids} | set(re.findall(DEC, own))
        x = dict(standing=r["STANDING"].split(":")[0].split(".")[0].split(",")[0], owner=r["OWNER_ROLE"], title=r["TITLE"], part=c.get("part"), dec=sorted(dec),
                 study=[f for f, ids in d["named"].items() if f.startswith("reports") and i in ids],
                 other=[f for f in d["named"] if f.startswith("reports") and i not in d["named"][f] and re.search(rf"(?<![\w-]){re.escape(Path(f).name)}\b", c.get("other", ""))], step=[s for s, t in d["steps"].items() if re.search(rf"\b{i}\b", t)],
                 vt=sorted(set(re.findall(VT, r["PROOF"]))), hz=re.findall(HZ, r.get("HAZARDS", "")), also=sorted(v for v, ids in d["also"].items() if i in ids and v not in r["PROOF"]), pt=[p for p, t in d["pt"].items() if i in re.findall(REQ, t)],
                 it=sorted(({n for n, t in d["it"].items() if i in re.findall(REQ, t)} | set(c.get("its", []) if c.get("test") in ("most", "some") else [])) - {WALK}))
        x["fm"] = sorted({h for q, h_ in d["fmea"].values() if i in q for h in re.findall(HZ, h_)} - set(x["hz"])); x["depth"] = {"most": "main limits", "some": "only a piece"}.get(c.get("test"), "")
        x["harm"] = SYSTEM_HARM.get(i) or max([d["harm"].get(h, 0) for h in x["hz"]], default=0)
        rows[i] = x; used |= {*x["vt"], *x["it"], *x["also"]}
        if not (x["vt"] or x["it"] or x["pt"]): gaps["test"].add(i)
        if not (x["vt"] or x["it"]): gaps["virtual"].add(i)
        if not x["pt"]: gaps["real"].add(i)
        if not ([n for n in x["dec"] if n in d["dec"]] or x["study"] or x["other"]) or x["part"] == "none" or r["STANDING"].startswith("Not designed"): gaps["design"].add(i)
    for i, why in d["gaps"].get("enough", {}).items():  # a check by reading, measuring or a script is enough, with the reason
        gaps["test"].discard(i)
        for k in set(why) & {"virtual", "real"}: gaps[k].discard(i)
    gaps["loose"] = {t for t in d["vt"] if t not in used} | {p for p, t in d["pt"].items() if not re.findall(REQ, t)} | {t for t, a in d["it"].items() if t not in used and t != WALK and not re.search(r"\b[MN]-\d\d\b", a)}
    gaps["decision"] = {x for t in d["all"].values() for x in re.findall(DEC, t)} - d["dec"]
    return rows, gaps


def faults(d):
    """What must stop a merge."""
    rows, gaps = link(d); q, bad = d["req"], []
    def known(where, found, there): bad.extend(f"{where}: {x} does not exist" for x in sorted(set(found) - set(there)))
    for i, x in rows.items():
        known(i, x["vt"], d["vt"]); known(i, x["it"], d["it"]); known(i, x["hz"], d["hz"])
    for i, c in d["cover"].items():
        known(f"safety-coverage.yaml {i}", c.get("its", []), d["it"])
        if c.get("test") not in ("most", "some", "words", "none") or c.get("part") not in ("example", "some", "none", "place"): bad.append(f"safety-coverage.yaml {i}: unknown word for test or part")
    bad += [f"{i}: no row in safety-coverage.yaml" for i in q if i.startswith("SAF-") and i not in d["cover"]]
    bad += [f"{v}: unknown state '{s}'" for v, (_, s) in d["vt"].items() if s not in STATES]
    there = dict(SYS=q, SAF=q, LEG=q, VT=d["vt"], IT=d["it"], PT=d["pt"], HZ={*d["hz"], *d["kept"]})
    fields = {**{f"{i} {k}": r.get(k, "") for i, r in q.items() for k in ("PROOF", "HAZARDS", "PASS_LIMIT", "STANDING", "BASIS")}, **d["it"], **d["pt"], **d["hz"], **{n: "; ".join(t) for n, t in d["fmea"].items()}, **d["steps"]}
    for where, t in {**d["all"], **fields}.items():  # whole files, and once more the fields, which name the place better
        for kind, num in set(re.findall(FAMILY, t)):
            if len(num) != DIGITS.get(kind, 2): bad.append(f"{where}: {kind}-{num} has the wrong number of digits")
            elif kind in there: known(where, [f"{kind}-{num}"], there[kind])
    for where, t in fields.items():
        if " " not in where or where.endswith(("PROOF", "HAZARDS")): bad += [f"{where}: write '{x}' out in full, the second number is not read" for x in re.findall(SHORT, t)]
    for k in KINDS:
        listed = set(d["gaps"].get(k, ()))
        bad += [f"{x}: {KINDS[k]}, and trace-gaps.yaml does not say so" for x in sorted(gaps[k] - listed)]
    for i, why in d["gaps"].get("enough", {}).items():
        if i not in rows or not why or set(why) - MAY_BE_READ.get(i, set()): bad.append(f"trace-gaps.yaml enough {i}: this rule needs a numbered test")
        elif not all(isinstance(w, str) and len(w) > 30 for w in why.values()): bad.append(f"trace-gaps.yaml enough {i}: no proper reason")
    if len(d["vt"]) != 25: bad.append(f"{len(d['vt'])} virtual tests read, the brief has 25")
    return bad


def stale(d):
    """Good news and old pages. Said aloud, but no reason to stop somebody else's merge."""
    gaps = link(d)[1]
    out = [f"{x}: listed under '{k}' in trace-gaps.yaml, but that gap is closed or unknown. Take it out" for k in KINDS for x in sorted(set(d["gaps"].get(k, ())) - gaps[k])]
    return out + ([] if PAGE.exists() and text(PAGE) == page(d) else ["traceability.md is out of date: python requirements/trace.py --write"])


def page(d):
    rows, gaps = link(d); n = len(rows); up = lambda p: f"[{Path(p).stem}](../{p})"; none = "**none**"
    full = [i for i, x in rows.items() if (x["vt"] or x["it"]) and x["pt"] and i not in gaps["design"]]
    states = lambda i: [d["vt"].get(v, ("", "?"))[1] for v in rows[i]["vt"] + rows[i]["also"]]
    bad = [i for i in full if any("misses" in s for s in states(i))]; passed = [i for i in rows if rows[i]["vt"] and set(states(i)) == {"passed"}]
    harm = lambda ids: ", ".join(f"{i} ({rows[i]['harm']})" if rows.get(i, {}).get("harm") else i for i in sorted(ids, key=lambda i: (-rows.get(i, {}).get("harm", 0), i))) or "–"
    out = ["# Which design and which test stand behind each requirement", "",
           "Made by `python requirements/trace.py --write`; do not edit. The links come from the requirement files, decisions, study reports, build plan, test lists, hazard list and failure table.", "",
           f"**{len(passed)} of {n} requirements have passed their virtual test, and no real test has started.** {len(full)} have at least a design, a numbered virtual test and a planned real test; for {len(bad)} of these the virtual test already misses its limit.", "",
           "**A link proves little.** It says that a file names the requirement, not that the design is good or finished, nor that the test covers the whole limit. \"None\" can also mean that the work exists but never names the requirement; then its author adds the number.", "",
           "The trailer is the shorter gooseneck, chosen by the owner on 2026-12-25. Most linked studies were made before that, for other bodies.", "",
           "| Gap (in brackets: harm, 5 can kill several people) | How many | Which, worst first |", "| --- | --- | --- |"]
    out += [f"| {KINDS[k][0].upper() + KINDS[k][1:]} | {len(gaps[k])} | {harm(gaps[k])} |" for k in KINDS]
    out += ["", "## No real test planned, worst first", "", "| Requirement | Harm | Any virtual test | Why, and what would close it | Owner |", "| --- | --- | --- | --- | --- |"]
    out += [f"| **{i}** {rows[i]['title']} | {rows[i]['harm'] or '–'} | {'**no**' if i in gaps['test'] else 'yes'} | {d['gaps']['real'].get(i, '')} | {rows[i]['owner']} |" for i in sorted(gaps["real"], key=lambda i: (-rows[i]["harm"], i))]
    out += ["", "## Where reading, measuring or a script is enough", "", "No numbered test is asked for here, so these are not counted as gaps, nor as rules with a test. **None of them has been done.**", "", "| Requirement | Instead of | Why |", "| --- | --- | --- |"]
    out += [f"| **{i}** {rows[i]['title']} | a {k} test | {w} |" for i, why in sorted(d["gaps"].get("enough", {}).items()) for k, w in why.items()]
    out += ["", "## How to read the tables", "",
            "- **Named in:** decisions (DEC) and studies that name the requirement or are named by it. *By coverage* = only the [safety coverage](../interfaces/safety-coverage.md) points there. Steps are those of the [build plan](../manufacturing/results.md). **Nothing designed** = the requirement says so itself, or no part is chosen for it.",
            "- **Virtual test:** VT from the [list of 25](../reports/gate-4/virtual-tests.md) with its state. *Also* = that list names the requirement, but the requirement's own proof line does not, so it closes no gap. IT from the [interface test plan](../interfaces/test-plan.md); beside it how much of the rule the plan checks. IT-26, reading the handbook, is left out: it proves no limit.",
            "- **Real test:** PT from the [plan](../reports/gate-4/physical-tests.md).",
            "- **Hazard:** from the requirement; *failures* = only the [failure table](../safety/fmea.csv) makes the link.",
            "- **The check** stops a merge when a number leads nowhere or a gap is new. An old page or a closed gap is only reported. The gaps above are listed in `trace-gaps.yaml`. **Listed does not mean accepted.** A requirement that loses one of several tests shows only as a change on this page.", ""]
    for head, start in (("House as a whole", "SYS"), ("Safety", "SAF"), ("Law", "LEG")):
        out += [f"## {head}", "", "| Requirement | Standing | Named in | Virtual test | Real test | Hazard | Owner |", "| --- | --- | --- | --- | --- | --- | --- |"]
        for i, x in rows.items():
            if not i.startswith(start): continue
            design = [f"[{v}](../decisions/{v}.md)" if v in d["dec"] else f"{v} (not here yet)" for v in x["dec"]] + [up(f) for f in x["study"]]
            design += [up(f) + " (by coverage)" for f in x["other"]]
            cell = ("**nothing designed**; " if design and i in gaps["design"] else "") + (", ".join(design) or none) + (f"; steps {', '.join(x['step'])}" if x["step"] else "")
            tests = ", ".join([f"{v} ({d['vt'].get(v, ('', '?'))[1]})" for v in x["vt"]] + [f"also {v} ({d['vt'][v][1]})" for v in x["also"]] + [f"{t} ({'run in part' if t in d['run'] else 'still to be run'})" for t in x["it"]]) or none
            tests += f"; plan checks {x['depth']}" if x["it"] and x["depth"] else ""; hazards = ", ".join(x["hz"] + ([f"failures: {', '.join(x['fm'])}"] if x["fm"] else [])) or "–"
            out.append(f"| **{i}** {x['title']} | {x['standing']} | {cell} | {tests} | {', '.join(x['pt']) or none} | {hazards} | {x['owner']} |")
        out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    data = read(); found = link(data)[1]
    if "--gaps" in sys.argv: print("\n".join(f"{k}: [{', '.join(sorted(v))}]" for k, v in found.items())); sys.exit()
    problems = faults(data)
    if "--write" in sys.argv: PAGE.write_text(page(data), encoding="utf-8", newline="\n")
    print("\n".join(["to tidy: " + x for x in stale(data)] + problems) or "every link leads somewhere and every gap is listed"); sys.exit(bool(problems))
