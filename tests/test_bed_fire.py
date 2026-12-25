# SPDX-License-Identifier: GPL-3.0-or-later
"""The sum for a fire in the bed must agree with the first study's smoke layer, behave the right way round, and match its own output and report. Says nothing about whether the inputs are right."""
import math, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/fire"))
import bed_fire as F  # noqa: E402

TXT = (ROOT / "sim/fire/bed_fire.txt").read_text(encoding="utf-8"); REPORT = (ROOT / "reports/gate-3/bed-fire.md").read_text(encoding="utf-8"); H = "gooseneck"; D = F.draw(400)
s = lambda **k: F.simulate(H, d=D, **k)


def test_smoke_layer_agrees_with_the_first_study():
    h = F.B["houses"][H]; t = np.arange(0, 120, F.DT)[:, None]; far = np.full(1, 1e9); one = dict(n=1, loss=np.array([.75]), soot=np.array([.038])); q = F.smoke(h, .00293 * t * t, one, far, -far, far, far)
    a = np.argmax((q["z"][:, 0] < 1.863) & (q["k"][:, 0] >= 1)) * F.DT; b = F.E.run([[h["length"], h["width"], h["floor"], h["ceiling"]]], .00293, h["mattress"], [1.863], end=120)["sight"][0][0]; assert abs(a - b) < 2


def test_right_way_round():
    base = s(); left = lambda r: np.median(r["left"])
    assert left(s(bedding="legal, wool")) > left(base) > left(s(bedding="hard start")) and left(s(detect="photo")) < left(base) < left(s(door="open"))
    assert np.median(s(push=True)["need"]) < np.median(base["need"]) and s(door="open")["safe"].mean() > base["safe"].mean() + .1 and s(spray=True, hit=1.)["safe"].mean() > s(spray=True, hit=.5)["safe"].mean() > base["safe"].mean()


def test_water_that_misses_puts_nothing_out():
    a, b = (s(bedding="hard start", spray=True, hit=x)["safe"].mean() for x in (0., 1.)); assert a < b - .1 and a < s(bedding="hard start", spray=True)["safe"].mean() < b


def test_smoulder_gives_back_the_tests():      # in the test's own room, with no air, the dose limit must fall when it did there
    for k, (minute, room) in enumerate(F.B["smoulder"]["tests"]):
        F.B["houses"]["test"] = dict(length=room / F.FREE, width=1, floor=0, ceiling=1)
        try: assert round(F.smoulder("test", 0)[k][0]) == minute
        finally: del F.B["houses"]["test"]


def test_hand_sums():
    assert math.isclose(F.length([(0, 0), (3, 4), (3, 6)]), 7); assert F.seg(1., 1., 0, 0, 2, 0) == 1


def test_report_matches_output():
    rows = {q.split(" | ")[0].split()[0]: q.split(" | ") for q in TXT.split("2 MEASURES")[1].split("3 WHERE")[0].splitlines()[2:] if " | " in q}
    n = 0
    for line in REPORT.splitlines():
        c = [q.strip() for q in line.strip("|").split("|")]
        if line.startswith("| ") and c[0] and c[0].split()[0].strip("*") in rows and len(c) == 7:
            r = rows[c[0].split()[0].strip("*")]; lo, mid, hi = r[2].split("/"); assert c[2] == f"{mid} ({lo} to {hi})", line
            lo, mid, hi = r[3].split(",")[0].split("/"); assert c[3] == f"{mid} ({lo} to {hi})", line; assert c[4].strip("*") == r[5] and c[5] == r[6] and c[6] == r[7], line; n += 1
    assert n >= 10


def test_forecast_for_fds_is_as_written_before_the_run():
    import fds_forecast as S
    assert (ROOT / "sim/fire/fds_forecast.txt").read_text(encoding="utf-8") == S.report()


def test_cells_for_fds_are_as_written_before_the_run():
    import fds_cells as S
    assert (ROOT / "sim/fire/fds_cells.txt").read_text(encoding="utf-8") == S.report()
