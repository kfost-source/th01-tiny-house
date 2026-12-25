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
    assert len(DATA["it"]) == 26 and len(DATA["fmea"]) > 100 and len(DATA["steps"]) > 60


def test_page_is_up_to_date():
    assert trace.PAGE.read_text(encoding="utf-8") == trace.page(DATA), "python requirements/trace.py --write"


def test_planted_faults_are_caught():
    def after(change):
        d = copy.deepcopy(DATA); change(d); return " | ".join(trace.faults(d))
    def strip(d):  # SYS-002 loses its virtual and its real test
        d["req"]["SYS-002"]["PROOF"] = "Judgment."; d["pt"] = {k: v.replace("SYS-002", "SYS-001") for k, v in d["pt"].items()}
    assert "SYS-002: no test of any kind" in after(strip)
    assert "SYS-001: VT-26 does not exist" in after(lambda d: d["req"]["SYS-001"].update(PROOF="VT-26"))
    assert "PT-01: SAF-99 does not exist" in after(lambda d: d["pt"].update({"PT-01": "SAF-99"}))
    assert "PT-99: test tied to no requirement" in after(lambda d: d["pt"].update({"PT-99": ""}))
    assert "SAF-01: HZ-99 does not exist" in after(lambda d: d["req"]["SAF-01"].update(HAZARDS="HZ-99"))
    assert "FM-P01: SAF-98 does not exist" in after(lambda d: d["fmea"].update({"FM-P01": "SAF-98"}))
    assert "SAF-07: listed under 'test'" in after(lambda d: d["pt"].update({"PT-01": d["pt"]["PT-01"] + ", SAF-07"}))
    assert "SAF-46: no test of any kind" in after(lambda d: d["req"].update({"SAF-46": dict(d["req"]["SAF-07"], UID="SAF-46")}))
