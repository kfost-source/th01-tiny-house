# SPDX-License-Identifier: GPL-3.0-or-later
"""Writes router.nft and server.nft from plan.yaml. --check fails when the files are out of date or the plan breaks a rule that must never bend."""
import re, sys
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent
INSIDE4, PRIVATE4 = "10.41.0.0/16", "{ 0.0.0.0/8, 10.0.0.0/8, 100.64.0.0/10, 127.0.0.0/8, 169.254.0.0/16, 172.16.0.0/12, 192.168.0.0/16, 224.0.0.0/3 }"
ND = "{ nd-neighbor-solicit, nd-neighbor-advert, nd-router-solicit, nd-router-advert }"


def load(): return yaml.safe_load((HERE / "plan.yaml").read_text(encoding="utf-8"))
def net(p, z): return p["v4"].format(n=p["zones"][z]["n"])
def ports(x): return "{ " + ", ".join(map(str, x)) + " }"


MAY_OPEN = {("home", "server", 443), ("tunnel", "server", 8080), ("things", "server", 8883), ("server", "things", 554)}      # the most a plan may open between two zones
MAY_USE = {"home": "any", "guest": "any", "server": "web"}                                                              # the most internet a zone may have; the others none
MAY_ASK = {"home": {53, 67, 123}, "server": {53, 67, 123}, "things": {67, 123}, "guest": {67}, "service": {22, 67, 443}}     # the most the router answers, by zone


def lint(p):
    """The plan may open less than these three lists, never more. Whoever wants more must change them here on purpose, and explain it in DEC-033."""
    if set(p["zones"]) != set(MAY_ASK) | {"tunnel"} or not p["outside"] or not set(p["outside"]) <= {"wan-sat", "wan-cell"}: return ["the names of the zones and outside lines are fixed"]
    bad = []; n = [v["n"] for v in p["zones"].values()]
    if p["v4"] != "10.41.{n}.0/24" or any(type(x) is not int or not 1 <= x <= 254 for x in n) or len(set(n)) != len(n): bad.append("every zone needs an address range of its own inside 10.41")
    if any(not re.fullmatch(r"[\w ,.;:'()-]{1,200}", str(a.get("why", ""))) for a in p["allow"]): bad.append("a reason may hold plain words only")
    bad += [f"{a['from']} to {a['to']}, port {a.get('tcp', 'any')}" for a in p["allow"] if (a["from"], a["to"], a.get("tcp")) not in MAY_OPEN or set(a) != {"from", "to", "tcp", "why"}]
    for z, v in p["zones"].items():
        if v["internet"] not in ("none", "web", "any"): bad.append(f"{z}: internet must be none, web or any")
        elif v["internet"] != "none" and MAY_USE.get(z) not in ("any", v["internet"]): bad.append(f"{z} must not have this much internet")
    for z, r in p["router"].items():
        if z not in p["zones"] or (set(r["udp"]) | set(r["tcp"])) - MAY_ASK.get(z, set()): bad.append(f"the router answers {z} more than it may")
    return bad


def router(p):
    zs = p["zones"]; out = ports(f'"{o}"' for o in p["outside"]); L = []
    a = L.append
    a("# SPDX-License-Identifier: GPL-3.0-or-later\n# Written by firewall.py from plan.yaml. Do not edit by hand.\n# Loaded in one step: either all of it is in force or none of it. start.sh keeps everything shut before that.")
    a("table inet th01\ndelete table inet th01\ntable inet th01 {")
    a("  chain first {\n    type filter hook prerouting priority raw; policy accept;")
    a(f"    iifname {out} ip daddr {INSIDE4} counter drop comment \"someone on the provider's side aims at an inside address\"")
    a(f"    iifname {out} ip saddr {INSIDE4} counter drop")
    for z in zs: a(f"    iifname \"{z}\" ip saddr != {{ {net(p, z)}, 0.0.0.0 }} counter drop comment \"borrowed address\"")
    a(f"    iifname != {out} meta nfproto ipv6 ip6 saddr != {{ fe80::/10, :: }} fib saddr . iif oif missing counter drop\n  }}")
    a("  chain input {\n    type filter hook input priority filter; policy drop;\n    iifname \"lo\" accept\n    ct state invalid drop\n    ct state established,related accept")
    a(f"    icmpv6 type {ND} ip6 hoplimit 255 accept")
    a(f"    iifname {out} udp sport 67 udp dport 68 accept\n    iifname {out} ip6 saddr fe80::/10 udp sport 547 udp dport 546 accept")
    for z, r in p["router"].items():
        if r["udp"]: a(f"    iifname \"{z}\" udp dport {ports(r['udp'])} accept")
        if r["tcp"]: a(f"    iifname \"{z}\" tcp dport {ports(r['tcp'])} accept")
        if r["ping"]: a(f"    iifname \"{z}\" icmp type echo-request limit rate 10/second accept\n    iifname \"{z}\" icmpv6 type echo-request limit rate 10/second accept")
    a("    limit rate 6/minute log prefix \"th01 router: \"\n    counter\n  }")
    a("  chain forward {\n    type filter hook forward priority filter; policy drop;\n    ct state invalid drop\n    ct state established,related accept")
    for x in p["allow"]: a(f"    iifname \"{x['from']}\" oifname \"{x['to']}\" tcp dport {x['tcp']} accept comment \"{x['why'][:100]}\"")
    for z, v in zs.items():
        if v["internet"] == "any": a(f"    iifname \"{z}\" oifname {out} ip daddr != {PRIVATE4} accept\n    iifname \"{z}\" oifname {out} ip6 daddr 2000::/3 accept")
        if v["internet"] == "web": a(f"    iifname \"{z}\" oifname {out} ip daddr != {PRIVATE4} tcp dport 443 accept\n    iifname \"{z}\" oifname {out} ip6 daddr 2000::/3 tcp dport 443 accept")
    a("    limit rate 6/minute log prefix \"th01 forward: \"\n    counter\n  }")
    a(f"  chain nat {{\n    type nat hook postrouting priority srcnat; policy accept;\n    oifname {out} meta nfproto ipv4 masquerade\n  }}\n}}")
    return "\n".join(L) + "\n"


def server(p):
    """Second lock, on the server itself, for the day the router is replaced, reset or hijacked."""
    into = [x for x in p["allow"] if x["to"] == "server"]; outof = [x for x in p["allow"] if x["from"] == "server"]; gw = net(p, "server").replace(".0/24", ".1")
    L = ["# SPDX-License-Identifier: GPL-3.0-or-later\n# Written by firewall.py from plan.yaml. Do not edit by hand.", "table inet th01\ndelete table inet th01\ntable inet th01 {",
         "  chain input {\n    type filter hook input priority filter; policy drop;\n    iifname \"lo\" accept\n    ct state invalid drop\n    ct state established,related accept", f"    icmpv6 type {ND} ip6 hoplimit 255 accept"]
    L += [f"    ip saddr {net(p, x['from'])} tcp dport {x['tcp']} accept" for x in into] + ["    counter\n  }"]
    L += ["  chain output {\n    type filter hook output priority filter; policy drop;\n    oifname \"lo\" accept\n    ct state established,related accept", f"    icmpv6 type {ND} accept", f"    ip daddr {gw} udp dport {{ 53, 67, 123 }} accept\n    ip daddr {gw} tcp dport 53 accept"]
    L += [f"    ip daddr {net(p, x['to'])} tcp dport {x['tcp']} accept" for x in outof] + [f"    ip daddr != {PRIVATE4} tcp dport 443 accept\n    ip6 daddr 2000::/3 tcp dport 443 accept\n    counter\n  }}\n}}"]
    return "\n".join(L) + "\n"


def main():
    p = load(); bad = lint(p); files = {"router.nft": router(p), "server.nft": server(p)}
    for n, text in files.items():
        f = HERE / n
        if "--check" not in sys.argv: f.write_text(text, encoding="utf-8", newline="\n")
        elif not f.exists() or f.read_text(encoding="utf-8") != text: bad.append(f"{n} does not match plan.yaml: run firewall.py")
    for b in bad: print("NOT ALLOWED:", b)
    print("network plan:", "FAIL" if bad else f"pass, {len(p['zones'])} zones, {len(p['allow'])} openings"); return bool(bad)


if __name__ == "__main__": sys.exit(main())
