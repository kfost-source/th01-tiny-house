# SPDX-License-Identifier: GPL-3.0-or-later
"""The interface sheets name real files and real mismatches, and the check can tell an open mismatch from a closed one. A corrected design must not fail here."""
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "interfaces"))
import check as C  # noqa: E402
SHEETS = sorted((ROOT / "interfaces").glob("ICD-0[2-9]*.md"))
LIST = (ROOT / "interfaces/mismatches.md").read_text(encoding="utf-8")


def test_every_mark_in_a_sheet_is_in_the_list():
    listed = set(re.findall(r"^\| \*\*(M-\d\d)\*\*", LIST, re.M)); used = {m for s in SHEETS for m in re.findall(r"M-\d\d", s.read_text(encoding="utf-8"))}
    assert len(SHEETS) == 6 and used <= listed and {n for n, _ in C.status(C.figures())} <= listed


def test_links_in_the_index_exist():
    for link in re.findall(r"\]\(([^)]+)\)", (ROOT / "interfaces/README.md").read_text(encoding="utf-8")): assert (ROOT / "interfaces" / link).exists(), link


def test_heater_by_hand():
    """1,440 W in place of 750: room unit 1,000 + sockets 300 + 1,440 = 2,740 W."""
    row = {l["n"]: l["run"] for l in C.E["loads"]}
    assert C.figures()["half A with the water design's heater, W"] == row["Room mini-split"] + row["Room sockets"] + 1440


def test_a_corrected_heater_and_pump_close_their_mismatches(monkeypatch):
    monkeypatch.setitem(C.L["Water heater"], "run", 1440); monkeypatch.setitem(C.L["Garden and water pumps"], "half", C.L["Essential: water shutoff valve"]["half"]); monkeypatch.setitem(C.L["Garden and water pumps"], "shed", 0)
    s = {n: o for (n, _), o in C.status(C.figures()).items()}; assert not (s["M-09"] or s["M-06"] or s["M-07"])
