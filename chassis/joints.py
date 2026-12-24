# SPDX-License-Identifier: GPL-3.0-or-later
"""Bolted joints of the frame, the battery tray, tyre load and hitch height by hand sums. CALCULATED from ASSUMED bolts and the forces of frame3d.py.

Run with the toolset loaded, after chassis/rail_shell.py:  python chassis/joints.py     writes chassis/joints.txt
Loads are the brief's (3 g and the rest); 1.5 is asked on yield. Bolts: 8.8 steel, coated, with isolating washers. Prying and thread fit are left out.
"""
import json, sys
import numpy as np
from frame_loads import C, G, HERE, K, TONGUE, axle_place, blocks, fatigue_1g, places
import frame3d as T
F, J, H, W = C["frame"], C["joints"], C["frame"]["hanger"], C["wheel"]; LB = 2.20462; SF = C["loads"]["safety_yield"]; AL = C["materials"]["aluminium"]["fy"]; AREA = {12: 84.3, 16: 157}
shear = lambda d: 0.6 * 640 * AREA[d]                                 # N, one shear plane at yield
bearing = lambda d, t, fy: 1.6 * fy * d * t                           # N at yield of the hole edge
grip = lambda d: 0.7 * 800 * AREA[d] * J["friction"]                  # N, one sliding face, full bolt tension


def group(P, Vx, Vz, M):
    """Largest shear on one bolt of a pattern [(x, z)] for shears and a turning moment about its middle."""
    P = np.array(P, float); P -= P.mean(0); r = (P ** 2).sum(); fx = Vx / len(P) + M * P[:, 1] / r; fz = Vz / len(P) + M * P[:, 0] / r; fx2 = Vx / len(P) - M * P[:, 1] / r; return float(np.max(np.hypot(np.maximum(abs(fx), abs(fx2)), np.maximum(abs(fz), abs(Vz / len(P) - M * P[:, 0] / r)))))


def envelope():
    """Largest end forces of every member over all cases and axle places, and the same at 3 g only."""
    b, r = blocks(); a0 = axle_place(b, r, TONGUE); out = {}
    for c in C["cases"]:
        for a in ([a0] if "parked" in c else places(a0)):
            for k, (i, j) in T.ends(T.build(c, shift=a - a0).solve()).items():
                n = k[0] if isinstance(k, tuple) else k
                for e, (p, v) in (("start", i), ("end", j)): out.setdefault((n, e), []).append((c, np.abs(v)))
    return out


def rows():
    env = envelope(); R = []
    def add(name, d, n, V, caps, slip=1):
        cap = min(caps); one = {c: v for c, v in V.items()}; c = max(one, key=one.get); v = one[c]; R.append(dict(joint=name, bolts=f"{n} M{d}", worst=c, per_bolt_kN=round(v / 1e3, 1), safety=round(cap / v, 2), slips=bool(v > slip * grip(d)), g1_kN=round(one.get("shock 3 g", 0) / 3e3, 1)))
    def per(keys, f):
        out = {}
        for k in keys:
            for c, v in env[k]: out[c] = max(out.get(c, 0), f(v))
        return out
    # hanger to web: the 3 g push comes from the plate model (one axle takes 60%), the rest from the beam model
    shell = [json.loads(x) for x in (HERE / "rail_shell.txt").read_text(encoding="utf-8").splitlines() if x.startswith("   {")]; push = max(max(s["reactions"]) for s in shell); p = [(x, z) for x in J["hanger_x"] for z in J["hanger_z"]]
    V = per([("hanger", "start"), ("hanger", "end")], lambda v: group(p, v[1], v[0], v[5])); V["shock 3 g"] = group(p, 0, push, push * W["arm"]); add("hanger to rail web and web plate", 12, len(p), V, [shear(12), bearing(12, F["sections"]["C10"]["tw"], AL)])
    e = [(x, 0) for x in J["ear_x"]]; V2 = per([("hanger", "end"), ("hanger", "start")], lambda v: group(e, v[1], v[0], v[5])); V2["shock 3 g"] = group(e, 0, push, push * W["arm"]); add("hanger to the axle's bracket", 16, len(e), V2, [shear(16), bearing(16, H["t"], H["fy"])])
    tw = F["sections"]["C5"]["tw"]; q = [(x, z) for x in (0, J["cross"][1]) for z in (0, J["cross"][0])]
    for k in F["cross"]:
        n = F["cross"][k]["n"]; add(f"cross-member to clip angle: {k}", 12, 4 * n, per([(f"cross-member, {k}", s) for s in ("start", "end")], lambda v: group(q, v[0] / n, v[2] / n, (v[4] + v[2] * J["cross"][2]) / n)), [shear(12), bearing(12, tw, AL)])
    lap = [(x, z) for x in J["leg_x"] for z in J["leg_z"]]; add("tongue leg to rail web", 12, len(lap), per([("tongue leg", "end")], lambda v: group(lap, v[0], v[2], v[4])), [shear(12), bearing(12, min(F["sections"]["C8"]["tw"], F["sections"]["C10"]["tw"]), AL)])
    nose = [(x, z) for x in J["nose_x"] for z in J["nose_z"]]; add("tongue leg to nose plate", 12, len(nose), per([("tongue leg", "start")], lambda v: group(nose, v[0], v[2], v[4])), [shear(12), bearing(12, F["sections"]["C8"]["tw"], AL)])
    add("battery beam to its cross-members", 12, 2, per([("battery beam", s) for s in ("start", "end")], lambda v: group([(0, 0), (0, J["cross"][0])], v[0], v[2], v[2] * J["cross"][2])), [shear(12), bearing(12, tw, AL)])
    return R, push


def tray():
    """Battery tray: a bent sheet that spans from the sun-side rail to the battery beam."""
    b = K.boxes(K.CHOSEN)["battery box"]; q = b["box"]; m = K.v("mass_budget", "battery"); L = q[3] - q[2]; ln = q[1] - q[0]; t = F["tray"]["t"]; M = 3 * G * m * L / 8; s = M / (ln * t * t / 6); fy = J["tray_fy"]; hold = J["tray_g"] * G * m; n = 2 * J["tray_bolts"]
    free = [q[1] - q[0] - 3 * (K.C["pack"]["size"][0] + K.C["pack"]["plug"]), q[3] - q[2] - K.C["pack"]["size"][1], q[5] - q[4] - 2 * K.C["pack"]["size"][2] - 5]
    return dict(sheet_mm=t, bending_3g=round(s), safety=round(fy / s, 2), at_1g=round(s / 3), sideways_hold_g=J["tray_g"], bolt_kN=round((hold ** 2 + (3 * G * m) ** 2) ** .5 / n / 1e3, 1), bolt_safety=round(min(shear(12), bearing(12, t, fy)) / ((hold ** 2 + (3 * G * m) ** 2) ** .5 / n), 1), room_each_side_mm=dict(length=free[0] / 2, width=free[1] / 2, height=free[2] / 2))


def axle_tube():
    """Bending in the axle tube at 3 g in every plate-model case: what the axle maker must confirm."""
    q = (HERE / "rail_shell.txt").read_text(encoding="utf-8").splitlines(); out = {}
    for n, r in zip(q[::2], q[1::2]):
        r = json.loads(r); out[n] = max(m * s / (1 - s) for m, s in zip(r["moment_kNm"], r["tube_share"])) if "first" not in n else 0
    n = max(out, key=out.get); s = out[n] * 1e6 * F["tube"]["half"] / F["tube"]["I"]; fy = C["materials"]["steel"]["fy"]; e = out["axles even"]
    return dict(worst=n, kNm=round(out[n], 1), stress=round(s), safety_on_assumed_yield=round(fy / s, 2), even_axles_kNm=round(e, 1), even_axles_safety=round(fy / (e * 1e6 * F["tube"]["half"] / F["tube"]["I"]), 2), yield_moment_needed_kNm=round(SF * out[n], 1))


def tyres():
    """Load on the worst tyre at the cap, and what a wrong hitch height does."""
    cap = K.v("limits", "loaded_mass"); on = cap - TONGUE; b, r = blocks(); a = axle_place(b, r, TONGUE); g = K.C["under_floor"]["gap"]; per = W["rate"] * g / a / (on * G)          # share moved to one axle per mm of hitch height
    f = lambda s, u: on * s / 2 * (1 + u) * LB; t = W["ratings_lb"]; out = dict(share_per_25_mm_hitch=round(25 * per, 3), hitch_mm_for_60=round(.1 / per)); 
    out["lb"] = {f"{s:.0%} on one axle, sides {u:.0%} apart from equal": round(f(s, u)) for s in (.5, .5 + 25 * per, .6) for u in (0, .05, .1)}; out["use"] = {k: round(f(.6, .1) / v, 2) for k, v in t.items()}; return out


if __name__ == "__main__":
    R, push = rows(); lim = fatigue_1g("aluminium, bolt holes in the flange", C["fatigue"]["rms_g"]["used"]); out = [f"push of one wheel on its hanger at 3 g {push / 1e3:.1f} kN; grip of one tight bolt face M12 {grip(12) / 1e3:.1f} kN, M16 {grip(16) / 1e3:.1f} kN; life limit at a hole {lim:.0f} N/mm2 at 1 g"]; bad = 0
    for r in R: bad += r["safety"] < SF; out.append(f"{r['joint']:52} {r['bolts']:7} worst {r['worst']:22} {r['per_bolt_kN']:5} kN a bolt, safety {r['safety']:5}{'' if r['safety'] >= SF else ' UNDER'}{', slips at this load' if r['slips'] else ', held by grip'}; 1 g {r['g1_kN']} kN")
    t, y = tray(), tyres(); bad += t["safety"] < SF or t["bolt_safety"] < SF; out += ["battery tray: " + json.dumps(t), "axle tube, for the axle maker to confirm: " + json.dumps(axle_tube()), "tyres: " + json.dumps(y), f"joints under the asked safety: {bad}"]
    print("\n".join(out)); (HERE / "joints.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); sys.exit(bool(bad))
