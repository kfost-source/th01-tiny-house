# SPDX-License-Identifier: GPL-3.0-or-later
"""Shell core study (gaps C-03, C-05): sizes each core and skin pair to meet U <= 0.30 with joints and the panel loads.

Run:  python sim/wall-core/wall_core.py        writes results.json and options.csv beside this file
Shared numbers come from params/th01.yaml. Everything typed below is local to this study and labelled.
SI units throughout (Pa, m, kg).
"""
import csv, itertools, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "params"))
from check_params import load_bumper_pull as load  # noqa: E402

P = load()
SH = P["shell"]

# ---- core foams. kind "min" = maker's guaranteed minimum; "typ" = typical or mean value ----------------------
# layers: boards of this XPS are at most 80 mm thick, so a thick wall is two boards with a glue line (0.034 is its 60 to 100 mm class).
# rho kg/m3, lam W/mK, tau Pa shear strength, G Pa, Ec Pa compressive modulus, sc Pa compressive strength. All SOURCED (README).
FOAMS = {
    "PIR 32 (Trymer 200L)":  dict(fam="PIR", rho=32.0, lam=.027, tau=159e3, G=1.793e6, Ec=5.171e6, sc=207e3, kind="typ"),
    "PIR 40 (Trymer 250L)":  dict(fam="PIR", rho=40.0, lam=.027, tau=206e3, G=2.344e6, Ec=6.894e6, sc=275e3, kind="typ"),
    "PIR 56 (Trymer 350L)":  dict(fam="PIR", rho=56.1, lam=.027, tau=241e3, G=2.688e6, Ec=8.963e6, sc=414e3, kind="typ"),
    "XPS 33 (Ravatherm LB)": dict(fam="XPS", rho=33.0, lam=.034, layers=2, tau=250e3, G=8.0e6, Ec=12e6, sc=300e3, kind="typ"),
    "PVC 48 (Divinycell H45)": dict(fam="PVC", rho=48.0, lam=.028, tau=460e3, G=12e6, Ec=45e6, sc=500e3, kind="min"),
    "PET 70 (Gurit PET 65)": dict(fam="PET", rho=70.0, lam=.032, tau=480e3, G=12e6, Ec=52e6, sc=610e3, kind="typ"),
    "PET 80 (Gurit PET 80)": dict(fam="PET", rho=80.0, lam=.032, tau=580e3, G=16e6, Ec=74e6, sc=860e3, kind="typ"),
}
KNOCK_TYP = 0.80     # ASSUMED: typical value -> design value
KNOCK_PIR = 0.73     # SOURCED ratio, Elfoam P200 shear modulus and strength across / along the rise; used for every PIR
# ---- skins ---------------------------------------------------------------------------------------------------
SKINS = {
    "glass-epoxy": dict(E=18e9, rho=P["materials"]["skin"]["density"]["value"],
                        s=150e6, a=14e-6),       # E, strength, expansion ASSUMED (E 15 to 22 GPa)
    "aluminium":   dict(E=70e9, rho=2700., s=110e6, a=23e-6),   # ASSUMED, 5052-type sheet
}
# least skin (outside, inside) in mm that survives handling, hail, stones and feet: ASSUMED, needs coupon tests
GAUGE = {"glass-epoxy": {"roof": (1.2, 0.8), "wall": (1.2, 0.8), "floor": (1.2, 2.0)},
         "aluminium":   {"roof": (1.0, 0.8), "wall": (1.0, 0.8), "floor": (1.0, 1.6)}}
STEP = [x / 5 for x in range(18)]
SF_FOOT = 1.5      # ASSUMED, on foam crushing under a small foot
FOOT_FE = 1.65     # SIMULATED: the Winkler formula reads 1.3 to 1.6 low against panel_fe.py case foot, more for thicker skins
# ---- areas and loads -----------------------------------------------------------------------------------------
L, W, H = (SH[k]["value"] / 1000 for k in ("body_length", "body_width", "wall_height"))
TAG = ""
if "--width" in sys.argv: TAG = "_w" + sys.argv[sys.argv.index("--width") + 1]; W = int(TAG[2:]) / 1000    # what-if only
sun = {k: P["sun"][k]["value"] for k in ("south_glass", "skylight", "other_glass")}
DOOR = 1.7                                     # m2, ASSUMED; doors have their own mass line
AREA = dict(roof=L * W - sun["skylight"], wall=2 * (L + W) * H - DOOR - sun["south_glass"] - sun["other_glass"], floor=L * W)
PSF = 47.880
SNOW = {"20 psf": 20 * PSF, "30 psf": 30 * PSF, "40 psf": 40 * PSF}   # SOURCED 24 CFR 3280.305, a benchmark, not a ruling
ROOF_DEAD = 10 * 9.81                          # ASSUMED solar and fittings, kg/m2 x g
WIND = 0.5 * 1.225 * 45 ** 2 * 1.3             # 45 m/s from VT-07, net pressure coefficient 1.3 ASSUMED
FLOOR_LIVE = 40 * PSF                          # SOURCED, same rule
FLOOR_SHOCK = 3 * 1.5e3                        # 3 g on 1.5 kPa of contents, ASSUMED spread
CROSS = 1.2                                    # m between frame cross members, ASSUMED until the chassis exists
FOOT = 1000.0                                  # N on a small patch, a person's heel or a furniture leg, ASSUMED
SF = 2.0                                       # brief, bonded joints
RS = 0.17                                      # m2K/W, both air films, ASSUMED (ISO 6946 wall value)


def core_for_u(lam, u_total=None):
    plain = (u_total or SH["u_opaque"]["value"]) / (1 + SH["joint_allowance"]["value"])
    return (1 / plain - RS) * lam


def design(f):
    k = KNOCK_TYP if f["kind"] == "typ" else 1.0
    kp = k * (KNOCK_PIR if f["fam"] == "PIR" else 1.0)
    return dict(tau=f["tau"] * kp, G=f["G"] * kp, Ec=f["Ec"] * k, sc=f["sc"] * k)


def panel(f, sk, tc, to, ti, q_live, q_str, span, ratio, foot=0.0):
    """One-way, simply supported strip per metre width. Thin-skin sandwich theory with core shear."""
    d, c = design(f), tc + (to + ti) / 2
    D = sk["E"] * to * ti / (to + ti) * c * c
    S = d["G"] * c * c / tc
    w = 5 * q_live * span ** 4 / (384 * D) + q_live * span ** 2 / (8 * S)
    M, V, tmin = q_str * span ** 2 / 8, q_str * span / 2, min(to, ti)
    skin = M / (c * tmin); wr = 0.5 * (sk["E"] * d["Ec"] * d["G"]) ** (1 / 3)
    r = dict(defl_mm=w * 1e3, defl_use=w / (span / ratio), skin_use=skin * SF / sk["s"], wrinkle_use=skin * SF / wr,
             shear_use=(V / c) * SF / d["tau"])
    if foot:                                   # inside skin as a plate on an elastic core (Winkler): p = P / 8 l^2
        l2 = (sk["E"] * ti ** 3 / 12 / 0.91 / (d["Ec"] / tc)) ** 0.5
        r["foot_use"] = SF_FOOT * FOOT_FE * foot / (8 * l2) / d["sc"]
    return r


def size(f, sk, name, zone, snow, tc):
    self_w = 12 * 9.81
    args = {"roof": (snow, snow + ROOF_DEAD + self_w, W - tc, 180, 0), "wall": (WIND, WIND, H, 180, 0),
            "floor": (FLOOR_LIVE, max(FLOOR_LIVE, FLOOR_SHOCK), CROSS, 240, FOOT)}[zone]
    best = None
    for a, b in itertools.product(STEP, STEP):
        to, ti = (GAUGE[name][zone][0] + a) / 1e3, (GAUGE[name][zone][1] + b) / 1e3
        r = panel(f, sk, tc, to, ti, *args)
        if max(x for k, x in r.items() if k.endswith("use")) <= 1:
            m = f["rho"] * tc + sk["rho"] * (to + ti)
            if best is None or m < best["kg_m2"] - 1e-9:
                best = dict(kg_m2=m, core_mm=tc * 1e3, outer_mm=to * 1e3, inner_mm=ti * 1e3, **r)
    return best


# weight that is not skin or core, (low, expected, high) kg. All ASSUMED.
EDGE = L * 4 + W * 4 + H * 4                          # m, body edges
OPEN = 36.0                                           # m, round glass and door, with cross ribs at the skylight and full-height posts at the big window, ASSUMED
EXTRA = {"glue and resin taken up by foam": [x * 2 * sum(AREA.values()) for x in (.20, .35, .60)],
         "edge and opening frames": [a * EDGE + b * OPEN for a, b in ((.8, 1.2), (1.2, 1.7), (1.8, 2.4))],
         "outside finish": [x * (AREA["roof"] + AREA["wall"]) for x in (.20, .35, .50)],
         "hard points, plates, sealant, trim": [25, 40, 65]}


MID_GLUE = 0.35                                       # kg/m2 for one full glue line between two boards, ASSUMED


def option(cores, skin, snow, tc=None, u_total=None):
    """cores: one foam name, or a dict with roof, wall and floor."""
    if isinstance(cores, str): cores = dict.fromkeys(AREA, cores)
    sk, out = SKINS[skin], {}
    for z in AREA:
        f = FOAMS[cores[z]]
        t = (tc.get(z) if isinstance(tc, dict) else tc) or -(-core_for_u(f["lam"], u_total) * 1e3 // 5) * 5 / 1e3      # up to the next 5 mm
        r = size(f, sk, skin, z, snow, t)
        if r is None: return dict(fails=z, core_mm=t * 1e3)
        r["kg_m2"] += MID_GLUE * (f.get("layers", 1) - 1)
        out[z] = dict(core=cores[z], **r)
    panels = sum(out[z]["kg_m2"] * AREA[z] for z in AREA)
    t = out["wall"]["core_mm"] / 1e3 + (out["wall"]["outer_mm"] + out["wall"]["inner_mm"]) / 1e3
    return dict(zones=out, panels_kg=panels, shell_kg=[panels + sum(e[i] for e in EXTRA.values()) for i in range(3)],
                floor_inside_m2=(L - 2 * t) * (W - 2 * t))


X, V, PT, PI = "XPS 33 (Ravatherm LB)", "PVC 48 (Divinycell H45)", "PET 80 (Gurit PET 80)", "PIR 40 (Trymer 250L)"
HYBRID = {"A. XPS walls and floor, PVC roof": dict(roof=V, wall=X, floor=X), "B. XPS everywhere": X, "C. PVC everywhere": V,
          "D. PVC, XPS floor": dict(roof=V, wall=V, floor=X)}
CH = "CHOSEN: A with a 120 mm roof for the skylight"
CHOSEN_TC = dict(roof=.120)      # panel_fe.py: 110 mm sags past L/180 round the skylight at 40 psf
GATE0_READY, GATE0_SHELL, DOSER_SAVED = 4114, 930, 162.5 - 35   # reports/gate-0: ready-to-tow with the shell on budget


def margins(shell):
    cap = P["limits"]["loaded_mass"]["value"]
    base = GATE0_READY - GATE0_SHELL + shell
    return [round((cap - m) / cap * 100, 1) for m in (base, base - DOSER_SAVED)]


def timber():
    """The boring one: 38 x 89 studs at 400 mm, mineral wool, plywood 9 + 6 mm, thin metal cladding. All ASSUMED."""
    m = .038 * .089 / .4 * 1.25 * 450 + .089 * .88 * 40 + .015 * 550 + 2.2
    fr = .038 / .4 * 1.25; rw, rs = .089 / .036, .089 / .12
    u = fr / (rs + RS + .115) + (1 - fr) / (rw + RS + .115)
    return m, u


def line(name, o):
    if "fails" in o: return [name, "does not fit: " + o["fails"]] + [""] * 9
    z, m = o["zones"], o["shell_kg"]
    return [name, "fits", "/".join(f"{z[k]['core_mm']:.0f}" for k in z), " ".join(f"{z[k]['outer_mm']:.1f}+{z[k]['inner_mm']:.1f}" for k in z),
            round(o["panels_kg"]), *(round(x) for x in m), round(o["floor_inside_m2"], 1), *margins(m[1])]


HEAD = ["option", "result", "core mm roof/wall/floor", "skins mm outside+inside roof wall floor", "panels kg", "shell low kg", "shell kg", "shell high kg",
        "inside floor m2", "margin % current doser", "margin % small doser"]

if __name__ == "__main__":
    q = SNOW["40 psf"]; rows = []; res = dict(area_m2=AREA, wind_Pa=WIND, extras_kg=EXTRA, options={}, sensitivity={})
    def run(name, *a, store="options", **k):
        o = option(*a, **k); res[store][name] = o; r = line(name, o); (rows if store == "options" else sens).append(r); return o
    sens = []
    for n, c in HYBRID.items(): run(n + ", glass skins", c, "glass-epoxy", q)
    run(CH, HYBRID["A. XPS walls and floor, PVC roof"], "glass-epoxy", q, tc=CHOSEN_TC)
    for f in FOAMS:
        for sk in SKINS: run(f"{f}, {sk} skins", f, sk, q)
    run("PIR 40, glass skins, 20 psf roof", PI, "glass-epoxy", SNOW["20 psf"])
    global_knock = KNOCK_PIR; KNOCK_PIR = 1.0
    for sk in SKINS: run(f"PIR 40, {sk} skins, no cut for foam direction", PI, sk, q)
    run("PIR 40, glass skins, 120 mm, no cut for foam direction", PI, "glass-epoxy", q, tc=.120); KNOCK_PIR = global_knock
    run("PIR 40, glass skins, wall 130 mm", PI, "glass-epoxy", q, tc=.130)
    for n, c in list(HYBRID.items())[:3] + [("PET 80", PT)]:
        run(n[:2] + " U target 0.27 (foam 10% worse than its sheet)", c, "glass-epoxy", q, store="sensitivity", u_total=.27)
        run(n[:2] + " joints not counted", c, "glass-epoxy", q, store="sensitivity", u_total=.36)
        for key, val, what in (("E", 15e9, "skin 15 GPa"),):
            keep = SKINS["glass-epoxy"][key]; SKINS["glass-epoxy"][key] = val
            run(f"{n[:2]} {what}", c, "glass-epoxy", q, store="sensitivity"); SKINS["glass-epoxy"][key] = keep
        keep = dict(GAUGE["glass-epoxy"]); GAUGE["glass-epoxy"].update(roof=(1.5, 1.5), wall=(1.5, 1.5), floor=(1.5, 2.0))
        run(f"{n[:2]} skins at least 1.5 mm", c, "glass-epoxy", q, store="sensitivity"); GAUGE["glass-epoxy"].update(keep)
    ch = res["options"][CH]; lining = [x * (AREA["roof"] + AREA["wall"]) for x in (5.0, 5.6, 6.5)]    # 5/16 in gypsum, ASSUMED kg/m2
    res["fire_lining_kg"] = lining; res["margin_with_lining_pct"] = margins(ch["shell_kg"][1] + lining[1])
    res["margin_low_expected_high_pct"] = [margins(x) for x in ch["shell_kg"]]
    res["largest_shell_for_10pct_margin_kg"] = [round(.9 * P["limits"]["loaded_mass"]["value"] - GATE0_READY + GATE0_SHELL + d) for d in (0, DOSER_SAVED)]
    span = dict(roof=W, wall=H, floor=CROSS)      # free bow for 50 K between the faces: a dT L^2 / 8c
    res["heat_bow_mm"] = {k: {z: SKINS[k]["a"] * 50 * span[z] ** 2 / 8 / (ch["zones"][z]["core_mm"] / 1e3) * 1e3 for z in ("roof", "wall")} for k in SKINS}
    for k in ("fire_lining_kg", "margin_with_lining_pct", "margin_low_expected_high_pct", "largest_shell_for_10pct_margin_kg", "heat_bow_mm"): print(k, res[k])
    res["U_plain_and_with_joints"] = {z: [1 / (RS + ch["zones"][z]["core_mm"] / 1e3 / FOAMS[ch["zones"][z]["core"]]["lam"]) * j for j in (1, 1.2)] for z in AREA}
    print(res["U_plain_and_with_joints"]); m, u = timber(); T = m * sum(AREA.values())
    res["timber"] = dict(kg_m2=m, U_plain=u, wall_kg=T)
    csv.writer((HERE / f"options{TAG}.csv").open("w", newline="", encoding="utf-8")).writerows([HEAD] + rows + [["SENSITIVITY"]] + sens)
    (HERE / f"results{TAG}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print({k: round(x, 1) for k, x in AREA.items()}, "wind Pa", round(WIND)); print({k: [round(i) for i in e] for k, e in EXTRA.items()})
    for f, d in FOAMS.items(): print(f"{f:26} lam*rho {d['lam']*d['rho']:.2f}  core for U {core_for_u(d['lam'])*1e3:.0f} mm")
    print(f"timber frame: {m:.1f} kg/m2, U {u:.2f} before extra joints, {T:.0f} kg")
    print(*HEAD, sep=" | ")
    for r in rows + sens: print(*r, sep=" | ")
    for z, o in res["options"][CH]["zones"].items(): print(z, {k: (round(x, 2) if isinstance(x, float) else x) for k, x in o.items()})
