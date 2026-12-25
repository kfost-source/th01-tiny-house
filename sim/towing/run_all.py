# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Runs the whole towing study and writes results/.  python sim/towing/run_all.py
Needs the toolset Python (numpy, scipy, yaml, matplotlib) and TOOL_CHRONO_PYTHON, the Python that holds PyChrono."""
import json, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.stats import qmc
from loads import G, I, P, axle_for, cargo, cases, dry, props, water, FULL, TRAVEL
import linear as L

HERE = Path(__file__).resolve().parent; OUT = HERE / "results"; LB = 2.20462; N = max(1, min(12, (os.cpu_count() or 4) - 2))
V, SLOW = I["pass_limits"]["speed"], 24.44                   # 105 and 88 km/h (65 and 55 mph)
LEFT = I["pass_limits"]["left_after_cycles"]; NC = I["pass_limits"]["cycles_to_die_out"]
q = np.log(1 / LEFT) / (2 * np.pi * NC); NEED = float(q / np.hypot(1, q))          # damping ratio that leaves 5% after 3 cycles
T, K = I["trailer"], I["truck"]


def job(name, rig, t, speed=V, **kw):
    return dict(name=name, rig=rig, V=speed, T=20, z1=K["z"], z2=t["z"], zh=I["hitch_z"], hz1=K["ride_hz"], hz2=T["ride_hz"], zeta1=K["ride_damping"],
                zeta2=T["ride_damping"], track1=K["track"], track2=T["track"], mu1=K["friction"], mu2=T["friction"], **kw)


def chrono(jobs):
    py = os.environ.get("TOOL_CHRONO_PYTHON") or sys.exit("Load the toolset first: TOOL_CHRONO_PYTHON is not set")
    chunks = [c for c in (jobs[i::N] for i in range(N)) if c]
    with tempfile.TemporaryDirectory() as d:
        def run(a):
            i, c = a; f, g = Path(d) / f"{i}.json", Path(d) / f"{i}.out"; f.write_text(json.dumps(c))
            subprocess.run([py, str(HERE / "chrono_sway.py"), str(f), str(g)], check=True); return json.loads(g.read_text())
        with ThreadPoolExecutor(N) as ex: return {o["name"]: o for part in ex.map(run, enumerate(chunks)) for o in part}


def decay(o, free_from):
    """Damping ratio and what is left three cycles after the first free swing, from the peaks of the hitch angle."""
    h = np.array(o["hist"]); t, th = h[:, 0], h[:, 1]
    k = [i for i in range(1, len(th) - 1) if t[i] > free_from and (th[i] - th[i - 1]) * (th[i + 1] - th[i]) <= 0 and abs(th[i]) > 1e-7]
    if o["folded"] or len(k) < 3: return dict(zeta=float("nan"), left=float("nan"))
    a = np.abs(np.diff(th[k]))                                      # swing to swing, so a steady offset drops out
    n = min(len(a), 2 * NC + 1); d = -np.polyfit(range(n), np.log(a[:n]), 1)[0]
    return dict(zeta=float(d / np.hypot(np.pi, d)), left=float(a[2 * NC] / a[0]) if len(a) > 2 * NC else float("nan"), swings=[round(float(np.degrees(x)), 2) for x in a[:8]])


def plot(R, o, A):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    ink, soft, col = "#191919", "#666666", ["#257de0", "#f47230", "#00b894"]
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": ink, "axes.labelcolor": soft, "xtick.color": soft, "ytick.color": soft, "axes.edgecolor": "#cccccc"})
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw=dict(width_ratios=[1.15, 1], wspace=1.0))
    for c, k, n in zip(col, (A, "U2 all cargo at the rear wall", f"long|{A}"), ("Loaded as planned", "All cargo at the rear wall", "Loaded as planned, tongue 0.3 m longer")):
        h = np.array(o[f"{k}|105" if k.startswith("long") else f"{k}|steer|105"]["hist"]); a.plot(h[:, 0] - 1, np.degrees(h[:, 1]), color=c, lw=2, label=n)
    a.set_xlim(0, 14); a.set_xlabel("seconds after the lane change starts"); a.set_ylabel("angle between truck and house, degrees"); a.grid(color="#eeeeee"); a.legend(frameon=False, loc="lower left", fontsize=8)
    a.set_title("Swing after a sudden lane change at 105 km/h", loc="left", fontsize=10.5, fontweight="bold")
    rows = list(R["cases"].items())[::-1]
    b.axvspan(10, 15, color="#f0f0f0", lw=0); b.axvspan(11, 12, color="#d9d9d9", lw=0)
    b.plot([v["frac"] * 100 for _, v in rows], range(len(rows)), "o", ms=9, color=col[0], mec="white", mew=1.5)
    for i, (k, v) in enumerate(rows): b.annotate(f"{v['frac']:.1%}, {v['tongue_lb']:,.0f} lb", (v["frac"] * 100, i), xytext=(0, 9), textcoords="offset points", ha="center", fontsize=8)
    b.set_yticks(range(len(rows)), [k for k, _ in rows]); b.set_ylim(-0.6, len(rows) - 0.3); b.set_xlim(5.5, 17.5); b.set_xlabel("tongue load, % of house mass\n(dark band: loaded target, light band: upset limit)")
    b.set_title("Tongue load by load case", loc="left", fontsize=10.5, fontweight="bold")
    for x in (a, b): x.spines[["top", "right"]].set_visible(False)
    fig.text(0.01, -0.07, "SIMULATED (left) and CALCULATED (right) from assumed masses and places. First model, not a safety approval.", fontsize=7.5, color=soft)
    fig.savefig(OUT / "tongue-and-sway.png", dpi=150, bbox_inches="tight", facecolor="white")


def main():
    if P["mass_budget"]["chassis"]["value"] != 620: sys.exit("This baseline study adds the longer tongue itself. Set TH01_PARAMS to reports/gate-0/params-gate0.yaml, or run dosing_machine.py")
    OUT.mkdir(exist_ok=True); R = {"needed_damping": NEED}; log = []; say = lambda *a: (print(*a), log.append(" ".join(map(str, a))))
    cs = cases(); A = "A travel water, cargo in place"; ax = axle_for(cs[A], I["design_tongue"]); pr = {k: props(v, ax) for k, v in cs.items()}
    st, gu, pa = (I["disturbances"][k] for k in ("steer", "gust", "pass")); rigs = {k: L.rig(v, ax) for k, v in pr.items()}
    kinds = dict(steer=(dict(steer=st), 1 + 1 / st["hz"]), gust=(dict(gust=gu), 1 + gu["time"]), passing=(dict(**{"pass": pa}), 1 + 1 / pa["hz"]))
    nudge = dict(steer=dict(amp=0.002, hz=0.5)); SP = {"105": V, "88": SLOW}
    say(f"needed damping ratio {NEED:.3f}; axle centre {ax:.3f} m behind the ball")

    # every Chrono job of the study, run together
    p = L.published(); goal = I["published"]["critical_speed"]; vs = [33, 34, 35, 36]; js = []
    for dt in (0.001, 0.0005): js += [{**job(f"pub{dt}|{v}", p, dict(z=0), v, steer=dict(amp=0.002, hz=0.5), flat=True, dt=dt), "track2": 2.0} for v in vs]
    for k in rigs:
        js.append(job(f"{k}|nudge", rigs[k], pr[k], **nudge))
        js += [job(f"{k}|{n}|{s}", rigs[k], pr[k], u, **d) for n, (d, _) in kinds.items() for s, u in SP.items()]
    js += [job("flat", rigs[A], dict(z=0), flat=True, **nudge), job("half", rigs[A], pr[A], dt=0.0005, **kinds["steer"][0])]
    half = {n: 0.5 for n in FULL}; mw = {"travel": 100.0, "half": 255.0}; xs = {"travel": 4.8, "half": 5.3}
    wp = {"travel": pr[A], "half": props(dry() + water(half) + cargo(), ax)}; grid = [(w, d) for w in (0.4, 0.6, 0.8, 1.2, 1.6) for d in (0.06, 0.10, 0.15, 0.25)]; old = dict(I["slosh"])
    for w, d in grid:
        I["slosh"].update(width=w, depth=d); sh = L.slosh_share(w, d)
        js += [job(f"slosh|{w}|{d}|{n}", L.rig(wp[n], ax, slosh=sh * mw[n], slosh_x=xs[n]), wp[n], **kinds["steer"][0]) for n in mw]
    I["slosh"].update(old)
    W2 = 2.42; tr2 = T["track"] - (P["shell"]["body_width"]["value"] / 1e3 - W2); np_ = {k: props(v, ax, W2) for k, v in cs.items()}
    js += [{**job(f"narrow|{k}|{s}", L.rig(np_[k], ax), np_[k], u, **kinds["steer"][0]), "track2": tr2} for k in cs for s, u in SP.items()]
    # the option we recommend: the frame grows forward, everything else sits 0.3 m further from the ball, same tongue share
    dx = I["longer_tongue"]; fr = I["layout"]["chassis"][0]; steel = I["longer_tongue_steel"] / dx
    mv = lambda it, d: [(m + steel * d, x + d / 2, z, l + d) if (x, l) == (fr[1], fr[3]) else (m, x if x == "axle" else x + d, z, l) for m, x, z, l in it]; keep = T["aero_x"]
    axl = axle_for(mv(cs[A], dx), I["design_tongue"]); lp = {k: props(mv(v, dx), axl) for k, v in cs.items()}; T["aero_x"] = keep + dx
    js += [job(f"long|{k}|{s}", L.rig(lp[k], axl), lp[k], u, **kinds["steer"][0]) for k in cs for s, u in SP.items()]
    c0 = P["load_budget"]["cargo"]["value"]; gate = {}                 # cargo sent to the rear wall until the tongue reads 11% or 10%
    for nm, d, x in (("baseline", 0, ax), ("longer tongue", dx, axl)):
        T["aero_x"] = keep + d
        for lim in (0.11, 0.10):
            load = lambda b: mv(dry() + water(TRAVEL) + cargo(c0 - b) + cargo(b, I["cargo_rear_x"], 0.6), d)
            b = float(brentq(lambda b: props(load(b), x)["frac"] - lim, 1, c0 - 1)); t = props(load(b), x); g = L.rig(t, x); gate[(nm, lim)] = (b, L.critical_speed(g, NEED) * 3.6)
            js += [job(f"gate|{nm}|{lim}|{s}", g, t, u, **kinds["steer"][0]) for s, u in SP.items()]
    T["aero_x"] = keep
    o = chrono(js)

    lin = L.critical_speed(p); res = {dt: float(np.interp(0, [decay(o[f"pub{dt}|{v}"], 4)["zeta"] for v in vs][::-1], vs[::-1])) for dt in (0.001, 0.0005)}
    R["published"] = dict(paper=goal, linear=lin, chrono=res[0.001], chrono_half_step=res[0.0005])
    say(f"published critical speed {goal} m/s: linear {lin:.2f}, Chrono {res[0.001]:.2f}, Chrono half step {res[0.0005]:.2f}")
    t = pr[A]; hz = L.hand(t, ax, V); r = L.rig(t, ax, relax=False, aero=False); r["m1"] *= 1e6; r["J1"] *= 1e6
    r["trailer_axles"] = [(ax, sum(c for _, c in r["trailer_axles"]))]; R["hand"] = dict(hand=hz[0], linear_heavy_truck=L.sway(r, V)[0], linear=L.sway(rigs[A], V)[0])
    say(f"hand {hz[0]:.3f}, linear with an endless truck {R['hand']['linear_heavy_truck']:.3f}, with the real truck {R['hand']['linear']:.3f}")

    R["cases"] = {}
    for k in rigs:
        t = pr[k]; row = dict(mass=t["m"], cg=t["x"], cg_z=t["z"], iz=t["iz"], tongue_kg=t["tongue"], tongue_lb=t["tongue"] * LB, frac=t["frac"], linear=L.sway(rigs[k], V)[0], linear_88=L.sway(rigs[k], SLOW)[0],
                          critical=L.critical_speed(rigs[k]) * 3.6, ok_to=L.critical_speed(rigs[k], NEED) * 3.6, chrono_small=decay(o[f"{k}|nudge"], 3.2)["zeta"])
        for n, (_, f) in kinds.items():
            for s, u in SP.items():
                q = o[f"{k}|{n}|{s}"]; h = np.array(q["hist"]); d = decay(q, f)
                row[f"{n}_{s}"] = dict(left=d["left"], swings=d.get("swings"), peak_deg=float(np.degrees(abs(h[:, 1]).max())), folded=q["folded"], lowest_wheel=q["lowest_wheel_load"], tyre_use=q["tyre_use"], truck_g=float(abs(h[:, 4]).max() * u / G))
        R["cases"][k] = row
        say(f"{k:44} {t['m']:5.0f} kg Iz {t['iz']:.0f} tongue {t['tongue']:4.0f} kg {t['tongue']*LB:5.0f} lb {t['frac']:.1%} | damping linear {row['linear']:.3f} Chrono {row['chrono_small']:.3f}, 88: {row['linear_88']:.3f} | meets rule to {row['ok_to']:.0f}, grows above {row['critical']:.0f} km/h | left after 3 cycles 105/88: "
            + ", ".join(f"{n} {row[n+'_105']['left']:.1%}/{row[n+'_88']['left']:.1%}" for n in kinds) + f" | steer 105: peak {row['steer_105']['peak_deg']:.1f} deg, truck {row['steer_105']['truck_g']:.2f} g, wheel {row['steer_105']['lowest_wheel']:.2f}, tyre {row['steer_105']['tyre_use']:.2f}{' FOLDED' if row['steer_105']['folded'] else ''}")
    R["flat_check"] = decay(o["flat"], 3.2)["zeta"]; a, b = (abs(np.array(o[n]["hist"])[:, 1]).max() for n in (f"{A}|steer|105", "half")); R["step_check"] = float(abs(a / b - 1))
    say(f"case A in Chrono without roll: damping {R['flat_check']:.3f}, with roll {R['cases'][A]['chrono_small']:.3f}, linear {R['cases'][A]['linear']:.3f}. Timestep halved: peak angle changes {R['step_check']:.2%}")

    R["slosh"] = []
    for w, d in grid:
        f = float(np.sqrt(G * np.pi / w * np.tanh(np.pi * d / w)) / 2 / np.pi); z = {n: decay(o[f"slosh|{w}|{d}|{n}"], kinds["steer"][1])["left"] for n in mw}
        R["slosh"].append(dict(width=w, depth=d, hz=f, share=L.slosh_share(w, d), **z)); say(f"water {w} m wide, {d} m deep, sloshes at {f:.2f} Hz, {L.slosh_share(w, d):.0%} moves: left after 3 cycles, travel water {z['travel']:.1%}, half-full tanks {z['half']:.1%}")
    R["narrow"] = {}
    for k in cs:
        z = {s: decay(o[f"narrow|{k}|{s}"], kinds["steer"][1])["left"] for s in SP}; q = o[f"narrow|{k}|105"]
        R["narrow"][k] = dict(tongue=np_[k]["tongue"], linear=L.sway(L.rig(np_[k], ax), V)[0], lowest_wheel=q["lowest_wheel_load"], **z); say(f"body 2.42 m wide, {k:44} left 105/88 {z['105']:.1%}/{z['88']:.1%}, lowest wheel load {q['lowest_wheel_load']:.2f}")

    # uncertain inputs, linear model
    lo = [0.79, 0.75, 0.9, 1.10, 3.45, 3150, 0.25]; hi = [1.40, 1.25, 1.25, 1.45, 3.70, 4100, 0.50]; X = qmc.scale(qmc.Sobol(7, seed=1).random(1024), lo, hi); R["spread"] = {}
    names = ["trailer tyre", "truck tyre", "trailer yaw inertia", "hitch overhang", "wheelbase", "truck mass", "wind centre"]
    for k, tp, at, d in [(k, pr[k], ax, 0) for k in cs] + [(f"longer tongue, {k[:2].strip()}", lp[k], axl, dx) for k in cs]:
        zz = []
        for x in X:
            T["aero_x"] = 1.5 + d + 6.7 * x[6]; rg = L.rig(tp, at, dict(mass=x[5], iz=K["iz"] * x[5] / K["mass"] * (x[4] / K["wheelbase"]) ** 2, wheelbase=x[4], overhang=x[3]), tyre=x[0], truck_tyre=x[1], iz=x[2])
            zz.append([L.sway(rg, u)[0] for u in (V, SLOW)])
        T["aero_x"] = keep; z = np.array(zz); rk = lambda y: np.argsort(np.argsort(y)); R["spread"][k] = {s: dict(p5=float(np.percentile(z[:, i], 5)), p50=float(np.median(z[:, i])), p95=float(np.percentile(z[:, i], 95)), meets=float((z[:, i] >= NEED).mean()), grows=float((z[:, i] < 0).mean())) for i, s in enumerate(SP)}
        R["spread"][k]["rank"] = {n: float(np.corrcoef(rk(X[:, i]), rk(z[:, 0]))[0, 1]) for i, n in enumerate(names)}
        say(f"spread {k:44} " + " | ".join(f"{s} km/h 5/50/95%: {q['p5']:.3f} {q['p50']:.3f} {q['p95']:.3f} meets {q['meets']:.0%} grows {q['grows']:.0%}" for s, q in R["spread"][k].items() if s != "rank"))
    say("what matters most in A:", {k: round(v, 2) for k, v in R["spread"][A]["rank"].items()})

    R["longer_tongue"] = {"axle": axl}
    for k in cs:
        z = {s: decay(o[f"long|{k}|{s}"], kinds["steer"][1])["left"] for s in SP}; R["longer_tongue"][k] = dict(tongue_lb=lp[k]["tongue"] * LB, frac=lp[k]["frac"], **z); say(f"tongue {dx} m longer, axle {axl:.2f} m, {k:44} {lp[k]['tongue']*LB:.0f} lb {lp[k]['frac']:.1%} left after lane change 105/88 {z['105']:.1%}/{z['88']:.1%}")
    R["gate"] = {}
    for (nm, lim), (b, ok) in gate.items():
        z = {s: decay(o[f"gate|{nm}|{lim}|{s}"], kinds["steer"][1])["left"] for s in SP}; R["gate"][f"{nm} {lim}"] = dict(kg=b, ok_to=ok, **z); say(f"tongue gate {lim:.0%}, {nm:14} reached with {b:.0f} kg at the rear wall: left 105/88 {z['105']:.1%}/{z['88']:.1%}, meets the rule to {ok:.0f} km/h")
    R["truck_only_braking"] = {}
    for nm, tp, at, d in (("baseline", pr, ax, 0), ("longer tongue", lp, axl, dx)):
        T["aero_x"] = keep + d
        for k in cs:
            for s, u in SP.items():
                v = [L.sway(L.rig(tp[k], at), u, g * G)[0] for g in (0, 0.1, 0.2, 0.3)]; R["truck_only_braking"][f"{nm}|{k}|{s}"] = v; say(f"truck slows alone at 0/0.1/0.2/0.3 g, {nm}, {s} km/h, {k:44} " + " ".join(f"{x:.3f}" for x in v))
    T["aero_x"] = keep

    R["axle"] = []
    for f in (0.10, 0.11, 0.118, 0.12, 0.13, 0.14):
        x = axle_for(cs[A], f); row = dict(design=f, axle=x)
        for k, v in cs.items(): t = props(v, x); g = L.rig(t, x); row[k[:2].strip()] = dict(tongue=t["tongue"], frac=t["frac"], zeta=L.sway(g, V)[0], z88=L.sway(g, SLOW)[0], ok_to=3.6 * L.critical_speed(g, NEED))
        R["axle"].append(row); say(f"design {f:.1%} axle {x:.2f} m | " + " | ".join(f"{k} {q['tongue']*LB:.0f} lb {q['frac']:.1%} {q['zeta']:.3f} ok to {q['ok_to']:.0f}" for k, q in row.items() if isinstance(q, dict)))
    R["levers"] = {}
    def lever(name, d=0.0, tyre=1.0, f=I["design_tongue"]):
        x = axle_for(mv(cs[A], d), f); T["aero_x"] = keep + d
        q = {k[:2].strip(): 3.6 * L.critical_speed(L.rig(props(mv(v, d), x), x, tyre=tyre), NEED) for k, v in cs.items()}; T["aero_x"] = keep; R["levers"][name] = q; say(f"lever {name:36} meets the rule up to km/h: " + " ".join(f"{k} {v:.0f}" for k, v in q.items()))
    lever("as designed"); lever("tongue 0.3 m longer", d=dx); lever("tyres 25% stiffer", tyre=1.25); lever("both", d=dx, tyre=1.25); lever("13% tongue", f=0.13)

    R["tanks"] = []; c0 = sum(w["full"] * w["x"] for w in I["water"].values()) / 510
    for place in (2.2, c0, 7.4):
        f = [props(dry() + water(w, place - c0) + cargo(), axle_for(dry() + water(TRAVEL, place - c0) + cargo(), I["design_tongue"]))["frac"] for w in ({}, TRAVEL, FULL)]
        R["tanks"].append(dict(x=place, empty=f[0], travel=f[1], full=f[2])); say(f"tanks centred {place:.2f} m: tongue empty {f[0]:.1%} travel {f[1]:.1%} full {f[2]:.1%}")
    m = pr[A]["m"]; mom = lambda lim: (pr[A]["frac"] - lim) * m * ax; far = I["cargo_rear_x"] - I["cargo"]["x"]
    R["room"] = dict(per_cm=0.01 / ax, rear_kg_11=mom(0.11) / far, rear_kg_10=mom(0.10) / far, all_cargo_10=I["cargo"]["x"] + mom(0.10) / 270, heaviest_lb_at_1100=1100 / I["design_tongue"])
    say("room:", {k: round(v, 4) for k, v in R["room"].items()})
    (OUT / "results.json").write_text(json.dumps(R, indent=1), encoding="utf-8", newline="\n"); (OUT / "log.txt").write_text("\n".join(log) + "\n", encoding="utf-8", newline="\n")
    plot(R, o, A)


if __name__ == "__main__":
    main()
