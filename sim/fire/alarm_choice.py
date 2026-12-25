# SPDX-License-Identifier: GPL-3.0-or-later
"""Which sensors, and where: false alarms a month from cooking against people out in time when oil burns. A HAND SUM with random mixes.
  python3 sim/fire/alarm_choice.py        writes alarm_choice.txt here. Inputs, labels and sources: alarm_choice.yaml, kitchen_fire.yaml"""
import sys
from pathlib import Path
import numpy as np, yaml

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]
import kitchen_fire as K  # noqa: E402

I = yaml.safe_load((HERE / "alarm_choice.yaml").read_text(encoding="utf-8")); H = I["heat"]; HEAD = K.D.TOP - K.P["hob_top"]


def share(kind, metres):
    """Share of cookings that set this sensor off."""
    return float(np.exp(np.interp(np.log(metres), np.log(I["distance"]), np.log(I["nuisance"][kind]))))


def month(sensors, hood):
    """False alarms a month if every sensor rings on its own: the most it can be."""
    return I["cookings"] * sum(share(k, I["places"][p]) * (I["hood"][k] if hood else 1) for k, p in sensors if k != "heat")


def warm(d, g):
    """Seconds from the flame until a 57 C heat sensor near the hob rings; NEVER if the fire stays too small."""
    n = d["n"]; u = lambda q: np.exp(g.uniform(*np.log(q["r"]), n)) if q.get("log") else g.uniform(*q["r"], n); start, rti, r = u(H["start"]), u(H["rti"]), u(H["distance"]); t, Q = K.heat(d); Q = Q * u(H["past_hood"])
    gas = 5.38 * (Q / r) ** (2 / 3) / HEAD; speed = .195 * np.cbrt(Q) * np.sqrt(HEAD) / r ** (5 / 6); T = np.zeros(n); at = np.full(n, K.NEVER)
    for i in range(len(t)): T = T + K.DT * np.sqrt(speed[i]) / rti * (gas[i] - T); at = np.where((at == K.NEVER) & (start + T >= H["at"]), i * K.DT, at)
    return at


SETS = {
    "ionization and light-scatter in the rooms, as in DEC-047": [("ion", "rooms"), ("photo", "rooms")],
    "the same and a third, light-scatter, in the rooms": [("ion", "rooms"), ("photo", "rooms"), ("photo", "rooms")],
    "ionization in the rooms alone": [("ion", "rooms")],
    "ionization in the rooms, light-scatter only at the bed": [("ion", "rooms"), ("photo", "bed")],
    "light-scatter in the rooms, nothing else": [("photo", "rooms")],
    "light-scatter in the rooms, heat sensor by the hob": [("photo", "rooms"), ("heat", "near")],
    "heat sensor by the hob alone": [("heat", "near")],
    "light-scatter in the rooms, heat by the hob, pair at the bed, bed door open": [("photo", "rooms"), ("heat", "near"), ("ion", "bed"), ("photo", "bed")],
    "the same, bed door shut while cooking": [("photo", "rooms"), ("heat", "near")],
    "no sensor but the pair at the bed, bed door open": [("ion", "bed"), ("photo", "bed")],
    "both kinds in the rooms and at the bed, bed door open": [("ion", "rooms"), ("photo", "rooms"), ("ion", "bed"), ("photo", "bed")],
    "all: both kinds in the rooms, heat by the hob, pair at the bed": [("ion", "rooms"), ("photo", "rooms"), ("heat", "near"), ("ion", "bed"), ("photo", "bed")],
    "chosen, third smoke sensor light-scatter at the far end: three in the rooms, heat by the hob, pair at the bed": [("ion", "rooms"), ("photo", "rooms"), ("photo", "far"), ("heat", "near"), ("ion", "bed"), ("photo", "bed")],
    "the same, third one ionization": [("ion", "rooms"), ("photo", "rooms"), ("ion", "far"), ("heat", "near"), ("ion", "bed"), ("photo", "bed")],
    "the same, but the sensor nearer to the hob is stuck or dead: ionization one": [("photo", "rooms"), ("ion", "far"), ("heat", "near"), ("ion", "bed"), ("photo", "bed")],
}


def later(sensors, d, base, hot, far):
    """Seconds between the ionization sensor in the rooms and the first of these."""
    when = {("ion", "rooms"): base, ("photo", "rooms"): base + I["late"]["photo"], ("ion", "far"): base + I["late"]["far"], ("photo", "far"): base + I["late"]["far"] + I["late"]["photo"], ("ion", "bed"): base + far, ("photo", "bed"): base + far + I["late"]["photo"], ("heat", "near"): hot}
    return np.minimum.reduce([when[s] for s in sensors]) - base


def report():
    o = []; W = lambda *a: o.append(" ".join(str(x) for x in a)); pc = lambda v: "/".join(f"{x:.0f}" for x in np.percentile(v, (10, 50, 90))); d = K.draw(); g = np.random.default_rng(11); big = d["peak"] > 111
    hot = warm(d, g); far = g.uniform(*I["late"]["bed"]["r"], d["n"]); base = K.simulate(d, way="rear")["alarm"]; who = (dict(), dict(upright=True), dict(dozing=True))
    W("Sensors against false alarms. HAND SUM, CALCULATED from SOURCED and ASSUMED inputs. Not a proof of safety. Written by sim/fire/alarm_choice.py.")
    W("Fire: oil burns on the hob, two people at the table leave by the glass door with steps. Shares are shares of our guesses, NOT chances of survival.\n")
    W("  Without the hood, then with it: fewer false alarms, but smoke reaches the sensors later.")
    W("  sensors | hood | false alarms a month | the same if light-scatter is as calm as in A2 | alarm, s after the flame 10/50/90 | awake, bent low | upright | half asleep"); calm = I["photo_like_nist"]
    for name, s in SETS.items():
        for hood in (False, True):
            L = np.minimum(later(s, d, base, hot, far) + (I["hood_late"] if hood and set(s) != {("heat", "near")} else 0), K.END); r = [K.simulate(d, way="rear", later=L, **w) for w in who]
            quiet = I["cookings"] * sum(share("ion", I["places"][p]) * (I["hood"][k] if hood else 1) * (1 if k == "ion" else calm) for k, p in s if k != "heat")
            W(f"  {name} | {'on' if hood else 'off'} | {month(s, hood):.1f} | {quiet:.1f} | {pc(np.minimum(base + L, K.END))} | " + " | ".join(f"{q['safe'].mean():.0%}" for q in r))
    W(f"\n  heat sensor: rings in {np.mean(hot < K.END):.0%} of the fires, {np.mean(hot[big] < K.END):.0%} of those above 111 kW; {pc(hot[hot < K.END])} s after the flame")
    W("\n  PEOPLE GO WHEN THEY SEE THE FIRE, hood running | ionization, bent low | upright | light-scatter, bent low | upright")
    for name, a, b in (("as counted, seen after 2 to 20 s", 2, 20), ("seen after 10 to 40 s", 10, 40), ("seen after 20 to 90 s", 20, 90), ("nobody looks", 199, 200)): e = d | dict(sees=np.exp(np.random.default_rng(13).uniform(np.log(a), np.log(b), d["n"]))); W(f"  {name} | " + " | ".join(f"{K.simulate(e, way='rear', seen=True, later=x + I['hood_late'], upright=u)['safe'].mean():.0%}" for x in (0., I["late"]["photo"]) for u in (False, True)))
    W("\n  HEAT SENSOR WITH OTHER ASSUMPTIONS, together with light-scatter in the rooms | awake, bent low | half asleep"); keep = dict(H)
    for name, c in (("slow sensor, 130 to 300", dict(rti={"r": [130, 300], "log": True})), ("hood holds back 60 to 90% of the heat", dict(past_hood={"r": [.1, .4]})), ("both", dict(rti={"r": [130, 300], "log": True}, past_hood={"r": [.1, .4]})), ("2.4 m from the hob", dict(distance={"r": [2.2, 2.6]}))):
        H.update(c); h = warm(d, np.random.default_rng(11)); H.clear(); H.update(keep); L = np.minimum(np.minimum(h, base + I["late"]["photo"]), K.END) - base
        W(f"  {name} | " + " | ".join(f"{K.simulate(d, way='rear', later=L, **w)['safe'].mean():.0%}" for w in (who[0], who[2])))
    W("\n  EXTINGUISHERS, both kinds of sensor in the rooms | both out in time | up to 111 kW | bigger | burnt"); X = K.X["blanket"]; old = dict(X); A = I["handheld"]
    rows = [("nobody fights, both go at the alarm", {}, None), ("nobody fights, both go when one sees the fire", dict(seen=True), None), ("fixed one over the hob, the best tested", dict(put_out=1., seen=True), None), ("fixed one, average of all tests", dict(put_out=K.X["extinguisher"]["all"], seen=True), None)]
    rows += [(f"one sprays by hand first, works in {w:.0%}", dict(blanket=True, seen=True), w) for w in A["works"]]
    for name, k, w in rows:
        if w: X.update(works=w, distance=A["stands"]); e = d | dict(reach=np.random.default_rng(12).uniform(*A["reach"]["r"], d["n"]))
        else: e = d
        q = K.simulate(e, way="rear", **k); X.clear(); X.update(old); W(f"  {name} | {q['safe'].mean():.0%} | {q['safe'][~big].mean():.0%} | {q['safe'][big].mean():.0%} | {q['burnt'].mean():.0%}")
    slow = I["late"]["photo"] + I["hood_late"]; W("\n  BEST FIXED EXTINGUISHER WHEN NOBODY LOOKS, light-scatter only, hood running | without | with")
    for name, w in (("awake, bent low", who[0]), ("half asleep", who[2])): W(f"  {name} | " + " | ".join(f"{K.simulate(d, way='rear', later=slow, put_out=x, **w)['safe'].mean():.0%}" for x in (None, 1.)))
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "alarm_choice.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
