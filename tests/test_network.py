# SPDX-License-Identifier: GPL-3.0-or-later
"""Network plan, gateway limit and phone messages. The packets themselves are tried in sim/network/lab.py, which needs a Linux computer and root."""
import copy, hashlib, json, random, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]; NET = ROOT / "software/network"
sys.path.insert(0, str(NET))
import firewall as F, gate as G, messages as M  # noqa: E402
PLAN = F.load(); ZONES = list(PLAN["zones"])


# --- plan and rules
def test_rules_match_the_plan():
    assert not F.lint(PLAN); assert (NET / "router.nft").read_text(encoding="utf-8") == F.router(PLAN); assert (NET / "server.nft").read_text(encoding="utf-8") == F.server(PLAN)


@pytest.mark.parametrize("f,t,port", [("guest", "server", 443), ("home", "guest", 80), ("wan-sat", "server", 443), ("internet", "home", 22), ("tunnel", "home", 443), ("tunnel", "server", 22), ("server", "home", 445), ("things", "home", 80), ("home", "service", 22), ("things", "server", 22), ("home", "things", 554), ("tunnel", "server", 443)])
def test_a_forbidden_opening_is_refused(f, t, port):
    p = copy.deepcopy(PLAN); p["allow"].append({"from": f, "to": t, "tcp": port, "why": "x"}); assert F.lint(p)


@pytest.mark.parametrize("change", [lambda p: p["zones"]["things"].update(internet="any"), lambda p: p["zones"]["server"].update(internet="any"), lambda p: p["router"]["home"].update(tcp=[53, 22]), lambda p: p["router"]["guest"].update(udp=[67, 161]), lambda p: p["router"]["things"].update(udp=[53, 67]), lambda p: p["zones"]["tunnel"].update(internet="any"), lambda p: p["zones"]["service"].update(internet="web"), lambda p: p["allow"][0].pop("tcp"), lambda p: p["outside"].append("serv*"), lambda p: p["allow"][0].update(why='x"\n    accept\n#'), lambda p: p["zones"]["guest"].update(n=10), lambda p: p.update(v4="10.42.{n}.0/24"), lambda p: p["router"].update({"wan-sat": {"udp": [], "tcp": [22], "ping": False}})])
def test_a_plan_that_opens_the_router_or_lets_things_out_is_refused(change):
    p = copy.deepcopy(PLAN); change(p); assert F.lint(p)


def test_no_door_that_opens_itself():
    """No port forwarding, no UPnP, no connection helpers: each would open a door without anybody deciding it."""
    text = (F.router(PLAN) + F.server(PLAN)).lower(); assert not any(w in text for w in ("dnat", "redirect", "ct helper", "flowtable", "1900"))


@pytest.mark.parametrize("part", ["ipv4-reach", "ipv4-ports", "ipv6-reach", "ipv6-ports"])
def test_lab_results_belong_to_these_rules(part):
    r = json.loads((ROOT / f"sim/network/results-{part}.json").read_text()); assert r["verdict"] == "pass" and r["IPv6 tried"] is part.startswith("ipv6")
    for n, h in r["files tested"].items(): assert hashlib.sha256((NET / n).read_bytes()).hexdigest()[:16] == h, f"{n} changed since the lab ran"
    if "reach" in part: assert not r["both locks"]["wrong"] and len(r["planted holes"]) >= 8 and all(r["planted holes"].values())


# --- the one door to the controllers
def test_gate_passes_three_words_and_nothing_else():
    r = random.Random(1); keys = ["server_ask", "mode", "shed", "main_valve", "btn_alarm", "ready"]; words = [*G.WORDS, "AWAY", "TRAVEL", "EMERGENCY", "MAINT", "home", None, 1, ["HOME"], {"HOME": 1}, ""]
    for _ in range(20000):
        m = {r.choice(keys): r.choice(words) for _ in range(r.randint(0, 3))}; got = G.Gate()(0, m)
        assert got is None or (set(m) == {"server_ask"} and got == m["server_ask"] and got in ("HOME", "SAVER", "WINTER"))
    assert all(G.Gate()(0, m) is None for m in (None, "HOME", ["server_ask"], {}, {"server_ask": "HOME", "x": 1}))


def test_gate_is_slow_on_purpose():
    g = G.Gate(); r = random.Random(2); seen = [g(t, {"server_ask": r.choice(G.WORDS)}) for t in range(0, 86400, 5)]; n = sum(a != b for a, b in zip(seen, seen[1:])); assert n < G.PER_DAY and None not in seen
    g = G.Gate(); assert g(1000, {"server_ask": "HOME"}) == "HOME" and g(1010, {"server_ask": "SAVER"}) == "HOME" and g(1000 + G.GAP_S, {"server_ask": "SAVER"}) == "SAVER"
    g(5, {"server_ask": "HOME"}); assert g(5 + G.GAP_S, {"server_ask": "WINTER"}) == "WINTER", "a clock set back must not lock the gate"


def test_forecast_gets_through_as_numbers_that_grow_old():
    w = G.Weather(); assert w(0, {"forecast_low": 8}) and w(0, {"forecast_high": 21.5}) and w(0, {"forecast_gust": 3.6}); assert w.words(600) == {"forecast_low": 8, "forecast_high": 21.5, "forecast_gust": 3.6, "forecast_gust_age_s": 600}
    assert w.words(G.OLD_S + 1) == {"forecast_gust_age_s": G.OLD_S + 1}
    for m in (None, [], {}, {"forecast_low": 8, "forecast_high": 9}, {"forecast_low": True}, {"forecast_low": "8"}, {"forecast_low": float("nan")}, {"forecast_low": -61}, {"forecast_gust": -1}, {"forecast_gust_age_s": 0}, {"t_out": 5}, {"server_ask": "HOME"}): assert not G.Weather()(0, m), m
    w = G.Weather(); assert w(0, {"forecast_gust": 1e300}) and w.words(0)["forecast_gust"] == 90; assert not w(1, {"forecast_gust": -5}) and w.words(1) == {}      # nonsense does not leave the older, nicer number standing
    w = G.Weather(); w(0, {"forecast_low": 8}); assert w(1, {"forecast_low": None}) and w.words(1) == {}                        # taken back
    w = G.Weather(); w(10000, {"forecast_gust": 3}); assert w.words(500)["forecast_gust_age_s"] == 0 and w.words(500 + G.OLD_S + 1) == {"forecast_gust_age_s": G.OLD_S + 1}      # the clock was set back


# --- messages
def test_messages_wait_for_the_internet_and_go_out_in_order():
    b = M.Outbox(); b.put(0, "mode"); b.put(60, "leak"); b.put(120, "heat"); b.put(180, "leak"); sent = []
    assert not b.send(200, lambda lv, t: False) and len(b.box) == 3
    b = M.Outbox(json.loads(json.dumps(b.box)))                                    # the server restarted in between
    assert b.send(7200, lambda lv, t: sent.append((lv, t)) or True) and not b.box; assert [x[0] for x in sent] == [3, 2, 1] and "2 times" in sent[1][1] and "118 min ago" in sent[0][1]


def test_message_box_never_drops_danger_first():
    b = M.Outbox(); b.box = [{"key": "mode", "at": i, "last": i, "count": 1} for i in range(M.KEEP)]; b.put(1e6, "heat"); assert len(b.box) == M.KEEP and any(m["key"] == "heat" for m in b.box)


def test_no_free_text_can_leave_the_house():
    with pytest.raises(KeyError): M.Outbox().put(0, "we are at home, door code 1234")


def test_silence_is_the_alarm():
    assert M.beat(100, 95) == {"alive": True} and M.beat(100, 80) is None and M.beat(100, None) is None and M.beat(100, 200) is None
    assert not M.watcher(1000, 0) and M.watcher(1300, 0); assert not M.watcher(50000, 0, quiet_until=60000) and not M.watcher(60500, 0, quiet_until=60000) and M.watcher(61300, 0, quiet_until=60000)


# --- the page for far away
def test_far_away_can_look_and_nothing_else(tmp_path):
    import http.client, threading, look as L
    f = tmp_path / "state.json"; f.write_text(json.dumps({"at": 1000, "mode": "<b>HOME", "battery": 71, "names": "secret"})); srv = L.Few(("127.0.0.1", 0), L.handler(f, lambda: 1010)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    def ask(verb, path="/"): c = http.client.HTTPConnection("127.0.0.1", srv.server_port, timeout=5); c.request(verb, path, body=b"x=1" if verb != "GET" else None); r = c.getresponse(); return r.status, r.read().decode()
    code, text = ask("GET"); assert code == 200 and "&lt;b&gt;HOME" in text and "71" in text and "secret" not in text and "Last report" in text and "refresh" in text and "No fresh" not in text and "<form" not in text and "<script" not in text
    assert all(ask(v)[0] == 501 for v in ("POST", "PUT", "DELETE", "PATCH", "OPTIONS")) and ask("GET", "/state.json")[0] == 404 and ask("GET", "/../etc/passwd")[0] == 404
    assert "No fresh report" in L.page({"at": 1000, "mode": "HOME"}, 5000) and "No fresh report" in L.page({}, 5); assert "Anna" not in L.page({"at": 1000, "mode": {"who": "Anna"}}, 1010); f.write_text("{"); assert "No fresh report" in ask("GET")[1]; srv.shutdown()
