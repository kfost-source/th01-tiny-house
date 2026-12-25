# SPDX-License-Identifier: GPL-3.0-or-later
"""The house has begun to sway: what should the driver do? The same swerve starts the sway, and 2.5 s after it began the driver does one of several things. Short-bed truck with soft springs, dry and wet road, 3D model. SIMULATED.
Foot off the pedal is run as 0.06 g of engine braking at the truck (ASSUMED). Braking in g at each wheel's load at rest. Hands still, or the middle and quick driver of brake_turn.py, who begin only then to steer back to the line, 0.2 s late (steering during the swerve itself, as first run, was unfair to them).
Run with the toolset loaded:  python sim/towing/sway_help.py     (6% downhill: gravity along the road on both.)  writes results/sway_help.{txt,json}"""
import numpy as np
import brake_turn as K, compare_cases as C, gooseneck as Q, layout_final as A, run_all as R, side_wind as S
AX, GO = 5.67, 3.5
DO = {"keeps the speed": None, "foot off": (.06, 0), "hand lever, light": (.06, .15), "hand lever, middle": (.06, .30), "hand lever, hard": (.06, .60), "foot brake, light, both brake": (.15, .15), "foot brake, middle, both brake": (.30, .30), "foot brake, hard, both brake": (.70, .60), "foot brake, middle, house brakes dead": (.30, 0)}
HANDS = {"hands still": None, "middle driver": .012, "quick driver": .02}


def main():
    ov, zh = C.setup(C.C["trailers"][S.NAME]); A.use("short"); js, out, res, st = [], [], {}, {}; say = lambda s: (print(s), out.append(s))
    st["loaded right, 18%, 55 mph"] = (A.slid(.20, .18, 5373, a=AX)[0], 88, 1); st["loaded wrong, 14%, 55 mph"] = (A.slid(.20, .14, 5373, a=AX)[0], 88, 1); st["loaded wrong, 14%, 65 mph downhill"] = (A.slid(.20, .14, 5373, a=AX)[0], 105, 1); st["loaded wrong, 14%, 55 mph, wet"] = (st["loaded wrong, 14%, 55 mph"][0], 88, .55)
    for n, x in (("", .03), (", mild swerve", .012)):
        for sh in (.18, .188): st[f"edge of the scale, true {sh:.1%}, 55 mph down a 6% grade{n}"] = (A.slid(.20, sh, 5373, a=AX)[0], 88, 1, x, .06)
    st["loaded right, 18%, 55 mph, mild swerve"] = (A.slid(.20, .18, 5373, a=AX)[0], 88, 1, .012, 0); st = {c: (*q, .03, 0)[:5] if len(q) == 3 else q for c, q in st.items()}
    for c, (t, v, mu, amp, gr) in st.items():
        g = Q.rig(t, AX, A.SHORT, tk=dict(overhang=ov))
        for d, b in DO.items():
            for h, gain in HANDS.items():
                j = {**Q.job(f"{c}|{d}|{h}", g, t, v / 3.6, steer=dict(amp=amp, hz=.5)), "grade": gr, "T": 16, "hz2": 1.5, "zh": zh}; j["mu1"] *= mu; j["mu2"] *= mu
                if b: j["brake"] = dict(start=GO, truck=b[0], trailer=b[1], set=True, cap=.9, low=True)
                if gain: j["driver"] = dict(gain=gain, ahead=20, start=GO)
                js.append(j)
    print(len(js), "runs"); o = R.chrono(js); say(f"Greatest hitch angle after the driver acts, degrees / angle still swinging 5 to 7 s after that / how far the rear strays sideways, m / lightest house wheel. Acts {GO - 1} s after the swerve begins")
    for c, (t, v, mu, *_) in st.items():
        say(f"{c}: {t['m']:.0f} kg, hitch {t['tongue']:.0f} kg")
        for d in DO:
            r = []
            for h in HANDS:
                q = o[f"{c}|{d}|{h}"]; x = np.array(q["hist"]); a = x[x[:, 0] >= GO]; late = x[(x[:, 0] >= GO + 5) & (x[:, 0] <= GO + 7)]; e = dict(most=float(np.degrees(abs(a[:, 1]).max())), late=float(np.degrees(np.ptp(late[:, 1])) / 2) if len(late) else 0.0, rear=float(abs(a[:, 3]).max()), wheel=float(max(0, a[:, 7].min())), folded=bool(q["folded"]))
                res[f"{c}|{d}|{h}"] = e; r.append(f"{h} {e['most']:.1f} / {e['late']:.2f} / {e['rear']:.2f} / {e['wheel']:.0%}" + (" FOLDED" if e["folded"] else ""))
            say(f"  {d:38} " + "; ".join(r))
    K.save("sway_help", out, res)


if __name__ == "__main__": main()
