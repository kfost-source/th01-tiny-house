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
@pytest.mark.parametrize("new_works", [True, False])
def test_update_and_the_way_back(tmp_path, new_works):
    r = tmp_path / "r"; b = r / "bin"; b.mkdir(parents=True); (r / "opt/th01/server").mkdir(parents=True); (r / "etc/th01").mkdir(parents=True); (r / "var/lib/th01").mkdir(parents=True); (r / "srv/th01/home/ha/.storage").mkdir(parents=True); (r / "srv/th01/home/broker").mkdir(); (r / "srv/th01/home/secrets").mkdir(); (r / "srv/th01/home/secrets/broker-gateway.pw").write_text("x")
    for n in ("backup.py",): shutil.copy(S / n, r / "opt/th01/server" / n)
    (r / "etc/th01/backup.key").write_text("a long password for tests"); data = r / "srv/th01/home/ha/.storage/data"; data.write_text("old data"); tags = r / "tags"; tags.write_text("localhost/th01-ha:now old\n"); alive = r / "var/lib/th01/ha-alive"
    prog = {"podman": f"""case "$1" in pull) ;; tag) v=$(grep "^$2 " {tags} | tail -1 | cut -d' ' -f2); [ -n "$v" ] || v=new; grep -v "^$3 " {tags} > {tags}.n || true; echo "$3 $v" >> {tags}.n; mv {tags}.n {tags};; image) grep -q "^$3 " {tags};; esac""",
        "systemctl": f"""case "$*" in "start th01-backup.service") exec {sys.executable} -B {r}/opt/th01/server/backup.py make {r}/srv/th01/home {r}/srv/th01/backup {r}/etc/th01/backup.key;; restart*th01-ha*|start*th01-ha*) v=$(grep "^localhost/th01-ha:now " {tags} | cut -d' ' -f2); if [ "$v" = old ] || [ {int(new_works)} = 1 ]; then [ "$v" = old ] || echo "new data" > {data}; (for i in 1 2 3 4 5 6; do touch {alive}; sleep 1.1; done) >/dev/null 2>&1 & else echo "spoiled" > {data}; fi;; esac""", "chown": ":"}
    for n, t in prog.items(): (b / n).write_text("#!/bin/sh\n" + t + "\n"); (b / n).chmod(0o755)
    env = {**os.environ, "PATH": f"{b}:{os.environ['PATH']}", "TH01_ROOT": str(r), "TH01_STEP": ".1"}; helper = S / "system/th01-server"; x = subprocess.run(["sh", str(helper), "update", "2027.1.0"], capture_output=True, text=True, env=env, timeout=60); now = tags.read_text()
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
