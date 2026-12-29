# SPDX-License-Identifier: GPL-3.0-or-later
"""How close the coupled house comes to the truck: straight, in turns, over a dip and a crest, and leaning, for both ball places.

Both surfaces become clouds of points (truck 14 mm apart, house 20 mm), and the nearest pair is searched. The clouds touch when the nearest pair is under 14 mm, so a gap is good to about 10 mm.
Reads the finished house model only. python fit.py HOUSE_FOLDER road|yard [low]   low: with the roof antenna replaced by a flat one.   Angles are the house against the truck, both on level ground unless pitched or rolled.
"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
W = Path(__file__).resolve().parents[2] / "_scratch/truck/log"; TOUCH = 14.; BALL_Z = 1085.; ROAD, YARD = 50., -380.; R = np.random.default_rng(1)


def cloud(tri, gap):
    a = np.linalg.norm(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]), axis=1) / 2; n = np.floor(a / gap ** 2 * 1.6 + R.random(len(a))).astype(int); i = np.repeat(np.arange(len(a)), n); u = np.sort(R.random((len(i), 2)), axis=1)
    p = tri[i, 0] * u[:, :1] + tri[i, 1] * (u[:, 1:] - u[:, :1]) + tri[i, 2] * (1 - u[:, 1:]); p = np.vstack([p, tri.reshape(-1, 3)]); return p[np.unique(np.round(p / (gap * .6)).astype(int), axis=0, return_index=True)[1]]


def truck(place="road", gate="up", low=False):
    """The built truck with the ball on the house's axes, as points above 600 mm: "body", "fixed" (mount), "moves" (trolley and ball). low: with a flat roof antenna."""
    d = Path(__file__).resolve().parents[2] / "_scratch/cad/th01-truck-concept"; out = {"body": [], "fixed": [], "moves": []}
    for q in json.loads((d / "job.json").read_text(encoding="utf-8"))["parts"]:
        z = np.load(d / "mesh" / f"{q['number']}.npz"); st = "yard place" if place == "yard" else "tailgate down" if gate == "down" else ""
        for m in q["states"].get(st, q["at"]):
            if not m: continue
            m = np.array(m); t = (z["v"] @ m[:, :3].T + m[:, 3])[z["f"]] - ((ROAD - YARD, 0, 0) if place == "yard" else (0, 0, 0))
            if low and "ntenna" in q["props"]["Description"]: low = "found"; t = t[t[:, :, 2].max(1) < 1852]          # a flat one, up to 1852 over the road
            if len(t) and t[:, :, 2].max() > 600: out["body" if q["assembly"] != "HIT" else "moves" if "yard place" in q["states"] else "fixed"].append(cloud(t, 14.))
    assert low in (False, "found"), "no antenna left out"; return {k: np.vstack(v) for k, v in out.items()}


def house(folder, reach=2400.):
    d = Path(folder); j = json.loads((d / "job.json").read_text(encoding="utf-8")); P, who = [], []
    for q in j["parts"]:
        z = np.load(d / "mesh" / f"{q['number']}.npz"); v, f = z["v"], z["f"]
        for i, m in enumerate(q["states"].get("travel", q["at"])):
            if not m: continue
            m = np.array(m); w = v @ m[:, :3].T + m[:, 3]
            if w[:, 0].min() > reach or w[:, 0].min() < -400: continue
            t = w[f]; t = t[t[:, :, 0].min(1) < reach]
            if len(t): c = cloud(t, 20.); P.append(c); who += [q["number"] + " " + q["props"]["Description"]] * len(c)
    return np.vstack(P), np.array(who)


def turned(p, yaw=0, pitch=0, roll=0, nose=0, lean=0):
    """house points turned about the ball. pitch, roll: the house along its own axes (pitch > 0 lifts its rear). nose, lean: the truck's own slope after the turn (nose > 0: truck nose up; lean > 0: its right side lower)."""
    a, b, c, n, l = np.radians([yaw, pitch, roll, nose, lean]); q = p - (0, 0, BALL_Z)
    X = lambda c: np.array([[1, 0, 0], [0, np.cos(c), -np.sin(c)], [0, np.sin(c), np.cos(c)]]); Y = lambda b: np.array([[np.cos(b), 0, -np.sin(b)], [0, 1, 0], [np.sin(b), 0, np.cos(b)]]); Z = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
    return q @ X(c).T @ Y(b).T @ Z.T @ Y(n).T @ X(l).T + (0, 0, BALL_Z)


if __name__ == "__main__":
    name, low = sys.argv[2], "low" in sys.argv; T = truck(name, low=low); H, who = house(sys.argv[1]); print({k: len(v) for k, v in T.items()}, len(H), "house points; front parts:", len(set(who)), flush=True); tr = cKDTree(T["body"]); out = {}
    def least(tree, p, sel=None):
        s = p if sel is None else p[sel]; n = who if sel is None else who[sel]; m = np.all((s > tree.mins - 300) & (s < tree.maxes + 300), axis=1); s, n = s[m], n[m]
        if not len(s): return 300., None, "nothing within 300 mm", None
        k0 = tree.query(s[::25], workers=2)[0].min(); d, i = tree.query(s, workers=2, distance_upper_bound=k0 + 1); k = d.argmin(); return float(d[k]), s[k], n[k], tree.data[i[k]]
    def scan(kind, angles, **o):
        rows = []; coarse = angles[::6]; stop = next((i for i, a in enumerate(coarse) if least(tr, turned(H, **{**o, kind: a}))[0] < 90), len(coarse)); fine = angles[max(0, (stop - 1) * 6):]
        for a in sorted({*coarse[:stop], *(fine if stop < len(coarse) else ())}, key=abs):
            d, p, w, q = least(tr, turned(H, **{**o, kind: a})); rows.append((float(a), round(d), w, None if q is None else [round(x) for x in q]))
            if d < TOUCH: break
        key = f"{name} {kind} {'+' if angles[-1] > 0 else '-'}" + "".join(f" {k}{v:g}" for k, v in o.items()); out[key] = rows; r = rows[-1]; k = min(rows, key=lambda x: x[1]); at = {round(a): d for a, d, *_ in rows if a in (20, 25, 30, 60, 80, 90)} if kind == "yaw" else {}
        print(f"{key:28s} start {rows[0][1]:4d} mm; " + (f"touches at {r[0]:g} deg: {r[2]} at truck point {r[3]}" if r[1] < TOUCH else f"free to {r[0]:g} deg, least {k[1]} mm at {k[0]:g} deg ({k[2]}, truck point {k[3]})") + (f"; gaps {at}" if at else ""), flush=True)
    turn, tip, side = np.arange(0, 95.1, 1), np.arange(0, 25.1, .5), np.arange(0, 12.1, .5)
    if low:
        for n in (0, 2, 3, -3): scan("yaw", turn, nose=n)
        for n in (2, -2): scan("yaw", turn, lean=n)
        for y in (60, 90):
            for k in ("nose", "lean"): scan(k, side, yaw=y); scan(k, -side, yaw=y)
    else:
        scan("yaw", turn); scan("yaw", -turn); scan("pitch", tip); scan("pitch", -tip); scan("roll", side); scan("roll", -side)
        for n in (4, -4): scan("yaw", turn, nose=n)
        for n in (4, -4): scan("yaw", turn, lean=n)
        if name == "road":
            scan("nose", tip[:31], yaw=20); scan("nose", -tip[:31], yaw=20); D = truck(gate="down"); tr = cKDTree(D["body"]); name = "road, tailgate down"; scan("yaw", turn); scan("pitch", -tip)
            lift = 1180 - 1050; d = [(x, *least(tr, H + (x, 0, lift))[::2]) for x in range(0, 1701, 50)]; k = min(d, key=lambda r: r[1]); print(f"coupling: house raised {lift} mm (coupler's lower end at 1180), truck backing under it, tailgate down: least {k[1]:.0f} mm, {k[0]} mm before the place ({k[2]})"); out["coupling"] = d; name = "road"
        coup = np.char.find(who, "Coupler") >= 0
        for what, t in (("fixed part of the mount", T["fixed"]), ("trolley", T["moves"][T["moves"][:, 2] < 1013])):
            for l, sel in (("house without its coupler", ~coup), ("coupler", coup)):
                d = [round(least(cKDTree(t), turned(H, yaw=a), sel)[0]) for a in (0, 30, 60, 90)]; e = [round(least(cKDTree(t), turned(H, pitch=a), sel)[0]) for a in (-15, 15)]; print(f"{name}: {l} to the {what}: turned 0, 30, 60, 90 deg {d}; pitched -15, 15 deg {e}"); out[f"{name} {l} {what}"] = [d, e]
    (W / f"../fit_{'_'.join(sys.argv[2:])}.json").write_text(json.dumps(out, indent=1, default=str))
