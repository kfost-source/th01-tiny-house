# SPDX-License-Identifier: GPL-3.0-or-later
"""The aluminium rail as thin plates for the shorter gooseneck and the bumper-pull with either tongue, with the plates that compare.py puts in their weight, judged alike. SIMULATED, sections ASSUMED.
Run with the toolset loaded and ccx on the path:  python sim/gooseneck/rail_both.py     writes rail_both.txt"""
from concurrent.futures import ThreadPoolExecutor
import neck_frame as N, compare as K, rail_local as R


def main():
    out = []; say = lambda t: (out.append(t), print(t, flush=True)); say("SIMULATED, sections ASSUMED. Rails with their plates, 5,670 kg, most load on the hitch (gooseneck 25%, bumper-pull 16%), shell gives no help, floor lets go in the strength cases. 1.5 on yield asked; in brackets without the stress of local bending.")
    for name in K.HOUSE:
        (now, most), o = K.setup(name); N.Q["cases"]["one g"] = {"up": 1}; plates, end = K.rail_plates(); J = []; say("\n" + name)
        for c, low in (("shock 3 g", True), ("side 0.5 g", False), (R.SB, False)):
            f = R.frame(c, low, share=most, shell=False); hx = min(float(p[0]) for k, p, *_ in R.loads(f, 1) if k == "hanger"); J += [(c, f, s, 20, {}) for s in (-1, 1)] + ([(c, f, 1, 12, {})] if c != "side 0.5 g" else [])
        g = R.frame("one g", share=now, joint="hinged"); h1 = min(float(p[0]) for k, p, *_ in R.loads(g, 1) if k == "hanger"); J += [("life", g, s, 20, dict(floor=True)) for s in (-1, 1)]
        with ThreadPoolExecutor(4) as ex: r_ = list(ex.map(lambda j: R.solve(j[1], j[2], j[3], over=plates(h1 if j[0] == "life" else hx), ribs=[end], **j[4]), J))
        for (c, f, s, h, k), r in zip(J, r_):
            side = "sun" if s < 0 else "door"
            if c == "life": a, b = (R.worst(r, [p], (N.Q["rail"]["x"][0] + 700, 1e5), "pr") for p in ("BOT", "TOP")); say(f"  life at {now:.1%}, {side} side: bottom flange {a[0]:.0f} N/mm2 at x {a[1][0]}, top {b[0]:.0f} at x {b[1][0]}; use {max(a[0], b[0]) / R.LIM['no holes in the flange'] * .2:.2f} without holes there, {max(a[0], b[0]) / R.LIM['holes in the flange'] * .2:.2f} with")
            else: say(f"  {c}, {side} side, mesh {h}: " + ", ".join(f"{n} {240 / (a := R.worst(r, p))[0]:.2f} ({240 / R.worst(r, p, what='mm')[0]:.2f}) at {a[1]}{'' if a[0] <= 160 else ' UNDER 1.5'}" for n, p in (("flanges", ["TOP", "BOT"]), ("web", ["WEB"]), ("web with plate", ["WEBP"]))))
    (N.S.HERE / "rail_both.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
