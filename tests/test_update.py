# SPDX-License-Identifier: GPL-3.0-or-later
"""Signed updates with a way back, on a model of a controller's two program slots. Skipped where the cryptography package is missing."""
import json, random, sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "software/update"))
pytest.importorskip("cryptography")
import device as D, release as R  # noqa: E402
KEY, SPARE, THIEF = (R.Ed25519PrivateKey.from_private_bytes(bytes([i]) * 32) for i in (1, 2, 3)); TRUST = [R.raw(k.public_key()) for k in (KEY, SPARE)]      # made up for the tests


def rel(n, key=KEY, name="WTR", hw="esp-1", **k):
    m = R.manifest(n, {c: (hw, f"{c} program {n} ".encode() * 50) for c in R.ORDER}, **k); return {"manifest": m, "sig": R.sign(m, key), "image": f"{name} program {n} ".encode() * 50}
def fresh(n=5, **k): c = D.Controller("WTR", "esp-1", TRUST, D.Flash(rel(n), **k)); c.start(); return c


def test_update_and_way_back():
    c = fresh(); assert c.take(rel(6)) is None and c.number() == 5; c.start(); assert c.number() == 6; assert c.confirm(True, True); c.start(); assert c.number() == 6
    assert c.go_back() is None; c.start(); assert c.number() == 5
    c = fresh(); c.take(rel(6, SPARE)); c.start(); assert c.number() == 6, "the second key works when the first is lost"


def test_not_confirmed_goes_back_by_itself():
    c = fresh(); c.take(rel(6)); seen = []
    for _ in range(5): c.start(); seen.append(c.number())
    assert seen == [6, 6, 5, 5, 5]
    c = fresh(); c.take(rel(6)); c.start(); assert not c.confirm(False, True) and not c.confirm(True, False)


def broken(what):
    x = rel(6)
    if what == "one bit": b = bytearray(x["image"]); b[7] ^= 1; x["image"] = bytes(b)
    if what == "cut short": x["image"] = x["image"][:-1]
    if what == "thief's key": x = rel(6, THIEF)
    if what == "number changed after signing": x["manifest"] = {**x["manifest"], "number": 99}
    if what == "other hardware": x = rel(6, hw="esp-2")
    if what == "the garden's program": x["image"] = rel(6, name="GDN")["image"]
    if what == "no signature": x["sig"] = b""
    if what == "another project's file": x["manifest"] = {**x["manifest"], "project": "other"}; x["sig"] = R.sign(x["manifest"], KEY)
    return x


@pytest.mark.parametrize("what", ["one bit", "cut short", "thief's key", "number changed after signing", "other hardware", "the garden's program", "no signature", "another project's file"])
def test_bad_files_are_refused_before_anything_is_written(what): c = fresh(); assert c.take(broken(what)) and c.f.writes == 0 and c.start() == "A"


def test_old_and_dangerous_releases():
    c = fresh(5); assert c.take(rel(4)) is None, "an older signed release may be put in by hand"
    c = fresh(5); assert c.raise_floor(5) and c.take(rel(4)) == "older than the oldest release still allowed" and c.start() == "A"; assert not c.raise_floor(6), "a floor above the running program would kill it"


def test_plug_pulled_at_every_step():
    """Update, trial, confirm, go back and raise the floor, with the power cut after every single write. The controller must start a whole, signed program each time, and be able to finish later."""
    def story(c):
        c.take(rel(6)); c.start(); c.confirm(True, True); c.start(); c.go_back(); c.start(); c.take(rel(7)); c.start(); c.confirm(True, True); c.raise_floor(7); c.start()
    c = fresh(); story(c); n = c.f.writes; assert n > 12 and c.number() == 7
    for cut in range(n):
        c = fresh(); c.f.cut = cut
        with pytest.raises(D.PowerCut): story(c)
        c.f.cut = None; c.start(); assert c.running and not c.bad(c.f.slot[c.running]) and c.outputs and c.number() in (5, 6, 7), cut
        for _ in range(3): c.start()
        assert c.running == c.f.good; c.take(rel(8)); c.start(); assert c.number() == 8 and c.confirm(True, True), cut


def test_both_programs_damaged_leaves_outputs_off():
    c = fresh(); c.f.slot["A"]["image"] = b"x"; assert c.start() is None and not c.outputs                      # relays rest at the hard-wired default; swap the controller


GOOD = dict(knob="MAINT", parked=True, alarms=0, latched=0, battery=.8, t_out=12, person_at_panel=True, asleep=False, spare_on_hand=True, on_trial=None, versions={c: 5 for c in R.ORDER}, bus={c: (1, 1) for c in R.ORDER}, days_since_wtr=0)


def test_house_must_be_ready():
    m = rel(6)["manifest"]; assert R.not_now(GOOD, "TRV", m) == []
    for k, v in dict(knob="HOME", parked=False, alarms=1, latched=1, battery=.4, t_out=-15, person_at_panel=False, asleep=True, spare_on_hand=False, on_trial="GDN").items(): assert R.not_now({**GOOD, k: v}, "TRV", m), k
    for k in GOOD:
        if k != "days_since_wtr": assert R.not_now({x: y for x, y in GOOD.items() if x != k}, "TRV", m), f"{k} unknown must count as a reason to wait"
    assert R.not_now(GOOD, "TRV", rel(6, bus=2, bus_oldest=2)["manifest"]) and R.not_now(GOOD, "TRV", rel(6, bus=2, bus_oldest=1)["manifest"]) == [], "a new language that the others do not know"


def test_one_after_the_other_and_the_panel_last():
    m = rel(6)["manifest"]; v = {c: 5 for c in R.ORDER}
    for c in R.ORDER:
        for later in R.ORDER[R.ORDER.index(c) + 1:]: assert R.not_now({**GOOD, "versions": v}, later, m)
        days = {"days_since_wtr": R.REST_DAYS if c == "PNL" else 0}; assert R.not_now({**GOOD, "versions": v, **days}, c, m) == []; v = {**v, c: 6}
    assert R.not_now({**GOOD, "versions": {**v, "PNL": 5}, "days_since_wtr": 3}, "PNL", m) == ["wait until WTR has run it for 7 days"]


def test_a_failed_program_is_never_the_way_back():
    c = fresh(); c.take(rel(6)); [c.start() for _ in range(3)]; assert c.number() == 5
    assert c.go_back() == "nobody ever confirmed the other program"; c.start(); assert c.number() == 5
    c.f.slot["A"]["image"] = b"x"; assert c.start() is None and not c.outputs, "rather nothing than a program that failed its trial"
    assert c.take(rel(7)) is None and c.start() and c.number() == 7 and c.confirm(True, True), "by cable it can still be repaired"


def test_one_damaged_place_can_be_repaired():
    c = fresh(); c.take(rel(6)); c.start(); c.confirm(True, True); c.f.slot["B"]["image"] = b"x"; c.start(); assert c.number() == 5 and c.outputs
    assert c.take(rel(7)) is None; c.start(); assert c.number() == 7 and c.confirm(True, True) and c.go_back() is None; c.start(); assert c.number() == 5


def test_trial_ends_after_an_hour_or_by_hand():
    c = fresh(); c.take(rel(6)); c.start(); c.clock(.5); assert c.number() == 6; c.clock(1); assert c.number() == 5; assert c.go_back()
    c = fresh(); c.take(rel(6)); assert c.go_back() is None; c.start(); assert c.number() == 5
    c = fresh(); c.take(rel(6)); c.start(); assert c.go_back() is None; c.start(); assert c.number() == 5


def test_a_stolen_key_can_be_struck_off():
    gone = R.raw(KEY.public_key()).hex(); c = fresh(); assert c.take(rel(6, KEY, strike=[gone])) == "a key cannot strike itself off"
    assert c.take(rel(6, SPARE, strike=[gone])) is None; c.start(); assert c.f.struck == () and c.confirm(True, True); c.start(); assert c.number() == 6
    assert c.take(rel(9)) == "signature is not from a trusted key" and c.go_back() == "signature is not from a trusted key"


def test_check_refuses_an_empty_or_unsigned_release(tmp_path):
    (tmp_path / "k").write_text(R.raw(KEY.public_key()).hex())
    def check(m, sig):
        f = tmp_path / "manifest.json"; f.write_text(json.dumps(m)); (tmp_path / "manifest.json.sig").write_bytes(sig)
        with pytest.raises(SystemExit) as e: R.main(["check", str(f), str(tmp_path / "k")])
        return e.value.code
    x = rel(6); [(tmp_path / f"{n}.bin").write_bytes(f"{n} program 6 ".encode() * 50) for n in R.ORDER]; empty = {**x["manifest"], "images": {}}
    assert check(x["manifest"], x["sig"]) == 0 and check(x["manifest"], b"x") == 1 and check(empty, b"x") == 1 and check(empty, R.sign(empty, KEY)) == 1


def test_no_story_ends_in_the_dark():
    """Any order of steps, the plug pulled anywhere: after a start a confirmed or trial program runs."""
    r = random.Random(3); gone = R.raw(KEY.public_key()).hex(); new = {n: rel(n, SPARE) for n in range(6, 14)}; new[14] = rel(14, SPARE, strike=[gone])
    for story in range(4000):
        c = fresh(); c.f.cut = r.randint(0, 25)
        for step in range(12):
            try: r.choice((lambda: c.take(new[r.randint(6, 14)]), c.start, c.go_back, lambda: c.confirm(True, True), lambda: c.clock(r.choice((0, 2))), lambda: c.raise_floor(c.number() or 0)))()
            except D.PowerCut: c.f.cut = None; c.start()
            assert not c.running or c.running == c.f.trial or c.running in c.f.confirmed, (story, step)
        c.f.cut = None; c.start(); assert c.outputs and not c.bad(c.f.slot[c.running]), story


def test_go_back_then_update_keeps_the_good_one():
    c = fresh(); c.take(rel(6)); c.start(); assert c.go_back() is None and c.number() == 5; assert c.take(rel(7)) is None; c.start(); c.start(); c.start(); assert c.number() == 5


@pytest.mark.parametrize("strike", [["zz"], [R.raw(SPARE.public_key()).hex().upper()], "ab", [1]])
def test_a_badly_written_strike_is_refused(strike):
    m = {**rel(6)["manifest"], "strike": strike}; x = {**rel(6), "manifest": m, "sig": R.sign(m, SPARE)}; assert fresh().take(x) == "keys to strike off are not written as they must be"
