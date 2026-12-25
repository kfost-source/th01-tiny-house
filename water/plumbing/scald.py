# SPDX-License-Identifier: GPL-3.0-or-later
"""How hot can the water at a tap get, for six ways to stop scalding, when one thing fails?  python water/plumbing/scald.py
Water moves through the pipe in slices without mixing (hard case). A mixer that works holds its setting + 2 K. When the cold water is lost NO mixer is counted on:
its maker's promise to shut is left out, and it passes hot water as it comes. So a way passes here only by something other than that promise."""
import itertools, json, math
from pathlib import Path
import empties as C
HERE = Path(__file__).parent; D = C.load(); DT = .05
HOT, COLD, LIMIT, Q = 65.0, 18.0, 49.0, 0.10           # C, C, C (SAF-18), L/s = 6 L/min
VESSEL = 2.0                                           # L that the heater's 5 L vessel still pushes out when the cold water is gone: 1.2 L with 3 L (reports/gate-3/tap-temperature.md), in proportion
COIL = min(C.behind_mixer(D, "TS-106").values())       # litres from the second probe to the nearest tap, since the shower valve moved: the shower
TRIP = dict(at=46.0, low=1.0, tau=1.0, relay=1.0, valve=1.0)      # set point; a probe may read 1 K too low; thin bare probe; relay and spring-shut valve together 2 s: ASSUMED, demands on the parts

# Each way: tank temperature, central mixer setting, tap mixer setting, wired trip, limiter at the tap (trip C, seconds, trickle L/s), heat store apart from drinking water
WAYS = {
 "1 One mixer at each tap, 49 C (first concept)": dict(tap=49),
 "2 One mixer at each tap, 43 C": dict(tap=43),
 "3 Mixer 43 C and a self-shutting limiter behind it": dict(tap=43, limiter=(47, 3, .95 / 60)),
 "4 Two mixers in a row, 45 and 43 C": dict(central=45, tap=43),
 "5 One central mixer at 43 C and two wired trips": dict(central=43, tap=None, trip=True),
 "6 Tank at 46 C by day, one hour at 60 C at night behind a shut valve": dict(tap=43, tank=46, cutout=49, night=True),
 "7 Heat kept in a separate closed store at 48 C, tap water heated on its way": dict(tap=43, tank=46, cutout=50, apart=True),
}
EVENTS = {
 "nothing fails": {}, "tap mixer stuck on hot": dict(tap_stuck=1), "central mixer stuck on hot": dict(central_stuck=1), "cold water lost": dict(cold_lost=1),
 "cold half lost, mixture slowly hotter": dict(creep=1), "thermostat stuck on": dict(thermostat=1), "trip A dead": dict(a_dead=1), "trip B dead": dict(b_dead=1), "hot valve XV-105 stuck open": dict(valve_dead=1), "second hot valve XV-106 stuck open": dict(b_valve=1), "house valve XV-102 stuck open": dict(house=1), "one check valve at the heater leaks": dict(check_leaks=1),
 "cold by-pass HV-102 stuck open": dict(bypass=1), "by-pass check CV-103 leaks": dict(cv103=1), "mixer feed check CV-102 leaks": dict(cv102=1), "mixer's own check leaks": dict(own=1), "flow limiter FL-101 lets everything through": dict(no_limit=1),
}
# Ordinary states, not faults: each is combined with every dead part. Cold water goes away at every power cut, leak alarm, empty tank or pump stop
LOSS = {"cold there": {}, "cold gone": dict(cold_lost=1), "cold weak": dict(creep=1)}; STARTS = ((None, .10), (20.0, .10), (None, 1 / 6), (20.0, 1 / 6))      # pipe warm or cooled to 20 C; 6 L/min, and 10, the most the flow limiter lets through


OPEN = 13 / 60                                         # L/s that shower and kitchen draw together without the limiter


def cold_tap(e):
    """Hot water that runs BACKWARDS out of the hot main to an open COLD tap when the cold water is gone. Two ways: through the by-pass, or through the mixer's cold port. Every barrier on a way must fail."""
    if not e.get("cold_lost"): return COLD
    by_pass = e.get("bypass") and e.get("cv103") and e.get("cv102"); mixer = e.get("own") and e.get("cv102")
    if e.get("no_by_pass_checks"): by_pass = e.get("bypass")                # as drawn before the fourth review
    return HOT if (by_pass or mixer) and VESSEL > .42 else COLD             # .42 L of pipe to the nearest cold tap


def run(w, e, mix=None, start=None, Q=Q):
    """Highest temperature at the tap, seconds and litres above 49 C within 60 s."""
    tank = w.get("tank", HOT)
    if e.get("thermostat"): tank = w.get("cutout", 80.0)
    if w.get("night") and (e.get("valve_dead")): tank = 60.0                       # the hour at 60 C, valve did not shut
    lost = e.get("cold_lost"); left = VESSEL if lost and not w.get("apart") else (0 if lost else 1e9)
    central, tap = w.get("central"), w["tap"] or 1e3; trip = w.get("trip")
    # Trip A shuts XV-105 before the central mixer and the house valve XV-102. Trip B, with its own probe and relay, shuts XV-106 behind the coil. Either stops the flow, if its parts live
    a_stops = not (e.get("a_dead") or e.get("valve_dead") or (e.get("house") and e.get("creep"))); b_stops = not (e.get("b_dead") or e.get("b_valve"))
    # check valve: two separate ones in a row in way 5, so one leaking does nothing (both leaking: not held, see report); a single one lets 1.2 L of tank water into the cold pipe
    backwards = e.get("check_leaks") and not w.get("trip") and not w.get("apart")
    n = max(1, round((COIL if central else .05) / (Q * DT))); start = start or (central + 2 if central else tank); pipe = [start] * n
    probe = start if central else tank; shut_at = None; flow_out = 0; peak = 0; sec = lit = 0; t = 0; lim = None
    while t < 60:
        q = Q
        if left <= 0: break
        feed = tank
        if central:
            if e.get("central_stuck") or lost: m = feed
            elif e.get("creep"): m = min(mix, feed)
            else: m = min(central + 2, feed)
        else: m = feed
        if trip:
            probe += (m - probe) * DT / TRIP["tau"]
            if shut_at is None and probe >= TRIP["at"] + TRIP["low"]: shut_at = t + TRIP["relay"] + TRIP["valve"]
            if shut_at is not None and t >= shut_at and (a_stops or b_stops): break
        pipe.append(m); at = pipe.pop(0)
        if e.get("tap_stuck") or lost or e.get("creep"): out = at             # creep: the shared cold pipe is weak, so the tap mixer is not counted either
        else: out = min(tap + 2, at)
        if backwards and flow_out < VESSEL: out = tank                        # hot water in both inlets
        if w.get("limiter") and out > w["limiter"][0] + 1:
            lim = lim if lim is not None else t
            if t - lim >= w["limiter"][1]: q = w["limiter"][2]
        peak = max(peak, out)
        if out > LIMIT + 1e-9: sec += DT; lit += q * DT
        left -= q * DT; flow_out += q * DT; t += DT
    if w.get("trip"): peak = max(peak, cold_tap(e))
    return dict(peak_c=round(peak, 1), seconds_over_49=round(sec, 1), litres_over_49=round(lit, 2))


def table():
    out = {}
    for w, a in WAYS.items():
        out[w] = {}
        for e, b in EVENTS.items():
            if ("central" in e or "creep" in b) and not a.get("central"): continue
            if ("trip" in e or "XV-106" in e or "HV-102" in e or "CV-10" in e or "own" in e or "FL-101" in e or "XV-102" in e) and not a.get("trip"): continue
            if "XV-105" in e and not (a.get("trip") or a.get("night")): continue
            if "check" in e and a.get("apart"): continue
            out[w][e] = max((run(a, b, m) for m in range(46, 66)), key=lambda r: (r["peak_c"], r["seconds_over_49"])) if "creep" in b else run(a, b, Q=OPEN if "no_limit" in b else Q)
    return out


def worst(a, e):
    """Highest temperature over all starts, flows and mixtures."""
    mixes = [x / 4 for x in range(184, 264)] if "creep" in e else (None,)
    return max(run(a, e, m, st, q)["peak_c"] for m in mixes for st, q in STARTS + (((None, OPEN), (20.0, OPEN)) if "no_limit" in e else ()))


def hidden(way):
    """Every ordinary state together with every single dead part."""
    a = WAYS[way]; dead = {k: v for k, v in EVENTS.items() if not v.keys() & {"cold_lost", "creep"}}
    return {f"{n}, {l}": worst(a, e | x) for n, e in dead.items() for l, x in LOSS.items()}


def pairs(way):
    """Two dead parts at once, together with the worst ordinary state."""
    a = WAYS[way]; dead = {k: v for k, v in EVENTS.items() if v and not v.keys() & {"cold_lost", "creep"}}; bad = []
    for (n1, e1), (n2, e2) in itertools.combinations(dead.items(), 2):
        p = max(worst(a, e1 | e2 | x) for x in LOSS.values())
        if p > LIMIT: bad.append((n1, n2, p))
    return bad


def slug(tau, start=20.0, q=1 / 6, lo=49.05, hi=80, act=None):
    """Litres hotter than 49 C that pass the probe before the valve is shut: worst over all temperatures the mixture may jump to."""
    at = TRIP["at"] + TRIP["low"]; act = TRIP["relay"] + TRIP["valve"] if act is None else act; return max(q * (tau * math.log((T - start) / (T - at)) + act) for T in (lo + i / 20 for i in range(int((hi - lo) * 20))))


def store():
    """Way 7: how many 12 L showers at 40 C does 15 L of store give, if it stays layered and the exchanger needs 4 K?"""
    o = {}
    for cold in (18, 8): o[f"cold water {cold} C"] = round(15 * (48 - (cold + 4)) / (12 * (40 - cold)), 1)
    o["exchanger_kw_at_5_l_min"] = round(5 / 60 * 4186 * 22 / 1000, 1); o["saves_standby_kwh_day"] = round(35 / 39 * ((65 - 21) - (48 - 21)) * 24 / 1000, 2); return o


if __name__ == "__main__":
    T = table(); P = {w: pairs(w) for w in WAYS if WAYS[w].get("trip")}; S = {f"probe {tau} s": round(slug(tau), 2) for tau in (.5, 1, 1.5, 2, 3)}; H = {w: hidden(w) for w in P}
    r = dict(limit_c=LIMIT, tank_c=HOT, litres_probe_to_nearest_tap=COIL, single_faults=T, ordinary_state_and_one_dead_part=H, pairs_over_49=P, litres_past_the_probe=S, separate_store=store())
    (HERE / "scald.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); L = []
    for w, ev in T.items():
        bad = [e for e, v in ev.items() if v["peak_c"] > LIMIT]; L.append(f"{w}: {len(ev) - len(bad)} of {len(ev)} stay at 49 C or less"); L += [f"    {e:46} {v['peak_c']:5.1f} C  {v['seconds_over_49']:5.1f} s  {v['litres_over_49']:5.2f} L over 49" for e, v in ev.items()]
    L += [f"any ordinary state with one dead part, cold or warm start, 6 or 10 L/min, {w}: {sum(v <= LIMIT for v in h.values())} of {len(h)} at 49 C or less, highest {max(h.values())}" for w, h in H.items()]
    L += [f"litres past the second probe with a 1 s probe, by seconds of relay and valve together: { {a: round(slug(1, act=a), 2) for a in (1, 2, 2.5, 3)} }"]
    L += [f"pairs of dead parts over 49 C, {w}: {p}" for w, p in P.items()] + [f"litres past the probe before the valve is shut: {S}; room to the nearest tap {COIL} L", f"separate store: {store()}"]
    (HERE / "scald.txt").write_text("\n".join(L) + "\n", encoding="utf-8"); print("\n".join(L))
