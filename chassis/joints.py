# SPDX-License-Identifier: GPL-3.0-or-later
"""Bolted joints of the frame, the battery tray, tyre load and hitch height by hand sums. CALCULATED from ASSUMED bolts and the forces of frame3d.py.

Run with the toolset loaded, after chassis/rail_shell.py:  python chassis/joints.py     writes chassis/joints.txt
Loads are the brief's (3 g and the rest); 1.5 is asked on yield. Bolts: 8.8 steel, coated, with isolating washers. Prying and thread fit are left out.
"""
import json, sys
import numpy as np
from frame_loads import C, G, HERE, K, TONGUE, axle_place, blocks, columns, fatigue_1g, places
import frame3d as T
F, J, H, W = C["frame"], C["joints"], C["frame"]["hanger"], C["wheel"]; LB = 2.20462; SF = C["loads"]["safety_yield"]; AL = C["materials"]["aluminium"]["fy"]; AREA = {12: 84.3, 16: 157}
shear = lambda d: 0.6 * 640 * AREA[d]                                 # N, one shear plane at yield
bearing = lambda d, t, fy: 1.6 * fy * d * t                           # N at yield of the hole edge
grip = lambda d: 0.7 * 800 * AREA[d] * J["friction"]                  # N, one sliding face, full bolt tension


def group(P, Vx, Vz, M):
    """Largest shear on one bolt of a pattern [(x, z)] for shears and a turning moment about its middle."""
    P = np.array(P, float); P -= P.mean(0); r = (P ** 2).sum(); fx = Vx / len(P) + M * P[:, 1] / r; fz = Vz / len(P) + M * P[:, 0] / r; fx2 = Vx / len(P) - M * P[:, 1] / r; return float(np.max(np.hypot(np.maximum(abs(fx), abs(fx2)), np.maximum(abs(fz), abs(Vz / len(P) - M * P[:, 0] / r)))))


def envelope():
    """Largest end forces of every member over all cases and axle places. At 3 g also 40 and 60% on the front axle and a tube half as stiff."""
    b, r = blocks(); a0 = axle_place(b, r, TONGUE); out = {}
    for c in C["cases"]:
        for a, q, u in ([(a0, .5, 1)] if "parked" in c else [(a, q, u) for a in places(a0) for q in ((.4, .5, .6) if "shock" in c else (.5,)) for u in ((1, .5) if "shock" in c else (1,))]):
            for k, (i, j) in T.ends(T.build(c, shift=a - a0, share=q, tube=u).solve()).items():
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
    # hanger to web: the 3 g push comes from the plate model (one axle takes 60%), the rest from the beam model. Worst usable axle place, bolts shared with the cross-member's angles
    push = max(max(s["reactions"]) for s in shells()); gap = K.C["under_floor"]["gap"] / 2; lo, hi = places(0)[1:]; pat = [(columns(b)[0], b) for a in range(round(lo), round(hi) + 1, 2) for b in (a - gap - W["arm"], a + gap - W["arm"])]
    tw = F["sections"]["C5"]["tw"]; q = [(x, z) for x in (0, J["cross"][1]) for z in (0, J["cross"][0])]; E = lambda k, f: per([(f"cross-member, {k}", s) for s in ("start", "end")], f); short = F["clip"]["short"]; extra = max(max(E(k, lambda v: np.hypot(v[1], v[2]) / 4).values()) for k in short)
    def top(Vx, Vz, M): return max(group([(x, z) for x in c for z in J["hanger_z"]], Vx, Vz, M + Vz * abs(sum(c) / len(c) - b)) for c, b in pat) + extra
    V = per([("hanger", "start"), ("hanger", "end")], lambda v: top(v[1], v[0], v[5])); V["shock 3 g"] = top(0, push, push * W["arm"]); dz = J["hanger_z"][1] - J["hanger_z"][0]
    legs = {}                                                          # the angle's leg on the rail web, bent open by the end moment: fixed at the heel and at the tight bolt
    for k in F["cross"]:
        s = k in short; z = J["hanger_z"] if s else J["clip_z"]; t = F["clip"]["t_short" if s else "t"]; zz = F["clip"]["z_short"] if s else [F["top"] - 254 + 12, F["top"] - 12]; strip = min(55, (z[1] - z[0]) / 2 + min(z[0] - zz[0], zz[1] - z[1])); m = 2 if s or F["cross"][k]["n"] == 2 else 1; f = max(E(k, lambda v: v[4] / (z[1] - z[0]) / m + abs(v[0]) / 2 / m).values()); legs[k] = (round(f / 1e3, 1), round(f * (F["clip"]["gauge"] - t) / 2 / (strip * t * t / 6)))
    pull = max(m * 1e6 / dz / 5 + f * 1e3 / 10 for s in shells() for f, m in zip(s["side_kN"], s["bolt_moment_kNm"])) + 1e3 * max(legs[k][0] for k in short); add("hanger to rail web and web plate, worst place", 16, 10, V, [shear(16), bearing(16, F["sections"]["C10"]["tw"], AL)], slip=1 - pull / (0.7 * 800 * AREA[16]))
    e = [(x, 0) for x in J["ear_x"]]; V2 = per([("hanger", "end"), ("hanger", "start")], lambda v: group(e, v[1], v[0], v[5])); V2["shock 3 g"] = group(e, 0, push, push * W["arm"]); add("hanger to the axle's bracket", 16, len(e), V2, [shear(16), bearing(16, H["t"], H["fy"])])
    for k in F["cross"]:                                               # paired angles grip on two faces
        n = F["cross"][k]["n"]; add(f"cross-member to clip angle: {k}", 12, 4 * n, E(k, lambda v: group(q, v[0] / n, v[2] / n, (v[4] + v[2] * J["cross"][2]) / n)), [shear(12), bearing(12, tw, AL)], slip=2 if k in short else 1)
    info = (legs, dict(pull_kN=round(pull / 1e3, 1), extra_kN=round(extra / 1e3, 1), fewest_columns=min(len(c) for c, _ in pat)))
    lap = [(x, z) for x in J["leg_x"] for z in J["leg_z"]]; add("tongue leg to rail web", 16, len(lap), per([("tongue leg", "end")], lambda v: group(lap, v[0], v[2], v[4])), [shear(16), bearing(16, min(F["sections"]["C8"]["tw"], F["sections"]["C10"]["tw"]), AL)])
    nose = [(x, z) for x in J["nose_x"] for z in J["nose_z"]]; add("tongue leg to nose plate", 12, len(nose), per([("tongue leg", "start")], lambda v: group(nose, v[0], v[2], v[4])), [shear(12), bearing(12, F["sections"]["C8"]["tw"], AL)])
    add("battery beam to its cross-members", 12, 2, per([("battery beam", s) for s in ("start", "end")], lambda v: group([(0, 0), (0, J["cross"][0])], v[0], v[2], v[2] * J["cross"][2])), [shear(12), bearing(12, tw, AL)])
    return R, push, *info


def tray():
    """Battery tray: a bent sheet with ribs that spans from the sun-side rail to the battery beam."""
    b = K.boxes(K.CHOSEN)["battery box"]; q = b["box"]; m = K.v("mass_budget", "battery"); L = q[3] - q[2]; ln = q[1] - q[0]; f = F["tray"]; t = f["t"]; h, u = f["rib"]; nr = f["ribs"]
    A = [ln * t, nr * h * u, nr * (h - u) * u]; z = [t / 2, t + u / 2, t + u + (h - u) / 2]; I0 = [ln * t ** 3 / 12, nr * h * u ** 3 / 12, nr * u * (h - u) ** 3 / 12]; zn = np.dot(A, z) / sum(A); I = sum(I0) + sum(a * (y - zn) ** 2 for a, y in zip(A, z))
    M = 3 * G * m * L / 8; sheet, rib = M * zn / I, M * (t + h - zn) / I; sf = min(J["tray_fy"] / sheet, AL / rib); hold = J["tray_g"] * G * m; n = 2 * J["tray_bolts"]; load = (hold ** 2 + (3 * G * m) ** 2) ** .5 / n
    return dict(sheet_mm=t, ribs=nr, sheet_3g=round(sheet), rib_3g=round(rib), safety=round(sf, 2), sag_1g_mm=round(5 * G * m * L ** 3 / 384 / C["materials"]["aluminium"]["E"] / I, 1), sideways_hold_g=J["tray_g"], bolt_kN=round(load / 1e3, 1), bolt_safety=round(min(shear(12), bearing(12, t, J["tray_fy"])) / load, 1))


def axle_tube():
    """The axle tube just outside the hanger, where it carries the whole wheel moment and the twist from the trailing arm. What the axle maker must confirm."""
    t = F["tube"]; Am = (2 * t["half"] - t["wall"]) ** 2; arm = W["y"] - F["rail"]["inside"] + H["t"] / 2; fy = C["materials"]["steel"]["fy"]; lim = [fatigue_1g("steel, welded cross-member on the flange", r) for r in (C["fatigue"]["rms_g"]["used"], C["fatigue"]["rms_g"]["high"])]
    def one(R): M, q = R * arm, R * W["arm"]; s, tau = M * t["half"] / t["I"], q / (2 * Am * t["wall"]); v = (s * s + 3 * tau * tau) ** .5; return dict(bending_kNm=round(M / 1e6, 1), twist_kNm=round(q / 1e6, 1), stress=round(v), safety=round(fy / v, 2), life_used=[round((s / 2 + (s * s / 4 + tau * tau) ** .5) / 3 / x, 2) for x in lim])
    r = [max(s["reactions"]) for s in shells()]; even = next(max(s["reactions"]) for n, s in shells(True) if n == "axles even"); return {"60% on one axle": one(max(r)), "even axles": one(even), "smaller 76 x 5 mm tube, 60%": round(fy / (((max(r) * arm * 38 / 1.2e6) ** 2 + 3 * (max(r) * W["arm"] / (2 * 71 ** 2 * 5)) ** 2) ** .5), 2)}


def shells(names=False):
    """Stored plate-model results of the present design."""
    q = (HERE / "rail_shell.txt").read_text(encoding="utf-8").splitlines(); z = [(n, json.loads(r)) for n, r in zip(q[::2], q[1::2]) if not n.startswith("first")]; return z if names else [r for _, r in z]


def tyres():
    """Load on the worst tyre at the cap, and what a wrong hitch height does."""
    cap = K.v("chassis", "design_mass"); on = cap - TONGUE; b, r = blocks(); a = axle_place(b, r, TONGUE); g = K.C["under_floor"]["gap"]; per = W["rate"] * g / a / (on * G)          # share moved to one axle per mm of hitch height
    f = lambda s, u: on * s / 2 * (1 + u) * LB; t = W["ratings_lb"]; out = dict(share_per_25_mm_hitch=round(25 * per, 3), hitch_mm_for_60=round(.1 / per)); 
    out["lb"] = {f"{s:.0%} on one axle, sides {u:.0%} apart from equal": round(f(s, u)) for s in (.5, .5 + 25 * per, .6) for u in (0, .05, .1)}; out["use"] = {k: round(f(.6, .1) / v, 2) for k, v in t.items()}; return out


if __name__ == "__main__":
    R, push, legs, info = rows(); lim = fatigue_1g("aluminium, bolt holes in the flange", C["fatigue"]["rms_g"]["used"]); out = [f"push of one wheel on its hanger at 3 g {push / 1e3:.1f} kN; grip of one tight bolt face M12 {grip(12) / 1e3:.1f} kN, M16 {grip(16) / 1e3:.1f} kN; life limit at a hole {lim:.0f} N/mm2 at 1 g"]; bad = 0
    for r in R: bad += r["safety"] < SF; out.append(f"{r['joint']:52} {r['bolts']:7} worst {r['worst']:22} {r['per_bolt_kN']:5} kN a bolt, safety {r['safety']:5}{'' if r['safety'] >= SF else ' UNDER'}{', slips at this load' if r['slips'] else ', held by grip'}; 1 g {r['g1_kN']} kN")
    for k, (f, s) in legs.items(): bad += s * SF > AL; out.append(f"{'angle on the rail web, ' + k:52} pull {f:5} kN a bolt row, bending in the angle {s} N/mm2, safety {AL / max(s, 1):.2f}{'' if s * SF <= AL else ' UNDER'}")
    t, y = tray(), tyres(); at = axle_tube(); bad += any(isinstance(v, dict) and v["safety"] < SF for v in at.values()); out.append("bolts at the top of the hanger: " + json.dumps(info)); bad += t["safety"] < SF or t["bolt_safety"] < SF; out += ["battery tray: " + json.dumps(t), "axle tube, for the axle maker to confirm: " + json.dumps(at), "tyres: " + json.dumps(y), f"joints under the asked safety: {bad}"]
    print("\n".join(out)); (HERE / "joints.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); sys.exit(bool(bad))
