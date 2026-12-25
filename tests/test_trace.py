# SPDX-License-Identifier: GPL-3.0-or-later
"""Every requirement leads to its tests and every test to something that exists. Links only: whether a test is good enough is judged by people."""
import copy
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("requirements_trace", ROOT / "requirements/trace.py")
trace = importlib.util.module_from_spec(spec)
spec.loader.exec_module(trace)
DATA = trace.read()


def test_links_lead_somewhere_and_gaps_are_listed():
    assert not trace.faults(DATA), "\n".join(trace.faults(DATA))


def test_everything_was_read():
    assert len(DATA["req"]) == sum((ROOT / "requirements" / f).read_text(encoding="utf-8").count("\nUID: ") for f in ("system.sdoc", "safety-and-legal.sdoc"))
    assert len(DATA["pt"]) == len((ROOT / "tests/physical/tests.csv").read_text(encoding="utf-8").split("\nPT-")) - 1
    assert len(DATA["it"]) >= 30 and len(DATA["fmea"]) > 100 and len(DATA["steps"]) > 60


def test_page_has_a_line_for_each_requirement():  # an old page on disk is only reported by trace.py, so that it never blocks another thread
    page = trace.page(DATA)
    assert all(page.count(f"\n| **{i}** {r['TITLE']} | {trace.link(DATA)[0][i]['standing']} |") == 1 for i, r in DATA["req"].items())


def test_planted_faults_are_caught():
    def after(change):
        d = copy.deepcopy(DATA); change(d); return " | ".join(trace.faults(d))
    def strip(d):  # SYS-002 loses its virtual and its real test
        d["req"]["SYS-002"]["PROOF"] = "Judgment."; d["pt"] = {k: v.replace("SYS-002", "SYS-001") for k, v in d["pt"].items()}
    prove = lambda i, t: lambda d: d["req"][i].update(PROOF=t)
    real = lambda p, t: lambda d: d["pt"].update({p: t})
    assert "SYS-002: no test of any kind" in after(strip)
    assert "VT-26 does not exist" in after(prove("SYS-001", "VT-26")) and "VT-126 has the wrong" in after(prove("SYS-001", "VT-01, VT-126"))
    assert "IT-99 does not exist" in after(prove("SYS-001", "VT-01, IT-99")) and "PT-99 does not exist" in after(prove("SYS-001", "VT-01, PT-99"))
    assert "PT-01: SAF-99 does not exist" in after(real("PT-01", "SAF-99")) and "SAF-9 has the wrong" in after(real("PT-01", "SAF-9"))
    assert "PT-03: write 'SAF-06, 08' out" in after(real("PT-03", "SAF-37, SAF-06, 08")) and "PT-99: test tied to no requirement" in after(real("PT-99", ""))
    assert "SAF-01: HZ-99 does not exist" in after(lambda d: d["req"]["SAF-01"].update(HAZARDS="HZ-99"))
    assert "HZ-98 does not exist" in after(lambda d: d["fmea"].update({"FM-P01": ("SAF-01", "HZ-98")})) and "SAF-98 does not exist" in after(lambda d: d["fmea"].update({"FM-P01": ("SAF-98", "HZ-01")}))
    assert "T1: IT-99 does not exist" in after(lambda d: d["steps"].update(T1="IT-99"))
    study = "reports/gate-1/chassis.md"; assert f"{study}: HZ-99 does not exist" in after(lambda d: d["all"].update({study: "HZ-99"}))
    assert "DEC-099: decision not in" in after(lambda d: d["all"].update({study: "DEC-099"}))
    d = copy.deepcopy(DATA); d["pt"]["PT-01"] += ", SAF-39"; assert any("SAF-39: listed under 'real'" in x for x in trace.stale(d))
    assert "SAF-98: no test of any kind" in after(lambda d: d["req"].update({"SAF-98": dict(d["req"]["SAF-07"], UID="SAF-98", PROOF="Judgment.")}))
    enough = lambda i, why: lambda d: d["gaps"].setdefault("enough", {}).update({i: why})
    assert "SAF-39: this rule needs" in after(enough("SAF-39", {"real": "A look at the drawing is quite enough here"})) and "SYS-001: this rule needs" in after(enough("SYS-001", {"virtual": "A look at the drawing is quite enough here"}))
    assert "LEG-02: this rule needs" in after(enough("LEG-02", {"real": "A look at the drawing is quite enough here"})) and "LEG-02: no proper reason" in after(enough("LEG-02", {"virtual": "yes"}))
    assert "VT-01: unknown state" in after(lambda d: d["vt"].update({"VT-01": ("Weight", "pass not shown")}))
    assert "SAF-01: no row in safety-coverage" in after(lambda d: d["cover"].pop("SAF-01")) and "SAF-12: unknown word" in after(lambda d: d["cover"]["SAF-12"].update(test="mst"))
