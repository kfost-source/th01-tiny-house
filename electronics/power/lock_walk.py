# SPDX-License-Identifier: GPL-3.0-or-later
"""Walks the start lock of one battery half through every order of switching, first with all parts well, then with every single fault.
   python electronics/power/lock_walk.py            walks the lock as drawn in wiring.yaml, writes wiring/lock-walk.md
   python electronics/power/lock_walk.py compare    walks the locks of lock-options.yaml beside it
Only the lines that act on the half are taken from the plan. Owner, professional, box, danger, frost, timers and power move one at a time, in any order; each timer may run out at any moment while it runs. A fault may be there from the start or arrive at any moment of a healthy life.
A WAY PAST is: the box can be started by its button although a trip, a refusal or a danger lies behind and nobody has turned the key since.
SIMULATED on the plan as written. What the walk takes for granted stands in RULES below."""
import hashlib
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import yaml
import wiring as W

RULES = [
    "The windows of 4 1/2 and 10 minutes end in both ways at the same moment. One that ends earlier leaves BOX dead, because it needs both stop relays (lines 127 and 128).",
    "One fault at a time. Two faults together are outside the walk.",
    "The maker's box obeys its interlock loop and its button.",
    "The proof RUNS opens in the moment the box opens, for whatever reason; two devices a half. Such a proof is still to be found and to be tried with every kind of trip. A closing shorter than about 10 ms, too short for any relay, stays unseen.",
    "The box's 'allowed' contacts may say anything at any moment. A half that is switched off while both are taken back counts as one that switched itself off.",
    "A welded contactor of the box holds both proofs closed at once. It is outside this walk and has a test of its own: START is dead, and our own cut-off opens when the box takes back both 'allowed'; in frost only the hand switches, gas and 75 °C open it.",
    "The key switch has one changeover contact for each way in a block of its own, so 'at rest' and 'turned' are never closed together and one jam reaches one way.",
    "A box that refuses without closing may be asked again inside the 60 s BOX window, because the first tap clears an old code. Once it has closed, however short, it counts as a start.",
    "A box that opens inside the second and a half after our own OFF counts as switched off.",
    "Inside that time nobody switches on again, presses START or turns the key.",
    "The professional turns the key after the danger has gone and the cause is mended. Turned too early, left turned or turned while the half runs: walked with all parts well. Together with a fault: the professional sees to it that the box's lamp is dark first.",
]
DANGERS = ("H45.A", "H53.A", "HOT75.A", "H45.B", "H53.B", "HOT75.B", "BG", "WET", "WHEEL", "H60.A", "H60.B")
ROOTS = ("=BOXKEYA", "KBXA", "K1A", "=FILLA")
PAIRED = {"TF A 1": "TF A", "TF A 2": "TF A", "TQ A 1": "TQ A", "TQ A 2": "TQ A"}      # windows of both ways that start and end together share one bit; one that says 'open' for ever is walked as its contact welded shut
GHOST = ("~run", "~says", "~tried", "~owed", "~danger", "~frost")      # what the walk itself remembers
LATE = {"KSUA": "0.5 s over, the box is told to open", "KSTA": "1.5 s over, our own cut-off opens", "KRXA1": "a third of a second over, way 1", "KRXA2": "a third of a second over, way 2", "KGD1": "10 s of battery gas over, way 1", "KGD2": "10 s of battery gas over, way 2"}      # off-delay timers hold on until their own move lets them go
HANDS = ("MAIN", "RED", "PLUG", "START", "OUTS", "BOXB", "BOXO", "KEY")
U = np.uint64


def plan(option=None):
    """Lines of the house as drawn, or with one of the compared locks in place of the lock."""
    if option is None: return W.LINES
    o = options()[option]; out = [l for l in W.LINES if l["n"] not in o["drop"]]
    for l in o["add"]:
        for k in [{"b": b} for b in "12"] if l["n"] > 800 else [{"h": h} for h in "AB"]: out.append({"n": l["n"], **{x: W.fill(l[x], **k) for x in ("from", "row", "to")}, "key": f"{l['n']}{k.get('h') or k['b']}"})
    return sorted(out, key=lambda l: l["n"])


def options(): return yaml.safe_load((W.HERE / "lock-options.yaml").read_text(encoding="utf-8"))
def poles(c): return next((n for n, v in W.sensors().items() if c in v), c.split(".")[0])      # the device a contact hangs on


def ways(row, skip=()):
    """All ways through a row, each as a set of contacts that must be closed. skip: contacts welded shut."""
    out = [frozenset()]
    for e in row:
        if W.PART(e) or isinstance(e, str) and e in skip: continue
        out = [a | b for a in out for b in ([frozenset([e])] if isinstance(e, str) else [x for b in e for x in ways(b, skip)])]
    return out


class Walk:
    """One half, one danger, at most one fault. A state is one whole number: a bit for each device, relay and memory. All states of a layer move together."""
    def __init__(self, option=None, danger="H45.A", outside=False, fault=None, red=True, strict=False):
        self.strict = strict or fault is not None; lines = [l for l in plan(option) if not {">V12G1", ">V12G2"} & set(l["to"])]; need, use = set(ROOTS), []; kind, what = fault or (None, None); weld = [what] if kind == "weld" else what if kind == "welds" else []      # welds: several at once, only to try the walk itself
        while new := [l for l in lines if l not in use and need & {t.lstrip(">") for t in l["to"]}]:      # only lines that can act on the half
            use += new; need |= {c.lstrip("/") for l in new for c in W.contacts(l["row"])} | {f for l in new for f in l["from"]}
        use.sort(key=lines.index); self.lines = use; made = {t.lstrip(">") for l in use for t in l["to"]}
        plain = {c.lstrip("/") for l in use for c in W.contacts(l["row"])} - made; self.device = {c: PAIRED.get(d := poles(c).replace("battery probe", c[:3]), d) for c in plain}; always = [c for c in plain if kind == "frozen" and poles(c) == what in PAIRED]      # one probe, two contacts: 45 °C opens the first alone
        feed = {f for l in use for f in l["from"]} - made
        self.start, self.box = ("OUTS", "BOXO") if outside else ("START", "BOXB"); self.danger = sorted({d for c, d in self.device.items() if c.startswith(danger)})
        moving = {"MAIN", "PLUG", self.start, self.box, "KEY A", "KEYW", "TW", "TB A 1", "TB A 2", "TF A", "TQ A", "RUNS A 1", "RUNS A 2", "AD", "AC", "DROP", "VEQ", "W6H1", "W6H2", *self.danger} | ({"RED"} if red else set())
        fixed = {d: W.HEALTHY.get(c, True) and not (outside and d == "PARK") for c, d in self.device.items() if d not in moving}      # stands still in this walk
        self.speaks = "DROP" in self.device.values(); names = sorted({d for d in self.device.values() if d in moving} | made) + ["POWER 1", "POWER 2", *(g for g in GHOST if self.speaks or g != "~says")]; assert len(names) <= 64, len(names)
        self.names = names; self.B = {n: 1 << i for i, n in enumerate(names)}; self.moving = [d for d in names if d in moving]
        self.held = self.bits(*[what.replace("battery probe", x) for x in ("H45", "H53")]) if kind == "frozen" else 0; self.stuck = self.bits(what) if kind == "stuck" else 0
        make = {}
        for l in use:
            t0 = [t.lstrip(">") for t in l["to"]]; [make.setdefault(t, []) for t in t0]
            if kind == "cut" and l["key"] == what: continue
            for way in ways(l["row"], [c for k, c in weld if k == l["key"]] + always):
                for f in l["from"]:
                    yes = no = 0; dead = False
                    for c in [*way, *([f"POWER {f[-1]}"] if f in ("V12G1", "V12G2") else [] if f in feed else [f])]:
                        n = c.lstrip("/"); n = self.device.get(n, n); shut = c[0] != "/"
                        if n in fixed: dead |= fixed[n] != shut
                        elif shut: yes |= self.B[n]
                        else: no |= self.B[n]
                    if not dead and not yes & no: [make[t].append((yes, no)) for t in t0]
        self.coils = [(self.B[t], make[t]) for t in make]; self.gone = sum(self.B[t] for t in made if t in ("KRXA1", "KRXA2") and not make[t]); self.late = [(txt, self.B[c], make[c]) for c, txt in LATE.items() if c in make]

    def bits(self, *n): return sum({self.B.get(x, 0) for x in n})

    def rest(self):
        """Half switched off by the main switch, everything well, no permit yet."""
        off = {"MAIN", "AD", "AC", "VEQ", "KEYW", "START", "OUTS", "BOXB", "BOXO", "KEY A", "RUNS A 1", "RUNS A 2"}
        return self.settle(np.array([self.bits("POWER 1", "POWER 2", *[d for d in self.moving if d not in off])], U))[0]

    def fed(self, s, ways):
        on = np.zeros(len(s), bool)
        for yes, no in ways: on |= s & U(yes | no) == U(yes)
        return on

    def once(self, s):
        """All lines one after the other, then what follows by itself."""
        B = self.B; late = {b for _, b, _ in self.late}; has = lambda n: s & U(self.bits(*n)) != 0
        for b, w in self.coils:
            if b & self.stuck: continue
            on = self.fed(s, w); s = np.where(on, s | U(b), s if b in late else s & ~U(b))
        s = np.where(has(["KSA", "KSCA"]), s, s | U(self.bits("TF A", "TQ A")))
        for i in "12": s = np.where(has([f"KBOA{i}"]), s, s | U(self.bits(f"TB A {i}")))
        s = np.where(has(["~run"]) & ~has(["KBXA"]), s & ~U(self.bits("~run", "~says", "AD", "AC", "RUNS A 1", "RUNS A 2")), s)      # interlock loop open: the box opens
        s = np.where(has(["=BOXKEYA"]) & ~has(["~says" if self.speaks else "~run"]), s | U(B["~tried"]), s)
        s = np.where(has(["~tried"]) & ~has(["K1A"]), s & ~U(B["~tried"]) | U(B["~owed"]), s)                # a try that ended without the box saying yes is a refusal
        return s | U(self.held | self.stuck)

    def settle(self, s):
        """Until all relays rest. Returns (states, whose they are). Relays that chatter without end: the walk goes on from each of their positions."""
        s = s | U(self.held | self.stuck); who = np.arange(len(s)); out, own = [], []
        for k in range(90):
            t = self.once(s); rest = t == s; keep = rest if k < 60 else np.ones(len(s), bool); out.append(s[keep]); own.append(who[keep]); s, who = t[~rest], who[~rest]
            if not len(s): break
        return np.concatenate(out), np.concatenate(own)

    def moves(self, s):
        """Everything that can happen next: (name, for which states, bits on, bits off)."""
        out = []; bits = self.bits; has = lambda *n: s & U(bits(*n)) != 0; free = lambda n: not bits(n) & self.held
        def add(name, when, on=0, off=0): out.append((name, np.broadcast_to(when, len(s)), np.broadcast_to(np.asarray(on, U), len(s)), np.broadcast_to(np.asarray(off, U), len(s))))
        when = lambda c, b: np.where(c, U(b), U(0))
        half = np.zeros(len(s), bool)
        for txt, b, w in self.late:
            soon = (s & U(b) != 0) & ~self.fed(s, w) & (not b & self.stuck); add(txt, (soon & ~half if txt[0] == "1" else soon), 0, b)
            if "." in txt[:4]: half |= soon
        run, says, inter, hand = has("~run"), has("~says"), has("KBXA"), ~has("MAIN") | (~has("RED") if "RED" in self.B else False)
        for k in ("MAIN", "RED", "PLUG"):
            if k in self.B and free(k): add(f"{k} off", has(k), when(run & inter & ~half & ~has("AD", "AC") & (not self.speaks), bits("~owed")), bits(k)); add(f"{k} on", ~has(k) & ~half, bits(k))
        # owner's buttons
        add("START pressed", ~has(self.start) & ~half, bits(self.start, "TW")); add("start window over", has(self.start) & has("TW"), 0, bits("TW")); add("BOX pressed", ~has(self.box), bits(self.box))
        if free(self.start): add("START released", has(self.start), bits("TW"), bits(self.start))
        if free(self.box): add("BOX released", has(self.box), 0, bits(self.box))
        add("fill window over", has("KSA", "KSCA"), 0, bits("TF A")); add("FULL is late", has("KSA", "KSCA"), 0, bits("TQ A")); add("row filled", has("=FILLA") & ~has("VEQ"), bits("VEQ")); add("row drained", has("VEQ") & ~has("BUSA") & ~half, 0, bits("VEQ"))
        # the key: a turn from rest with no danger there is the professional's yes to all that lies behind
        add("KEY turned", ~has("KEY A") & ~half & ~(run & self.strict), bits("KEY A", "KEYW"), when(~has("~danger"), bits("~owed", "~tried"))); add("key timer over", has("KEYW"), 0, bits("KEYW"))
        if free("KEY A"): add("KEY released", has("KEY A"), 0, bits("KEY A"))
        # the box: closed or open, and beside it what its two contacts say
        add("BOX CLOSES", has("=BOXKEYA") & inter & ~run, bits("~run", "RUNS A 1", "RUNS A 2", "DROP"), 0 if self.speaks else bits("~tried"))
        add("box opens by itself", run & inter, when(~(half & hand), bits("~owed")), bits("~run", "~says", "~tried", "RUNS A 1", "RUNS A 2", "AD", "AC"))
        if "KRXA1" in self.B: add("BOX CLOSES AND TRIPS AT ONCE", has("=BOXKEYA") & inter & ~run, bits("~owed", "KRXA1", "KRXA2") & ~self.gone, bits("~tried"))      # too short for every relay but the stretched ones
        window = has("KBOA1", "KBOA2"); add("60 s and the box still rests", has("~tried") & ~run | window & has("TB A 1", "TB A 2"), when(has("~tried") & ~run, bits("~owed")), when(~run, bits("~tried")) | U(bits("TB A 1", "TB A 2")))
        if not self.speaks:      # what the 'allowed' contacts say, at any moment and in any order
            for n, x in (("giving", "AD"), ("charging", "AC")): add(f"box allows {n}", ~has(x) & ~half, bits(x)); add(f"box forbids {n}", has(x), 0, bits(x))
            cold = bits("W6H1", "W6H2"); add("frost", ~has("~frost") & ~half, bits("~frost"), cold); add("6 h after frost", has("~frost") & ~half, cold, bits("~frost"))
        if self.speaks:      # the compared locks
            add("box says yes", run & inter & ~says & ~(half & self.strict), bits("~says", "AD", "AC"), bits("~tried")); add("box opens, 'charging allowed' stays", run & inter & says, bits("~owed", "AC"), bits("~run", "~says", "~tried", "RUNS A 1", "RUNS A 2", "AD"))
            add("drop-out reported", ~run & has("DROP"), 0, bits("DROP")); cold = bits("W6H1", "W6H2"); add("frost", ~has("~frost") & ~half, bits("~frost"), cold); add("6 h after frost", has("~frost") & ~half, cold, bits("~frost"))
            add("empty in frost: box forbids both", has("~frost") & says & has("AD", "AC") & ~half, 0, bits("AD", "AC")); add("box allows again", says & ~has("AD", "AC") & ~half, bits("AD", "AC"))
        # danger, and the power of the lock
        add("DANGER", ~has("~danger"), bits("~danger", "~owed"), bits(*self.danger)); add("danger gone", has("~danger"), bits(*self.danger), bits("~danger"))
        for i in "12": add(f"power of way {i} lost", has(f"POWER {i}"), 0, bits(f"POWER {i}")); add(f"power of way {i} back", ~has(f"POWER {i}"), bits(f"POWER {i}"))
        return out

    def past(self, s):
        """A debt behind it, the box open, and either its button is live or both cut-offs are held for a box that might close by itself."""
        b = self.bits; at = lambda *n: s & U(b("~owed", "~run", *n)) == U(b("~owed", *n)); return at("=BOXKEYA", "KBXA") | at("KSA", "KSCA", "K1A", "KBXA")

    def search(self, first):
        """Layer by layer. Returns (all states, shortest way past the lock or None)."""
        seen = np.unique(first); self.layers = [(seen, None, None)]
        while True:
            now = self.layers[-1][0]; hit = self.past(now)
            if hit.any(): return seen, self.story(now[hit][0])
            new, frm, how = [], [], []; names = []
            for name, ok, on, off in self.moves(now):
                i = np.flatnonzero(ok)
                if len(i): t = now[i] & ~off[i] | on[i]; new.append(t); frm.append(now[i]); how.append(np.full(len(i), len(names), np.int16)); names.append(name)
            new, frm, how = map(np.concatenate, (new, frm, how)); t, k = np.unique(new, return_index=True); frm, how = frm[k], how[k]
            t, own = self.settle(t); t, k = np.unique(t, return_index=True); frm, how = frm[own[k]], how[own[k]]
            at = np.searchsorted(seen, t); fresh = seen[np.minimum(at, len(seen) - 1)] != t
            if not fresh.any(): return seen, None
            self.layers.append((t[fresh], frm[fresh], [names[j] for j in how[fresh]])); seen = np.sort(np.concatenate([seen, t[fresh]]))

    def way_from_rest(self):
        """The fault is there before the first start, and nobody handles the key with care."""
        self.strict = False; return self.search(self.rest())[1]

    def story(self, s):
        """The moves that led to a state. The first entry is the state the walk began with."""
        out = []
        for states, frm, how in self.layers[::-1]:
            i = np.searchsorted(states, s)
            if i == len(states) or states[i] != s: continue
            if frm is None: break
            out.append(how[i]); s = frm[i]
        return [s] + out[::-1]


def well(option=None, danger="H45.A", outside=False, red=True, strict=False):
    """All parts well: (states, way past or None, the walk)."""
    w = Walk(option, danger, outside, red=red, strict=strict); states, way = w.search(w.rest()); return states, way and way[1:], w


CHAIN = ("KBS", "KBG", "KFO", "KGD", "STOP")      # what stands between a sensor and the lock


def faults(option=None, danger=None):
    """Every broken wire, welded contact, relay stuck in and device that says 'well' for ever, in the lines that act on the half. With a danger: only those between its sensors and the lock, the rest is the same for all."""
    w = Walk(option, danger or "H45.A"); made = sorted({t for l in w.lines for t in l["to"] if t[0] not in "=>"}); near = lambda c: danger is None or c.lstrip("/").startswith((*CHAIN, danger))
    return [("cut", l["key"]) for l in w.lines if near(l["to"][0].lstrip(">"))] + [("weld", (l["key"], c)) for l in w.lines for c in sorted(set(W.contacts(l["row"]))) if near(c)] + [("stuck", r) for r in made if near(r)] + [("frozen", d) for d in sorted({poles(c) for c in w.device if near(c)})]


def mark(option=None):
    """Fingerprint of the lines that act on the half and of this program: a changed circuit asks for a new walk."""
    lines = [[l["key"], l["from"], l["row"], l["to"]] for l in Walk(option).lines]; return hashlib.sha256((repr(lines) + Path(__file__).read_text(encoding="utf-8")).encode()).hexdigest()[:16]


def one(job):
    """The fault arrives: go on from every state that a healthy half can reach."""
    option, danger, outside, red, fault = job; key = job[:4]
    if key not in SOUND: SOUND[key] = well(*key, strict=True)
    states, _, h = SOUND[key]; w = Walk(option, danger, outside, fault, red); before = states[states & U(w.held) != 0] if fault[0] == "frozen" and fault[1].split()[0] in HANDS and w.held else states      # a switch sticks where it stands
    first, own = w.settle(before); seen, way = w.search(first)
    if way is None: return len(seen), None
    return len(seen), h.story(before[own[np.flatnonzero(first == way[0])[0]]])[1:] + ["FAULT"] + way[1:]


SOUND = {}


def walk_faults(option=None, danger="H45.A", outside=False, red=False, only=None):
    """(states walked, {fault: way past or None}). Without the red switch: it stands beside the main switch in every row, so each way with one is a way with the other."""
    F = only or faults(option)
    with ProcessPoolExecutor() as pool: R = list(pool.map(one, [(option, danger, outside, red, f) for f in F], chunksize=4))
    return sum(n for n, _ in R), dict(zip(F, [way for _, way in R]))


def report():
    o = ["<!-- written by lock_walk.py, do not edit -->", "# The start lock, every order of switching", "", "SIMULATED by `electronics/power/lock_walk.py` on the lines of `wiring.yaml`. A way past means: the box can be started by its button although a trip, a refusal or a danger lies behind and nobody has turned the key since.", "", f"Circuit and program: `{mark()}`. The first and the last row try every single fault; the others the faults between their sensors and the lock, because all the rest is the same.", "", "**What the walk takes for granted**", ""] + ["- " + r for r in RULES] + ["", "| Danger, buttons | All parts well: states | Way past | Single faults | States | Faults with a way past |", "| --- | --- | --- | --- | --- | --- |"]
    notes = []
    for d, out in [(d, False) for d in DANGERS] + [("H45.A", True)]:
        states, way, _ = well(None, d, out); n, R = walk_faults(None, d, out, only=None if d == "H45.A" else faults(None, d)); bad = {f: w for f, w in R.items() if w}
        o.append(f"| {W.C['inputs'][d.split('.')[0]]}{', half ' + d[-1] if '.' in d else ''}{'; buttons outside' if out else ''} | {len(states):,} | {', '.join(way) if way else 'none'} | {len(R)} | {n:,} | {len(bad) or 'none'} |"); print(o[-1], flush=True); notes += [f"- {d}, {f[0]} {f[1]}: {', '.join(w)}" for f, w in bad.items()]
    return "\n".join(o + ([""] + notes if notes else [])) + "\n"


if __name__ == "__main__":
    if sys.argv[1:] == ["compare"]:
        for o in options():
            states, way, _ = well(o); print(f"{o}: all parts well, {len(states):,} states: {'WAY PAST: ' + ', '.join(way) if way else 'no way past'}", flush=True)
            if not way: n, R = walk_faults(o); print(f"   {len(R)} single faults, {n:,} states: {sum(1 for w in R.values() if w)} with a way past")
    else: (W.HERE / "wiring" / "lock-walk.md").write_text(report(), encoding="utf-8", newline="\n")
