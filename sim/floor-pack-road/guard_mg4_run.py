# SPDX-License-Identifier: GPL-3.0-or-later
"""The runs still open for the battery's guard: does the frame stay clear of the fire floor under a jack, and the guard's five open cases. CalculiX, plastic, large movements. TO BE RUN on the project's computer; mesh, loads, supports and the reading of a made-up result are checked (2026-12-26).
  python sim/floor-pack-road/guard_mg4_run.py           everything, two runs at a time, writes rerun/guard_mg4.txt
  python sim/floor-pack-road/guard_mg4_run.py frame     only the frame: five places of a jack
  python sim/floor-pack-road/guard_mg4_run.py guard     only the guard's five cases (guard_mg3_run.py, "open")
  python sim/floor-pack-road/guard_mg4_run.py write     only the frame's input files, to rerun/guard_mg4/
The frame of lower_frame.yaml as solid walls: both cross tubes, side beams, crossbar, legs with straps and gussets, corner plates, strips with ribs. Welds as whole steel; the side beams sit on the rear tube by four pads in place of their bolts.
Every tube's end is closed by a plug and rests on one upright line in the middle of its end face, free to turn both ways, the soft side. Steel 700 counts with 0.9 of its strength, as beside welds; plain plates with 0.8, since one element through a plate makes it about 15% too strong in bending. The load goes on and comes off again: what then stays up is the bend for good. Batteries and cradles are left out, though they would help. Loads of legs and shoes come from the grid of frame_rise.py."""
import re, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import guard_mg3_run as R  # noqa: E402
from frame_rise import FLOOR, LEGS, LEG_X, MARGIN, SHOE_X, UNDER, frame, merged, rises  # noqa: E402
from guard import HERE, solver  # noqa: E402
from guard_mg_run import BREAK, CURVE, cells  # noqa: E402

JACKS = {"jack at the front end, middle": (60., 463., 50.), "jack at the front corner": (60., 62., 50.), "jack, painted middle": (352., 463., 80.), "jack at the rear end, middle": (684., 463., 50.), "jack at the rear corner": (684., 62., 50.)}
KN, WEAK, LOW = 45., .9, .8 * 355 / 700          # WEAK: steel beside welds; LOW: legs, strips and plates of steel 355
BENT, STAY = .01, .5          # strain above which elements are counted for each part; mm that any part may stay up once the load is off
LOCAL = {"pads", "plugs", "feet"}          # where the model's own supports and loads dent the steel


def parts():
    """Solid boxes ((x, y, z from and to), strong steel or plain, name)."""
    d = merged(); b = d["boxes"]; out = []; add = lambda n, x, y, z, strong=False: out.append((tuple(x) + tuple(y) + tuple(z), strong, n))
    def hollow(n, q, t, axis, strong=True):
        x, y, z = (list(map(float, q[a])) for a in "xyz")
        if axis != "z": add(n, x, y, [z[0], z[0] + t], strong); add(n, x, y, [z[1] - t, z[1]], strong)
        if axis != "x": add(n, [x[0], x[0] + t], y, z, strong); add(n, [x[1] - t, x[1]], y, z, strong)
        if axis != "y": add(n, x, [y[0], y[0] + t], z, strong); add(n, x, [y[1] - t, y[1]], z, strong)
    for e in ("front", "rear"):
        q = b[f"cross_tube_{e}"]; hollow(f"{e} tube", q, 4, "y"); y = q["y"]
        for v in ([y[0], y[0] + 16], [y[1] - 16, y[1]]): add("plugs", q["x"], v, q["z"], True)
    for e in ("sun", "door"):
        q = b[f"side_beam_{e}"]; x1 = q["x"][1]; hollow("side beams", {**q, "x": [q["x"][0], x1 - 2]}, 4, "x"); add("side beams", [x1 - 10, x1 - 2], q["y"], q["z"]); y, z = sum(q["y"]) / 2, sum(q["z"]) / 2
        for i in (-10, 10):
            for j in (-25, 25): add("pads", [x1 - 2, x1], [y + i - 5, y + i + 5], [z + j - 5, z + j + 5], True)
        for k in ("top", "bottom"): c = b[f"corner_plate_{e}_{k}"]; add("corner plates", c["x"], c["y"], c["z"])
    q = b["crossbar_rear"]; hollow("crossbar", q, 5, "y"); y = q["y"]; add("crossbar ends", q["x"], [y[0], y[0] + 8], q["z"]); add("crossbar ends", q["x"], [y[1] - 8, y[1]], q["z"]); tube_z, face = b["cross_tube_front"]["z"], b["cross_tube_front"]["x"]
    for i in range(1, 5):
        l = b[f"front_leg_{i}"]; hollow("legs", l, 4, "z", False); y = l["y"]
        for v in ([y[0], y[0] + 4], [y[1] - 4, y[1]]): add("gussets", [face[1], l["x"][0]], v, tube_z)
        f = b[f"front_foot_{i}"]; add("feet", f["x"], f["y"], f["z"], True); add("straps over the legs", [face[0], l["x"][1]], y, [tube_z[1], tube_z[1] + 4]); add("straps under the tube", [face[0], l["x"][0]], y, [tube_z[0] - 4, tube_z[0]])
        s = b[f"rear_strip_{i}"]; y = s["y"]; add("rear strips", s["x"], y, s["z"]); add("rear strips", s["doubler"]["x"], y, s["doubler"]["z"])
        for v in ([y[0], y[0] + 8], [y[1] - 8, y[1]]): add("ribs", s["ribs_x"], v, s["ribs_z"])
    return out


def deck(loads, h=22.):
    """Input for the solver. loads: kN up on the four legs and the four strips."""
    P = parts(); ends = [364. + 3, 1782. - 3]; mids = (2624., 3692.); mid = sum(merged()["boxes"]["cross_tube_front"]["z"]) / 2
    X, Y, Z = (cells({v for p, _, _ in P for v in p[2 * a:2 * a + 2]} | extra, h) for a, extra in ((0, {v + s for v in (*mids, LEG_X) for s in (-8.5, 0, 8.5)}), (1, {v + s for v in LEGS for s in (-8.5, 8.5)} | {ends[0] + 8, ends[1] - 8}), (2, {mid - 8.5, mid, mid + 8.5})))
    nx, ny, nz = len(X), len(Y), len(Z); full = np.zeros((nx - 1, ny - 1, nz - 1), int); c = [(v[1:] + v[:-1]) / 2 for v in (X, Y, Z)]; name = {}
    for p, strong, n in sorted(P, key=lambda q: q[1]):
        i, j, k = (np.nonzero((c[a] > p[2 * a]) & (c[a] < p[2 * a + 1]))[0] for a in range(3)); full[np.ix_(i, j, k)] = 2 if strong else 1
        for q in np.stack(np.meshgrid(i, j, k, indexing="ij"), -1).reshape(-1, 3): name.setdefault(n, set()).add(tuple(q))
    num = lambda i, j, k: 1 + i + nx * (j + ny * k); corners = lambda i, j, k: [num(i + a, j + b, k + c_) for c_ in (0, 1) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]; where = [tuple(q) for q in np.argwhere(full)]; el = [corners(*q) for q in where]
    used = sorted({q for e in el for q in e}); at = lambda q: (X[(q - 1) % nx], Y[((q - 1) // nx) % ny], Z[(q - 1) // (nx * ny)]); has = set(used); sets = {}
    for n in ("front tube", "side beams", "corner plates", "crossbar", "straps over the legs", "rear strips"):
        q = {v for w in name[n] for v in corners(*w)}; top = max(at(v)[2] for v in q); sets[n] = [v for v in q if at(v)[2] > top - .1]
    under = []          # nodes that take the push: the sleeve's place on each front foot, the lower edge of each strip
    for x, ys in ((LEG_X, LEGS), (SHOE_X, UNDER)):
        for y in ys: under.append([v for v in used if abs(at(v)[2] - 346.5) < .1 and abs(at(v)[0] - x) < (8.6 if x == LEG_X else 40) and abs(at(v)[1] - y) < (8.6 if x == LEG_X else 38)])
    # hold: one upright line at each end, so the tubes stay free to turn both ways
    hold = [v for v in used if min(abs(at(v)[1] - e) for e in ends) < .1 and min(abs(at(v)[0] - e) for e in mids) < .1]; pin = [v for v in hold if at(v)[0] < 3000 and abs(at(v)[2] - mid) < .1]
    st = lambda n, v: [f"*NSET,NSET={n}"] + [f"{q}," for q in sorted(v)]
    s = ["*NODE,NSET=ALL"] + ["%d,%.4f,%.4f,%.4f" % (q, *at(q)) for q in used] + ["*ELEMENT,TYPE=C3D8I,ELSET=E"] + ["%d,%s" % (i + 1, ",".join(map(str, e))) for i, e in enumerate(el)] + st("HOLD", hold) + st("PIN", pin) + st("LINE", [v for v in pin if at(v)[1] < 1000])
    keys = {f"T{i}": n for i, n in enumerate(sets)}; s += [q for i, n in enumerate(sets) for q in st(f"T{i}", sets[n])] + [q for i, v in enumerate(under) for q in st(f"L{i}", v)]
    for n, kind, f in (("M", 2, WEAK), ("W", 1, LOW)): s += [f"*ELSET,ELSET={n}"] + [f"{i + 1}," for i, q in enumerate(where) if full[q] == kind] + [f"*MATERIAL,NAME={n}", "*ELASTIC", "210000,.3", "*PLASTIC"] + ["%g,%g" % (c_ * f, e) for c_, e in CURVE] + [f"*SOLID SECTION,ELSET={n},MATERIAL={n}"]
    s += ["*BOUNDARY", "HOLD,3,3", "PIN,1,1", "LINE,2,2"] + ["*STEP,NLGEOM,INC=100", "*STATIC", ".2,1.,1e-5,.25", "*CLOAD"] + [f"{q},3,{1000 * p / len(v):.4f}" for v, p in zip(under, loads) for q in v]
    show = [q for n in [*keys, *(f"L{i}" for i in range(8))] for q in (f"*NODE PRINT,NSET={n},FREQUENCY=1", "U")] + ["*NODE PRINT,NSET=HOLD,TOTALS=ONLY,FREQUENCY=1", "RF", "*EL PRINT,ELSET=E,FREQUENCY=1", "PEEQ", "*END STEP"]; s += show + ["*STEP,NLGEOM,INC=100", "*STATIC", ".25,1.,1e-5,.5", "*CLOAD,OP=NEW"] + [f"{q},3,0." for v in under for q in v] + show
    names = {q: n for n, v in name.items() for q in v}; return "\n".join(s), dict(names=[names[q] for q in where], elements=el, at=at, sets=sets, keys=keys, under=under, hold=hold)


def read(text, names=()):
    """Last point under load: time, highest rise of every node set (mean for the loaded ones), largest strain, elements over 1% in every part, held load in kN; and "stays", the highest rise left once the load is off (none if that step is missing)."""
    part = re.split(r"\n\s*(displacements|equivalent plastic strain|total force)[^\n]*?(?:set (\w+) and )?time\s+([\dE+.\-]+)\s*\n", text); out = {}
    for kind, name, tm, body in zip(part[1::4], part[2::4], part[3::4], part[4::4]):
        r = np.array([v for v in (l.split() for l in body.splitlines()) if len(v) in (3, 4) and re.match(r"[-\d]", v[0])], float); q = out.setdefault(float(tm), {})
        if kind[0] == "t": q["held"] = abs(r[0][2]) / 1000
        elif kind[0] == "e": q["strain"] = r[:, 2].max(); q["bent"] = Counter(names[i - 1] if names else "steel" for i in {int(v) for v in r[r[:, 2] > BENT, 0]})
        else: q[name] = r[:, 3].mean() if name[0] == "L" else r[:, 3].max()
    t = max(v for v in out if v < 1.0001); off = out.get(max(out)) if max(out) > 1.9999 else None; return t, out[t] | {"stays": max(v for k, v in off.items() if k[0] in "LT") if off else None}


def loads(case):
    up, N, _ = rises(frame(), *JACKS[case][:2], KN, side=JACKS[case][2]); return N[:8] / 1000 + np.r_[np.zeros(4), N[8:] / 1000], up


def air():
    """Free height under the fire floor over each part of the lowered frame."""
    top = {}
    for p, _, n in parts(): top[n] = max(top.get(n, 0.), p[5])
    b = merged()["boxes"]["box_1"]["z"][1]; return {n: FLOOR - z for n, z in top.items() if n in ("front tube", "side beams", "corner plates", "crossbar", "straps over the legs", "rear strips")} | {"battery, front lifting ears": FLOOR - b, "battery, rear lifting ears": FLOOR - b}


def verdict(case, t, q, keys, up):
    room = air(); r = {n: q[k] for k, n in keys.items()}; line = lambda x: max(q[f"L{i}"] + (q[f"L{i + 4}"] - q[f"L{i}"]) * (x - LEG_X) / (SHOE_X - LEG_X) for i in range(4)); r |= {"battery, front lifting ears": line(2801.), "battery, rear lifting ears": line(3416.)}; why = [] if t > .999 else [f"load missed, {t * KN:.0f} of {KN:.0f} kN"]
    why += [f"{n} touches the fire floor, {v:.1f} of {room[n]:.1f} mm" for n, v in r.items() if v >= room[n]] + [f"{n} leaves {room[n] - v:.1f} mm, under the {MARGIN:g} asked" for n, v in r.items() if 0 < room[n] - v < MARGIN] + ([f"torn, strain {100 * q['strain']:.1f}%"] if q["strain"] > BREAK else []) + (["load off is missing"] if q["stays"] is None else [f"bent for good, {q['stays']:.1f} mm stay, {STAY} allowed"] if q["stays"] > STAY else []) + ([f"ends hold {q['held']:.1f} instead of {KN * t:.1f} kN"] if abs(q["held"] - KN * t) > .01 * KN else [])
    return f"frame, {case}, {KN:.0f} kN: {'FAIL, ' + '; '.join(why) if why else 'PASS'}; strain {100 * q['strain']:.2f}%, elements over 1%: {', '.join(f'{n} {v}' + ' (local)' * (n in LOCAL) for n, v in q['bent'].items()) or 'none'}; stays up {-1 if q['stays'] is None else q['stays']:.2f} mm; rises, mm (by hand; free): " + ", ".join(f"{n} {v:.1f} ({up[n]:.1f}; {room[n]:.1f})" for n, v in r.items()) + f"; held {q['held']:.1f} kN"


def run(case):
    p, up = loads(case); text, m = deck(p); t, q = read(R.solve(text), m["names"]); return verdict(case, t, q, m["keys"], up)


if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) > 1 else ""
    if word not in ("", "frame", "guard", "write"): raise SystemExit("use frame, guard, write or nothing")
    out = HERE / "rerun"; out.mkdir(exist_ok=True)
    if word == "write":
        (out / "guard_mg4").mkdir(exist_ok=True)
        for i, c in enumerate(JACKS, 1): (out / "guard_mg4" / f"{i}.inp").write_text(deck(loads(c)[0])[0], encoding="ascii"); print(f"{i}.inp  frame, {c}")
        raise SystemExit
    solver(); jobs = ([] if word == "guard" else [(run, (c,)) for c in JACKS]) + ([] if word == "frame" else [(R.run, ("open", c)) for c in R.cases("open")]); name = out / f"guard_mg4{'-' + word if word else ''}.txt"; name.write_text("")
    def safe(j):
        try: r = j[0](*j[1])
        except Exception as e: r = f"{', '.join(j[1])}: NO RESULT, {str(e)[-300:]!r}"
        with name.open("a", encoding="utf-8") as f: f.write(r + "\n")
        print(r, flush=True)
    with ThreadPoolExecutor(2) as ex: list(ex.map(safe, jobs))
