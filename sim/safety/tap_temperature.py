# SPDX-License-Identifier: GPL-3.0-or-later
"""How hot can the water at each tap get after each fault, and what stops it (SAF-18).
   python sim/safety/tap_temperature.py [--write]     --write renews tap_temperature.txt

Hand sums in steps of 0.1 s from tap_temperature.yaml. A mixer counts as a barrier only inside the limits its maker
publishes; outside them the script lets full hot water through. So "NOT SHOWN" means: no paper promises it, not: it will happen.
No product was tested."""
import math, sys
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
D = yaml.safe_load((HERE / "tap_temperature.yaml").read_text(encoding="utf-8"))
S, LIMIT, GRACE, DT, C = D["supply"], D["limit_c"], D["grace_s"], 0.1, 4186.0      # C: J per litre and K
STUCK, MOVED, LEAKS = "this tap's mixer stuck on hot", "this tap's limit stop moved up", "this tap's check valve leaks"
TSTAT, CUT, INLET = "tank thermostat stuck on", "heater cut-out dead", "heater inlet check valve leaks"
CSTUCK, CMOVED, LDEAD = "central mixer stuck on hot", "central mixer set too high", "limiter dead"


def burn_time(temp, who):
    """Seconds until a burn; inf below the table. Above it the last value stands."""
    p = sorted(D["burn_s"][who].items())
    if temp < p[0][0]: return math.inf
    for (a, ta), (b, tb) in zip(p, p[1:]):
        if temp <= b: return math.exp(math.log(ta) + (math.log(tb) - math.log(ta)) * (temp - a) / (b - a))
    return p[-1][1]


def vessel_l(volume, full, charge):
    """Water a pressure tank gives back until it is empty (Boyle)."""
    return volume * (1 - (charge + 1) / (full + 1))


def tank_c(g, faults):
    if TSTAT not in faults: return S["tank_c"]
    return S["relief_c"] if CUT in faults else g["cutout_c"]


def mixer(spec, setting, hot, cold, cold_there, flow, t, moved, steady=False):
    """Water leaving a working mixer: (°C, share of the flow, True if the maker's paper covers it)."""
    m = D["mixers"][spec]
    if cold > setting + 2: return cold, 1.0, True          # hot water in the cold pipe: no mixer can cool it
    if hot <= setting: return hot, 1.0, True
    if not m["known"]:
        if cold_there and steady and hot <= S["tank_max_setting_c"]: return min(hot, setting + 2), 1.0, True      # a limit stop at least holds in steady use
        return hot, 1.0, False
    if hot > m["max_hot_c"]: return hot, 1.0, False
    if flow < m["min_l_min"]: return hot, 1.0, False
    if not cold_there:
        if hot <= LIMIT: return hot, 1.0, True             # cannot scald, so nothing has to shut
        if hot - setting < m["shut_diff_k"]: return hot, 1.0, False
        left = max(0.0, 1 - t / m["shut_s"])
        return (min(hot, D["capped_c"]) if m["capped"] else hot), left, True
    up = D["spike"]["k"] if moved and t < D["spike"]["s"] else m["swing_k"]
    return min(hot, setting + up), 1.0, True


def run(design, tap, event, faults=()):
    """One event at one tap. Returns the result row; the course is in row['course'] as (s, °C, L/min)."""
    g, e, q0 = D["designs"][design], D["events"][event], D["taps"][tap]
    kind, tank, cold = e.get("flow", "alone"), tank_c(g, faults), S["cold_c"]
    q = q0[kind]
    if g["open_shut_taps"]: q = {"thin": q0["alone"]}.get(kind, q)
    if g["open_shut_taps"] and tap != "shower": q = max(q, 2.5)
    if g["topup_limited"] and kind == "three": q = max(q, 3.0 if tap == "shower" else 2.5)
    hv = S["heater_vessel"]; push = e.get("push")
    pushed = {None: math.inf, "pump": math.inf, "air": S["air_push_l"], "vessel": vessel_l(hv["volume_l"], hv["full_bar"], hv["precharge_bar"])}[push]
    check_ok = g["heater_check"] and INLET not in faults
    # A leaking check valve lets hot water from the heater's vessel creep into the cold branch before the tap opens
    crept = vessel_l(hv["volume_l"], hv["full_bar"], hv["precharge_bar"]) if LEAKS in faults else 0.0
    cen, course, covered, used, limited_at = g["central"], [], True, 0.0, None
    calm = event == "normal use at every setting"; asked = min(e.get("set_c", 99), g["set_c"])
    for i in range(int(D["watch_s"] / DT)):
        t = i * DT
        cold_there, c = not e["loss"], cold
        if push == "vessel" and not check_ok:              # the heater's vessel also pushes backwards into the cold pipes
            cold_there = True
            if used > S["cold_pipe_before_tank_water_l"][tap]: c = tank
        # the central mixer sees only the hot share of the flow
        qc = q * min(1.0, (asked - cold) / (cen["set_c"] - cold)) if cen and STUCK not in faults else q
        zone_only = push == "pump"                         # only this tap's cold branch is shut; the central mixer keeps its cold water
        h, share, ok1 = tank, 1.0, True
        if e.get("hot_lost"): h = cold
        elif cen and CSTUCK not in faults:
            cs = D["mixers"][cen["mixer"]]["top_setting_c"] if CMOVED in faults else cen["set_c"]
            h, share, ok1 = mixer(cen["mixer"], cs, tank, c, cold_there or zone_only, qc, t, True)
        if used < crept: c = max(c, h)
        if STUCK in faults: temp, s2, ok2 = h, 1.0, True
        else:
            spec, setting = g["local"][tap], asked
            if MOVED in faults: setting = D["mixers"][spec].get("top_setting_c", 50)
            temp, s2, ok2 = mixer(spec, setting, h, c, cold_there, q, t, not calm, calm)
        flow = q * min(share, s2) if used < pushed else 0.0
        if g["limiter"] and LDEAD not in faults:
            if temp > D["limiter"]["trip_c"] and limited_at is None: limited_at = t
            if limited_at is not None and t - limited_at >= D["limiter"]["shut_s"]: flow = min(flow, D["limiter"]["left_l_min"])
        if flow > 0.05:
            if temp > LIMIT and not (ok1 and ok2): covered = False
            course.append((t, temp, flow))
        used += flow * DT / 60
    return judge(design, tap, event, faults, course, covered)


def dose(course, who, window=math.inf):
    """1 or more: this water burns skin that stays under it for the window (s). The worst window counts."""
    d = [DT / burn_time(x, who) if x > LIMIT else 0.0 for _, x, _ in course]
    n = min(len(d), int(round(window / DT)) if window < math.inf else len(d)); now = best = sum(d[:n])
    for i in range(n, len(d)): now += d[i] - d[i - n]; best = max(best, now)
    return best


def judge(design, tap, event, faults, course, covered):
    g, loss = D["designs"][design], D["events"][event]["loss"]
    over = [(t, q) for t, x, q in course if x > LIMIT + 1e-9]
    late = [(t, q) for t, q in over if not loss or t >= GRACE - 1e-9]
    if not late: v = "PASS"
    elif g["limiter"] and LDEAD not in faults and all(q <= D["limiter"]["left_l_min"] for t, q in late if t >= over[0][0] + GRACE - 1e-9): v = "TRICKLE"
    else: v = "FAIL" if covered else "NOT SHOWN"
    r = D["reaction_s"]
    return dict(design=design, tap=tap, event=event, faults=tuple(faults), course=course, verdict=v, early=bool(over) and not late,
                peak=max((x for _, x, _ in course), default=S["cold_c"]), over_s=len(over) * DT,
                adult=dose(course, "adult_deep", r) >= 1, child=dose(course, "child_deep", r) >= 1, stay=dose(course, "adult_deep") >= 1)


def faults_of(design):
    g = D["designs"][design]
    return [k for k, f in D["faults"].items() if not f.get("needs") or g[f["needs"]]]


def singles(design, tap):
    """Every event with sound parts, and every broken part in normal use."""
    return [run(design, tap, e) for e in D["events"]] + [run(design, tap, "normal use at every setting", (f,)) for f in faults_of(design)]


def pairs(design, tap):
    """Every event behind every hidden broken part, and every two broken parts in normal use."""
    fs = faults_of(design); n = "normal use at every setting"
    return [run(design, tap, e, (f,)) for f in fs for e in D["events"] if e != n] + [run(design, tap, n, (a, b)) for i, a in enumerate(fs) for b in fs[i + 1:]]


def loop(flow, switch=True, cutout=True, drop=None, heater_l=None, lag=None, seconds=600, thermostat=None):
    """Loop shower heater. flow(t) in L/min. Returns peak °C at the hand shower, seconds over 49, and when what stopped it."""
    L = D["loop"]; V = heater_l or L["heater_l"]; drop = L["drop_k"] if drop is None else drop; lag = lag or L["cutout_lag_s"]
    ce, ua = L["element"]["j_per_k"], L["element"]["w_per_k"]
    out = L["start_c"]; bath = out; el = out + L["power_w"] / ua; feel = out; low = 0.0; tripped = None; peak, over, stopped = 0.0, 0.0, None
    for i in range(int(seconds / DT)):
        t = i * DT; q = flow(t)
        low = low + DT if q < L["switch_l_min"] else 0.0
        on = not (switch and low > L["switch_delay_s"])
        if not on and stopped is None: stopped = f"flow switch, {t:.0f} s"
        feel += (out - feel) * DT / lag
        if cutout and tripped is None and feel >= L["cutout_c"]: tripped = t; stopped = stopped or f"cut-out, {t:.0f} s"
        if tripped is not None or thermostat and feel > thermostat: on = False
        heat = ua * (el - out); el += ((L["power_w"] if on else 0.0) - heat) * DT / ce
        back = bath - drop if q > 0 else out
        out += (heat + q / 60 * C * (back - out)) * DT / (V * C)
        out = min(out, 100.0)
        if q > 0:
            bath += q / 60 * (out - bath) * DT / L["water_l"]
            peak = max(peak, out); over += DT if out > LIMIT else 0.0
    return dict(peak=peak, over_s=over, stopped=stopped or "nothing")


def pause(t, a=60, b=120): return 0.0 if a <= t < b else D["loop"]["flow_l_min"]


LOOP_CASES = {          # name: (flow, flow switch sound, cut-out sound, extra)
    "steady 8 L/min": (lambda t: 8, True, True, {}),
    "steady, water cools only 2 K on its way": (lambda t: 8, True, True, dict(drop=2)),
    "screen clogs to 4.1 L/min": (lambda t: 8 if t < 60 else 4.1, True, True, {}),
    "screen clogs to 2 L/min": (lambda t: 8 if t < 60 else 2, True, True, {}),
    "pump stops for a minute, then runs": (pause, True, True, {}),
    "flow switch stuck, steady": (lambda t: 8, False, True, {}),
    "cut-out stuck, steady": (lambda t: 8, True, False, {}),
    "hot cleaning run asked for, cut-out sound": (lambda t: 8, True, True, dict(drop=0)),
    "PAIR flow switch stuck, clogs to 2 L/min": (lambda t: 8 if t < 60 else 2, False, True, {}),
    "flow switch stuck, pump stops, then runs": (pause, False, True, {}),
    "PAIR cut-out stuck, clogs to 2 L/min": (lambda t: 8 if t < 60 else 2, True, False, {}),
    "cut-out stuck, water cools only 2 K": (lambda t: 8, True, False, dict(drop=2)),
    "PAIR cut-out stuck, hot cleaning run": (lambda t: 8, True, False, dict(drop=0)),
    "PAIR both stuck, clogs to 2 L/min": (lambda t: 8 if t < 60 else 2, False, False, {}),
    "PROPOSED flow switch stuck, pump stops, then runs": (pause, False, True, dict(heater_l=1.5, thermostat=42)),
    "PROPOSED cut-out stuck, water cools only 2 K": (lambda t: 8, True, False, dict(drop=2, heater_l=1.5, thermostat=42)),
    "PROPOSED cut-out stuck, pump stops, then runs": (pause, True, False, dict(heater_l=1.5, thermostat=42)),
}


def loop_volume_needed():
    """Smallest heater content (L) that keeps the water left in it at 49 °C or less when the flow switch is stuck and the pump stops."""
    v = 0.1
    while loop(pause, False, True, heater_l=v)["peak"] > LIMIT: v += 0.1
    return round(v, 1)


def text():
    o = ["SAF-18: temperature at each tap after each event. Output of tap_temperature.py. CALCULATED from published limits and ASSUMED inputs; nothing measured.",
         "PASS: never over 49 °C, or not later than 5 s after the cold water is lost. FAIL: over 49 °C although each part does what its paper says.",
         "NOT SHOWN: outside what a maker promises, so full hot water is counted. TRICKLE: over 49 °C but under 1 L/min.",
         "'!' behind PASS: over 49 °C inside the 5 s. Burn within %g s: a = adult, c = child, deep burn. 's' = an adult who does not move away." % D["reaction_s"], ""]
    o.append("1. SECONDS UNTIL A BURN"); o.append("  °C   adult deep  adult first  child deep")
    for x in (45, 49, 50, 52, 55, 57, 60, 65, 70, 80, 88):
        o.append(f"  {x:<4} " + " ".join(f"{(f'{burn_time(x, w):.0f}' if burn_time(x, w) >= 10 else f'{burn_time(x, w):.1f}') if burn_time(x, w) < math.inf else '-':>11}" for w in ("adult_deep", "adult_first", "child_deep")))
    o += ["", "2. MAY THE MIXER BE TRUSTED TO SHUT? hot water minus mixed water, K, against what the maker asks"]
    for h in (55, 57, 59, 60, 63):
        o.append(f"  hot {h} °C: " + "; ".join(f"set {s}: {h - s} K, " + ", ".join(f"{n.split('_')[0].capitalize()} {'yes' if h - s >= D['mixers'][n]['shut_diff_k'] else 'NO'}" for n in ("caleffi_5213", "rada_215_t3")) for s in (49, 45, 43)))
    hv = S["heater_vessel"]; v = vessel_l(hv["volume_l"], hv["full_bar"], hv["precharge_bar"])
    o += ["", f"3. HOT WATER THAT STILL COMES when the cold is gone: heater's 3 L vessel gives {v:.2f} L = {v / 5 * 60:.0f} s of shower at 5 L/min.",
          f"   Pump's 5 L tank gives {vessel_l(S['pump_vessel_l'], hv['full_bar'], hv['precharge_bar']):.2f} L before that, to both sides.",
          "   Through a mixer that shuts in a straight line in 2 s: %.0f mL, in 5 s: %.0f mL (5 L/min)." % (5 / 60 * 2 / 2 * 1000, 5 / 60 * 5 / 2 * 1000),
          "   Thermostat stuck: 60 to 88 °C takes " + " / ".join(f"{S['tank_l'] * C * 28 / w / 60:.0f} min at {w} W" for w in S["heater_w"]) + ", without losses or draws."]
    for d, g in D["designs"].items():
        o += ["", f"4. DESIGN {d}", f"   {g['note']}", "   " + f"{'':42}" + "".join(f"{t:>27}" for t in D["taps"]), "   " + f"{'':42}" + "   peak   s>49  result     " * 3]
        rows = {t: singles(d, t) for t in D["taps"]}
        for k in range(len(rows["shower"])):
            r0 = rows["shower"][k]; line = "   " + f"{(r0['faults'][0] if r0['faults'] else r0['event']):42}"
            for t in D["taps"]:
                r = rows[t][k]
                line += f"{r['peak']:7.1f}{('all' if r['over_s'] > D['watch_s'] - 1 else format(r['over_s'], '.0f')):>6}  " + f"{r['verdict'] + ('!' if r['early'] else '') + (' ' + 'a' * r['adult'] + 'c' * r['child'] + 's' * r['stay'] if r['child'] or r['stay'] else ''):<12}"
            o.append(line.rstrip())
        for t in D["taps"]:
            p = pairs(d, t); bad = [r for r in p if r["verdict"] != "PASS"]
            o.append(f"   {t}: single {sum(r['verdict'] != 'PASS' for r in rows[t])} of {len(rows[t])} do not pass; pairs, hidden fault first, {len(bad)} of {len(p)} do not pass")
        if d.startswith("D"):
            o.append("   Pairs at the shower that do not pass:")
            o += [f"     {' + '.join(r['faults']) + ('' if r['event'].startswith('normal') else ' + ' + r['event'])}: {r['peak']:.0f} °C, {r['verdict']}" for r in pairs(d, "shower") if r["verdict"] != "PASS"]
            o.append("   Pairs at the shower that pass, but with water over 49 °C inside the 5 s: " + str(sum(r["early"] for r in pairs(d, "shower"))))
    o += ["", "5. LOOP SHOWER HEATER, 1.7 kW. Its size, stored heat and switch delays are ASSUMED; no product is chosen. PROPOSED: 1.5 L heater with its own 42 °C thermostat.",
          "   One pass warms the water by " + ", ".join(f"{D['loop']['power_w'] * 60 / (q * C):.1f} K at {q} L/min" for q in (8, 5, 4, 2, 1)), f"   {'':50}   peak   s>49  what stopped it"]
    for n, (f, s, c, x) in LOOP_CASES.items():
        r = loop(f, s, c, **x); o.append(f"   {n:50}{r['peak']:7.1f}{r['over_s']:7.0f}  {r['stopped']}{'' if r['peak'] <= LIMIT else '   <- over 49 °C'}")
    o.append(f"   Flow switch stuck and pump stopped: stays at 49 °C or less only if the heater holds {loop_volume_needed():.1f} L or more (with the ASSUMED lag).")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    out = text(); print(out, end="")
    if "--write" in sys.argv: (HERE / "tap_temperature.txt").write_text(out, encoding="utf-8")
