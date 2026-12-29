# SPDX-License-Identifier: GPL-3.0-or-later
"""Garden water in the front dirty tank: how much hydrogen sulfide stands in the tank's air, how much reaches the bath.  python water/plumbing/garden_gas.py   writes garden_gas.json
CALCULATED at 25 °C: closed tank, water and air in balance, the careful side; real air holds less. Dirty water's sulfide and hardness ASSUMED, nobody has measured ours."""
import json, math
from pathlib import Path
import empties as C
D = C.load(); HERE = Path(__file__).parent; R, T = .08206, 298.15
KH = .10                            # mol per L and atm, hydrogen sulfide in water at 25 °C (textbook)
PK_S, PK_C, PK_P = 7.0, 6.35, 7.2   # first step of H2S, of carbonic acid, second of phosphoric acid (textbook)
GREY = dict(alk=3.0, ph=7.5)        # meq/L and pH of old shower water, ASSUMED
GARDEN = dict(p=1.2, ph=5.9)        # mmol/L phosphate (37 mg/L P) and pH of a loop, garden/recipes.md
SULFIDE = {"likely": 3.0, "bad": 10.0, "very bad": 30.0}      # mg/L as sulfur, ASSUMED
BATH, HOUSE = 4000.0, 35000.0       # L of air
TOTAL = C.used_litres(D, 1.0)["front, grey"]
DEADLY, SMELL_GONE = 500, 100       # ppm: collapse within 5 minutes; danger at once by NIOSH, nose goes numb. OSHA, NIOSH

h = lambda ph: 10 ** -ph
share = lambda ph, pk: 1 / (1 + 10 ** (ph - pk))      # part still carrying its hydrogen
def charge(ph, ct, p, s): return ct * (1 - share(ph, PK_C)) + p * (1 - share(ph, PK_P)) + s * (1 - share(ph, PK_S)) - 1000 * h(ph) + 1000 * 1e-14 / h(ph)


def mix(old, new, sulfide, acid=0.0, water=GARDEN, total=TOTAL):
    """pH, ppm of H2S in the tank's air, mol of it per litre of air. old, new: litres of dirty and garden water. acid: mol that came with the garden water."""
    ct = GREY["alk"] / (1 - share(GREY["ph"], PK_C)); s = sulfide / 32.06; v = old + new; air = max(total - v, 1.0)
    want = (old * charge(GREY["ph"], ct, 0, s) + new * charge(water["ph"], water.get("c", 0), water["p"], 0) - 1000 * acid) / v; c, p, sm = (ct * old + water.get("c", 0) * new) / v, water["p"] * new / v, s * old / v; lo, hi = 1.0, 9.0
    for _ in range(60): m = (lo + hi) / 2; lo, hi = (m, hi) if charge(m, c, p, sm) < want else (lo, m)
    f = share(lo, PK_S); n = sm / 1000 * v; atm = n / (v * KH / f + air / R / T); return dict(ph=round(lo, 1), gas_share=round(f, 2), air_l=round(air), ppm=round(1e6 * atm)), atm / R / T


def bath(atm_mol, pushed, room=BATH): return round(1e6 * atm_mol * pushed * R * T / room)      # ppm if all air that is pushed out ends there and mixes


def main():
    o = {}; half = TOTAL / 2; stop = .75 * TOTAL; room = stop - half
    for n, s in SULFIDE.items():
        a, m0 = mix(half, 0, s); b, m1 = mix(half, room, s); c, m2 = mix(half, room, s, 1.0 * room / 40); d, m3 = mix(half, room, s, 1.0)
        o[n] = {"sulfide mg/L": s, "tank half full, before": a, "garden water up to the 75% stop": b | dict(bath_ppm=bath(m1, room)), "the same, a loop that holds a whole bottle of acid": c | dict(bath_ppm=bath(m2, room)), "a whole bottle in what comes": d | dict(bath_ppm=bath(m3, room)),
                "shower water of the same amount instead": dict(bath_ppm=bath(m0, room)), "all 84 L with the sewer open, tank's first air": dict(bath_ppm=bath(m1, 84), house_ppm=bath(m1, 84, HOUSE)), "84 L with a whole bottle of acid": dict(bath_ppm=bath(m2, 84)),
                "ceiling: every bit of sulfide as gas in the bath": dict(bath_ppm=round(s / 32060 * half * R * T / BATH * 1e6))}
    rear = C.used_litres(D, 1.0)["rear, kitchen"]; can = {}
    for n, s in SULFIDE.items(): a, _ = mix(rear / 2, 0, s, total=rear); b, m = mix(rear / 2, 9, s, water=dict(p=1.2, ph=7.0), total=rear); can[n] = dict(ppm_before=a["ppm"], ppm_after=b["ppm"], ppm_after_with_120_g_of_soda_left=mix(rear / 2, 9, s, water=dict(p=1.2, ph=8.3, c=1000 * 120 / 84 / 9), total=rear)[0]["ppm"], ppm_in_1_m3_round_the_person=bath(m, 9, 1000))
    ph = {str(p): round(100 * share(p, PK_S)) for p in (8, 7.5, 7, 6, 5.8)}; vent = bath(mix(half, room, 30.0)[1], 12 / 60, 1.0 * .5 * 1000)      # ppm after a square of 0.7 m in 1 m/s of wind: 500 L/s
    own = own_way(); r = dict(dissolved_gas_percent_by_ph=ph, tank_l=dict(all=TOTAL, half=half, stop=stop), cases=o, machine_can_9_l_at_ph_7_into_the_rear_tank=can, roof_vent_ppm_in_light_wind=vent, own_way=own); (HERE / "garden_gas.json").write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"); return r


def own_way():
    w = D["garden_way"]; a = math.pi / 4 * (w["bore_mm"] / 1000) ** 2; head = (w["funnel"]["box"][5] - 30 - w["flap_opens_mm"] - w["wall"]["z_in"]) / 1000; q = 60000 * a * math.sqrt(2 * 9.81 * head / w["losses"]); run = D["ways_out"]["bath window"][1][0]
    return dict(funnel_takes_l_min=round(q), comes_l_min=w["comes_l_min"], minutes=round(w["loops"]["leaves"][0] / 6 + max(w["loops"][n][0] / 3 for n in ("sun wall", "roots")), 1), litres=round(sum(l for l, _ in w["loops"].values())), hole_from_the_bath_window_mm=round(w["wall"]["x"] - run), kg_house=round(sum(w["kg_house"].values()), 2), kg_truck=round(sum(w["kg_truck"].values()), 2))


if __name__ == "__main__": print(json.dumps(main(), indent=1, ensure_ascii=False))
