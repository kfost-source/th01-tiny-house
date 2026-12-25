# SPDX-License-Identifier: GPL-3.0-or-later
"""VT-18, the network half: the house network in small, inside one Linux computer. Needs root, nftables, iproute2, wireguard-go, nmap, mosquitto.
Every machine is a network namespace, the wires are virtual, the packets and the firewall are the real Linux ones. Nothing leaves this computer:
the namespaces have no way out. `lab.py reach` tries who reaches whom, `lab.py ports` scans all 65,535 TCP ports; without a word it does both.
Pass limit, written before the run: what is reached equals what plan.yaml allows, on every pair, port and address tried. One extra opening is a fail."""
import hashlib, json, os, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; NET = ROOT / "software/network"
sys.path[:0] = [str(NET), str(HERE)]
import firewall as F, agent as A  # noqa: E402
SLOW = float(os.environ.get("LAB_SLOW", 1))                   # vm.sh sets 8: an emulated computer needs more patience
PLAN = F.load(); PRE = "t1-"; procs = []; TMP = Path(tempfile.mkdtemp(prefix="th01-lab-"))
V6 = "2001:db8:41:{n:x}::"                                     # documentation range, stands in for what the provider hands out
ZONE = {z: v["n"] for z, v in PLAN["zones"].items()}
HOST = {"home1": ("home", 11), "home2": ("home", 12), "guest1": ("guest", 11), "guest2": ("guest", 12), "camera": ("things", 11), "server": ("server", 2), "service": ("service", 11), "away": ("tunnel", 2)}
NETSIDE = {"wan-sat": ("100.64.7", "2001:db8:a::"), "wan-cell": ("100.65.7", "2001:db8:b::")}
PUBLIC = ("203.0.113.10", "2001:db8:ffff::10"); AWAY = "198.51.100.7"


def four(cmd):
    """On a kernel without IPv6 the lab still runs, without the IPv6 half, and says so in the results."""
    keep = [c for c in re.split(r"; ?| && ", cmd) if not re.search(r"ipv6|ip -6|2001:db8", c)]
    return "; ".join(keep) or "true"


def sh(cmd, ns=None, check=True, **k):
    if isinstance(cmd, str) and not A.HAS6: cmd = four(cmd)
    r = subprocess.run((["ip", "netns", "exec", PRE + ns] if ns else []) + (cmd if isinstance(cmd, list) else ["sh", "-ec" if check else "-c", cmd]), capture_output=True, text=True, **k)
    if check and r.returncode: raise RuntimeError(f"{ns}: {cmd}\n{r.stdout}{r.stderr}")
    return r.stdout + (r.stderr if not check else "")


def spawn(cmd, ns, ready=None):
    p = subprocess.Popen(["ip", "netns", "exec", PRE + ns, *cmd], stdout=subprocess.PIPE if ready else subprocess.DEVNULL, stderr=subprocess.DEVNULL, text=True, env={**os.environ, "WG_PROCESS_FOREGROUND": "1", "LOG_LEVEL": "silent"}); procs.append(p)
    if ready: assert ready in p.stdout.readline()
    return p


def down():
    for p in procs: p.kill()
    procs.clear()
    for n in re.findall(rf"^{PRE}\S+", sh("ip netns list", check=False), re.M): sh(f"ip netns del {n}", check=False)


def addr(h): z, i = HOST[h]; return f"10.41.{ZONE[z]}.{i}", V6.format(n=ZONE[z]) + str(i)


def up():
    down(); names = ["router", "internet", "far", *(h for h in HOST if h != "away"), "cell"]
    for n in names: sh(f"ip netns add {PRE}{n}"); sh("ip link set lo up; sysctl -qw net.ipv6.conf.all.accept_dad=0; sysctl -qw net.ipv6.conf.default.accept_dad=0", n)
    wire = lambda a, ia, b, ib: sh(f"ip link add {ia} netns {PRE}{a} type veth peer name {ib} netns {PRE}{b}")
    for z in ZONE:                                             # each zone is one bridge in the router, as a cable port or a Wi-Fi name would be
        if z != "tunnel": sh(f"ip link add {z} type bridge && ip addr add 10.41.{ZONE[z]}.1/24 dev {z} && ip addr add {V6.format(n=ZONE[z])}1/64 dev {z} && ip link set {z} up", "router")
    for h, (z, i) in HOST.items():
        if z == "tunnel": continue
        a4, a6 = addr(h); wire("router", f"p-{h}", h, "eth0"); sh(f"ip link set p-{h} master {z} up" + ("; bridge link set dev p-%s isolated on" % h if z == "guest" else ""), "router")
        sh(f"ip addr add {a4}/24 dev eth0; ip addr add {a6}/64 dev eth0; ip link set eth0 up; ip route add default via 10.41.{ZONE[z]}.1; ip -6 route add default via {V6.format(n=ZONE[z])}1", h)
    for w, (p4, p6) in NETSIDE.items():
        far = w if w == "wan-sat" else "cable"; wire("router", w, "internet", far)
        if w == "wan-cell":                                    # one more customer on the phone network, who sends straight to our inside addresses
            wire("internet", "p-cell", "cell", "eth0"); sh("ip link add wan-cell type bridge; ip link set cable master wan-cell up; ip link set p-cell master wan-cell up; sysctl -qw net.bridge.bridge-nf-call-iptables=0; sysctl -qw net.bridge.bridge-nf-call-ip6tables=0", "internet")
            sh(f"ip addr add {p4}.66/24 dev eth0; ip addr add {p6}66/64 dev eth0; ip link set eth0 up; ip route add default via {p4}.2; ip -6 route add default via {p6}2", "cell")
        sh(f"ip addr add {p4}.2/24 dev {w}; ip addr add {p6}2/64 dev {w}; ip link set {w} up", "router"); sh(f"ip addr add {p4}.1/24 dev {w}; ip addr add {p6}1/64 dev {w}; ip link set {w} up", "internet")
    sh("sysctl -qw net.bridge.bridge-nf-call-iptables=0; sysctl -qw net.bridge.bridge-nf-call-ip6tables=0", "router", check=False)      # machines on one switch talk without the router, as in life
    sh("ip route add default via 100.64.7.1 metric 10; ip route add default via 100.65.7.1 metric 20; ip -6 route add default via 2001:db8:a::1 metric 10; ip -6 route add default via 2001:db8:b::1 metric 20", "router")
    # the internet, and an attacker beside us on the provider's own network who knows our inside addresses and sends to them directly
    sh(f"ip addr add {PUBLIC[0]}/32 dev lo; ip addr add {PUBLIC[1]}/128 dev lo; ip route add 10.41.0.0/16 via 100.64.7.2; ip -6 route add 2001:db8:41::/48 via 2001:db8:a::2; sysctl -qw net.ipv4.ip_forward=1; sysctl -qw net.ipv6.conf.all.forwarding=1", "internet")
    wire("internet", "far0", "far", "eth0"); sh("ip addr add 198.51.100.1/24 dev far0; ip link set far0 up", "internet"); sh(f"ip addr add {AWAY}/24 dev eth0; ip link set eth0 up; ip route add default via 198.51.100.1", "far")
    # the tunnel: the phone far away. The router calls out and keeps the line open, so no port is open to the outside
    keys = {k: sh("wg genkey").strip() for k in ("router", "far")}; pub = {k: sh(["wg", "pubkey"], input=v).strip() for k, v in keys.items()}
    for n, dev in (("router", "tunnel"), ("far", "phone0")): (TMP / n).write_text(keys[n]); spawn(["wireguard-go", "-f", dev], n)
    time.sleep(1.5)
    sh(f"wg set tunnel private-key {TMP}/router peer {pub['far']} allowed-ips 10.41.50.2/32 endpoint {AWAY}:51821 persistent-keepalive 1; ip addr add 10.41.50.1/24 dev tunnel; ip link set tunnel up", "router")
    sh(f"wg set phone0 private-key {TMP}/far listen-port 51821 peer {pub['router']} allowed-ips 0.0.0.0/0; ip addr add 10.41.50.2/24 dev phone0; ip link set phone0 up; ip route add 10.41.0.0/16 dev phone0", "far")
    for _ in range(80):                                        # wait for the first handshake
        if sh("wg show tunnel latest-handshakes", "router").split()[-1] != "0": break
        time.sleep(.2)
    else: raise RuntimeError("the tunnel did not come up")
    for h in ("router", "internet", *HOST):
        if h != "away": spawn([sys.executable, str(HERE / "agent.py"), "serve", h], h, "ready")
    spawn([sys.executable, str(HERE / "agent.py"), "serve", "far", ""], "far", "ready")


def rules(router=None, server=None):
    """Load rules, or None for no rules at all, which is what a router with an empty configuration does."""
    for ns, text in (("router", router), ("server", server)):
        sh("nft flush ruleset", ns); f = TMP / f"{ns}.nft"; f.write_text(text or "")
        if ns == "router": print("   ", (sh([str(NET / "start.sh"), str(f)], ns, check=False).strip() if text else sh("sysctl -qw net.ipv4.ip_forward=1; sysctl -qw net.ipv6.conf.all.forwarding=1", ns) or "no rules, all passed on"))
        elif text: sh(["nft", "-f", str(f)], ns)
    sh("conntrack -F", "router", check=False); time.sleep(1.5 + SLOW / 4)      # the router's next keepalive opens the tunnel again


def probe(origin, targets, wait=.6): return json.loads(sh([sys.executable, str(HERE / "agent.py"), "probe", str(wait * SLOW)], origin, input=json.dumps(targets)))


ORIGINS = {"home1": "home", "guest1": "guest", "camera": "things", "server": "server", "service": "service", "far": "tunnel", "internet": "outside", "cell": "outside"}


def targets(origin):
    """Every address of every machine, the router's address in every zone and on both outside lines included."""
    t = [(h, ip) for h in HOST if h not in (origin, "away") for ip in addr(h)] + [("router", ip) for z in ZONE if z != "tunnel" for ip in (f"10.41.{ZONE[z]}.1", V6.format(n=ZONE[z]) + "1")]
    t += [("router", ip) for p4, p6 in NETSIDE.values() for ip in (p4 + ".2", p6 + "2")]
    if origin not in ("internet", "far", "cell"): t += [("internet", ip) for ip in PUBLIC]
    if origin == "far": t = [x for x in t if ":" not in x[1] and x[1].startswith("10.41.")] + [("router", "10.41.50.1")]      # through the tunnel; from outside it the phone is just another stranger, see `internet`
    return [(h, proto, ip, port) for h, ip in t if A.HAS6 or ":" not in ip for proto, ps in (("tcp", A.TCP), ("udp", A.UDP)) for port in ps]


def expected(origin, host, proto, ip, port, second_lock):
    z = ORIGINS[origin]
    if z == "outside": return False
    v = PLAN["zones"][z]
    if origin == host: return True
    if host == "router":
        if not ip.startswith(("10.41.", "2001:db8:41:")): return z != "tunnel" and port in PLAN["router"][z][proto]       # its outside address, asked from inside, is still the router itself
        return port in PLAN["router"][z][proto]
    if host == "internet": ok = v["internet"] == "any" or (v["internet"] == "web" and proto == "tcp" and port == 443)
    elif HOST[host][0] == z: ok = z != "guest"                 # same network, except that visitors are kept apart
    else: ok = proto == "tcp" and any(a["from"] == z and a["to"] == HOST[host][0] and a["tcp"] == port for a in PLAN["allow"])
    if ok and second_lock and ":" in ip and ("server" in (origin, host)) and host != "internet": ok = False                # the server speaks IPv4 only inside the house
    if ok and second_lock and origin == "server" and host == "router": ok = ip == "10.41.40.1"
    return ok


def matrix(second_lock=True, only=None):
    wrong, tried, reached = [], 0, 0
    todo = {o: targets(o) for o in only or ORIGINS}
    with ThreadPoolExecutor(8) as ex: answers = dict(zip(todo, ex.map(lambda o: probe(o, [x[1:] for x in todo[o]]), todo)))
    for o, t in todo.items():
        want = [expected(o, h, proto, ip, port, second_lock) and not (second_lock and o == "server" and h == "router" and ip != "10.41.40.1") for h, proto, ip, port in t]
        again = [i for i, (w, got) in enumerate(zip(want, answers[o])) if w and not got]              # a door that should be open may be asked twice, all of them in one go; one that should be shut and is open never gets a second chance
        for i, got in zip(again, probe(o, [t[i][1:] for i in again], 1.5) if again else []): answers[o][i] = got
        for x, w, got in zip(t, want, answers[o]):
            tried += 1; reached += got
            if got != w: wrong.append((o, *x, "OPEN" if got else "shut"))
    return {"tried": tried, "reached": reached, "wrong": wrong}


def full_scan():
    """All 65,535 TCP ports. nmap calls a port filtered when nothing comes back; open and closed both mean that the packet arrived."""
    srv, cam, h1 = addr("server"), addr("camera"), addr("home1"); out = {}
    jobs = [("guest1", srv[0]), ("guest1", srv[1]), ("guest1", "10.41.20.1"), ("guest1", "10.41.40.1"), ("guest1", V6.format(n=20) + "1"), ("guest1", cam[0]), ("guest1", h1[0]), ("guest1", addr("guest2")[0]), ("camera", srv[0]), ("camera", PUBLIC[0]), ("server", h1[0]), ("far", srv[0]), ("far", h1[0]),
            ("internet", "100.64.7.2"), ("internet", "100.65.7.2"), ("internet", "2001:db8:a::2"), ("internet", srv[1]), ("internet", h1[1]), ("internet", srv[0]), ("cell", "100.65.7.2"), ("cell", srv[0]), ("cell", srv[1]), ("home1", addr("home2")[0]), ("home1", addr("home2")[1])]; jobs = [j for j in jobs if A.HAS6 or ":" not in j[1]]
    if A.HAS6 and SLOW > 1: jobs = [j for j in jobs if ":" in j[1]]                             # the IPv4 half is done faster on the computer itself
    def scan(job):
        o, ip = job; text = sh(["nmap", *(["-6"] if ":" in ip else []), "-sS", "-Pn", "-n", "-p-", "--min-rate", str(int(4000 / SLOW)), "--max-rate", str(int(8000 / SLOW)), "--max-retries", "2", "-oG", "-", ip], o)
        assert "Status: Up" in text or "(0 hosts up)" in text, (o, ip, text)                    # no hosts up: not even an answer to "who has this address", so nothing is reached
        return f"{o} to {ip}", sorted(int(n) for n in re.findall(r"(\d+)/(?:open|closed)/", text)) + (["and it refused the rest"] if re.search(r"Ignored State: closed", text) else [])
    with ThreadPoolExecutor(8 if SLOW == 1 else 2) as ex: out.update(ex.map(scan, jobs))
    return out


def borrowed():
    """A visitor pretends to be a phone of the house: raw packets with a home address as sender. Count what gets to the server."""
    sh("nft add table inet seen; nft 'add chain inet seen c { type filter hook prerouting priority -350; }'; nft add rule inet seen c ip saddr 10.41.10.0/24 counter", "server")
    code = ("import socket,struct\ns=socket.socket(socket.AF_INET,socket.SOCK_RAW,socket.IPPROTO_RAW)\na,b=map(socket.inet_aton,('10.41.10.11','10.41.40.2'))\nfor i in range(50):\n"
            " t=struct.pack('!HHIIBBHHH',40000+i,443,1,0,80,2,9999,0,0); ps=a+b+struct.pack('!BBH',0,6,20)+t; c=sum(struct.unpack('!%dH'%(len(ps)//2),ps)); c=(c>>16)+(c&65535); c=~(c+(c>>16))&65535\n"
            " t=t[:16]+struct.pack('!H',c)+t[18:]; s.sendto(struct.pack('!BBHHHBBH4s4s',69,0,40,i,0,64,6,0,a,b)+t,('10.41.40.2',0))")
    n = lambda: int(re.search(r"packets (\d+)", sh("nft list table inet seen", "server"))[1])
    sh([sys.executable, "-c", code], "guest1"); time.sleep(.3); bad = n(); sh([sys.executable, "-c", code], "home1"); time.sleep(.3); good = n() - bad; sh("nft delete table inet seen", "server")
    return {"from the visitor": bad, "same packets from a real phone, as a control": good}


def broker():
    """The real Mosquitto broker with the real access list, called from the things network over TLS and from the server itself."""
    d = TMP / "broker"; d.mkdir(exist_ok=True); users = ("gateway", "app", "screen", "sensor1", "sensor2")
    for n in ("broker.conf", "broker.acl"): (d / n).write_text((NET / n).read_text())
    sh(f"openssl req -x509 -newkey rsa:2048 -nodes -days 2 -subj /CN=10.41.40.2 -addext subjectAltName=IP:10.41.40.2 -keyout {d}/broker.key -out {d}/broker.crt; touch {d}/broker.passwd; chmod 700 {d}/broker.passwd; " + "; ".join(f"mosquitto_passwd -b {d}/broker.passwd {u} pw-{u}" for u in users) + f"; chown -R mosquitto {d}; chmod 755 {TMP} {d}")
    sh("pkill -f 'agent.py serve server'", check=False); time.sleep(.3); spawn([sys.executable, str(HERE / "agent.py"), "serve", "server", "1883,8883"], "server", "ready")
    p = subprocess.Popen(["ip", "netns", "exec", PRE + "server", "mosquitto", "-c", "broker.conf"], cwd=d, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); procs.append(p); time.sleep(1)
    def say(user, topic, inside, pw=None, tls=True):
        """True when a listener who may hear everything of that kind really hears it."""
        ear = "app" if not topic.startswith("ask/mode") else "gateway"
        hear = subprocess.Popen(["ip", "netns", "exec", PRE + "server", "mosquitto_sub", "-h", "127.0.0.1", "-u", ear, "-P", f"pw-{ear}", "-t", topic, "-C", "1", "-W", "2"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True); time.sleep(.4)
        where = ["-h", "127.0.0.1"] if inside else ["-h", "10.41.40.2", "-p", "8883", *(["--cafile", f"{d}/broker.crt"] if tls else [])]
        sh(["mosquitto_pub", *where, *(["-u", user, "-P", pw or f"pw-{user}"] if user else []), "-t", topic, "-m", "AWAY"], "server" if inside else "camera", check=False, timeout=5)
        return "AWAY" in hear.communicate()[0]
    cases = [("gateway program reports a leak", ("gateway", "th01/water/zone2/leak", True), True), ("automation asks for a mode", ("app", "ask/mode", True), True), ("sensor writes under its own name", ("sensor1", "things/sensor1/temp", False), True),
             ("sensor asks for a mode", ("sensor1", "ask/mode", False), False), ("sensor fakes a leak report", ("sensor1", "th01/water/zone2/leak", False), False), ("sensor writes as another sensor", ("sensor1", "things/sensor2/temp", False), False),
             ("wall screen asks for a mode", ("screen", "ask/mode", False), False), ("automation fakes a report", ("app", "th01/water/zone2/leak", True), False), ("gateway program asks for a mode", ("gateway", "ask/mode", True), False),
             ("no name", (None, "things/sensor1/temp", False), False), ("wrong password", ("sensor1", "things/sensor1/temp", False, "guess"), False), ("not encrypted", ("sensor1", "things/sensor1/temp", False, None, False), False)]
    return {name: {"passed": say(*a), "should": want} for name, a, want in cases}


SEEN = {"guests may open the screens": ("guest1", "server", "OPEN"), "forward lets everything by": ("home1", "server", "shut"), "IPv6 forgotten": ("internet", "home1", "OPEN"), "cameras may call home": ("camera", "internet", "OPEN"), "router set up from the phone network": ("internet", "router", "OPEN"),
        "tunnel reaches the phones at home": ("far", "home1", "OPEN"), "phone network into the house": ("cell", "home1", "OPEN"), "a UDP hole": ("guest1", "server", "OPEN"), "answers stop coming back": ("home1", "server", "shut")}      # who must be seen to reach whom. The second one is refused by start.sh, so all stays shut
FAULTS = {      # planted holes: the tests are worth nothing unless each one is noticed
    "guests may open the screens": lambda t: t.replace('iifname "home" oifname "server"', 'iifname { "home", "guest" } oifname "server"'),
    "forward lets everything by": lambda t: t.replace("hook forward priority filter; policy drop", "hook forward priority filter; policy accept"),
    "IPv6 forgotten": lambda t: t.replace("    ct state invalid drop\n    ct state established,related accept\n    iifname \"home\" oifname", "    meta nfproto ipv6 accept\n    ct state established,related accept\n    iifname \"home\" oifname"),
    "cameras may call home": lambda t: t.replace('iifname "guest" oifname {', 'iifname { "guest", "things" } oifname {'),
    "router set up from the phone network": lambda t: t.replace('iifname "service" tcp dport { 22', 'iifname { "service", "wan-cell" } tcp dport { 22'),
    "tunnel reaches the phones at home": lambda t: t.replace('iifname "tunnel" oifname "server" tcp dport 8080', 'iifname "tunnel" tcp dport 8080'),
    "phone network into the house": lambda t: t.replace('iifname { "wan-sat", "wan-cell" } ip daddr 10.41', 'iifname "wan-sat" ip daddr 10.41').replace('    iifname "home" oifname "server"', '    iifname "wan-cell" oifname "home" accept\n    iifname "home" oifname "server"'),
    "a UDP hole": lambda t: t.replace("  chain nat", "  chain nat", 1).replace('    iifname "home" oifname "server"', '    iifname "guest" udp dport 47808 accept\n    iifname "home" oifname "server"'),
    "answers stop coming back": lambda t: t.replace("    ct state established,related accept\n    iifname \"home\" oifname", "    iifname \"home\" oifname"),
}


def lost():
    """Both outside lines cut. The house network must not notice."""
    ask = lambda o, *t: probe(o, list(t)); screens, names, sensor, net = ("tcp", "10.41.40.2", 443), ("udp", "10.41.10.1", 53), ("tcp", "10.41.40.2", 8883), ("tcp", PUBLIC[0], 443)
    see = lambda: {"screens from a phone": ask("home1", screens)[0], "names at home": ask("home1", names)[0], "sensor to broker": ask("camera", sensor)[0], "camera picture": ask("server", ("tcp", "10.41.30.11", 554))[0], "internet": ask("home1", net)[0], "visitor reaches the screens": ask("guest1", screens)[0], "phone far away sees its page": ask("far", ("tcp", "10.41.40.2", 8080))[0]}
    r = {"both lines up": see()}; sh("ip link set wan-sat down", "internet"); sh("ip route del default via 100.64.7.1; conntrack -F", "router", check=False); time.sleep(2); r["satellite lost, phone network carries on"] = see()
    sh("ip link set wan-cell down", "internet"); time.sleep(.5); r["both lost"] = see()
    sh("ip link set wan-cell up; ip link set wan-sat up", "internet"); return r


def held(new):
    """A visitor holds a connection to the router's own set-up port, opened under careless rules. Does it still carry anything after the new rules are in?"""
    ear = subprocess.Popen(["ip", "netns", "exec", PRE + "router", sys.executable, "-c", "import socket\ns=socket.create_server(('10.41.20.1',2222)); print('ready',flush=True); c,_=s.accept()\nwhile True: c.sendall(c.recv(9))"], stdout=subprocess.PIPE, text=True); procs.append(ear); assert "ready" in ear.stdout.readline()
    say = subprocess.Popen(["ip", "netns", "exec", PRE + "guest1", sys.executable, "-c", f"import socket,sys\ns=socket.create_connection(('10.41.20.1',2222)); s.settimeout({2 * SLOW})\nfor l in sys.stdin:\n s.sendall(b'x')\n try: print(bool(s.recv(9)),flush=True)\n except OSError: print(False,flush=True)"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True); procs.append(say)
    def ask(): say.stdin.write("\n"); say.stdin.flush(); return "True" in say.stdout.readline()
    before = ask(); said = sh([str(NET / "start.sh"), str(new)], "router", check=False); assert "in force" in said, said; return {"before": before, "after": ask()}


def stamp():
    """Which rules these results belong to. tests/test_network.py refuses results of older rules."""
    return {n: hashlib.sha256((NET / n).read_bytes()).hexdigest()[:16] for n in ("router.nft", "server.nft", "start.sh", "broker.acl", "broker.conf")}


def main():
    parts = [x for x in sys.argv[1:] if x in ("reach", "ports")] or ["reach", "ports"]; R, S = F.router(PLAN), F.server(PLAN); res = {"files tested": stamp(), "IPv6 tried": bool(A.HAS6), "tools": {k: sh(c, check=False).strip().splitlines()[0] for k, c in (("kernel", "uname -r"), ("nftables", "nft --version"), ("nmap", "nmap --version"), ("wireguard-go", "wireguard-go --version"), ("mosquitto", "mosquitto -h"))}}; ok = True
    def verdict(name, good, detail): nonlocal ok; ok &= bool(good); print(f"{'pass' if good else 'FAIL'}  {name}: {detail}", flush=True)
    try:
        if "ports" in parts:
            up(); rules(R, S); res["all ports"] = p = full_scan(); every = [*A.TCP, "and it refused the rest"]; want = {f"home1 to {ip}": every for ip in addr("home2")} | {"camera to 10.41.40.2": [8883], "far to 10.41.40.2": [8080]}
            verdict("all 65,535 ports, and every open port of an unprotected neighbor is found", all(v == want.get(k, []) for k, v in p.items()), json.dumps(p))
        if "reach" in parts:
            up()
            print("control: no rules at all"); rules(); m = matrix(False); res["no rules"] = {"tried": m["tried"], "reached": m["reached"], "open that should be shut": sum(x[-1] == "OPEN" for x in m["wrong"])}; verdict("control, the probes find the open doors, also on a busy computer", res["no rules"]["open that should be shut"] > 1000 and m["reached"] > .97 * m["tried"], res["no rules"])
            print("the design: both locks"); rules(R, S); assert sh("nft list tables", "router").split() == ["table", "inet", "th01"], "the design's own rules are not in force"; m = res["both locks"] = matrix(); verdict("reached is exactly what the plan allows", not m["wrong"], f"{m['tried']} tried, {m['reached']} reached, wrong {m['wrong'][:8]}")
            verdict("two visitors cannot see each other", not any(probe("guest1", [("tcp", ip, 80) for ip in addr("guest2")[:1 + A.HAS6]])), "")
            res["borrowed address"] = b = borrowed(); verdict("borrowed sender address", b["from the visitor"] == 0 and list(b.values())[1] >= 50, b)
            res["internet lost"] = l = lost(); inside = [k for k in l["both lost"] if k not in ("internet", "visitor reaches the screens", "phone far away sees its page")]
            verdict("internet lost", all(l["both lost"][k] for k in inside) and not l["both lost"]["internet"] and l["satellite lost, phone network carries on"]["internet"] and not any(x["visitor reaches the screens"] for x in l.values()) and l["both lines up"]["phone far away sees its page"], json.dumps(l))
            res["broker"] = b = broker(); verdict("message broker", all(v["passed"] == v["should"] for v in b.values()), json.dumps({k: v["passed"] for k, v in b.items()}))
            print("one lock at a time"); up(); rules(None, S); m = matrix(False); got = sorted({(o, p, port) for o, h, p, ip, port, w in m["wrong"] if h == "server" and w == "OPEN"}); res["router open, server lock only"] = got
            verdict("router wide open: strangers still cannot reach the server", not got, got)
            rules(R, None); m = matrix(False); res["server without its own lock"] = m; verdict("server lock missing: the router alone still holds the plan", not m["wrong"], m["wrong"][:6])
            wide = re.sub(r"  chain first \{.*?\n  \}\n", "", R, flags=re.S).replace("policy drop", "policy accept")      # what an older, careless file may have left behind
            for name, prepare, words, open_ in (("damaged rules", "", "DID NOT LOAD", True), ("empty rules file over old, wide open rules", "", "DID NOT LOAD", True), ("firewall program gone", f"mkdir -p {TMP}/no; printf '#!/bin/sh\\nexit 1\\n' > {TMP}/no/nft; chmod 755 {TMP}/no/nft; PATH={TMP}/no:$PATH ", "NO FIREWALL", False)):
                (TMP / "bad.nft").write_text("" if "empty" in name else R[:1800]); (TMP / "wide.nft").write_text(wide if "empty" in name else ""); sh(f"nft flush ruleset; nft -f {TMP / 'wide.nft'}; sysctl -qw net.ipv4.ip_forward=1", "router"); was = probe("guest1", [("tcp", "10.41.20.1", 22), ("tcp", "10.41.10.11", 22)]) if "empty" in name else None; assert was in (None, [True, True]), "the old rules were not wide open"; said = sh(f"{prepare}{NET / 'start.sh'} {TMP / 'bad.nft'}", "router", check=False).strip().splitlines()[-1]; m = matrix(False)
                got = [w for w in m["wrong"] if w[-1] == "OPEN" and (open_ or w[0] != "service")]; crossed = sum(probe("home1", [("tcp", "10.41.40.2", 443), ("tcp", PUBLIC[0], 443), ("tcp", "10.41.10.1", 53)])); svc = probe("service", [("tcp", "10.41.60.1", 22)])[0]
                res[name] = {"said": said, "open that should be shut": len(got), "a phone reaches server, internet or router": crossed, "service socket still answers": svc}; verdict(f"{name}: all shut, the router itself too", words in said and not got and not crossed and svc >= open_, res[name])
            up(); (TMP / "wide.nft").write_text(wide); (TMP / "good.nft").write_text(R); sh(f"nft -f {TMP / 'wide.nft'}", "router"); res["open connection over new rules"] = o = held(TMP / "good.nft"); verdict("a visitor's open connection ends when better rules load", o == {"before": True, "after": False}, o)
            res["planted holes"] = {}
            for name, plant in FAULTS.items():
                if "IPv6" in name and not A.HAS6: continue
                bad = plant(R); assert bad != R, name; print("planted:", name); rules(bad, None); m = matrix(False, None); res["planted holes"][name] = len(m["wrong"]); hit = [w for w in m["wrong"] if (w[0], w[1], w[-1]) == SEEN[name]]; verdict(f"planted hole noticed: {name}", hit, hit[:1])
            sh("bridge link set dev p-guest1 isolated off; bridge link set dev p-guest2 isolated off", "router"); rules(R, S); n = sum(probe("guest1", [("tcp", ip, 80) for ip in addr("guest2")[:1 + A.HAS6]])); res["planted holes"]["visitors not kept apart"] = n; verdict("planted hole noticed: visitors not kept apart", n, n)

    finally: down()
    res["verdict"] = "pass" if ok else "FAIL"; (HERE / f"results-{'ipv6' if A.HAS6 else 'ipv4'}-{'-'.join(parts)}.json").write_text(json.dumps(res, indent=1) + "\n")
    print("network lab:", res["verdict"]); return not ok


if __name__ == "__main__": sys.exit(main())
