# SPDX-License-Identifier: GPL-3.0-or-later
"""3D truck and trailer in Project Chrono: two rigid bodies, a ball joint, sprung wheels, tyres that saturate.

Run with the Chrono Python:  python chrono_sway.py jobs.json out.json     (run_all.py does this)
Each job is a rig from linear.rig() plus heights, suspension, disturbance and speed. No numpy in that Python.
x forward, y left, z up. Each body frame sits at its centre of gravity.
"""
import json, math, sys
import pychrono as c
G = 9.81
V3 = c.ChVector3d


def fiala(C, a, muF):
    """Tyre side force: linear at small slip, never more than friction allows."""
    if muF <= 0: return 0.0
    t = math.tan(a); k = abs(C * t)
    if k >= 3 * muF: return math.copysign(muF, a)
    return C * t * (1 - k / (3 * muF) + k * k / (27 * muF * muF))


class Wheel:
    """One tyre. Side stiffness C0 belongs to the static load F0 and grows less than in step with load."""
    def __init__(s, x, y, C0, F0, k, cd, sig, mu, front, group):
        s.x, s.y, s.C0, s.F0, s.k, s.cd, s.sig, s.mu, s.front, s.group = x, y, C0, F0, k, cd, sig, mu, front, group
        s.a = 0.0; s.Fz = F0; s.lat = 0.0


def simulate(j):
    r, V, dt, flat = j["rig"], j["V"], j.get("dt", 0.001), j.get("flat", False)
    sys_ = c.ChSystemNSC(); sys_.SetGravitationalAcceleration(V3(0, 0, -G))
    sys_.SetTimestepperType(c.ChTimestepper.Type_EULER_IMPLICIT_PROJECTED)
    sys_.SetSolverType(c.ChSolver.Type_BARZILAIBORWEIN); sys_.GetSolver().AsIterative().SetMaxIterations(200)
    sys_.GetSolver().AsIterative().SetTolerance(1e-12)
    z1, z2, zh = (0, 0, 0) if flat else (j["z1"], j["z2"], j["zh"])

    def body(m, ix, iy, iz, x, z):
        b = c.ChBody(); b.SetMass(m); b.SetInertiaXX(V3(ix, iy, iz)); b.SetPos(V3(x, 0, z))
        b.SetPosDt(V3(V, 0, 0)); b.AddAccumulator(); sys_.AddBody(b); return b
    m1, m2, e, h = r["m1"], r["m2"], r["e"], r["h"]
    t1 = body(m1, 0.35 * r["J1"], r["J1"], r["J1"], e, z1)           # ball at x = 0
    t2 = body(m2, 1.13 * m2, r["J2"], r["J2"], -h, z2)
    ln = c.ChLinkLockSpherical(); ln.Initialize(t1, t2, c.ChFramed(V3(0, 0, zh))); sys_.AddLink(ln)
    sl = None
    if r["ms"]:                                                     # water that moves sideways on a spring
        sl = body(r["ms"], 5, 5, 5, -r["xs"], z2)
        pr = c.ChLinkLockPrismatic(); q = c.QuatFromAngleX(-math.pi / 2)
        pr.Initialize(sl, t2, c.ChFramed(V3(-r["xs"], 0, z2), q)); sys_.AddLink(pr)

    # static wheel loads, then springs that carry exactly those loads at rest
    mt = m2 + r["ms"]; xt = (m2 * h + r["ms"] * r["xs"]) / mt; d = [a[0] for a in r["trailer_axles"]]; dm = sum(d) / len(d)
    tong = mt * G * (1 - xt / dm); xf, xr = r["truck_axles"][0][0], r["truck_axles"][1][0]
    Ff = (m1 * G * (-xr) - tong * (e + xr)) / (xf - xr); Fr = m1 * G + tong - Ff
    bars = 0.0 if flat else j.get("bars", 0.0)                      # spring bars at the hitch: a steady couple in Nm, nose down on the truck, nose up on the trailer. No friction in the bars.
    Ff += bars / (xf - xr) + bars / dm * (e + xr) / (xf - xr); Fr = m1 * G + tong - bars / dm - Ff
    B = (t1, t2); wh = ([], [])
    for i, (x, C) in enumerate(r["truck_axles"]):
        F = (Ff, Fr)[i] / 2; mc = F / G; w = 2 * math.pi * j["hz1"]
        for y in (-1, 1): wh[0].append(Wheel(x, y * j["track1"] / 2, C / 2, F, mc * w * w, 2 * j["zeta1"] * mc * w, r["sig1"], j["mu1"], i == 0, (i, y)))
    for x, C in r["trailer_axles"]:
        F = (mt * G - tong + bars / dm) / 2 / len(d); mc = F / G; w = 2 * math.pi * j["hz2"]
        for y in (-1, 1): wh[1].append(Wheel(h - x, y * j["track2"] / 2, C / 2, F, mc * w * w, 2 * j["zeta2"] * mc * w, r["sig2"], j["mu2"], False, ("t", y)))

    for n, w in enumerate(wh[1]): w.n = n
    if j.get("side"):                                               # uneven grip: share of the grip under the right and the left wheels
        for w in wh[0] + wh[1]: w.mu *= j["side"][w.y > 0]
    late = [0.0] * max(1, round(0.2 / dt)); dv = j.get("driver"); arc = None     # driver who steers back to the line: rad per m of the offset seen dv["ahead"] m in front, 0.2 s late
    st, gu, pa = j.get("steer"), j.get("gust"), j.get("pass"); T0 = 1.0; hold, br = j.get("hold"), j.get("brake")      # hold: steady turn; brake: from a set time, in g
    wd = j.get("sidewind"); bu = j.get("burst"); dr_ = j.get("drop")      # drop: the right-hand wheels leave the edge of the road
    hist = []; low = 9e9; top = 0.0; use = 0.0; t = 0.0; n = 0
    head = lambda b: (lambda q: math.atan2(q.y, q.x))(b.TransformDirectionLocalToParent(V3(1, 0, 0)))
    while t < j["T"]:
        s = t - T0
        s_ = s - (st or {}).get("late", 0.0); dl = st["amp"] * math.sin(2 * math.pi * st["hz"] * s_) if st and 0 < s_ < 1 / st["hz"] else 0.0
        if hold: dl += hold["amp"] * min(1.0, max(0.0, s / hold["ramp"]))
        if dv:
            p_ = t1.GetPos(); off, ang = p_.y, head(t1)
            if hold:                                                 # in a turn the line is the circle driven when the brakes come on
                if arc is None and br and t >= br["start"] - dt:
                    u_ = t1.GetPosDt(); R_ = math.hypot(u_.x, u_.y) / t1.GetAngVelLocal().z; c_ = math.atan2(u_.y, u_.x); arc = (p_.x - R_ * math.sin(c_), p_.y + R_ * math.cos(c_), R_, ang - c_)
                off, ang = (arc[2] - math.copysign(math.hypot(p_.x - arc[0], p_.y - arc[1]), arc[2]), 0.0) if arc else (0.0, 0.0)
                if arc: ang = math.remainder(head(t1) - math.atan2(math.copysign(1, arc[2]) * (p_.x - arc[0]), -math.copysign(1, arc[2]) * (p_.y - arc[1])) - arc[3], 2 * math.pi)
            late.append(max(-.12, min(.12, -dv["gain"] * (off + dv["ahead"] * math.sin(ang)))) if t >= dv.get("start", 0) else 0.0); dl += late.pop(0)
        stop = br and t >= br["start"]
        wind = gu["wind"] / 2 * (1 - math.cos(2 * math.pi * s / gu["time"])) if gu and 0 < s < gu["time"] else 0.0
        if wd: wind = wd["speed"] * min(1.0, max(0.0, t - wd["start"]) / wd["rise"]) * (t < wd["start"] + wd["hold"]); head_ = wind * math.sin(math.radians(wd.get("ahead", 0))); wind *= math.cos(math.radians(wd.get("ahead", 0)))      # side gust that comes up and stays, from the inside of a left turn; ahead: degrees it comes from in front of square
        push = pa["force"] * math.sin(2 * math.pi * pa["hz"] * s) if pa and 0 < s < 1 / pa["hz"] else 0.0
        psi = [head(b) for b in B]
        for i, (b, z0) in enumerate(((t1, z1), (t2, z2))):
            b.EmptyAccumulator(0); cp, sp = math.cos(psi[i]), math.sin(psi[i]); g = {}
            for w in wh[i]:                                          # vertical: tandem axles share load evenly
                p = V3(w.x, w.y, 0); q = b.TransformPointLocalToParent(p); v = b.PointSpeedLocalToParent(p)
                w.r = b.PointSpeedLocalToParent(V3(w.x, w.y, -z0))       # slip is felt at the road, where the force acts
                w.g = b.TransformPointLocalToParent(V3(w.x, w.y, -z0)); w.q, w.v = q, v; w.Fz = w.F0 - w.k * (q.z - z0 + (dr_["depth"] if dr_ and w.y < 0 and dr_["start"] <= t + w.x / V < dr_["end"] else 0.0)) - w.cd * v.z; g.setdefault(w.group, []).append(w)
            for ws in g.values():
                f = max(0.0, sum(w.Fz for w in ws) / len(ws))
                for w in ws: w.Fz = f
                if i and bu and t >= bu["time"] and any(w.n == bu["wheel"] for w in ws):      # burst tyre: it keeps a share of its load, its neighbour on that side takes the rest
                    for w in ws: w.Fz = f * (bu["share"] if w.n == bu["wheel"] else (len(ws) - bu["share"]) / (len(ws) - 1))
            weak = min(w.mu * w.Fz for w in wh[0] if not w.front) if stop and br.get("low") else None      # truck's rear axle braked for its weaker side ("select low"), as pickups' anti-lock systems do
            for w in wh[i]:
                de = dl if w.front else 0.0; cw, sw = math.cos(psi[i] + de), math.sin(psi[i] + de)
                vx, vy = w.r.x * cw + w.r.y * sw, -w.r.x * sw + w.r.y * cw
                ss = -math.atan2(vy, abs(vx))
                w.a = w.a + (ss - w.a) * min(1.0, dt * abs(vx) / w.sig) if w.sig else ss
                u = w.Fz / w.F0; C = w.C0 if flat else w.C0 * u * (1.3 - 0.3 * u)
                gone = i and bu and t >= bu["time"] and w.n == bu["wheel"]
                if gone: C *= bu["side"]
                bk = 0.0                                                 # braking uses up grip (friction circle)
                if stop:
                    bk = br["truck"] if i == 0 else br["trailer"][w.n] if isinstance(br["trailer"], list) else br["trailer"]      # a list: one value per house wheel, front right, front left, rear right, rear left
                    if br.get("set") and i: bk = bk * w.F0 / max(w.Fz, 1.0)      # the brake is set for the load at rest, so a lightly loaded wheel is braked harder than its load
                    bk = min(bk, w.mu * br.get("cap", 1.0) if i or not br.get("cap") else .9 * (w.mu if weak is None or w.front else weak / max(w.Fz, 1.0)))      # cap: share of the grip at which an anti-lock system holds the wheel. 1.0: the wheel may lock
                if gone: bk = max(bk, min(bu["drag"], w.mu))
                Fy = fiala(max(C, 0.0), w.a, math.sqrt(w.mu ** 2 - bk ** 2) * w.Fz); Fb = -bk * w.Fz
                if (stop or gone) and bk >= w.mu:                                  # locked wheel: friction points against the sliding direction
                    vv = math.hypot(vx, vy) or 1.0; Fb, Fy = -w.mu * w.Fz * vx / vv, -w.mu * w.Fz * vy / vv
                b.AccumulateForce(0, V3(Fb * cw - Fy * sw, Fb * sw + Fy * cw, w.Fz), V3(w.g.x, w.g.y, 0.0), False)      # the tyre stays on the road under the body, so a leaning body moves its weight sideways (roll centre at the road)
                low = min(low, w.Fz / w.F0); use = max(use, abs(Fy) / (w.mu * w.Fz) if w.Fz > 1 else 1.0)
            if bars: b.AccumulateTorque(0, V3(0, bars if i == 0 else -bars, 0), True)
            ka, xa = (r["aero1"], 0.0) if i == 0 else (r["aero"], h - r["aero_x"])
            if ka or (push and i):
                p = V3(xa, 0, 0); v = b.PointSpeedLocalToParent(p); vy = -v.x * sp + v.y * cp
                Fa = ka * V * (wind * (wd["sign"] if wd else 1) - vy) + (push if i else 0)
                if wd and i:                                         # measured side force and lift over the wind's angle, at the height where the wind presses
                    p = V3(xa, 0, wd["height"] - z0); vx = v.x * cp + v.y * sp + head_; side_ = wind * wd["sign"] - vy; an = math.degrees(math.atan2(abs(side_), abs(vx))); T_ = wd["table"]
                    k = min(max(1, next((q for q, a in enumerate(T_) if a[0] >= an), len(T_) - 1)), len(T_) - 1); u = (min(an, T_[-1][0]) - T_[k - 1][0]) / (T_[k][0] - T_[k - 1][0]); cy, cl = (T_[k - 1][q] + u * (T_[k][q] - T_[k - 1][q]) for q in (1, 2))
                    qq = .6 * (vx * vx + side_ * side_); Fa = math.copysign(qq * wd["side"] * cy, side_); b.AccumulateForce(0, V3(0, 0, qq * wd["roof"] * cl), b.TransformPointLocalToParent(V3(xa, 0, 0)), False)
                b.AccumulateForce(0, V3(-Fa * sp, Fa * cp, 0), b.TransformPointLocalToParent(p), False)
        v = t1.GetPosDt(); cp, sp = math.cos(psi[0]), math.sin(psi[0])
        Fx = 0.0 if stop else 20 * (m1 + mt) * (V - v.x * cp - v.y * sp)               # holds the speed
        t1.AccumulateForce(0, V3(Fx * cp, Fx * sp, 0), t1.GetPos(), False)
        if j.get("grade"):                                           # downhill: gravity along the road on both bodies
            for b, m in ((t1, m1), (t2, m2)): b.AccumulateForce(0, V3(m * G * j["grade"], 0, 0), b.GetPos(), False)
        if sl:
            sl.EmptyAccumulator(0); cp, sp = math.cos(psi[1]), math.sin(psi[1]); q = V3(h - r["xs"], 0, 0)
            a, b_, va, vb = sl.GetPos(), t2.TransformPointLocalToParent(q), sl.GetPosDt(), t2.PointSpeedLocalToParent(q)
            y = -(a.x - b_.x) * sp + (a.y - b_.y) * cp; yd = -(va.x - vb.x) * sp + (va.y - vb.y) * cp
            F = -r["ks"] * y - r["cs"] * yd
            sl.AccumulateForce(0, V3(-F * sp, F * cp, 0), a, False); t2.AccumulateForce(0, V3(F * sp, -F * cp, 0), b_, False)
        if n % max(1, round(0.01 / dt)) == 0:
            th = psi[1] - psi[0]; tail = t2.TransformPointLocalToParent(V3(h - 8.2, 0, 0))
            ac = t2.GetPosDt2(); side = -ac.x * math.sin(psi[1]) + ac.y * math.cos(psi[1]); up = t2.TransformDirectionLocalToParent(V3(0, 1, 0)).z      # house: sideways g, lean, lightest wheel over its load at rest
            lo_ = max(w.Fz / w.F0 for w in wh[1]); top = max(top, lo_)
            hist.append([round(t, 4), th, t1.GetPos().y, tail.y, t1.GetAngVelLocal().z, side / G, math.asin(max(-1.0, min(1.0, up))), min(w.Fz / w.F0 for w in wh[1])] + ([*(lambda q: (q.x, q.y))(t2.TransformPointLocalToParent(V3(h, 0, 0))), psi[1], v.x * cp + v.y * sp] if br else []) + ([min(w.Fz / w.F0 for w in wh[1] if w.y > 0)] if dr_ else []))      # with brakes also: hitch place, house heading, truck speed
            if stop and v.x * cp + v.y * sp < 3.0: break
            if abs(th) > 0.7: break                                  # folded up
        sys_.DoStepDynamics(dt); t += dt; n += 1
    return dict(name=j["name"], V=V, hist=hist, lowest_wheel_load=low, highest_wheel_load=top, tyre_use=use, folded=abs(hist[-1][1]) > 0.7)


if __name__ == "__main__":
    jobs = json.load(open(sys.argv[1])); out = [simulate(j) for j in jobs]
    json.dump(out, open(sys.argv[2], "w"))
