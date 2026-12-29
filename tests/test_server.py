# SPDX-License-Identifier: GPL-3.0-or-later
"""The home server's own programs. The real Home Assistant beside a simulated house runs in sim/server/rig.py, which needs Linux and root; this file checks that its result is not older than the files."""
import json, os, random, re, shutil, sqlite3, subprocess, sys, time
from pathlib import Path
import pytest, yaml
ROOT = Path(__file__).resolve().parents[1]; S = ROOT / "software/server"
sys.path[:0] = [str(S), str(ROOT / "software/network"), str(ROOT / "sim/server")]
import backup as K, bridge as B, gate as G, link, make, nonsense, todo as T  # noqa: E402


# --- names, screens, cards
def test_signals_are_known_to_the_controls_and_built():
    assert make.main(["--check"]) is False


def test_every_alarm_of_the_controls_has_its_own_advice():
    """A new alarm in logic.py without a line in todo.py fails here."""
    text = (ROOT / "software/control/logic.py").read_text(encoding="utf-8"); said = []
    for m in re.finditer(r'(?:alarms|alarm|out|al)\.append\(\s*(?:\(?f?"([^"]+)")', text): said.append(m[1])
    said = [re.sub(r"\{[^}]*\}", "X", x) for x in said if len(x) > 12]; assert len(said) > 15
    assert not [x for x in said if T.rule(x) == T.ELSE]
    first = re.findall(r'(?:append\(|\(|else |if step == 2 else \()f?"([A-Z][A-Z ,]{12,}[^"]*)"', text); assert len(first) > 15 and not [x for x in first if T.rule(x) == T.ELSE and not any(x in w for w, *_ in T.RULES)]      # also those put together from parts: whatever is shouted


def test_each_alarm_tells_people_the_right_thing():
    said = lambda *a, **k: B.news({"alarms": [], "emergency": [], "wind": 3}, {"alarms": list(a), "emergency": [], "wind": 3, **k})
    assert said("SMOKE: EVERYONE LEAVE NOW", emergency=["smoke"]) == said("AIR IS USED UP, EVERYONE LEAVE NOW") == ["emergency"] and said("EVERYONE LEAVE NOW: the rooms are over 30 C, or the cooling has been off for half an hour") == said("ONE ROOM IS OVER 30 C: check it now") == ["heat"]
    for a in ("HEATING IS OFF after the alarm until a person resets it at the house", "NOT WARM ENOUGH, WAKE UP and leave", "TOO COLD OUTSIDE FOR WHAT STILL WORKS, WAKE UP and leave"): assert said(a) == ["cold"], a
    assert said("STRONG WIND, WAKE UP: the bed windows may not open") == ["storm"]; go = T.LIMITS["leave_gust"]["straps"] * .44704; assert said(wind=go) == ["storm"] and said(wind=go - .5) == []


def test_no_message_hides_one_about_something_else():
    """Found by the long run: "cooling lost" took the place of "smoke", on the screen and on the phones, because both were level 3."""
    text = (S / "ha/packages/people.yaml").read_text(encoding="utf-8"); assert "house_message_{{ key" in text and 'tag: "house_{{ key' in text; assert 'key: "{{ trigger.payload_json.key }}"' in (S / "ha/packages/house.yaml").read_text(encoding="utf-8")


def test_every_emergency_of_the_controls_has_its_own_card():
    text = (ROOT / "software/control/logic.py").read_text(encoding="utf-8"); kinds = re.findall(r'"(\w+)"', re.search(r"^ALARMS = \(([^)]*)\)", text, re.M)[1]); assert len(kinds) >= 5 and {*kinds, "battery", "person"} == set(T.EMERGENCY)
    assert T.EMERGENCY["refr_rooms"][1] == T.EMERGENCY["refr_garden"][1] == T.GAS and T.EMERGENCY["batt_gas"][1] == T.EMERGENCY["battery"][1] == T.FIRE


def test_advice_does_not_contradict_the_alarm():
    for a, no in (("CARBON MONOXIDE: everyone goes outside now, do not stop to air", "Open a bed window"), ("NO FRESH AIR, BOTH FANS STAND STILL: if you do not know why, everybody goes outside now, do not stop to air", "Open a bed window"), ("BATTERY GAS, GET OUT: everyone leaves now", "window")): lv, do, _ = T.rule(a); assert lv == T.DANGER and no not in do, a
    for a, card in (("SMOKE: EVERYONE LEAVE NOW", T.FIRE), ("AIR IS USED UP, EVERYONE LEAVE NOW", T.AIR), ("EVERYONE LEAVE NOW: the rooms are over 30 C", T.HOT), ("REFRIGERANT GAS, GET OUT: leave the entrance door open", T.GAS)): assert T.rule(a)[2] == card, a
    for a in ("STRONG WIND, WAKE UP: the bed windows may not open", "HEAT WILL NOT LAST UNTIL MORNING, WAKE UP: plug in", "NOT WARM ENOUGH, WAKE UP and leave"): assert T.rule(a)[0] == T.DANGER, a


def test_cards_and_entities_on_the_screens_exist():
    ui = (S / "ha/ui-lovelace.yaml").read_text(encoding="utf-8"); house = (S / "ha/packages/house.yaml").read_text(encoding="utf-8"); made = make.OUT.read_text(encoding="utf-8")
    pages = {f.stem for f in (ROOT / "handbook").glob("*/*.md")}; assert {c for *_, c in T.RULES if c} | {c for _, c in T.EMERGENCY.values() if c} <= pages; assert set(re.findall(r"/local/house/([\w-]+)\.html", ui)) <= pages
    have = set(re.findall(r"default_entity_id: ([\w.]+)", made)) | {f"sensor.{k}" for k in ("house_battery", "house_use_now", "house_charge_now", "house_use", "house_charge", "house_use_today", "house_charge_today")} | {"input_boolean.house_may_ask", "input_boolean.house_reminders"}
    used = set(re.findall(r"\b(?:sensor|binary_sensor|button|input_boolean)\.(?:th01|house)_\w+", ui + house)); assert used and used <= have, used - have
    yaml.safe_load(ui.replace("!secret", ""))


def test_no_screen_or_automation_can_do_more_than_ask():
    text = (S / "ha/packages/house.yaml").read_text(encoding="utf-8") + (S / "ha/packages/people.yaml").read_text(encoding="utf-8") + (S / "ha/ui-lovelace.yaml").read_text(encoding="utf-8"); assert set(re.findall(r"(?<![\w.])(?:perform_action|action): (?!perform-action)([\w.]+)", text)) <= {"button.press", "script.tell_people", "persistent_notification.create", "persistent_notification.dismiss", "notify.send_message", "weather.get_forecasts", "notify.mobile_app_first_phone"}
    assert "mqtt.publish" not in text and "shell_command" not in text


def test_nothing_calls_outside_as_delivered():
    c = yaml.safe_load((S / "system/bridge.yaml").read_text(encoding="utf-8")); assert not c["beat_url"] and not c["internet_check"]
    h = json.loads((S / "ha/http.json").read_text(encoding="utf-8"))["data"]; assert h["stable"]["ssl_certificate"] and h["stable"]["login_attempts_threshold"] == 10 and h["pending"] is None
    assert not re.search(r"^(default_config|cloud|analytics|http)\b", (S / "ha/configuration.yaml").read_text(encoding="utf-8"), re.M)


# --- the line
def test_line_there_and_back_and_no_damage_unseen():
    m = {"mode": "HOME", "t_room": 21.5, "alarms": ["leak: kitchen é"]}; x = link.pack(m); assert link.unpack(x) == m; r = random.Random(1)
    for _ in range(4000):
        b = bytearray(x)
        for i in r.sample(range(len(b) - 1), r.randint(1, 3)): b[i] ^= 1 << r.randrange(8)
        assert link.unpack(bytes(b)) is None
    b = link.Lines(100); assert b.feed(b"y" * 5000) == [] and len(b.buf) <= 100 and b.feed(b"tail\n") == [] and b.feed(b"ok\n") == [b"ok\n"]


@pytest.mark.parametrize("kind", ["bytes", "one endless line", "wrong words, right form", "damaged true words", "status echoed back"])
def test_nonsense_from_the_server_moves_nothing(kind):
    x = nonsense.silent_kinds(kind, .03, 7); assert x["steps that differ"] == 0 == x["words let through"] and x["alarms at the end"]


def test_flood_of_allowed_words():
    a, k = nonsense.flood(.1, 3, "AUTO"), nonsense.flood(.1, 3, "HOME"); assert k["steps that differ"] == 0 and 0 < a["mode changes"] <= a["changes allowed at most"] and a["steps that differ"] > 0


def test_nonsense_never_reaches_a_screen(): assert nonsense.screens_side(2, 3000)["unfit values on the way to a screen"] == 0


# --- bridge
def bridge(): put = []; wire = []; return B.Bridge(lambda t, x: put.append((t, x)), wire.append), put, wire
def report(**k): return link.pack({"alarms": [], "mode": "HOME", "knob": "AUTO", **k})


def test_blind_screen_says_so_and_drops_old_values():
    b, put, _ = bridge(); b.data(0, report(t_room=21.0)); b.tick(1, 12); assert ("th01/air/t_room" in dict(put)) and dict(put)["th01/house/hears"] == "ON"
    put.clear(); b.tick(40, 12); d = dict(put); assert d["th01/house/hears"] == "OFF" and "does not hear the house" in d["th01/house/todo"] and "th01/air/t_room" not in d


def test_history_stays_small():
    """Readings that jump every second are told every 15 s only; a leak at once."""
    b, put, _ = bridge()
    for t in range(600): b.data(t, report(load_w_a=100 * (t % 9), leak="kitchen" if t == 301 else "none")); b.tick(t, 12)
    n = [x for t, x in put if t.endswith("load_w_a")]; assert 38 <= len(n) <= 41 and ("th01/water/leak", "kitchen") in put


def test_line_without_alarm_list_is_no_report(): b, _, _ = bridge(); b.data(0, link.pack({"mode": "HOME"})); assert b.heard is None


def test_only_three_words_go_back():
    b, _, wire = bridge(); assert [b.ask(w) for w in ("HOME", "SAVER", "WINTER", "AWAY", "home", "", "TRAVEL")] == [True] * 3 + [False] * 4; assert len(wire) == 3


def test_messages_are_few_and_wait_for_the_internet(tmp_path):
    b, put, _ = bridge(); b.dir = tmp_path
    for t in range(0, 600, 10): b.data(t, report(alarms=["leak: kitchen"] if t % 20 else []))
    assert [m["key"] for m in b.box.box] == ["leak"]; b.deliver(700, lambda: False); assert not put; assert json.loads((tmp_path / "outbox.json").read_text())
    b.deliver(700, lambda: True); b.deliver(710, lambda: True); assert len(put) == 1 and put[0][0] == "th01/house/message" and json.loads(put[0][1])["key"] == "leak"
    b.deliver(761, lambda: True); assert len(put) == 2 and b.box.box                      # not confirmed: once more
    b.ask("GOT mode"); assert b.box.box; b.ask("GOT leak"); assert json.loads((tmp_path / "outbox.json").read_text()) == []


def test_messages_fit_the_broker():
    """The broker refuses anything over 4096 bytes: the longest list must fit."""
    b, put, _ = bridge(); long = [f"{'x' * 150} {i}" for i in range(40)]; b.data(0, report(alarms=long, emergency=["smoke", "co", "batt_gas"])); b.tick(1, 12); assert max(len(x.encode()) for _, x in put) < 4000


def rester(tmp_path):
    c = [0.0]; put = []; b = B.Bridge(lambda t, x: put.append((t, x)), lambda x: None, folder=tmp_path, up=lambda: c[0]); flag = tmp_path / "rest"
    def run(n, got=True, blind=False, **k):
        """n seconds of the house saying k; the first second at which the flag was there."""
        first = None
        for i in range(n):
            c[0] += 1; blind or b.data(c[0], report(**k)); b.tick(c[0], 23); b.alive = c[0]; b.deliver(c[0], lambda: True)
            if got: [b.ask("GOT " + m["key"]) for m in list(b.box.box)]
            if first is None and flag.exists(): first = i + 1
        return first
    return b, put, run, flag, c


def test_rests_at_the_word_and_wakes_without_it(tmp_path):
    b, put, run, flag, c = rester(tmp_path); assert run(30) is None and run(9, server_rests=True) is None and run(20) is None      # a word that flickers
    at = run(120, server_rests=True); assert B.REST_S <= at <= B.REST_S + 5 and sum(json.loads(x)["key"] == "rest" for t, x in put if t.endswith("message")) == 1; was = json.loads(flag.read_text()); run(15, server_rests=True); assert json.loads(flag.read_text()) > was      # kept young
    run(1); assert not flag.exists(); run(20, server_rests=True); assert flag.exists() and sum(json.loads(x)["key"] == "rest" for t, x in put if t.endswith("message")) == 2; run(1, server_rests=None); assert not flag.exists()
    run(20, server_rests=True); assert flag.exists(); run(40, blind=True); assert not flag.exists()                                # nobody knows what the house does: stay up


def test_rests_after_the_messages_are_out_and_in_time(tmp_path):
    import yaml; b, put, run, flag, c = rester(tmp_path); assert run(200, server_rests=True, alarms=["carbon monoxide at 9 ppm or more"]) == pytest.approx(B.REST_S, abs=5)      # which alarm ends the rest is the controllers' word: they cut on time, so the history has to be closed
    flag.unlink(); b, put, run, flag, c = rester(tmp_path); at = run(200, got=False, server_rests=True); assert at == pytest.approx(B.REST_S + B.SAY_S, abs=2)      # nobody confirms the message
    warn = yaml.safe_load((ROOT / "software/control/settings.yaml").read_text(encoding="utf-8"))["power"]["server_warn_s"]; unit = (S / "system/th01-ha.service").read_text(); stop = int(re.search(r"TimeoutStopSec=(\d+)", unit)[1]); poll = int(re.search(r"TH01_POLL:-(\d+)", (S / "system/th01-server").read_text())[1]); assert at + 1 + poll + stop + 60 <= warn
    run(1, got=False); assert "rest" not in [m["key"] for m in b.box.box]                                                          # an old "I rest now" is not sent in the morning
    flag.write_text("1"); os.utime(flag, (time.time() - 90,) * 2); n = B.Bridge(lambda t, x: None, lambda x: None, [{"key": "rest", "at": 0, "last": 0, "count": 1}], tmp_path); assert not flag.exists() and not n.box.box


def test_bridge_that_starts_again_in_a_rest_keeps_it(tmp_path):
    for word in (True, False):
        flag = tmp_path / "rest"; flag.write_text("0"); c = [0.0]; put = []; b = B.Bridge(lambda t, x: put.append((t, x)), lambda x: None, folder=tmp_path, up=lambda: c[0])
        for i in range(3): c[0] += 1; b.tick(c[0], 23); assert flag.exists()                                                       # the house is still to be heard
        c[0] += 1; b.data(c[0], report(server_rests=word)); b.tick(c[0], 23); assert flag.exists() is word and not b.box.box
    flag.write_text("0"); b = B.Bridge(lambda t, x: None, lambda x: None, folder=tmp_path, up=lambda: c[0]); c[0] += 1; b.tick(c[0], 23); c[0] += B.BLIND_S + 1; b.tick(c[0], 23); assert not flag.exists()


def test_a_full_disk_does_not_stop_the_rest(tmp_path):
    c = [0.0]; run = tmp_path / "run"; run.mkdir(); b = B.Bridge(lambda t, x: None, lambda x: None, folder=tmp_path / "gone", up=lambda: c[0], run=run)
    for i in range(120): c[0] += 1; b.data(c[0], report(server_rests=True)); b.tick(c[0], 23)
    assert (run / "rest").exists() and b.full


def test_typed_forecast_goes_to_the_controllers():
    c = [0.0]; wire = []; b = B.Bridge(lambda t, x: None, wire.append, up=lambda: c[0]); door = link.Door(G.Gate(), G.WORDS, G.Weather())
    def words(): c[0] += 15; wire.clear(); b.data(c[0], report()); b.tick(c[0], 20); got = door.heard(c[0], b"".join(wire), "HOME"); assert got is None; return door.weather.words(c[0])
    assert words() == {}; b.ask("SAY n_gust 9"); assert words() == {}                                                              # a weather service alone says nothing
    for x in ("SAY s_low 52", "SAY s_high 70", "SAY s_gust 8"): assert b.ask(x)
    w = words(); assert w == {"forecast_low": 11.11, "forecast_high": 21.11, "forecast_gust": 4.02, "forecast_gust_age_s": 0}; b.ask("SAY n_gust 30"); b.ask("SAY n_low -3"); w = words(); assert w["forecast_gust"] == 13.41 and w["forecast_low"] == -3      # it can only make it worse
    c[0] += 9 * 3600; b.up_heard = c[0]; assert words()["forecast_gust"] == 13.41 and b.said.get(c[0], "s_gust") is None; c[0] += 5 * 3600; b.up_heard = c[0]; assert words() == {}      # nobody is woken at 4 by a forecast that is missing
    for x in ("SAY s_low 52", "SAY s_high 70", "SAY s_gust 8"): b.ask(x)
    assert words()["forecast_gust"] == 3.58; b.ask("SAY s NEW"); assert words() == {}                                               # taken back: at once
    for x in ("SAY s_low 52", "SAY s_high 70", "SAY s_gust 8"): b.ask(x)
    c[0] += 15; wire.clear(); b.data(c[0], report(wind=11.5, t_out=2.0)); b.tick(c[0], 20); door.heard(c[0], b"".join(wire), "HOME"); w = door.weather.words(c[0]); assert w["forecast_gust"] >= 11.5 and w["forecast_low"] == 2      # proved wrong by the house itself
    L = nonsense.H.L
    assert {k: v for k, v in G.FORECAST.items()} == L.FORECAST


@pytest.mark.skipif(sys.platform != "linux", reason="needs Linux")
def test_helper_stops_home_assistant_for_the_rest_and_starts_it_again(tmp_path):
    r = tmp_path; b = r / "bin"; b.mkdir(); (r / "var/lib/th01").mkdir(parents=True); (r / "run/th01-bridge").mkdir(parents=True); flag = r / "run/th01-bridge/rest"; on = r / "on"; on.write_text(""); log = r / "log"; log.write_text(""); (r / "var/lib/th01/ha-alive").write_text("1")
    for n, t in (("systemctl", f'case "$1" in is-active) [ -e {on} ]; exit;; stop) [ ! -e {r}/stuck ] || {{ rm {r}/stuck; exit 1; }}; rm -f {on};; start) touch {on};; esac; echo "$*" >> {log}'), ("sync", f"echo sync >> {log}")): (b / n).write_text("#!/bin/sh\n" + t + "\n"); (b / n).chmod(0o755)
    go = lambda: subprocess.Popen(["sh", str(S / "system/th01-server"), "watch"], env={**os.environ, "PATH": f"{b}:{os.environ['PATH']}", "TH01_ROOT": str(r), "TH01_POLL": ".1"}, stdout=subprocess.DEVNULL); said = lambda: [x for x in log.read_text().splitlines()]
    import time
    def until(want):
        for _ in range(60):
            if said() == want: time.sleep(.4); return said() == want                                                                # and nothing more after it
            time.sleep(.1)
        return False
    p = go()
    try:
        assert until([]); flag.write_text("1"); assert until(["stop th01-ha", "sync"]); flag.unlink(); assert until(["stop th01-ha", "sync", "start th01-ha"]); log.write_text("")
        flag.write_text("1"); assert until(["stop th01-ha", "sync"]); p.kill(); p.wait(); p = go(); assert until(["stop th01-ha", "sync"])      # the helper itself died: it knows what it has done
        log.write_text(""); on.write_text(""); assert until(["stop th01-ha", "sync"]); log.write_text(""); (r / "stuck").write_text(""); on.write_text(""); assert until(["sync", "stop th01-ha", "sync"])      # started again by somebody; a stop that fails is tried again
        for w in ("update 2027.1.0", "back", "restore x", "accounts"): x = subprocess.run(["sh", str(S / "system/th01-server"), *w.split()], env={**os.environ, "PATH": f"{b}:{os.environ['PATH']}", "TH01_ROOT": str(r)}, capture_output=True, text=True); assert x.returncode == 1 and "Nothing was changed" in x.stderr, w
        log.write_text("stop th01-ha\nsync\n"); os.utime(flag, (time.time() - 90,) * 2); assert until(["stop th01-ha", "sync", "start th01-ha"])                                  # the bridge has died and the file grows old
    finally: p.kill(); p.wait()


def test_help_button_never_says_stay_out():
    assert B.news({}, {"emergency": ["person"]}) == ["person"] and B.news({}, {"emergency": ["smoke"]}) == ["emergency"]; import messages as M; assert "Go and look" in M.TEXT["person"][1]


def test_just_started_is_not_all_normal():
    b, put, _ = bridge(); b.tick(0, 12); d = dict(put); assert d["th01/house/hears"] == "OFF" and "not heard the house yet" in d["th01/house/todo"]


def test_full_disk_stops_nothing(tmp_path):
    b, put, _ = bridge(); b.dir = tmp_path / "gone"; b.data(0, report(alarms=["leak: kitchen"])); b.tick(1, 12); b.tick(2, 12); assert "disk is full" in dict(put)["th01/house/todo"] and "leak" in dict(put)["th01/house/todo"]


def test_clock_set_back():
    b, put, _ = bridge(); b.data(10000, report(t_room=20)); b.tick(10000, 12); put.clear(); b.data(6400, report(t_room=20)); b.tick(6400, 12); assert "th01/air/t_room" in dict(put); put.clear(); b.tick(6440, 12); assert dict(put)["th01/house/hears"] == "OFF"


def test_a_hand_on_the_knob_ends_an_old_wish():
    d = link.Door(G.Gate(), G.WORDS); assert d.heard(0, link.pack({"server_ask": "SAVER"}), "AUTO") == {"server_ask": "SAVER"}; assert d.heard(10, b"", "HOME") == {"server_ask": "HOME"}; assert d.heard(20, link.pack({"server_ask": "WINTER"}), "HOME") == {"server_ask": "HOME"}; assert d.heard(30, b"", "AUTO") is None
    a = nonsense.H.House(server=False, knob="AUTO", people=2); door = link.Door(G.Gate(), G.WORDS); seen = []
    for i in range(1200):
        a.knob = "HOME" if 400 <= i < 800 else "AUTO"; w = door.heard(a.now, link.pack({"server_ask": "SAVER"}) if i == 100 else b"", a.knob)
        if w: a.bus.put(a.now, w)
        a.step(5); seen.append(a.bus.d["mode"][0])
    assert seen[350] == "SAVER" and seen[700] == "HOME" and seen[-1] == "HOME"


# --- what to do now
def test_advice_in_deep_frost_and_wind():
    for h in (2, 12, 21, 23): x = T.todo({"t_out": -25}, 0, 0, h); assert x[0]["card"] == T.COLD and x[0]["level"] == T.SOON and "Leave now" in x[0]["do"]
    assert T.todo({"t_out": T.LIMITS["both_c"] + 2, "shore_ok": True}, 0, 0, 22)[0]["level"] == T.HINT; assert T.todo({"t_out": -1, "shore_ok": False}, 0, 0, 22)[0]["card"] == T.COLD and "Nobody sleeps" in T.rule("backup heater on: main")[1]
    assert T.todo({"t_out": -25, "alarms": ["NO HEAT: someone must come."]}, 0, 0, 3)[0]["level"] == T.DANGER; assert T.todo({"wind": 16}, 0, 0)[0]["card"] == T.STORM and T.todo({"wind": 23}, 0, 0)[0]["level"] == T.DANGER
    assert "bed window" in T.rule("stale air: open a window")[1] and "water specialist" in T.rule("ultraviolet light has failed")[1]


def test_danger_first_and_fire_before_all():
    x = T.todo({"alarms": ["top up the garden water", "leak: kitchen"], "emergency": ["smoke"], "level_fresh": 20}, 0, 0); assert x[0]["card"] == T.FIRE and [i["level"] for i in x] == sorted((i["level"] for i in x), reverse=True)
    many = T.todo({"alarms": [f"level unknown {i}" for i in range(30)]}, 0, 0); assert len(many) == 9 and "22 more" in many[-1]["title"]


# --- backup
@pytest.fixture
def home(tmp_path):
    h = tmp_path / "home"; (h / "ha/.storage").mkdir(parents=True); (h / "ha/.storage/auth").write_text("accounts"); (h / "ha/x.log").write_text("no"); d = sqlite3.connect(h / K.DB); d.execute("pragma journal_mode=wal"); d.execute("create table states(x)"); d.executemany("insert into states values(?)", [(i,) for i in range(5000)]); d.commit(); k = tmp_path / "key"; k.write_text("correct horse battery staple"); yield h, tmp_path / "b", k, d; d.close()


def test_backup_and_restore(home, tmp_path):
    h, b, k, _ = home; f = K.make(h, b, k); out = tmp_path / "new"; out.mkdir(); lst = K.unpack(f, K.secret_of(k), out); assert (out / "ha/.storage/auth").read_text() == "accounts" and not any(n.endswith(".log") for n in lst); d = sqlite3.connect(out / K.DB); assert d.execute("select count(*) from states").fetchone()[0] == 5000; d.close(); assert b"accounts" not in f.read_bytes()


def test_backup_damaged_cut_or_wrong_password(home, tmp_path):
    h, b, k, _ = home; f = K.make(h, b, k); x = f.read_bytes(); r = random.Random(2); w = tmp_path / "w"
    for i, y in enumerate([x[:-1], x[:len(x) // 2], x + b"0", b"", *(x[:j] + bytes([x[j] ^ 4]) + x[j + 1:] for j in r.sample(range(len(x)), 12))]):
        w.write_bytes(y); e = tmp_path / f"e{i}"; e.mkdir()
        with pytest.raises(ValueError): K.unpack(w, K.secret_of(k), e)
    e = tmp_path / "e"; e.mkdir()
    with pytest.raises(ValueError): K.unpack(f, b"another password of some length", e)


def test_which_backups_stay():
    t0 = time.mktime((2026, 1, 1, 3, 20, 0, 0, 0, -1)); s = [time.strftime("%Y%m%d-%H%M%S", time.localtime(t0 + i * 86400)) for i in range(500)]; k = K.keep(None, s); assert len(k) <= 24 and set(s[-7:]) <= k


def test_the_backup_for_the_way_back_stays(tmp_path):
    for i in range(1, 29): (tmp_path / f"house-202601{i:02d}-032000.bak").write_text("x")
    keep = "house-20260102-032000.bak"; K.tidy(tmp_path, keep); assert (tmp_path / keep).exists() and not (tmp_path / "house-20260103-032000.bak").exists()


def test_missing_stick_does_not_spoil_a_backup(home, tmp_path, capsys):
    h, b, k, _ = home; f = K.make(h, b, k, tmp_path / "stick"); assert f.exists() and "NOT on the stick" in capsys.readouterr().out and (tmp_path / "last-good").stat().st_mode & 0o004


# --- the helper for updates, with stand-ins for podman and systemd that behave as told
@pytest.mark.skipif(sys.platform != "linux" or os.geteuid() != 0 or not shutil.which("openssl"), reason="needs Linux, root and openssl")
@pytest.mark.parametrize("new_works", [True, False, "a short rest during the trial"])
def test_update_and_the_way_back(tmp_path, new_works):
    r = tmp_path / "r"; b = r / "bin"; b.mkdir(parents=True); (r / "opt/th01/server").mkdir(parents=True); (r / "etc/th01").mkdir(parents=True); (r / "var/lib/th01").mkdir(parents=True); (r / "srv/th01/home/ha/.storage").mkdir(parents=True); (r / "srv/th01/home/broker").mkdir(); (r / "srv/th01/home/secrets").mkdir(); (r / "srv/th01/home/secrets/broker-gateway.pw").write_text("x")
    for n in ("backup.py",): shutil.copy(S / n, r / "opt/th01/server" / n)
    (r / "etc/th01/backup.key").write_text("a long password for tests"); data = r / "srv/th01/home/ha/.storage/data"; data.write_text("old data"); tags = r / "tags"; tags.write_text("localhost/th01-ha:now old\n"); alive = r / "var/lib/th01/ha-alive"
    prog = {"podman": f"""case "$1" in pull) ;; tag) v=$(grep "^$2 " {tags} | tail -1 | cut -d' ' -f2); [ -n "$v" ] || v=new; grep -v "^$3 " {tags} > {tags}.n || true; echo "$3 $v" >> {tags}.n; mv {tags}.n {tags};; image) grep -q "^$3 " {tags};; esac""",
        "systemctl": f"""case "$*" in "start th01-backup.service") exec {sys.executable} -B {r}/opt/th01/server/backup.py make {r}/srv/th01/home {r}/srv/th01/backup {r}/etc/th01/backup.key;; restart*th01-ha*|start*th01-ha*) v=$(grep "^localhost/th01-ha:now " {tags} | cut -d' ' -f2); if [ "$v" = old ] || [ {int(new_works is True)} = 1 ]; then [ "$v" = old ] || echo "new data" > {data}; (for i in 1 2 3 4 5 6; do touch {alive}; sleep 1.1; done) >/dev/null 2>&1 & else echo "spoiled" > {data}; if [ {int(new_works not in (True, False))} = 1 ]; then mkdir -p {r}/run/th01-bridge; touch {r}/run/th01-bridge/rest; (sleep 1; rm {r}/run/th01-bridge/rest) >/dev/null 2>&1 & fi; fi;; esac""", "chown": ":"}
    for n, t in prog.items(): (b / n).write_text("#!/bin/sh\n" + t + "\n"); (b / n).chmod(0o755)
    env = {**os.environ, "PATH": f"{b}:{os.environ['PATH']}", "TH01_ROOT": str(r), "TH01_STEP": ".1"}; helper = S / "system/th01-server"; x = subprocess.run(["sh", str(helper), "update", "2027.1.0"], capture_output=True, text=True, env=env, timeout=60); now = tags.read_text()
    if new_works not in (True, False): assert x.returncode == 1 and "in the middle of the trial" in x.stderr and "th01-ha:now new" in now and not (r / "run/th01-bridge/rest").exists(), x.stderr; return      # the rest stopped it, so the trial says nothing about the new program
    if new_works:
        assert x.returncode == 0 and "runs" in x.stdout and data.read_text() == "new data\n" and "th01-ha:now new" in now, x.stderr
        x = subprocess.run(["sh", str(helper), "back"], capture_output=True, text=True, env=env, timeout=60); assert x.returncode == 0, x.stderr
    else: assert x.returncode == 1 and "going back" in x.stderr, x.stderr
    assert data.read_text() == "old data" and "th01-ha:now old" in tags.read_text() and "the old one runs again" in x.stdout


@pytest.mark.skipif(sys.platform != "linux" or not shutil.which("openssl"), reason="needs openssl")
def test_certificate_is_made_once_and_again_for_a_new_address(tmp_path):
    env = {**os.environ, "TH01_ROOT": str(tmp_path)}; go = lambda: subprocess.run(["sh", str(S / "system/th01-server"), "cert"], capture_output=True, text=True, env=env, check=True).stdout.strip(); assert [go(), go()] == ["new", ""]; ca = (tmp_path / "srv/th01/home/ha/tls/ca.crt").read_bytes(); (tmp_path / "etc/th01").mkdir(parents=True); (tmp_path / "etc/th01/address").write_text("10.41.40.3"); assert go() == "new" and go() == "" and (tmp_path / "srv/th01/home/ha/tls/ca.crt").read_bytes() == ca


# --- the big run is not older than the files
@pytest.mark.parametrize("name", ["results.json", "nonsense.json"])
def test_last_big_run_passed(name): assert json.loads((ROOT / "sim/server" / name).read_text(encoding="utf-8"))["verdict"] == "pass"


def test_big_run_belongs_to_these_files():
    assert json.loads((ROOT / "sim/server/results.json").read_text(encoding="utf-8"))["files tested"] == nonsense.stamp()


def test_a_little_carbon_monoxide_and_untreated_water_reach_the_phones():
    import bridge as B
    said = lambda a: B.news({"alarms": []}, {"alarms": [a]})
    assert said("carbon monoxide at 9 ppm or more: go outside, find out why") == ["emergency"] and said("carbon monoxide meter dead: replace it, nobody sleeps here without it") == []
    assert said("the house valve of the water stands open: taps shut, use the canister. Untreated water may have passed. No tap until the water reset, then run each tap for a minute") == ["water"]


def test_advice_about_dirty_water_follows_the_pages():
    """Handbook: the dosing can's water has no allowed way out (page 17), dirty tanks and hoses only with the shore plug out (page 15), no garden loop is filled (page 9), no shower (card 14)."""
    for words, _, do, card in T.RULES:
        if re.search(r"(?i)\b(empty|shut) (the|this)( \w+)? (tank|dirty tank|hose)|only then (a knob|drain)|drain (it|them)", do): assert "plug out" in do, (words, do)
        if "empty the" in do and "tank" in do or "this tank" in do: assert "cord in again" in do or "Look" in do, (words, do)
        if "dosing can" in words.lower() or "dosing machine has been" in words: assert "achine off" in do and "gloves" in do and "soda" not in do and "est it" not in do and card == "17-rejected-food-can", (words, do)
        assert "shower" not in do.lower() and "Fill the garden" not in do and len(do) <= 200, (words, do)
        if "acid bottle" in do or "plug out" in do and "DRINKING TANK" not in words and "freezing and" not in words:
            for live, go in ((True, False), (False, True)): assert not re.search("plug out|acid bottle|achine off", T.hold_back(do, live, go, T.SOON, words)), (words, do)
    src = (T.ROOT if hasattr(T, "ROOT") else Path(T.__file__).parents[2]) / "software/control/logic.py"; plug = re.search(r'^PLUG_OUT = "([^"]+)"', src.read_text(encoding="utf-8"), re.M)[1]
    full = "THE DOSING CAN IS FULL AND MAY HOLD ACID: look from the door. Floor or drain wet: everybody out of the house. Dry: machine off, acid bottle out, and the can stays shut"
    for a in ("the dosing can is nearly full: machine off, acid bottle out, and the can stays shut until its water has a way out of its own. Feeding waits", full, "waste tank 80% full: empty it, the toilet cannot be stopped. " + plug, "tanks close to freezing: drain them. " + plug):
        [x] = [x for x in T.todo({"alarms": [a], "level_waste": 10, "level_fresh": 90, "t_out": 15}, 0, 0, 12) if x["level"] == T.SOON]; assert not re.search("empty|drain|test it", x["title"].lower()) and "soda" not in json.dumps(x), x
    assert "card 14" in T.hold_back(T.rule(full)[1], True, False, T.SOON, full)      # beside a live frame the look for acid stays


def test_out_of_use_rear_steps_get_no_visitors():
    a = "ICE CAN FORM AT THE REAR STEPS within hours, the low tray is cold: look at the rear steps now and grit them"
    for v in ({}, {"emergency": ["smoke"]}): x = " ".join(x["title"] + x["do"] for x in T.todo({"alarms": [a], "t_out": -2, "shore_ok": True, **v}, most=99)); assert "Keep off the rear steps" in x and "grit" not in x
