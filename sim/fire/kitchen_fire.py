# SPDX-License-Identifier: GPL-3.0-or-later
"""Oil burns on the hob and two people sit at the table: which way out, and which fix helps most? A HAND SUM with random mixes, not a fire model.
  python3 sim/fire/kitchen_fire.py        writes kitchen_fire.txt here. Inputs, labels and sources: kitchen_fire.yaml, inputs.yaml, bed_fire.yaml

One smoky layer lies under the ceiling of the house. The burning pan is a point that sends out heat; each person walks along a drawn path, gathers heat and leaves by the rear window or the front door."""
import math, sys
from pathlib import Path
import numpy as np, yaml

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]
import bed_door as D  # noqa: E402

E, F = D.E, D.F; I = yaml.safe_load((HERE / "kitchen_fire.yaml").read_text(encoding="utf-8")); P, G, U, X = (I[k] for k in ("places", "fire", "people", "fixes")); R = I["rear_door"]; DT = .25; END = 200.; NEVER = 1e9; WHO = ("stool", "seat")


def draw(n=2000, seed=5):
    g = np.random.default_rng(seed); u = lambda q, *m: np.exp(g.uniform(*np.log(q["r"]), (*m, n))) if q.get("log") else g.uniform(*q["r"], (*m, n)); b = F.B["people"]
    return dict(n=n, peak=u(G["peak"]), to_peak=u(G["to_peak"]), smoke=u(G["smoke"]), loss=g.uniform(*E.M["heat_loss"]["r"], n), lag=u(b["alarm_lag"]), react=u(U["react"], 2), sees=u(U["sees"]), walk=u(U["walk"]), open_window=u(U["open_window"]), climb=u(U["climb"], 2), open_door=u(U["open_door"]), step=u(U["step"], 2), head=g.uniform(0, 1, n), acts=u(X["extinguisher"]["acts"]), luck=g.uniform(0, 1, n), reach=u(X["blanket"]["reach"]),
                rear_open=u(R["open"]), rear_steps=u(R["steps"], 2), rear_drop=u(R["drop"], 2), dozing=u(R["asleep"], 2))


def heat(d, out=None):
    """kW for every time step. out: when it is put out."""
    t = np.arange(0, END, DT)[:, None]; Q = d["peak"] * np.minimum(t / d["to_peak"], 1); return t, Q if out is None else np.where(t >= out, 0, Q)


def layer(d, Q, shut):
    """Height, darkness, C and ppm of the smoke for every step. shut: when the bed door closes and keeps the bed space's part of the smoke; until then one layer lies under the whole ceiling."""
    n = d["n"]; zone = np.full(n, D.A_BED); V = np.full(n, 1e-6); m = V * E.RHO; s = np.zeros(n); co = np.zeros(n); o = {k: np.zeros((Q.shape[0], n), np.float32) for k in "zKTc"}
    for i, q in enumerate(Q):
        now = (i * DT >= shut) & (zone > 0); z = D.level(V, zone)
        if now.any(): keep = np.where(now, np.clip(F.FREE * D.A_LOW * (D.TOP - z) / V, 0, 1), 1); V, m, s, co = V * keep, m * keep, s * keep, co * keep; zone = np.where(now, 0., zone)
        T = E.PER * V / m; o["z"][i], o["K"][i], o["T"][i], o["c"][i] = z, s / V, T - 273, co / m * 29 / 28 * 1e6
        me = F.PL * np.cbrt(q) * np.maximum(z - P["hob_top"], 0) ** (5 / 3); dV = q * (1 - d["loss"]) / (E.PER * E.CP); f = np.where(z > .05, 0, np.minimum(dV, .5 * V / DT)) / V; b = q / G["oil_heat"]
        V = np.clip(V + DT * (me / E.RHO + dV - f * V), 1e-6, F.FREE * (D.A_LOW * D.TOP + zone * (D.TOP - D.DECK))); m = np.maximum(m + DT * (me - f * m), 1e-9); s = s + DT * (d["smoke"] * b - f * s); co = co + DT * (.018 * b - f * co)
    return o


def where(points, go, walk, t):
    s = np.clip((t - go) * walk, 0, F.length(points)); x, y = np.full(s.shape, points[0][0]), np.full(s.shape, points[0][1]); acc = 0.
    for a, b in zip(points, points[1:]): l = math.dist(a, b); w = np.clip((s - acc) / l, 0, 1); x, y = np.where(s > acc, a[0] + w * (b[0] - a[0]), x), np.where(s > acc, a[1] + w * (b[1] - a[1]), y); acc += l
    return x, y


def simulate(d, way="window", seen=False, ladder=False, second=False, moved=False, put_out=None, blanket=False, bed_open=False, late=0., past=None, upright=False, body=None, hotter=1., stuck=0., slow=1., smoke=1., drop=False, dozing=False, top=None, own_pace=False, later=0., acts=None, lower=0., quick=1.):
    """Is everybody out before the first limit of SAF-10 or a skin burn? Counted from the first flame, given from the alarm. put_out: share of fires that the automatic extinguisher puts out. seen: people start when one of them sees the fire, not at the alarm. past: m that the middle of the fire lies past the cupboard front, in the aisle. upright: nobody bends. rear: the planned glass door; drop: its steps are missing; dozing: people wake first. top: kW at which the fire stops growing; own_pace: it takes its full time to get there, as oil alone does. lower: m that the smoke hangs lower than the sum says. quick: share of the time in which the fire reaches its peak. later: s more until the smoke alarm rings. acts: s after the first flame when the extinguisher works, in place of the tested times. stuck: s more to open the door."""
    if top: d = d | dict(peak=np.minimum(d["peak"], top), to_peak=d["to_peak"] * (1 if own_pace else np.minimum(1, top / d["peak"])))      # the same start, then no more
    d = d | dict(to_peak=d["to_peak"] * quick, rear_open=d["rear_open"] * (slow if way == "rear" else 1), lag=d["lag"] + later, react=(d["dozing"] if dozing else d["react"]) * (slow if way == "rear" else 1), walk=d["walk"] / slow, step=d["step"] * slow, climb=d["climb"] * slow, smoke=d["smoke"] * smoke, open_door=d["open_door"] + stuck); t, Q = heat(d); far = np.full(d["n"], NEVER); q = layer(d, Q, far); alarm = np.argmax((q["K"] >= E.val(E.X, "alarm_extinction")) & (D.TOP - q["z"] > .05), 0) * DT + d["lag"]; shut = far if bed_open else alarm + I["bed_door_shuts"]; start = np.minimum(d["sees"], alarm) if seen else alarm; end = None
    if put_out is not None: end = np.where(d["luck"] < put_out, d["acts"] if acts is None else acts, NEVER)
    extra = 0.
    if blanket: ok = d["luck"] < X["blanket"]["works"]; use = start + d["react"][0] + d["reach"]; end = np.where(ok, use, NEVER); extra = np.where(ok, 0, d["reach"] + 5)      # 5 s more to give up
    t, Q = heat(d, end); q = layer(d, Q, shut)
    hob = P["hob_moved"] if moved else P["hob"]; go = [start + d["react"][i] + extra + late for i in (0, 1)]; hob = hob if past is None else [hob[0], P["hob_front"] - past]; body = I["body"] if body is None else body; path = [P["to_" + way][w] for w in WHO]; at = [go[i] + F.length(path[i]) / d["walk"] for i in (0, 1)]
    if way == "window":
        ready = d["open_window"] + (0 if ladder else U["ladder"])
        if second: done = [at[i] + ready + d["climb"][i] for i in (0, 1)]
        else: a = np.minimum(*at) + ready; one = np.maximum(a, at[1]) + d["climb"][1]; done = [np.maximum(one + (0 if ladder == "both" else U["down"]), at[0]) + d["climb"][0], one]      # the one on the seat goes first
        w = P["window"]; head = w["sill"] + (1 / 3 + d["head"] / 3) * (w["top"] - w["sill"])
    else:
        rear = way == "rear"; pace = d["rear_drop" if drop else "rear_steps"] * slow if rear else d["step"]; a = np.minimum(*at) + (d["rear_open"] + stuck if rear else d["open_door"]); f = 1 if rear else 0      # the nearer one goes first
        one = np.maximum(a, at[f]) + pace[f]; two = np.maximum(one, at[1 - f]) + pace[1 - f]; done = [two, one] if rear else [one, two]; lo, hi = P["upright" if upright else "door_head"]; head = lo + d["head"] * (hi - lo)
    q = q | dict(z=q["z"] - lower); limit, burn, smoke = [], [], []; first = lambda b: np.where(b.any(0), np.argmax(b, 0) * DT, END)
    bad = (q["z"] < head) & ((q["K"] >= 1) | (q["T"] >= 60) | (q["c"] >= E.LIM["co_ppm"])) | (q["T"] >= 185)
    for i in (0, 1):
        x, y = where(path[i], go[i], d["walk"], t); r = np.maximum(np.hypot(x - hob[0], y - hob[1]) - body, 0); near = r < np.sqrt(Q / F.B["flame_kw_m2"] / math.pi) + F.B["contact"]; fl = hotter * G["radiant"] * Q / (4 * math.pi * np.maximum(r, .2) ** 2)
        dose = np.cumsum(np.where(fl > 1, fl ** F.B["burn"]["n"], 0) / (F.B["burn"]["k"] * 60) * DT, 0)
        if blanket and i == 0: a = start + d["react"][0]; fb = G["radiant"] * Q / (4 * math.pi * X["blanket"]["distance"] ** 2); at_hob = (t >= a) & (t < a + d["reach"]); dose += np.cumsum(np.where(at_hob & (fb > 1), fb ** F.B["burn"]["n"], 0) / (F.B["burn"]["k"] * 60) * DT, 0)      # the one who fights stands at the hob
        burn.append(first((dose >= 1) | near)); smoke.append(first(bad)); limit.append(np.minimum(burn[i], smoke[i]))
    left = np.minimum(*limit) - alarm; safe = (limit[0] >= done[0]) & (limit[1] >= done[1]); return dict(safe=safe, left=left, need=np.maximum(*done) - alarm, alarm=alarm, burnt=(burn[0] < done[0]) | (burn[1] < done[1]), q=q)


CASES = {
    "1 as drawn: rear window, one after the other, ladder hung out first": dict(),
    "2 ladder hangs ready": dict(ladder=True), "2a the same, both on the ladder at once": dict(ladder="both"), "3 a second window at the table, both ladders ready": dict(ladder=True, second=True),
    "4 front door, past the hob": dict(way="door"), "4a front door, they start when they see the fire": dict(way="door", seen=True), "4c front door, upright": dict(way="door", upright=True), "4d upright, door 5 s slower": dict(way="door", upright=True, stuck=5), "4b front door, 15 s wasted first": dict(way="door", late=15),
    "5 hob at the rear, front door": dict(way="door", moved=True), "5a hob at the rear, start when they see it": dict(way="door", moved=True, seen=True),
    "6 blanket first, then the front door if it fails": dict(way="door", blanket=True, seen=True), "6a blanket first, then the rear window": dict(blanket=True, seen=True, ladder=True),
    "7 best automatic extinguisher, rear window, ladder ready": dict(put_out=1.0, ladder=True), "7a average extinguisher, the same": dict(put_out=X["extinguisher"]["all"], ladder=True), "7b best extinguisher, front door": dict(put_out=1.0, way="door"),
    "8 as 2, bed door stays open and takes smoke": dict(ladder=True, bed_open=True), "8a as 4, bed door stays open": dict(way="door", bed_open=True),
    "9 as 2, they start when they see the fire": dict(ladder=True, seen=True),
}


def report():
    o = []; W = lambda *a: o.append(" ".join(str(x) for x in a)); pc = lambda v: "/".join(f"{x:.0f}" for x in np.percentile(v, (10, 50, 90))); d = draw(); big = d["peak"] > 111
    W("Oil burns on the hob, two people at the table. HAND SUM, CALCULATED from ASSUMED and SOURCED inputs. Not a fire model, not a proof of safety. Written by sim/fire/kitchen_fire.py.")
    W(f"{d['n']} random mixes, the same for every case. Shares are shares of our guesses, NOT chances of survival. 10/50/90 in seconds after the alarm. Bed door shut, unless named.\n")
    W("  case | left | needed | both out in time | fires up to 111 kW | bigger ones | burnt on the way"); r = {k: simulate(d, **v) for k, v in CASES.items()}
    for k, q in r.items(): W(f"  {k} | {pc(q['left'])} | {pc(q['need'])} | {q['safe'].mean():.0%} | {q['safe'][~big].mean():.0%} | {q['safe'][big].mean():.0%} | {q['burnt'].mean():.0%}")
    W("\n  GLASS DOOR IN THE REAR WALL, down to the floor"); W("  case | left | needed | both out in time | fires up to 111 kW | bigger ones")
    for n, k in (("awake, bent low, steps in place", {}), ("the same, upright", dict(upright=True)), ("steps missing, 0.84 m down", dict(drop=True)), ("handle takes 10 s longer", dict(stuck=10)), ("half asleep", dict(dozing=True)), ("twice as slow in everything, as an older person", dict(slow=R["old"])), ("twice as slow, steps missing", dict(slow=R["old"], drop=True)), ("half asleep, twice as slow, steps missing, upright", dict(slow=R["old"], drop=True, dozing=True, upright=True)), ("oil on the floor before the hob", dict(past=.2)), ("alarm 10 s later, as with the hood running", dict(later=10)), ("alarm 10 s later, upright", dict(later=10, upright=True)), ("smoke hangs 0.2 m lower", dict(lower=.2)), ("smoke 0.2 m lower, upright", dict(lower=.2, upright=True)), ("smoke 0.2 m lower, half asleep", dict(lower=.2, dozing=True)), ("fire at its peak in half the time", dict(quick=.5)), ("5 s lost at the seat", dict(stuck=5))):
        q = simulate(d, way="rear", **k); W(f"  {n} | {pc(q['left'])} | {pc(q['need'])} | {q['safe'].mean():.0%} | {q['safe'][~big].mean():.0%} | {q['safe'][big].mean():.0%}")
    W("\n  BEFORE ANYBODY RUNS: of 100 fires that start at once, not everybody out in time, by the glass door with steps"); W("  measure | awake | half asleep | twice as slow")
    who = (dict(), dict(dozing=True), dict(slow=R["old"])); lost = lambda k: [100 * (1 - simulate(d, way="rear", **w, **k)["safe"].mean()) for w in who]
    for n, k in (("nothing more", {}), ("nothing above or beside the hob can burn: the fire stays at 111 kW, a third of a litre of oil", dict(top=111)), ("the same, and it grows no faster than oil alone", dict(top=111, own_pace=True)), ("a fire with a twentieth of the smoke, as spirit", dict(smoke=.05)), ("full alarm held back 15 s", dict(later=15)), ("held back 30 s", dict(later=30)), ("the same as the second line, but the fire stays at 200 kW", dict(top=200)), ("only a light-scatter alarm near the kitchen, 41 s later", dict(later=F.B["people"]["late"]["photo"])), ("best extinguisher as tested", dict(put_out=1.)), ("average extinguisher as tested", dict(put_out=X["extinguisher"]["all"])), ("an extinguisher that always works 30 s after the first flame", dict(put_out=1., acts=30.)), ("bed door stays open", dict(bed_open=True))):
        W(f"  {n} | " + " | ".join(f"{v:.0f}" for v in lost(k)))
    W("\n  WHAT IF: both out in time"); W("  change | 2 rear window, ladder ready | 4 front door | 4a front door, start when seen | 5 hob at the rear, front door")
    for n, k in (("as counted", {}), ("fire at the cupboard front", dict(past=0.)), ("middle of the fire 0.1 m into the aisle", dict(past=.1)), ("0.2 m into the aisle, as oil on the floor", dict(past=.2)), ("people as points without a body", dict(body=0.)), ("body 0.35 m, or flames that lean out", dict(body=.35)), ("three times the heat on the skin", dict(hotter=3)), ("front door 10 s slower", dict(stuck=10)), ("people take three times as long to walk, step and climb", dict(slow=3)), ("half as much smoke", dict(smoke=.5)), ("twice as much smoke", dict(smoke=2))):
        W(f"  {n} | " + " | ".join(f"{simulate(d, **a, **k)['safe'].mean():.0%}" for a in (dict(ladder=True), dict(way="door"), dict(way="door", seen=True), dict(way="door", moved=True))))
    W(f"\n  alarm after the first flame: {pc(r['1 as drawn: rear window, one after the other, ladder hung out first']['alarm'])} s; the best extinguisher acts after {pc(d['acts'])}")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "kitchen_fire.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
