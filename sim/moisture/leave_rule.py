# SPDX-License-Identifier: GPL-3.0-or-later
"""The control system's leave rule against the hard case: the 30 minutes count only while the rooms are above 26 C or it is warmer outside than in; 30 C in a room means leave now. How long is left until 32 C? python sim/moisture/leave_rule.py"""
import numpy as np, pandas as pd
import garden_screens as S
import house as H
import three_days as D
import unit_lost as U
C26 = (("b[12] += stop * dt", "b[12] = (_ + 1) * dt / 3600 if tr > 26.0 and b[12] == 0 else b[12]"),)
def at(r, col): x = r[col].values; i = int(np.argmax(x > 0)); return i + x[i] if (x > 0).any() else 99.0


if __name__ == "__main__":
    rows = []
    for site in ("Atlanta", "Phoenix", "Denver", "Minneapolis"):
        d = H.weather(site).reset_index(drop=True); up = S.sun(site, 1.0, 1.0, 1.0).reset_index(drop=True); go = [i for i in d.index[d.month.between(3, 11)] if i + 14 <= len(d) and d.year[i] == d.year[i + 13]]
        for t0 in (20.0, 23.0, 25.0, 27.0):
            H.run = U.patched(*(D.SHUT + D.CROSS + C26 + D.START(t0, t0 + 1, .55))); o = []
            for i in go:
                r = H.simulate(site, opt=D.B, a=H.A | D.OFF | D.HARD | dict(hp_heat_w=0.0), d=up.iloc[i:i + 14], base_w=D.STRICT_W); c26 = 0.0 if t0 > 26 else at(r, "plants_stopped"); c30, c32 = D.crossed(r, 30), D.crossed(r, 32); w = d.temp_air.values[i:i + 14] > np.r_[t0, r.t_room.values[:-1]]; warm = float(np.argmax(w)) if w.any() else 99.0
                o.append((i, c26, c30, c32, min(min(c26, warm) + .5, c30), min(.5, c30), d.temp_air[i], d.hour[i], d.month[i], r.t_max.max()))
            o = pd.DataFrame(o, columns="i c26 c30 c32 go old out hour month peak".split()); o["left"] = o.c32 - o.go; h = o[o.c32 < 99]
            if not len(h): continue
            for lab, q in (("all hours", h), ("5 to 9 in the morning, cooler outside", h[h.hour.between(5, 9) & (h.out < t0)])):
                if not len(q): continue
                b = q.loc[q.left.idxmin()]; rows.append(dict(site=site, start_c=t0, losses=lab, cases=len(q), left_min_shortest=60 * q.left.min(), left_min_1pct=60 * q.left.quantile(.01), left_min_old_rule=60 * (q.c32 - q.old).min(), told_after_min=60 * b.go, month=b.month, hour=b.hour, outdoors=b.out, by_30_first_pct=100 * (q.c30 <= q.go + 1e-9).mean()))
            n = o[o.c32 >= 99]; print(site, t0, "never reach 32 within 14 h:", len(n), "of them told to leave: new", int((n.go < 14).sum()), "old", int((n.old < 14).sum()))
    R = pd.DataFrame(rows).round(1); R.to_csv(H.HERE / "leave_rule.csv", index=False, lineterminator="\n"); print(R.to_string(index=False))
