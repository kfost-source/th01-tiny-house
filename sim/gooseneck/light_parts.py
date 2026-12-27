# SPDX-License-Identifier: GPL-3.0-or-later
"""Parts of the frame that carry little: the neck's crossed flats in a smaller section, all load cases. And booked parts that neither the drawing nor a strength model has. SIMULATED, sections ASSUMED.
Run with the toolset loaded:  python sim/gooseneck/light_parts.py     writes light_parts.txt"""
import neck_frame as N, savings as V
FLATS = ((8, 50), (6, 40)); PARKED = [c for c, d in N.Q["cases"].items() if d.get("legs")]


def look():
    o, l = {}, {}
    for how in (dict(shell=False), {}, dict(joint="hinged")):
        for c in (*V.STRENGTH, "one g", *PARKED):
            for sh in V.SHARES if c not in PARKED else V.SHARES[1:]:
                try: st = N.run(c, share=sh, step=100, **how)[1]
                except RuntimeError: continue                              # the house tips over first
                for n, v in st.items():
                    if c == "one g": l[n] = max(l.get(n, 0), v[0] / V.LIFE[n]) if n in V.LIFE else 0
                    else: o[n] = min(o.get(n, (99,)), (v[1] / v[0], c))
    return o, l


def main():
    V.setup(); out = []; say = lambda s: (print(s, flush=True), out.append(s)); R = {}; d = N.Q["diagonals"]; long = 2 * ((2 * N.Q["neck"]["y"]) ** 2 + (d["to"][0] - d["from"][0]) ** 2) ** .5 / 1000
    say("SIMULATED with the frame model, road and parked cases, alone and with a stiff or hinged house; sections ASSUMED. 1.5 to yield asked, use of the life limit at most 1")
    for t, b in FLATS:
        N.Q["sections"]["flat"].update(d=t, b=b); o, l = R[t] = look(); say(f"crossed flats of the neck {b} x {t}, {long * t * b * 7.85e-3:.1f} kg: themselves {o['diagonals'][0]:.2f} ({o['diagonals'][1]}), life {l['diagonals']:.2f}; whole frame: " + ", ".join(f"{n} {v[0]:.2f} ({v[1]})" for n, v in sorted(o.items(), key=lambda q: q[1][0])[:6]))
    a, b = R[8], R[6]; say("largest change elsewhere: strength " + f"{max(abs(b[0][n][0] / a[0][n][0] - 1) for n in a[0] if n != 'diagonals'):.1%}, life {max(abs(b[1][n] - a[1][n]) for n in a[1]):.3f}")
    (N.S.HERE / "light_parts.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
