# SPDX-License-Identifier: GPL-3.0-or-later
"""Can the floor panel hold the frame sideways? Hand sums for the floor and its glue line, and the chassis study's own rail model with the
floor as an elastic glue line instead of a rigid hold (DEC-018 asks for this).

Run with the toolset loaded:  python sim/shell-joints/floor_hold.py [hand | quick | bolts]     writes floor_hold.json. About 15 minutes; "quick" leaves out the fine mesh, "bolts" runs only the bolted cases and adds them to the stored ones.
chassis/rail_shell.py is used as it is; only the text of its CalculiX input is changed on the way out.
"""
import json, os, re, shutil, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent; sys.path[:0] = [str(ROOT / "chassis"), str(ROOT / "params")]
from check_params import load  # noqa: E402
P = load(); G = 9.81
CAP = 5670.0                     # kg, the owner's new cap, 12,500 lb. params/th01.yaml still says 4,536; the requirements job changes it
GLUE = dict(G=0.7, lap=2.5, use=0.4, sf=2.0)     # MPa. Lap strength 2.5 SOURCED (Sikaflex-252 sheet). Shear modulus from Shore A 50, and 0.4 of the strength left when hot, aged and shaken: ASSUMED
STRIP, THICK = 50.0, 5.0         # mm, glue strip on each rail flange, ASSUMED
SKIN = dict(E=18000., G=3500., tau=70., a=14e-6)      # glass-epoxy skins: shear values ASSUMED for woven cloth at 0 and 90 degrees
AL_A = 23e-6
LEG_END, BOLT_K = 3140.0, 5000.0     # mm behind the ball, where the tongue leg ends on the rail; N/mm sideways for one M8 in a potted insert, ASSUMED
ALLOW = GLUE["lap"] * GLUE["use"] / GLUE["sf"]


def hand(L, m=CAP, rail_I=1.6e6, name=""):
    """L: length of the floor on the frame, mm. All of the house's side load goes through one section: more than can happen."""
    V = 0.5 * m * G; W = P["shell"]["body_width"]["value"]; tb = 1.2; k = GLUE["G"] * STRIP / THICK      # N/mm of slip per mm of rail
    tau = V / (W * tb); M = V * L / 8; bend = 6 * M / (tb * W ** 2)             # floor as a deep beam lying flat, bottom skin only
    sag = 5 * V * L ** 3 / 384 / (SKIN["E"] * tb * W ** 3 / 12) + 1.2 * V * L / 8 / (SKIN["G"] * W * tb)
    mean = V / (2 * L * STRIP); lam = (k / (4 * 69000 * rail_I)) ** .25; point = V / 4; peak = point * lam / 2 / STRIP; slip = peak * STRIP / k
    warp = (AL_A - SKIN["a"]) * 50 * L / 2; warp_tau = GLUE["G"] * warp / THICK      # 50 K away from the bonding temperature, end of the rail, no help from stretch of the parts
    return dict(length_mm=L, side_load_kN=V / 1e3, floor_shear_MPa=tau, floor_shear_safety=SKIN["tau"] / tau, floor_bending_MPa=bend, floor_sideways_mm=sag, glue_mean_MPa=mean, glue_peak_at_a_wheel_MPa=peak, slip_mm=slip,
                glue_allowed_MPa=ALLOW, glue_safety=GLUE["lap"] * GLUE["use"] / (mean + peak), heat_slip_mm=warp, heat_shear_strain=warp / THICK, heat_glue_MPa=warp_tau, all_together_safety=GLUE["lap"] * GLUE["use"] / ((mean + peak) ** 2 + warp_tau ** 2) ** .5)


def bolts_by_hand(kN=6.66, n=8, hole=25.0, rail_end=8480.0):
    """Bolts at one place only, where the tongue leg ends, become the fixed point. Everything else slides on the glue as the aluminium shrinks more than the floor, so the glue at the far end of the rail works hardest."""
    each = kN / n; bear = each * 1e3 / (1.2 * hole); slip = (AL_A - SKIN["a"]) * 50 * (rail_end - LEG_END); tau = GLUE["G"] * slip / THICK; h = hand(P["shell"]["body_length"]["value"])
    return dict(kN_each=each, skin_bearing_MPa=bear, bearing_safety=100 / bear, heat_slip_at_far_end_mm=slip, glue_all_together_safety=GLUE["lap"] * GLUE["use"] / ((h["glue_mean_MPa"] + h["glue_peak_at_a_wheel_MPa"]) ** 2 + tau ** 2) ** .5)      # 100 MPa bearing strength of the floor's 1.2 mm bottom skin on a 25 mm potted plug, ASSUMED


def rail(job):
    """One case of the chassis study, 40% on the front axle, mount at its rear end: the worst one without a sideways hold."""
    name, k, h, *b = job; bolts = b[0] if b else 0; os.environ["PATH"] = str(Path(shutil.which("ccx")).parent.parent / "mingw-w64" / "bin") + ";" + os.environ["PATH"]
    import rail_shell as R
    if k is None or k == 0: r = R.run(place=2, front=.4, h=h, floor=k is None); return name, dict(top=r["TOP"], safety=240 / r["TOP"][0], away=240 / r["TOP"][2])
    old, oldread = Path.write_text, Path.read_text; info = {}

    def write(self, text, *a, **kw):
        if self.name == "m.inp" and "*BOUNDARY" in text:
            head, rest = text.split("*BOUNDARY\n", 1); bc, tail = rest.split("*STEP", 1); rows = bc.split(); sym = {q.split(",")[0] for q in rows if q.endswith(",4,4")}
            hold = [q.split(",")[0] for q in rows if q.endswith(",2,2") and q.split(",")[0] not in sym]; keep = [q for q in rows if not (q.endswith(",2,2") and q.split(",")[0] in hold)]
            X = {q.split(",")[0]: [float(z) for z in q.split(",")[1:]] for q in head.split("*NODE, NSET=NALL\n", 1)[1].split("*ELEMENT", 1)[0].split()}
            x = [X[q][0] for q in hold]; each = k * (max(x) - min(x)) / len(hold); e0 = 900001; info.update(nodes={int(q): X[q] for q in hold}, each=each)      # nodes are not evenly spaced; the sum of the springs is right
            near = [q for q in hold if abs(X[q][0] - LEG_END) <= 100]; info["near"] = near
            sp = "*ELEMENT, TYPE=SPRING1, ELSET=GLUE\n" + "\n".join(f"{e0 + i},{q}" for i, q in enumerate(hold)) + f"\n*SPRING, ELSET=GLUE\n2\n{each:.6g}\n"
            if bolts: sp += "*ELEMENT, TYPE=SPRING1, ELSET=BOLTS\n" + "\n".join(f"{e0 + 100000 + i},{q}" for i, q in enumerate(near)) + f"\n*SPRING, ELSET=BOLTS\n2\n{bolts * BOLT_K / len(near):.6g}\n"
            sp += "*NSET, NSET=HOLD\n" + "\n".join(f"{q}," for q in hold) + "\n"; assert tail.count("*END STEP") == 1; tail = tail.replace("*END STEP", "*NODE PRINT, NSET=HOLD\nU\n*END STEP")
            text = head + sp + "*BOUNDARY\n" + "\n".join(keep) + "\n*STEP" + tail
        return old(self, text, *a, **kw)

    def read(self, *a, **kw):
        t = oldread(self, *a, **kw)
        if self.name == "m.dat":              # the last block of displacements is ours: what the glue and the bolts carry
            rows = [q.split() for q in t[t.rindex("displacements"):].splitlines()[1:]]; u = {int(q[0]): float(q[2]) for q in rows if len(q) == 4 and q[0].isdigit()}; near = {int(q) for q in info["near"]}
            info["bolts_kN"] = bolts * BOLT_K / len(near) * abs(sum(u[q] for q in near)) / 1e3; info["glue_MPa"] = max(abs(q) for q in u.values()) * k / STRIP; info["slip_mm"] = max(abs(q) for q in u.values())
        return t
    Path.write_text, Path.read_text = write, read
    try: r = R.run(place=2, front=.4, h=h)
    finally: Path.write_text, Path.read_text = old, oldread
    return name, dict(spring_N_mm_per_mm=k, top=r["TOP"], safety=240 / r["TOP"][0], away=240 / r["TOP"][2], held_nodes=len(info["nodes"]), bolts=bolts, bolts_carry_kN=info["bolts_kN"], largest_slip_mm=info["slip_mm"], glue_there_MPa=info["glue_MPa"])


if __name__ == "__main__":
    out = dict(allowed_glue_MPa=ALLOW, bumper_pull=hand(P["shell"]["body_length"]["value"]), gooseneck_lower_body=hand(5950.0), eight_bolts=bolts_by_hand()); print(json.dumps(out, indent=1))
    if "hand" not in sys.argv:
        k = GLUE["G"] * STRIP / THICK; jobs = [(f"{n}, {h} mm mesh", s, h) for h in ((20,) if "quick" in sys.argv else (20, 13)) for n, s in (("glue strip 50 x 5 mm", k), ("the same, a third as stiff", k / 3), ("glue strip 80 x 3 mm", GLUE["G"] * 80 / 3))]
        jobs = [(*q, 0) for q in jobs] + [(f"glue strip 50 x 5 mm and {n} M8 bolts in inserts within 100 mm of the leg end, {h} mm mesh", k, h, n) for h, n in ((20, 4),) + (() if "quick" in sys.argv else ((13, 4), (13, 8)))]
        if "bolts" in sys.argv: jobs = [q for q in jobs if q[3] or q[2] == 13 and q[1] == k]
        with ProcessPoolExecutor(1) as ex: out["rail"] = dict(ex.map(rail, jobs))      # one at a time: the fine mesh needs several GB
        known = {"rigid hold": (94, 117), "no hold": (151, 228)}                         # largest stress at the same place, 20 and 13 mm mesh, read from chassis/rail_shell.txt
        out["rail_from_chassis_study"] = {n: dict(MPa_20_and_13_mm=q, safety=[240 / z for z in q]) for n, q in known.items()}
        if "bolts" in sys.argv: out["rail"] = json.loads((HERE / "floor_hold.json").read_text(encoding="utf-8")).get("rail", {}) | out["rail"]
        for n, r in out["rail"].items(): print(n, r)
    if "hand" not in sys.argv: (HERE / "floor_hold.json").write_text(json.dumps(out, indent=1, default=float) + "\n", encoding="utf-8", newline="\n")
