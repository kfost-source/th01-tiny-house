# SPDX-License-Identifier: GPL-3.0-or-later
"""Can two sleepers get out when the fire starts in their bed? A HAND SUM with thousands of random mixes, not a fire model.
  python3 sim/fire/bed_fire.py        writes bed_fire.txt here. Inputs, labels and sources: bed_fire.yaml, inputs.yaml, options.yaml

The bed space is one box with a hot smoky layer on top. Smoke leaves over the open door and, once open, the windows. The fire is a point on the bed that sends out 30% of its heat;
each person lies, gets up, goes and climbs along a drawn path, and gathers heat on the way. Three ways out: sun window, far window, bed door (and then the front door)."""
import math, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, yaml

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]
import escape as E  # noqa: E402

B = yaml.safe_load((HERE / "bed_fire.yaml").read_text(encoding="utf-8")); P = B["people"]; HOUSES = list(B["houses"]); DT = .25; END = 300.
FREE, EXT, HC, PL = (E.val(E.M, k) for k in ("free_volume", "extinction", "heat_of_combustion", "plume")); CD = E.val(E.M, "opening_flow")


def draw(n=None, seed=7):
    """One set of random fires and people, used for every measure, so that they are compared like with like."""
    n = n or B["draws"]; g = np.random.default_rng(seed); u = lambda d: np.exp(g.uniform(*np.log(d["r"]), n)) if d.get("log") else g.uniform(*d["r"], n)
    d = {k: u(P[k]) for k in ("alarm_lag", "crawl", "open_window", "push_window", "door_push")} | {k: np.stack([u(P[k]), u(P[k])]) for k in ("wake", "climb", "door_step")}
    S = B["spray"]; return d | dict(grow=g.uniform(0, 1, n), cap=g.uniform(0, 1, n), fx=g.uniform(0, 1, n), fy=g.uniform(0, 1, n), loss=g.uniform(*E.M["heat_loss"]["r"], n), soot=np.exp(g.uniform(*np.log(E.M["soot_yield"]["r"]), n)),
                                    head=g.uniform(0, 1, n), confirm=u(S["confirm"]), dies=u(S["dies"]), hit=g.uniform(0, 1, n), n=n)


def smoke(h, Q, d, alarm, shut, win_open, on, opened=1e9, closed=1e9):
    """Layer height, C, ppm, darkness of the layer and of the space if stirred, for every time step. shut: when the bed door closes; opened to closed: a person opens it again, passes, and it shuts; win_open: when a window opens."""
    n = d["n"]; a = FREE * h["length"] * h["width"]; H = h["ceiling"]; tot = a * (H - h["floor"]); N = Q.shape[0]; V = np.full(n, 1e-6); m = V * E.RHO; s = np.zeros(n); co = np.zeros(n); out = {k: np.zeros((N, n), np.float32) for k in "zTckmo"}
    w_door = (h["door"]["y"][1] - h["door"]["y"][0]) * d.get("drape", 1.); w_win = h["sun"][1] - h["sun"][0]
    for i in range(N):
        t = i * DT; z = np.clip(H - V / a, h["floor"], H); T = E.PER * V / m; hot = np.maximum(T - E.TA, 0) / E.TA; me = PL * np.cbrt(Q[i]) * np.maximum(z - h["mattress"], 0) ** (5 / 3); dV = Q[i] * (1 - d["loss"]) / (E.PER * E.CP)
        gap = lambda top, sill, w: 2 / 3 * CD * w * np.sqrt(2 * E.G * hot) * np.clip(top - np.maximum(z, sill + .45 * (top - sill)), 0, None) ** 1.5
        ajar = (t < shut) | ((t >= opened) & (t < closed)); vd = np.where(ajar, gap(h["door"]["top"], h["floor"], w_door), 0); vw = np.where(t >= win_open, gap(h["top"], h["sill"], w_win), 0); full = z <= h["floor"] + .05; vo = np.minimum(np.maximum(vd + vw, np.where(full, dV, 0)), .5 * V / DT); f = vo / V
        k = EXT * s / V; out["z"][i], out["T"][i], out["c"][i], out["k"][i], out["m"][i] = z, T - 273, co / m * 29 / 28 * 1e6, k, EXT * s / tot; out["o"][i] = vd / V * s
        V = np.clip(V + DT * (me / E.RHO + dV - vo), 1e-6, tot); m = np.maximum(m + DT * (me - f * m), 1e-9); b = Q[i] / HC; s = np.maximum(s + DT * (d["soot"] * b - f * s), 0); co = np.maximum(co + DT * (.018 * b - f * co), 0)
    return out


def seg(px, py, ax, ay, bx, by):
    q = np.clip(((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / max((bx - ax) ** 2 + (by - ay) ** 2, 1e-9), 0, 1); return np.hypot(px - ax - q * (bx - ax), py - ay - q * (by - ay))


def paths(h):
    """Way of each sleeper to each way out: corner points. The last one is where the person climbs or steps through."""
    x0 = B["sleepers"]["head_x"]; ya, yb = B["sleepers"]["y"]; sx, fx = np.mean(h["sun"]), np.mean(h["far"]); lane = (h["bed"][3] + h["width"]) / 2; dy = np.mean(h["door"]["y"]); L = h["length"]
    return [dict(sun=[(x0, y), (sx, .10)], far=[(x0, y), (fx, h["width"] - .15)], door=[(x0, y), (1.1, lane), (L - .1, dy)]) for y in (ya, yb)]


def length(p): return sum(math.dist(a, b) for a, b in zip(p, p[1:]))


def choose(plan, h, fx, person):
    """Which way each person takes, one array of names. windows: each their own. rule: 'fire at the head end, go by the door; at the foot end, go by your window'. """
    own = ("sun", "far")[person]; n = fx.size
    if plan == "windows": return np.full(n, own)
    if plan == "door": return np.full(n, "door")
    return np.where(fx < h["length"] / 2, "door", own)


def simulate(house, bedding="legal, ordinary", plan="windows", door="shuts", detect="both", push=False, spray=False, d=None, hit=None, detail=False, reclose=True, slow=1., grow=1., door_head=0., jam=0., auto=False, alarm_at=None, shut_at=None, mix=False, drop=0.):
    """Everything counted from ignition; results from the alarm. door: open (stays open), shuts (at the alarm, as adopted), absent. alarm_at, shut_at: times worked out elsewhere (bed_door.py); d["drape"]: share of the doorway that a curtain leaves open. mix: smoke is stirred through the whole bed space from the start, no clean air below; "hot": the same, but as hot as the layer was. drop: m that the smoke hangs lower than the sum says."""
    d = d or draw(); n = d["n"]; h = B["houses"][house]; f = B["fire"][bedding]; lr = np.log(f["growth"]); al = grow * np.exp(lr[0] + d["grow"] * (lr[1] - lr[0])); cap = f["cap"][0] + d["cap"] * (f["cap"][1] - f["cap"][0]); t = np.arange(0, END, DT)[:, None]
    fx = h["bed"][0] + d["fx"] * (h["bed"][1] - h["bed"][0]); fy = h["bed"][2] + d["fy"] * (h["bed"][3] - h["bed"][2]); Q = np.minimum(al * t * t, cap)
    far = np.full(n, 1e9); q0 = smoke(h, Q[:400], d, far, far if door != "none" else far, far, far)      # until the alarm nothing else happens
    ring = np.argmax((q0["k"] >= E.val(E.X, "alarm_extinction")) & (h["ceiling"] - q0["z"] > .05), 0) * DT; alarm = ring + d["alarm_lag"] + (0 if detect == "both" else P["late"][detect])
    if alarm_at is not None: alarm = alarm_at
    on = np.full(n, 1e9)
    if spray:
        on = alarm + d["confirm"]; reach = B["spray"]["reaches"]["v"] if hit is None else hit; good = d["hit"] < reach; Q = np.where((t > on) & good, np.minimum(al * on * on, cap) * np.exp(-(t - on) / d["dies"]), Q)
    ways = paths(h); sleep = B["sleepers"]; go = []; mv = []; pick = [choose(plan, h, fx, i) for i in (0, 1)]
    r_flame = np.sqrt(Q / B["flame_kw_m2"] / math.pi); flux = lambda r: B["radiant_share"] * Q / (4 * math.pi * np.maximum(r, .2) ** 2)
    for i in (0, 1):      # asleep: the nearest part of the body. Pain wakes too
        r = seg(fx, fy, sleep["head_x"], sleep["y"][i], sleep["feet_x"], sleep["y"][i]); hurt = np.where((flux(r) >= B["pain"]).any(0), np.argmax(flux(r) >= B["pain"], 0) * DT + 3, 1e9); go.append(np.minimum(alarm + slow * d["wake"][i], hurt + 5)); mv.append(r)
    shut = alarm + P["door_shuts"] if door == "shuts" else np.full(n, 1e9); shut = shut if shut_at is None else shut_at; open_t = d["push_window" if push else "open_window"]; win = np.full(n, 1e9); arrive = []
    sprung = alarm + 5 if auto else np.full(n, 1e9); wait = lambda a: np.minimum(a + open_t, np.maximum(a, sprung))      # auto: both windows swing open by themselves 5 s after the alarm
    for i in (0, 1):
        D = {k: length(p) / d["crawl"] for k, p in ways[i].items()}; arrive.append(go[i] + np.select([pick[i] == k for k in D], list(D.values()))); win = np.where(pick[i] != "door", np.minimum(win, wait(arrive[i])), win)
    door_wait = np.zeros(n); both = (pick[0] == "door") & (pick[1] == "door"); done = []; pushed = np.full(n, 1e9)
    order = arrive[1] <= arrive[0]      # who comes to the door first
    for i in (0, 1):
        via = pick[i] == "door"; need_push = np.where(via & (arrive[i] > shut), d["door_push"] + jam, 0); o = np.where(via, arrive[i] + need_push + d["door_step"][i], wait(arrive[i]) + d["climb"][i]); pushed = np.where(via & (need_push > 0), np.minimum(pushed, arrive[i] + need_push), pushed); done.append(o)
    first, second = np.where(order, done[1], done[0]), np.where(order, done[0], done[1]); late = np.where(both, np.maximum(second, first + d["door_step"].mean(0)), second); done = [np.where(order, late, done[0]), np.where(order, done[1], late)]
    win = np.minimum(win, sprung)
    q = smoke(h, Q, d, alarm, shut, win, on, opened=pushed, closed=np.where(pushed < 1e8, np.maximum(*[np.where(pick[i] == "door", done[i], 0) for i in (0, 1)]) + 3, 1e9) if reclose is True else 0. if reclose == "blocked" else 1e9); stirred = np.broadcast_to((t >= on) | bool(mix), q["k"].shape); part = np.where(stirred, q["m"] / np.maximum(q["k"], 1e-9), 1) if mix is True else 1.; q = q | dict(z=q["z"] - drop, T=20 + (q["T"] - 20) * part, c=q["c"] * part); lie = []; dose_ok, smoke_ok, smoke_act, touch = [], [], [], []; end = []
    # spray stirs the smoke whether it hits or not; that thins it, but there is no clean air below it, and we leave it as hot as the layer was
    for i in (0, 1):
        X = np.full((t.size, n), np.nan); Y = X.copy(); hd = X.copy(); bad_r = X
        for k, p in ways[i].items():      # where this person is at each moment
            u = pick[i] == k; s = np.clip((t - go[i]) * d["crawl"], 0, length(p)); acc = 0.; x = np.full_like(X, p[0][0]); y = np.full_like(X, p[0][1])
            for a, b in zip(p, p[1:]): l = math.dist(a, b); w = np.clip((s - acc) / l, 0, 1); x = np.where(s > acc, a[0] + w * (b[0] - a[0]), x); y = np.where(s > acc, a[1] + w * (b[1] - a[1]), y); acc += l
            low = h["mattress"] + .3; mid = h["sill"] + (1 / 3 + d["head"] / 3) * (h["top"] - h["sill"]) if k != "door" else h["floor"] + (h["door_head"] + door_head) * np.ones(n); X = np.where(u, x, X); Y = np.where(u, y, Y); hd = np.where(u, np.where(t < go[i], low, mid), hd)
        r = np.where(t < go[i], mv[i], np.hypot(X - fx, Y - fy)); g = np.where(flux(r) > 1.0, flux(r) ** B["burn"]["n"], 0) / (B["burn"]["k"] * 60) * DT; dose = np.cumsum(g, 0); near = (r < r_flame + B["contact"]) & (t >= go[i] + 2)      # 2 s to roll away from where one lay
        lie.append(((r < r_flame + B["contact"]) & (t < done[i])).any(0))      # the flames touch this person at some moment, asleep or not
        K = np.where(stirred, q["m"], q["k"]); inside = (q["z"] < hd) | stirred; awake = t >= alarm
        strict = (inside & ((K >= 1) | (q["T"] >= 60) | (q["c"] >= E.LIM["co_ppm"])) | (q["T"] >= 185)) & awake; act = (inside & ((K >= 3) | (q["T"] >= 60) | (q["c"] >= E.LIM["co_ppm"])) | (q["T"] >= 185)) & awake
        when = lambda m: np.where(m.any(0), np.argmax(m, 0) * DT, END); dose_ok.append(when((dose >= 1) | near)); smoke_ok.append(when(strict)); smoke_act.append(when(act))
    below = EXT * np.cumsum(q["o"], 0) * DT / B["lower_room"]["volume"]; dark = np.where((below >= 1).any(0), np.argmax(below >= 1, 0) * DT, END)      # sight in the lower room, for those who leave by the bed door
    front = h["to_front"] / h["walk"] + B["lower_room"]["front_door"]; down = (h["sill"] + E.I["road_to_floor"]) / E.val(E.X, "ladder_speed"); foot = [done[i] + np.where(pick[i] == "door", front, down) for i in (0, 1)]
    for i in (0, 1): miss = (pick[i] == "door") & (dark < foot[i]); smoke_ok[i] = np.where(miss, np.minimum(smoke_ok[i], done[i] - .01), smoke_ok[i])
    out = np.maximum(*done); lim = lambda i, s: np.minimum(dose_ok[i], s[i]); safe = np.all([lim(i, smoke_ok) >= done[i] for i in (0, 1)], 0); able = np.all([lim(i, smoke_act) >= done[i] for i in (0, 1)], 0); warm = np.all([dose_ok[i] >= done[i] for i in (0, 1)], 0)
    left = np.minimum(lim(0, smoke_ok), lim(1, smoke_ok)) - alarm; r = dict(left=left, need=out - alarm, spare=np.min([lim(i, smoke_ok) - done[i] for i in (0, 1)], 0), safe=safe, able=able, heat=warm, touched=lie[0] | lie[1], alarm=alarm, ground=np.maximum(*foot) - alarm, kw=al * alarm ** 2)
    if detail: r |= dict(fx=fx, fy=fy, pick=pick, heat_t=np.minimum(*dose_ok) - alarm, smoke_t=np.minimum(*smoke_ok) - alarm, act_t=np.minimum(*smoke_act) - alarm, onset=on, Q=Q, q=q)
    return r


def smoulder(house, air):
    """Minutes until the carbon monoxide dose of B14 is reached in the shut bed space, and the ppm then."""
    s = B["smoulder"]; h = B["houses"][house]; v = FREE * h["length"] * h["width"] * (h["ceiling"] - h["floor"]); r = []
    for t0, room in s["tests"]:
        c2 = 3 * s["dose_limit"] / t0 ** 3 * room      # % x m3 per min2: content of the room = c2 t^2 with no air change, so its dose is c2 t^3 / 3 / room
        c = dose = 0.; t = 0.; dt = .05
        while dose < s["dose_limit"] and t < 400: c += dt * (2 * c2 * t - c * air * .06) / v; dose += c * dt; t += dt
        r.append((t, 1e4 * c))
    return r


def at_minute(house, air, minute):
    s = B["smoulder"]; h = B["houses"][house]; v = FREE * h["length"] * h["width"] * (h["ceiling"] - h["floor"]); o = []
    for t0, room in s["tests"]:
        c2 = 3 * s["dose_limit"] / t0 ** 3 * room; c = dose = 0.
        for i in range(int(minute / .05)): c += .05 * (2 * c2 * i * .05 - c * air * .06) / v; dose += c * .05
        o.append((1e4 * c, dose / s["dose_limit"]))
    return o


M = {  # name: settings. Order as in the report
    "0 bare foam, as in the first study, no bed door": dict(bedding="bare foam", door="open"),
    "1 as adopted: legal mattress, ordinary bedding, door shuts itself, own windows": dict(),
    "1a the same, but the door stays open": dict(door="open"),
    "1b the same as 1, but lit hard": dict(bedding="hard start"),
    "2 wool and cotton bedding": dict(bedding="legal, wool"),
    "3 alarm only in the next room": dict(detect="linked"),
    "3a alarm over the bed, light-scatter sensor only": dict(detect="photo"),
    "4 windows that open with one push": dict(push=True),
    "4a windows that swing open by themselves at the bed alarm": dict(auto=True),
    "5 both leave by the bed door, which shut itself": dict(plan="door"),
    "5a both leave by the bed door, which stayed open": dict(plan="door", door="open"),
    "7 water spray over the bed, hits 70% of fires": dict(spray=True),
    "7a water spray that hits every fire": dict(spray=True, hit=1.0),
    "8 wool, push windows (2 + 4)": dict(bedding="legal, wool", push=True),
    "8a as 8, by the door instead": dict(bedding="legal, wool", push=True, plan="door"),
    "8d as 8, bed door stays open in a bed fire": dict(bedding="legal, wool", push=True, door="open"),
    "8e wool, windows that open by themselves": dict(bedding="legal, wool", auto=True),
    "8f as 8e, but lit hard": dict(bedding="hard start", auto=True),
    "8b as 8, but lit hard": dict(bedding="hard start", push=True),
    "8c as 8d, but lit hard": dict(bedding="hard start", push=True, door="open"),
    "9 as 8 with the spray": dict(bedding="legal, wool", push=True, spray=True),
    "9a as 9, but lit hard": dict(bedding="hard start", push=True, spray=True),
}


def row(k):
    d = draw(); r = simulate(HOUSES[0], d=d, **M[k]); pc = lambda q: "/".join(f"{x:.0f}" for x in np.percentile(q, (10, 50, 90)))
    return f"  {k} | {HOUSES[0]} | {pc(r['left'])} | {pc(r['need'])}, road {np.median(r['ground']):.0f} | {pc(r['spare'])} | {r['safe'].mean():.0%} | {r['able'].mean():.0%} | {(r['safe'] & ~r['touched']).mean():.0%}"


def report():
    o = []; W = lambda *a: o.append(" ".join(str(x) for x in a)); pc = lambda q: "/".join(f"{x:.0f}" for x in np.percentile(q, (10, 50, 90))); d = draw()
    W("Fire that starts in the bed. HAND SUM, CALCULATED from ASSUMED and SOURCED inputs. Not a fire model, not a proof of safety. Written by sim/fire/bed_fire.py.")
    W("IN DOUBT since 2026-12-25: every share with the bed door open. A coarse simulation loses the windows 54 to 58 s after the alarm, this sum almost never. See reports/gate-3/fire-simulation-yardstick.md.")
    W(f"{d['n']} random mixes, the same for all measures. Shares are shares of our guesses, NOT chances of survival. 10/50/90 in seconds after the alarm.\n")
    W("1 CHECKS"); W("  smoke layer against escape.py, shut bed space, slow fire 0.00293, floor to head 0.6 above the mattress:")
    for h in HOUSES:
        H = B["houses"][h]; one = {k: (np.full(1, v) if np.ndim(v) < 2 else v) for k, v in dict(loss=.75, soot=.038).items()} | dict(n=1); t = np.arange(0, END, DT)[:, None]; far = np.full(1, 1e9); q = smoke(H, .00293 * t * t, one, far, np.full(1, -1.), far, far)
        z = [[H["length"], H["width"], H["floor"], H["ceiling"]]]; e = E.run(z, .00293, H["mattress"], [H["mattress"] + .6], end=300); mine = np.argmax((q["z"][:, 0] < H["mattress"] + .6) & (q["k"][:, 0] >= 1)) * DT
        W(f"    {h}: 3 m of sight lost at {mine:.0f} s, escape.py {e['sight'][0][0]:.0f}; alarm at {np.argmax((q['k'][:, 0] >= .0523) & (H['ceiling'] - q['z'][:, 0] > .05)) * DT:.0f}, escape.py {e['alarm'][0]:.0f}")
    q = 2.5; W(f"  by hand: 2.5 kW/m2 at 0.5 m needs {q * 4 * math.pi * .25 / .3:.0f} kW, a slow fire has that after {math.sqrt(q * 4 * math.pi * .25 / .3 / .00293):.0f} s; skin burns at 2.5 kW/m2 after {4 / 2.5 ** 1.36 * 60:.0f} s, at 10 after {4 / 10 ** 1.36 * 60:.0f}")
    W("\n2 MEASURES. left: first limit of SAF-10 or skin burn, first of the two people. needed: second person out of the bed space / on the road. safe: both out before that. able: the same, but 1 m of sight is enough. untouched: safe, and the flames never reach either of them, asleep included: the harsh reading")
    W("  measure | house | left | needed | to spare | safe | able | untouched")
    with ProcessPoolExecutor(4) as ex: o.extend(ex.map(row, M))
    W("\n3 DOOR OR WINDOW? Share safe, legal mattress and ordinary bedding (1, 5) and with wool (8, 8a)")
    for n, k in (("as counted: the door shuts again 3 s after the last person", {}), ("the same, but the two people fill the doorway and no smoke leaves past them", dict(reclose="blocked")), ("door 10 s harder to open", dict(jam=10)), ("head 0.2 m higher in the doorway", dict(door_head=.2)), ("everybody wakes twice as slowly", dict(slow=2)), ("fire grows twice as fast", dict(grow=2)), ("door never shuts in a bed fire", dict(door="open"))):
        for h in HOUSES: W(f"  {n} | " + " | ".join(f"{w}: windows {simulate(h, d=d, **a, **k)['safe'].mean():.0%}, door {simulate(h, plan='door', d=d, **a, **k)['safe'].mean():.0%}" for w, a in (("ordinary", {}), ("wool, push windows", dict(bedding="legal, wool", push=True)))))
    for h in HOUSES:
        r = simulate(h, d=d, detail=True); S = B["sleepers"]; near = np.minimum(*[seg(r["fx"], r["fy"], S["head_x"], y, S["feet_x"], y) for y in S["y"]]); u = near < B["contact"]; W(f"  fire starts within {B['contact']} m of a sleeper in {u.mean():.0%} of the mixes: case 1 safe {r['safe'][u].mean():.0%}, elsewhere {r['safe'][~u].mean():.0%}")
        kw = lambda s_: pc(np.array([np.interp(a + s_, np.arange(0, END, DT), r["Q"][:, i]) for i, a in enumerate(r["alarm"])])); W("  size of the fire in case 1, kW: " + ", ".join(f"{x} s after the alarm {kw(x)}" for x in (0, 30, 45)))
    W("\n3a HOW THE SMOKE LIES: share safe, windows. door shuts / stays open")
    for n, a in (("ordinary bedding, windows as now (1, 1a)", {}), ("wool, push windows (8, 8d)", dict(bedding="legal, wool", push=True)), ("hard start, push windows (8b, 8c)", dict(bedding="hard start", push=True))): W(f"  {n} | " + " | ".join(f"{w}: {simulate(HOUSES[0], d=d, **m, **a)['safe'].mean():.0%} / {simulate(HOUSES[0], d=d, door='open', **m, **a)['safe'].mean():.0%}" for w, m in (("smooth layer", {}), ("layer hangs 0.2 m lower", dict(drop=.2)), ("stirred, thinner and cooler", dict(mix=True)), ("stirred, but as hot as the layer", dict(mix="hot")))))
    W("\n4 WHAT THE RESULT HANGS ON, measure 8: share safe when one input is held")
    for n, f in (("fire grows in the slowest third", lambda d: d["grow"] < 1 / 3), ("fastest third", lambda d: d["grow"] > 2 / 3), ("people move within 15 s", lambda d: d["wake"].max(0) < 15), ("one needs more than 35 s", lambda d: d["wake"].max(0) > 35), ("little soot, under 0.02", lambda d: d["soot"] < .02), ("much soot, over 0.05", lambda d: d["soot"] > .05)):
        W(f"  {n} | " + " | ".join(f"{h} {simulate(h, d=d, **M['8 wool, push windows (2 + 4)'])['safe'][f(d)].mean():.0%}" for h in HOUSES))
    W("\n5 A CHARGED LAPTOP IN THE BED"); L = B["laptop"]
    for r in (.3, .5, 1.): fl = .3 * L["kw"] / 4 / math.pi / r / r; W(f"  {r} m away: {fl:.0f} kW/m2 at {L['kw']} kW, skin burns after {4 / fl ** 1.36 * 60:.1f} s; the outburst lasts {L['seconds'][0]} to {L['seconds'][1]} s")
    W("\n6 SMOULDERING, no flames: carbon monoxide in the shut bed space, tests of B14 turned to our volume, in the order of the input file"); s = B["smoulder"]
    for h in HOUSES:
        for a in s["air_ls"]:
            r = smoulder(h, a); W(f"  {h} | fresh air {a} L/s | dose limit after " + ", ".join(f"{x[0]:.0f}" for x in r) + " min" + "".join(f" | {n} alarm at {m} min: " + ", ".join(f"{c:.0f} ppm, {q:.0%} of the dose" for c, q in at_minute(h, a, m)) for n, m in (("light-scatter", s["photo_min"]), ("ionization", s["ion_min"]))))
        for c in (*s["co_alarm"], E.LIM["co_ppm"]):
            for a in s["air_ls"]: W(f"  {h} | fresh air {a} L/s | {c} ppm is reached after " + ", ".join(str(next((m for m in range(5, 300) if at_minute(h, a, m)[j][0] >= c), "never")) for j in range(len(s["tests"]))) + " min")
    W("\n7 WATER"); S = B["spray"]; U = S["pump"]
    for h in HOUSES:
        a = B["houses"][h]["length"] * B["houses"][h]["width"]; bed = (B["houses"][h]["bed"][1] - B["houses"][h]["bed"][0]) * (B["houses"][h]["bed"][3] - B["houses"][h]["bed"][2]); W(f"  {h}: bed space {a:.2f} m2, bed {bed:.2f} m2. House pump alone {S['house_pump'] / a:.2f} mm/min over the space. As in the Danish test {S['density']['tested'] * a:.1f} L/min; at 2 mm/min {S['density']['rule'] * a:.1f} L/min, {S['density']['rule'] * a * S['minutes']:.0f} L in {S['minutes']} min")
    W(f"  own pump {U['flow']} L/min at {U['bar']} bar: up to {U['volt'] * U['amps']} W, {U['volt'] * U['amps'] * S['minutes'] / 60:.0f} Wh in {S['minutes']} min")
    for k in ("7 water spray over the bed, hits 70% of fires",):
        for h in HOUSES: r = simulate(h, d=d, detail=True, spray=True); kw = B["fire"]["legal, ordinary"]; g = np.exp(np.log(kw["growth"][0]) + d["grow"] * np.log(kw["growth"][1] / kw["growth"][0])) * r["onset"] ** 2; W(f"  {h}: size of the fire when the water comes, 10/50/90%: {pc(g)} kW")
    for v in (.5, .7, .9): W(f"  spray that hits {v:.0%}, case 9: share safe " + ", ".join(f"{h} {simulate(h, d=d, hit=v, **M['9 as 8 with the spray'])['safe'].mean():.0%}" for h in HOUSES))
    W("\n8 GAS EXTINGUISHER"); G = B["gas"]
    for h in HOUSES:
        q = B["houses"][h]; v = q["length"] * q["width"] * (q["ceiling"] - q["floor"]); r = simulate(h, d=d); W(f"  {h}: {v:.1f} m3, {v / (1 - G['share']) * G['share'] * G['per_m3']:.1f} kg of agent for {G['share']:.1%}. Fire at the alarm {np.median(r['kw']):.0f} kW = {np.median(r['kw']) / v:.2f} kW/m3; the maker's example of a fire found in time {G['small_fire'][0] / G['small_fire'][1]:.2f}")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "bed_fire.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
