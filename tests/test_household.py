# SPDX-License-Identifier: GPL-3.0-or-later
"""The renewed household list: every line has a source, the report says what the files say, and the battery's books are the twin's."""
import csv, pathlib, sys

import numpy as np, yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]; HERE = ROOT / "electronics/household"
D = yaml.safe_load((HERE / "loads.yaml").read_text(encoding="utf-8")); REP = (ROOT / "reports/gate-2/household-power.md").read_text(encoding="utf-8")
rows = lambda f: list(csv.DictReader(open(HERE / f, encoding="utf-8"))); CITIES = ["Denver", "Minneapolis", "Seattle", "Phoenix", "Atlanta"]


def test_every_line_is_complete():
    for n, x in D["lines"].items():
        assert x["src"] in "SCMA" and x["where"] and x["bus"] in D["bus"] and 0 <= x["a"] <= 1 and 0 <= x["warm"] <= 1, n; assert 0 <= x["saving"] <= x["normal"] <= x["hookup"], n
    for n, v in D["levers"].items(): assert set(v.get("cut", {})) | set(v.get("kwh", {})) <= set(D["lines"]) and v["state"], n


def test_sums_in_the_report():
    for garden, name in ((False, "without"), (True, "with")):
        k = [sum(x[m] for x in D["lines"].values() if garden or not x.get("garden")) for m in ("normal", "saving", "hookup")]; assert f"| **Sum {name} garden, at the machines** | " + " | ".join(f"{v:.1f}" for v in k) in REP


def test_days_and_levers_in_the_report():
    for w, a in (("False", "new"), ("True", "worn")):
        q = {r["city"]: r for r in rows("days.csv") if r["case"] == "no hookup" and r["worn"] == w}; assert f"| No hookup, {a} | " + " | ".join(f"{q[c]['normal_days']} / {q[c]['saving_days']} / **{int(float(q[c]['short_days']))}**" for c in CITIES) in REP
    for n in list(D["levers"]) + list(D["sets"]): q = {r["city"]: r for r in rows("levers.csv") if r["change"] == n}; assert f"| {n} | " + " | ".join(q[c]["short_won"] for c in CITIES) + " |" in REP, n


def test_days_won_are_against_the_house_without_garden():
    base = {r["city"]: float(r["short_days"]) for r in rows("days.csv") if r["case"] == "no hookup" and r["worn"] == "False"}
    for r in rows("levers.csv"): assert float(r["short_won"]) == base[r["city"]] - float(r["short_days"]), r["change"]


def test_books_are_the_twins():
    argv, path = sys.argv, list(sys.path); sys.argv = sys.argv[:1]; sys.path.insert(0, str(HERE))
    try:
        import household as h, final_table as F
        n = 24 * 90; hr = np.tile(np.arange(24), 90); day = np.repeat(np.arange(90), 24); roof = 1.6 * np.clip(np.sin((hr - 6) / 12 * np.pi), 0, 1) * (.3 + .7 * (day % 7 < 5)); t = 10 + 30 * np.sin(day / 14) + 0. * hr; a = np.full((2, n), .33); b = np.full((2, n), .22)
        for aged in (False, True):
            full, ohm = F.FULL * (.8 if aged else 1), F.MOHM[aged]; o, state, *_ = F.year(roof, t, hr, day, a, b, full, ohm); s, short, fed = h.books(roof, t, hr, day, a, b, full, ohm); assert (s == state).all() and fed.sum() == 0 and abs(short.sum() / (n / 8766) - o["hookup_kwh"]) < 1
        s4, short4, fed4 = h.books(roof, t, hr, day, a, b, F.FULL, 12., 4.); assert fed4.max() <= 4 + 1e-6 and (s4 == 2).sum() <= (h.books(roof, t, hr, day, a, b, F.FULL, 12.)[0] == 2).sum()
    finally: sys.argv, sys.path[:] = argv, path
