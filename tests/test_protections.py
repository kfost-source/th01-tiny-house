# SPDX-License-Identifier: GPL-3.0-or-later
"""The list of SAF-41: every hidden protection of the failure table is in it, with a test, an interval and an end date. Says nothing about whether the test would find the fault."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "safety"))
import protections as P  # noqa: E402

ROWS = P.rows()


def test_every_hidden_protection_is_listed():
    named = {x for r in ROWS for x in re.findall(r"FM-\w\d+", r["failures"])}
    real = {f["id"] for f in P.failures()}
    assert named <= real, named - real
    assert not [f["id"] for f in P.failures() if P.hidden(f) and f["id"] not in named]


def test_each_line_meets_saf_41_on_paper():
    rules = set(re.findall(r"UID: (S\w\w-\d+)", "".join((ROOT / "requirements" / f).read_text(encoding="utf-8") for f in ("safety-and-legal.sdoc", "system.sdoc"))))
    assert [r["id"] for r in ROWS] == [f"P-{n:02}" for n in range(1, len(ROWS) + len(P.RETIRED) + 1) if n not in P.RETIRED]
    assert not [r["id"] for r in ROWS if None in r or None in r.values()]      # a comma without quotes moves every later column
    for r in ROWS:
        assert all(r[k] for k in ("protection", "against", "test", "who", "interval", "end_date", "part")), r["id"]
        assert set(r["rules"].split("; ")) <= rules, r["id"]
        if r["kind"] in ("alarm", "gfci"):
            assert ("month" in r["interval"] and "move" in r["interval"]) or "arrival" in r["interval"], r["id"]
        assert not r["minutes"] or int(r["minutes"]) <= 5, r["id"]
        assert P.round_of(r) != P.ROUNDS[-1][0] or r["who"] == "nobody", r["id"]


def test_page_is_up_to_date():
    assert (ROOT / "safety/protections.md").read_text(encoding="utf-8") == P.page(ROWS)


def test_every_protection_without_a_part_is_ranked_once():
    text = (ROOT / "safety/missing-parts.md").read_text(encoding="utf-8")
    part = text[text.index("in order\n"):text.index("P-14 and P-49 stand")]
    ranked = re.findall(r"P-\d\d", part)
    assert sorted(ranked) == sorted(r["id"] for r in ROWS if r["part"] == "none")
