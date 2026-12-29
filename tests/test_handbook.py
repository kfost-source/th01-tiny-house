# SPDX-License-Identifier: GPL-3.0-or-later
"""Every page of the owner's handbook warns, is short, and says where each step comes from. It cannot tell whether a step is right."""
import re
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; BOOK = ROOT / "handbook"; PAGES = sorted(BOOK.glob("*/*.md")); read = lambda p: p.read_text(encoding="utf-8")
RULES = {*re.findall(r"UID: (S\w\w-\d+)", read(ROOT / "requirements/safety-and-legal.sdoc") + read(ROOT / "requirements/system.sdoc")), *re.findall(r"^\| \*\*(M-\d\d)\*\*", read(ROOT / "interfaces/mismatches.md"), re.M), *(l.split(",")[0] for l in read(ROOT / "safety/fmea.csv").splitlines())}
WORDS = {"NO RULE", "brief", "controls", "water", "heater", "interior", "electrical", "climate", "dosing", "food", "shell", "guides", "makers", "sway", "windows", "anchors", "aid"}
STEP = re.compile(r"^(\d+\.|- ) ?")
visible = lambda t: re.sub(r"<!--.*?-->", "", t)


def test_all_pages_are_there(): assert len(PAGES) == 44 and all(f"({p.relative_to(BOOK).as_posix()})" in read(BOOK / "README.md") for p in PAGES)


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.stem)
def test_page(page):
    t = read(page); assert "DRAFT. Relying on it is forbidden. House still to be built, every step still to be tested." in t and len(visible(t).split()) <= {"guides": 745, "routines": 700, "cards": 720 if page.stem.startswith("10-") else 580 if page.stem.startswith("11-") else 550}[page.parent.name]      # cards and routines are read in a hurry, guides at home; page 10 is mostly a timetable, card 10 is read before the drive
    body, foot = t.split("\n---\n")
    for l in body.splitlines():
        src = re.findall(r"<!-- (.*?) -->", l)
        if STEP.match(l): assert src, l
        for s in src:
            for x in s.split(", "): assert x in RULES | WORDS, (x, l)
        if "†" in visible(l): assert set(re.findall(r"M-\d\d", " ".join(src))) & set(re.findall(r"M-\d\d", foot)), l      # names the open point it rests on
    assert not re.search(r"\b(certified|approved|road legal|is safe|guaranteed)\b", visible(t), re.I)
    for link in re.findall(r"\]\(([^)]+)\)", t): assert (page.parent / link).exists(), link


def test_towing_wind_stands_in_one_place():
    """The steps may change again: only card 10 has them."""
    assert [p.stem for p in PAGES if re.search(r"\|[^|\n]*\b(20|22|26) mph[^|\n]*\|[^|\n]*(mph|set off|tow)", visible(read(p)))] == ["10-sway-or-burst-tyre"]
    assert not [p.stem for p in PAGES if re.search(r"\b(27|31) mph", visible(read(p))) and p.stem not in ("10-sway-or-burst-tyre", "8-storm-warning", "1-quick-start")]      # 27 there is the alarm of the parked house


def test_no_page_counts_on_the_diesel_heater():
    """It dropped out of the plan on 2026-12-25; a page that still trusts it would leave people in the cold."""
    for p in PAGES: assert not re.search(r"diesel|backup heater|house empty", read(p), re.I), p.stem


def test_a_page_never_hides_an_open_point():
    """Each point found with the handbook is named on a page."""
    named = {m for p in PAGES for m in re.findall(r"M-\d\d", read(p))}; assert {f"M-{n}" for n in range(33, 56)} - {"M-38", "M-43", "M-54"} <= named      # two are about the diesel heater's fuel and exhaust, which dropped out on 2026-12-25; M-43 about storing the ground panels, out by the owner's DEC-093
