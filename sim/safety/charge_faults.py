# SPDX-License-Identifier: GPL-3.0-or-later
"""Fault table for SAF-02: charging in frost, over-voltage when the packs switch off, warmers stuck on.
   python sim/safety/charge_faults.py [--write]     --write renews charge_faults.txt

Logic and hand sums from charge_faults.yaml. No product was tested. Every fault of every part is tried alone,
and again behind each fault that nobody would have noticed."""
import math, sys
from collections import Counter
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
D = yaml.safe_load((HERE / "charge_faults.yaml").read_text(encoding="utf-8"))
LIM, KINDS, V, W = D["limits"], D["kinds"], D["voltage"], D["warmers"]
COLDEST = -40.0        # the fall in temperature ends here


def expand(design):
    """Write the design out for both halves."""
    g, dev, src = D["designs"][design], {}, []
    for h in "AB":
        f = lambda s: s.replace("{h}", h)
        for k, d in g["devices"].items():
            if d.get("half", h) == h: dev[f(k)] = {**d, "half": h}
        for s in g["sources"]:
            if s.get("half", h) == h:
                src.append(dict(n=s["n"], half=h, machine=f(s["machine"]), volts=s["volts"], stops=[{k: [f(x) for x in v] for k, v in st.items()} for st in s["stops"]]))
    return dev, src, {h: [c.replace("{h}", h) for c in g["clamps"]] for h in "AB"}


def modes(dev):
    """Every way every part can stick: (part, mode)."""
    return [(k, m) for k, d in dev.items() for m in KINDS[d["kind"]]]


def does(dev, faults, k):
    """What the faults do to part k. Two faults in one part: the worse for people counts."""
    got = {KINDS[dev[k]["kind"]][m]["does"] for q, m in faults if q == k}
    return next((x for x in ("lies", "never", "warm", "always") if x in got), None)


def asks_below(dev, faults, k, probe_warmer=0.0):
    """Cell temperature below which part k asks for a stop. inf: always, -inf: never."""
    x, kind = does(dev, faults, k), dev[k]["kind"]
    if x == "always": return math.inf
    if x in ("never", "lies"): return -math.inf
    if kind == "thermostat": return LIM["hold_c"] - probe_warmer - (LIM["warm_offset_k"] if x == "warm" else 0)
    if kind == "bms": return LIM["bms_c"]
    return -math.inf


def carries(dev, faults, k):
    """True if part k can carry out a stop; 'always' if it stops for good."""
    x = does(dev, faults, k)
    return "always" if x == "always" else x not in ("never", "lies")


def lowest_charged(dev, stops, faults, probe_warmer=0.0, locked=False):
    """The coldest cell that this source still charges, on a cell that slowly cools. inf: it never charges."""
    at = -math.inf
    for st in stops:
        thr = [carries(dev, faults, k) for k in st["through"]]
        if "always" in thr: return math.inf
        if all(thr): at = max([at] + [math.inf if locked and dev[k].get("tie") and does(dev, faults, k) is None else asks_below(dev, faults, k, probe_warmer) for k in st["detect"]])
    return at


def frost(design, faults, tie=None, probe_warmer=0.0):
    """Worst source for each half: (half, source, lowest cell temperature that is charged, what stops it).
    tie='B' : half B is locked off, the tie is closed and B's chargers feed the cells of A (and the other way round)."""
    dev, src, _ = expand(design); out = []
    for s in src:
        h = s["half"]; to = h
        if tie: to = "A" if tie == "B" else "B"
        own = lowest_charged(dev, s["stops"], faults, LIM["warm_offset_k"] if tie == h else probe_warmer, locked=tie == h)   # the resting half may be the warmer one, ASSUMED
        cut = asks_below(dev, faults, f"B{to}"); t = max(own, cut)
        by = "does not charge" if t == math.inf else "our thermostat" if own >= cut and own > -math.inf else "the pack itself" if cut > -math.inf else "NOTHING"
        out.append(dict(half=to, source=s["n"], from_half=h, t=max(t, COLDEST) if t != math.inf else t, by=by, own=own))
    return out


def verdict(rows):
    """PASS: no cell under 3 °C is charged. WEAK: charged under 3 but not under 0. FAIL: charged under 0."""
    t = min(r["t"] for r in rows)
    return "PASS" if t >= LIM["hold_c"] else "WEAK" if t >= LIM["freeze_c"] else "FAIL"


def lowest_rating(): return min(r["v"] for r in V["ratings"] if r["v"])


def overvolt(design, faults):
    """Packs of a half switch off, full sun, everything charging. Returns one row per source.
    The first milliseconds need a clamp; after that the machine's own control or a stop must hold."""
    dev, src, clamps = expand(design); out = []; lo, hi = [V["full"]["v"] * r for r in V["overshoot_ratio"]["v"]]
    for s in src:
        top = V["solar_open"][design][s["half"]]
        held = any(carries(dev, faults, c) is True for c in clamps[s["half"]])
        dead = does(dev, faults, s["machine"]) == "always"
        stop = dead
        for st in s["stops"]:
            thr = [carries(dev, faults, k) for k in st["through"]]
            ov = [k for k in st["detect"] if dev[k]["kind"] == "ov_relay" and does(dev, faults, k) != "never"]
            if "always" in thr or any(does(dev, faults, k) == "always" for k in st["detect"]): dead = stop = True
            elif all(thr) and ov: stop = True
        lies = does(dev, faults, s["machine"]) == "lies"
        if dead: r, text = "PASS", "does not charge"
        elif held and (stop or not lies): r, text = "PASS", f"held at about {V['clamp_v']['v']} V"
        elif held: r, text = "FAIL", "clamp overheats, then up to " + (f"{top} V, lasting" if s["volts"] == "solar" else "an unknown voltage, lasting")
        elif lies and not stop: r, text = "FAIL", (f"up to {top} V, lasting" if s["volts"] == "solar" else "unknown, lasting")
        else: r, text = "FAIL", (f"{lo:.0f} to {hi:.0f} V for milliseconds, {top} V at most" if s["volts"] == "solar" else "unknown for milliseconds")
        out.append(dict(half=s["half"], source=s["n"], r=r, text=text, rank=(r == "FAIL") * (1 + (s["volts"] == "solar") + 2 * ("lasting" in text))))
    return out


def singles(design): return modes(expand(design)[0])
def hidden(design):
    dev = expand(design)[0]
    return [f for f in modes(dev) if KINDS[dev[f[0]]["kind"]][f[1]]["hidden"]]


def pairs(design):
    """A hidden earlier fault, then any second fault in another part. Unordered twins once."""
    seen = set()
    for a in hidden(design):
        for b in singles(design):
            key = frozenset((a, b))
            if a[0] != b[0] and key not in seen: seen.add(key); yield (a, b)


def needed(design="P"):
    """Take one added part away: how many single faults then fail? 0 would mean the part is not needed."""
    dev, _, _ = expand(design); out = {}
    for k, d in dev.items():
        never = next((m for m, x in KINDS[d["kind"]].items() if x["does"] == "never"), None)
        if d["half"] == "A" and never and d["kind"] != "bms": out[k] = sum(not all_good(design, ((k, never), f)) for f in singles(design) if f[0] != k)
    return out


def all_good(design, faults):
    return all(verdict(r) == "PASS" for r in frost_worst(design, faults).values()) and all(r["r"] == "PASS" for r in overvolt(design, faults))


def frost_worst(design, faults):
    """The normal house and both ways of closing the tie."""
    return {name: frost(design, faults, tie) for name, tie in (("normal", None), ("tie, B locked off", "B"), ("tie, A locked off", "A"))}


# ---------------------------------------------------------------- warmers
def box(b, out_c, heat):
    """Final temperature, time constant in hours."""
    x, y, z = b["size_m"]; u = 1 / (W["foam"]["film"] + W["foam"]["mm"] / 1000 / W["foam"]["k"]); ua, top = (x * y + 2 * (x + y) * z) * u, x * y * W["floor_u"]["v"]
    return (ua * out_c + top * W["room_c"] + b["own_w"] + heat) / (ua + top), b["kj_per_k"] * 1000 / (ua + top) / 3600


def pipe(p, out_c, heat):
    r1, r2 = p["od_mm"] / 2000, p["od_mm"] / 2000 + p["foam_mm"] / 1000
    res = math.log(r2 / r1) / (2 * math.pi * W["foam"]["k"]) + 1 / (p["h_out"] * 2 * math.pi * r2)
    c = math.pi * (p["bore_mm"] / 2000) ** 2 * 1000 * 4186
    return out_c + heat * res, c * res / 3600


def hours_to(limit, start, end, tau):
    return 0.0 if start >= limit else math.inf if end <= limit else tau * math.log((end - start) / (end - limit))


def warmer_table():
    out = []
    for n, b in W["boxes"].items():
        for o, _ in W["outdoors"]:
            idle, tau = box(b, o, 0); end, _ = box(b, o, b["heat_w"]); start = max(idle, 5.0)
            out.append(dict(n=n, out=o, idle=idle, end=end, tau=tau, h=[hours_to(L, start, end, tau) for L in b["limits"]]))
    p = W["pipe"]
    for o, _ in W["outdoors"]:
        end, tau = pipe(p, o, p["w_per_m"]); out.append(dict(n="pipe, full, 10 W/m", out=o, idle=float(o), end=end, tau=tau, h=[hours_to(L, max(o, 5.0), end, tau) for L in p["limits"]]))
    return out


def cutout_table():
    """Highest temperature the box can reach with the thermostat stuck, or another cut-out stuck, box without any other limit."""
    out = []
    for n, c in W["cutouts"].items():
        if n == "opens_at": continue
        for stuck in [None] + c["parts"]:
            left = [5 if q == "thermostat" else W["opens_at"][q] for q in c["parts"] if q != stuck]
            out.append(dict(design=n, stuck=stuck or "nothing", cut=min(left) if left else None, ok=bool(left) and min(left) <= W["pack_charge_max_c"]["v"]))
    return out


# ---------------------------------------------------------------- report
def fmt_t(t): return "none" if t == math.inf else f"{t:.0f} °C" + (" and colder" if t <= COLDEST else "")
def fmt_h(h): return "never" if h == math.inf else "already" if h == 0 else f"{h:.1f} h"


def report():
    L = []; p = L.append
    p("TH-01, SAF-02: charging in frost, over-voltage, warmers. Output of sim/safety/charge_faults.py. Logic and hand sums, nothing measured.")
    for g in D["designs"]:
        d = D["designs"][g]; dev, src, _ = expand(g)
        p(""); p("=" * 110); p(f"{g}  {d['name']}"); p(f"    from: {d['from']}"); p(f"    assumed: {d['assumed']}")
        p(f"    {len(dev)} parts, {len(src)} charge sources, {len(singles(g))} single faults, {len(hidden(g))} of them hidden")
        p(""); p(f"FROST. Coldest cell that is still charged, by source, normal house. {'no fault:':>10} {verdict(frost(g, ()))}")
        p(f"{'half':4} {'source':58} {'part':32} {'stuck how':40} {'charged down to':20} {'stopped by':18} {'noticed by'}")
        for f in singles(g):
            k = dev[f[0]]["kind"]
            for r in frost(g, (f,)):
                if r["half"] == dev[f[0]]["half"] and r["t"] < LIM["hold_c"]: p(f"{r['half']:4} {r['source'][:57]:58} {(f[0] + ' ' + dev[f[0]]['n'])[:31]:32} {f[1]:40} {fmt_t(r['t']):20} {r['by']:18} {KINDS[k][f[1]]['seen']}")
        ok = [f for f in singles(g) if verdict(frost(g, (f,))) == "PASS"]
        p(f"    Single faults, normal house: {dict(Counter(verdict(frost(g, (f,))) for f in singles(g)))}. The {len(ok)} that pass:")
        for k in dict.fromkeys(f[0] for f in ok): p(f"      {k:8} {'; '.join(f[1] for f in ok if f[0] == k)}")
        tie0 = {n: verdict(r) for n, r in frost_worst(g, ()).items()}; p(f"    With no fault, resting half read 5 K warmer (ASSUMED): {tie0}")
        c = Counter(max((verdict(r) for n, r in frost_worst(g, (f,)).items() if n != 'normal'), key=["PASS", "WEAK", "FAIL"].index) for f in singles(g)); p(f"    Single faults with the tie closed: {dict(c)}")
        both = [verdict(frost(g, q)) for q in pairs(g)]; p(f"    Pairs, a hidden fault first: {len(both)} tried, {dict(Counter(both))}")
        deep = [q for q in pairs(g) if any(r["by"] == "NOTHING" for r in frost(g, q))]; p(f"    Pairs after which NOTHING stops frost charging: {len(deep)}")
        if g == "P":
            for q in pairs(g):
                if verdict(frost(g, q)) != "PASS" and q[0][0][-1] == "A": p(f"      {q[0][0]} {q[0][1]}  +  {q[1][0]} {q[1][1]}: down to {fmt_t(min(r['t'] for r in frost(g, q)))}")
            p("    Is each part needed? Taken away, this many other single faults fail (frost, tie or over-voltage):"); p("      " + ", ".join(f"{k} {n}" for k, n in needed().items()))
        cc = frost(g, (), probe_warmer=LIM["warm_offset_k"]); p(f"    ALL probes read 5 K warm at once (case warm, core cold): {verdict(cc)}, charged down to {fmt_t(min(r['t'] for r in cc))}")
        p(""); p(f"OVER-VOLTAGE. Packs switch off in full sun. Lowest known rating on the bus: {lowest_rating()} V. PASS = held below it.")
        for r in overvolt(g, ()): p(f"    no fault   half {r['half']}  {r['source'][:57]:58} {r['r']}  {r['text']}")
        bad = [(f, max((r for r in overvolt(g, (f,))), key=lambda r: r["rank"])) for f in singles(g)]
        p(f"    Single faults: {dict(Counter(r['r'] for _, r in bad))}")
        for f, r in bad:
            if "lasting" in r["text"]: p(f"      worst: {f[0]:8} {f[1]:40} {r['source'][:40]:41} {r['text']}")
        ov = [max((r for r in overvolt(g, q)), key=lambda r: r["rank"]) for q in pairs(g)]; p(f"    Pairs, a hidden fault first: {len(ov)} tried, {dict(Counter(r['r'] for r in ov))}, lasting over-voltage in {sum('lasting' in r['text'] for r in ov)}")
    p(""); p("=" * 110); p("CHARGE PATHS THAT NO THERMOSTAT STOPS (need a second event, not counted above)")
    for o in D["outside_the_loops"]: p(f"    {o['n']}: when {o['when']}. Stopped by: {o['stops_at']}. Cure: {o['cure']}")
    p(""); p("HOW FAST THE BUS RISES with the packs gone and no load (CALCULATED; bus capacitance ASSUMED)")
    span = lowest_rating() - V["full"]["v"]
    for mf in V["bus_mf"]["v"]: p(f"    {mf:3} mF, {V['current_a']['S2']} A: {V['full']['v']} to {lowest_rating()} V in {mf * span / V['current_a']['S2']:.1f} ms; a contactor alone needs {V['act_ms']['v']} ms to open")
    i, vc = V["current_a"]["P"], V["clamp_v"]["v"]; p(f"    Clamp: {i} A at {vc} V is {i * vc / 1000:.1f} kW, so at most {vc / i:.2f} ohm; {i * vc * .05:.0f} J if the stops need 50 ms")
    p("    Ratings on the bus:")
    for r in V["ratings"]: p(f"      {str(r['v'] or '?'):>4} V  {r['n']}: {r['src']}")
    p(""); p("WARMERS STUCK ON (CALCULATED, one temperature for the whole box; a spot under the warmer gets hotter)")
    p(f"    {'what':22} {'outdoors':>9} {'without it':>11} {'stuck on':>9} {'time const.':>12} {'to 45 °C':>10} {'to 60 °C':>10}")
    for r in warmer_table(): p(f"    {r['n']:22} {r['out']:>6} °C {r['idle']:>8.0f} °C {r['end']:>6.0f} °C {r['tau']:>10.1f} h {fmt_h(r['h'][0]):>10} {fmt_h(r['h'][1]):>10}")
    p(f"    The packs' own electronics act only at {W['packs_cut_c']['v']} °C; the maker's charging limit is {W['pack_charge_max_c']['v']} °C.")
    p(""); p("    Cut-outs of the battery box: which temperature still opens the warmer's circuit")
    for r in cutout_table(): p(f"    {r['design']:9} stuck: {r['stuck']:20} next cut: {str(r['cut'] or 'NONE'):>4} °C  {'PASS' if r['ok'] else 'FAIL'}")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    text = report()
    if "--write" in sys.argv: (HERE / "charge_faults.txt").write_text(text, encoding="utf-8")
    print(text, end="")
