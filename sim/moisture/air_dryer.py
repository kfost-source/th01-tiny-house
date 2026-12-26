# SPDX-License-Identifier: GPL-3.0-or-later
"""Drying the garden without a dryer: the climate units dry with a firmer control, and a heat-recovery box (or plain fans) blows damp garden air outdoors; the same amount of outdoor air comes back into the rooms, and room air follows into the garden through its slot.
Report: reports/gate-3/garden-dryer.md. python sim/moisture/air_dryer.py   (about 3 minutes; needs _scratch/weather). House of short_house.py. SIMULATED from ASSUMED inputs, nothing measured."""
import multiprocessing
import numpy as np, pandas as pd
import short_house as S
import unit_lost as U

H = S.H
VENT = "if vent > 0 and left > 0 and wo < ws:"
START, SPAN = .50, .04                      # room humidity at which the box starts, and how much higher it runs flat out
CATCH = 1.06 / 3600                         # kg/s, most that one unit takes out of the air: the maker's sheet


def way(rec, start=START, stop=S.COOL_STOP, both=23.5, warm=0.0, ramp=1800.0, coil=.081, keep=0.0, quiet=(0, 0), pre=False, first=0, rooms=False, hush=(1.0, 1.0), lone=None):
    """Program of the house with the box. rec: share of the heat got back. stop: below this outdoors no unit dries. both: over this many C in the rooms the second unit helps to dry; under it one unit dries and the other may heat (0: never two). warm: while the rooms are damper than 50 to 52%, the heating unit may warm them up to this many C (0: off), as warmer air at the same water is drier. ramp: seconds in which the units aim to undo the excess; 1800 is house.py's gentle ramp, which runs flat out only far above the setting. coil: m3/s that one unit can dry down to its coil's water. keep: share of the moisture that the core hands back. One unit catches at most the sheet's 1.06 L/h. quiet: hours without drying and without extra flow, from and to; with a third entry only the extra flow rests. pre: the preheater warms outdoor air to 0 C, so that the core cannot ice up, and the extra flow halves under -10 C; without it the box runs on in frost. first: hour of day of the first row. rooms: the extra flow is drawn from the rooms through the bath as the everyday flow is, so it needs no duct to the garden. hush: from 22 to 6 h, the share of each hour in which a unit may dry, and the share of the garden fan's air. lone: under this many C outdoors one unit alone dries (the garden's), at any room temperature, as the rooms' unit drains outdoors. The box runs only while outdoor air holds less water than room air."""
    old = 'mdry = min(rdry / max(1e-4, wr - w2), 0.081 * rho) if wr > w2 and to > -10.0 else 0.0'
    swaps = [(a, (b.replace("to > -10.0", f"to > {stop}").replace("0.081 * rho)", "{coil} * rho * (1.0 + clip((tr - {both}) / 0.5, 0.0, 1.0)))".replace("{both}", str(both)) if both else "{coil} * rho)").replace("{coil}", str(coil)) if b == old else b)) for a, b in S.WAYS["none"] if a != VENT and not a.startswith("if vent")]
    night = f"(({first} + h) % 24 >= {quiet[0]} or ({first} + h) % 24 < {quiet[1]})" if quiet[0] else "False"
    swaps = [(a, b.replace(") if wr > w2 and to >", f", (1.0 + (1.0 if tr > {both} else 0.0)) * {CATCH} / max(1e-4, wr - w2)) if wr > w2 and not {night if len(quiet) == 2 else False} and to >") if b.startswith("mdry") else b) for a, b in swaps]
    late = lambda x: "1.0" if x == 1.0 else f"({x} if (({first} + h) % 24 >= 22 or ({first} + h) % 24 < 6) else 1.0)"
    if hush[0] != 1.0: swaps = [(a, b.replace(f"{coil} * rho", f"{coil} * {late(hush[0])} * rho").replace(f"* {CATCH} /", f"* {late(hush[0])} * {CATCH} /") if b.startswith("mdry") else b) for a, b in swaps]
    if lone is not None: swaps = [(a, b.replace("clip((tr - ", f"(to >= {lone}) * clip((tr - ").replace("(1.0 if tr > ", f"(1.0 if to >= {lone} and tr > ") if b.startswith("mdry") else b) for a, b in swaps]
    toe, watts = ("max(to, 0.0)", "mv * CP * max(0.0, -to)") if pre else ("to", "0.0")
    if ramp != 1800.0: swaps += [("* vol * rho * buf / 1800.0", f"* vol * rho * buf / {ramp}")]
    if warm: swaps += [("if tr < hset:", f"hs_ = hset + ({warm} - hset) * clip((rhr - .50) / .02, 0.0, 1.0)\n            if tr < hs_:"), ("q = clip((hset - tr) / 0.7", "q = clip((hs_ - tr) / 0.7")]
    out = tuple(swaps) + (
        ("G = ml + hum;", f"G = ml * {late(hush[1])} + hum; mv = gvent * 1e-3 * rho * clip((rhr - {start}) / {SPAN}, 0.0, 1.0) * (0.5 if ({pre} and to < -10.0) else 1.0) if (vent == 9 and wo < wr - 3e-4 and not {night}) else 0.0;"),
        ("need = e - G * (ws - wr)", "need = e - (G + mv) * (ws - wr)"), ("wg = ws if need > 0 else max(wr + e / G, 1e-4)", "wg = ws if need > 0 else max(wr + e / (G + mv), 1e-4)"),
        ("if vent > 0 and left > 0 and wo < ws:", "if False:"),
        ("wg = ws + left / G; wmax = wrh(tg, 0.97, p)", "wg = ws + left / (G + mv); wmax = wrh(tg, 0.97, p)"), ("if wg > wmax: stop = (wg - wmax) * G; wg = wmax", "if wg > wmax: stop = (wg - wmax) * (G + mv); wg = wmax"),
        ("mix = G * CP * (tg - tr) + gwall * (tg - tr)", f"mix = G * CP * (tg - tr) + gwall * (tg - tr); rv = 0.0 if (tr > 23.5 and to < tr) else {rec}; tin = {toe}; qr += mv * CP * (tin + rv * (tg - tin) - tr); e_heat += {watts}; qg += mv * CP * (tr - tg); lost_g += mv * (1.0 - KEEP) * (wg - wo); fv = mv / (gvent * 1e-3 * rho) * FANW if gvent > 0 else 0.0; e_fan += fv; qr += .5 * fv".replace("FANW", "BOXW").replace("KEEP", str(keep))),
        ("wr += dt * (Src[h] / 3600 + G * (wg - wr) + vin - cond_r)", "wr += dt * (Src[h] / 3600 + G * (wg - wr) + mv * (wo + KEEP * (wg - wo) - wr) + vin - cond_r)".replace("KEEP", str(keep))))
    if not rooms: return out
    for a, b in (("(G + mv)", "G"), ("tin + rv * (tg - tin) - tr", "tin + rv * (tr - tin) - tr"), ("qg += mv * CP * (tr - tg); ", ""), ("* (wg - wo)", "* (wr - wo)")): out = tuple((x, y.replace(a, b)) for x, y in out)
    return out


_run = {}
def simulate(site, flow, rec, watts, d, air=30, start=START, rset=.52, stop=S.COOL_STOP, heat_w=1900.0, dt=150.0, both=23.5, warm=0.0, ramp=1800.0, coil=.081, keep=0.0, quiet=(0, 0), pre=False, rooms=False, hush=(1.0, 1.0), lone=None, **ch):
    """flow: L/s through the box; watts: both its fans at full flow; rset: room humidity at which the climate units begin to dry."""
    k = (rec, start, stop, watts, both, warm, ramp, coil, keep, quiet, pre, int(d.hour.iloc[0]), rooms, hush, lone)
    if k not in _run: _run[k] = U.patched(*[(a, b.replace("BOXW", str(float(watts)))) for a, b in way(rec, start, stop, both, warm, ramp, coil, keep, quiet, pre, int(d.hour.iloc[0]), rooms, hush, lone)])
    H.OPT["Nb"] = dict(vent=9, split=2, cold=0, erv=1); H.run = _run[k]
    r = H.simulate(site, "full", "Nb", S.A | dict(garden_leak_l_s=air, garden_vent_l_s=float(flow), room_rh_set=rset, hp_heat_w=heat_w) | ch, dt=dt, d=d); r["lamp_room"] = d.lamp_room.values; r["total_w"] += r.lamp_room * (1 + H.val("energy_common", "loss_fraction")); r["vapor_room"] = d.vapor_room.values; return r


OLD = dict(flow=.001, rec=.7, watts=1, both=0, warm=0.0, rset=.44, air=30)                                                           # one unit dries on a gentle ramp, the other heats only to 20.5 C: gas-leak-fix.md
NEW = dict(flow=.001, rec=.7, watts=1, both=24.0, warm=24.0, rset=.53, air=60, ramp=450.0, coil=.093, coil_c=10.0)                     # firm start at 53%, second unit warms damp rooms to 24 C and may dry only above that, garden fan 60 L/s; coil: high fan step, 111 L/s, a sixth untouched by the coil; 10 C from the sheet's 1.06 L/h at 26.7 C and 50%, by hand
NIGHT, FROST = dict(quiet=(22, 6)), dict(stop=0.0)                                                                                     # no unit on high and no extra flow while people sleep; under 0 C both units only heat (plan-5-air-gas-heat.md)
EXCH = NEW | dict(flow=30, watts=60, keep=.5, pre=True)                                                                                # the house's own exchanger gives 30 L/s more, drawn from the garden; its core hands half the moisture back
HRV, FANS = NEW | dict(flow=30, watts=60), NEW | dict(flow=30, watts=15, rec=0.0)                                                      # a second exchanger without moisture return; two plain fans. Both run on in frost
DEAD = dict(both=0, stop=99.0, hp_evap_w=2300.0)                                                                                       # one climate unit dead: the other heats or cools, and dries only while it cools
W = {"units": NEW, "exchanger": EXCH, "second exchanger": HRV, "plain fans": FANS}
CASES = {"units, old control": OLD} | {f"{n}, day and night, any cold": c for n, c in W.items()} | {f"{n}, not in frost": c | FROST for n, c in W.items()} | {n: c | FROST | NIGHT for n, c in W.items()} | {f"{n}, one unit dead": c | NIGHT | DEAD for n, c in W.items()}
P = EXCH | FROST | dict(quiet=(22, 6, "box"))                                                                                         # the pick: units may dry at night, the exchanger's extra flow rests, because its duct is loud
CASES |= {"units alone, vapour +25%": NEW | dict(more=1.25)} | {f"pick, {n}": P | c for n, c in {"coil 11.3 C": dict(coil_c=11.3), "medium fan step": dict(coil=.055, coil_c=8.0), "vapour +25%": dict(more=1.25), "vapour +25%, lamps 80%": dict(more=1.25, lamps=.8), "store 2.5": dict(moisture_buffer=2.5, ramp=281.0), "core hands back 60%": dict(keep=.6), "+15 L/s": dict(flow=15, watts=25), "+45 L/s": dict(flow=45, watts=100), "no units under 5 C": dict(stop=5.0), "warm to 23 C": dict(warm=23.0), "units start 50%": dict(rset=.50), "units start 44%": dict(rset=.44), "units start 55%": dict(rset=.55), "box starts 47%": dict(start=.47), "as chosen": {}, "no drying at night": NIGHT, "extra flow at night too": dict(quiet=(0, 0)), "garden fan 30": dict(air=30), "half the time step": dict(dt=75.0), "extra flow from the rooms": dict(rooms=True), "the same, 60 L/s in all": dict(rooms=True, flow=45, watts=100), "the same, garden fan 90": dict(rooms=True, air=90), "from the rooms, no units under 5 C": dict(rooms=True, stop=5.0), "from the rooms, vapour +25%": dict(rooms=True, more=1.25), "from the rooms, vapour +25%, lamps 80%": dict(rooms=True, more=1.25, lamps=.8), "from the rooms, store 2.5": dict(rooms=True, moisture_buffer=2.5, ramp=281.0), "from the rooms, coil 11.3 C": dict(rooms=True, coil_c=11.3), "from the rooms, garden fan 45": dict(rooms=True, air=45), "from the rooms, box starts 47%": dict(rooms=True, start=.47), "from the rooms, medium fan step": dict(rooms=True, coil=.055, coil_c=8.0), "as chosen, one unit dead": DEAD, "from the rooms, one unit dead": DEAD | dict(rooms=True), "from the rooms, no drying at night": NIGHT | dict(rooms=True), "from the rooms, core hands back 60%": dict(rooms=True, keep=.6), "chosen in full": dict(rooms=True, hush=(.4, .5)), "chosen, one unit dries under 5 C": dict(rooms=True, hush=(.4, .5), lone=5.0), "chosen, no unit dries under 5 C": dict(rooms=True, hush=(.4, .5), stop=5.0), "chosen, one unit dries at any time": dict(rooms=True, hush=(.4, .5), lone=99.0), "rooms, garden fan half at night": dict(rooms=True, hush=(1.0, .5)), "rooms, garden fan off at night": dict(rooms=True, hush=(1.0, .04)), "rooms, drying 40% of a night hour": dict(rooms=True, hush=(.4, .5)), "rooms, drying 25% of a night hour": dict(rooms=True, hush=(.25, .5)), "rooms, drying 25%, garden fan off at night": dict(rooms=True, hush=(.25, .04)), "rooms, silent night, garden fan off": dict(rooms=True, hush=(.001, .04)), "rooms, silent night, garden fan half": dict(rooms=True, hush=(.001, .5)), "rooms, silent night, garden fan off, lamps 80%": dict(rooms=True, hush=(.001, .04), lamps=.8), "rooms, silent night, garden fan half, lamps 80%": dict(rooms=True, hush=(.001, .5), lamps=.8), "rooms, silent night, fan off, units start 50%": dict(rooms=True, hush=(.001, .04), rset=.5), "rooms, medium step, garden fan half at night": dict(rooms=True, hush=(1.0, .5), coil=.055, coil_c=8.0), "lamps 80%": dict(lamps=.8), "lamps 60%": dict(lamps=.6)}.items()}


def one(site):
    out = []
    D = {l: S.forcing(site, "full", lamps=l) for l in (1.0, .8, .6)}
    for n, c in CASES.items():
        c = dict(c); lamps, more = c.pop("lamps", 1.0), c.pop("more", 1.0); d = D[lamps]
        if more != 1.0: d = d.assign(src=d.src + (more - 1) * d.vapor_room, vapor_room=d.vapor_room * more, vapor_kg=d.vapor_kg * more)
        r = simulate(site, d=d, **c); out.append(S.row(r, site=site, case=n, lamps=lamps) | dict(box_out_l=r.lost_garden.iloc[48:].mean() * 24, not_dry_l=r.plants_stopped.mean() * 24, fan_kwh=r.fan_w.mean() * .024, peak_w=r.total_w.iloc[48:].max(), room_mean_c=r.t_room.iloc[48:].mean(), night_over23_pct=100 * (r.t_room[r.hour.isin([22, 23, 0, 1, 2, 3, 4, 5, 6])] > 23).mean(), unit_water_day_max_l=r.cond_room.iloc[48:].groupby([r.year, r.month, r.day]).sum().max()))
    return out


if __name__ == "__main__":
    pd.set_option("display.width", 220)
    with multiprocessing.get_context("spawn").Pool() as pool: rows = sum(pool.map(one, H.SITES), [])
    T = pd.DataFrame(rows).round(2); T.to_csv(H.HERE / "air_dryer.csv", index=False, lineterminator="\n")
    for c in ("in_band_pct", "over60_pct", "over70_pct", "under40_pct", "garden_over80_pct", "garden_over90_pct", "garden_max_c", "garden_min_c", "room_min_c", "total_kwh", "dry_kwh", "cool_kwh", "heat_kwh", "fan_kwh", "box_out_l", "caught_l"): print(c); print(T.pivot_table(index=["lamps", "case"], columns="site", values=c, sort=False).round(1).to_string())
