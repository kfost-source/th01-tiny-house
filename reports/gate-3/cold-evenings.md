# Cold evenings on a post: passing the 90% test at 20:00

> 2026-12-29, climate. SIMULATED on wiring's hourly house, design stage. Nobody sleeps aboard today, and at 3 °C or colder nobody stays until the outdoor trays have passed their cold test. The protection stays as strict as it is: both battery halves at 90% at 20:00, and again at 22:00.

**Result: three steps, no new part and no food lost, bring nearly every cold night through on a good 30 A post:**

1. **Share the post's 24 A as 14 for half A and 10 for half B,** in place of 12 and 12 (wiring's idea; a setting on the inverters' panels).
2. **On cold nights both showers are over by 16:00** in place of 19:00, **dishes done before 19:00, hob at most 30 minutes and off by 19:30.** The water heater runs as always.
3. **Charge to 100% on cold afternoons** in place of 95%. Open: the battery's papers allow the voltage (wiring), and are silent on how long it may stand full. Decided so far: [DEC-096](../../decisions/DEC-096.md).

| Nights a year that pass at 20:00 and still at 22:00 | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| Cold nights, coldest hour -5 to +10 °C | 207 | 152 | 259 | 110 | 136 |
| **As planned today,** good post | 55 | 4 | 0 | 75 | 2 |
| **Steps 1 and 2, good post** | **200** | **118** | **211** | **110** | **128** |
| **All three, good post** | **207** | **151** | **259** | **110** | **136** |
| As planned, weak post (108 V) | 7 | 0 | 0 | 18 | 0 |
| Steps 1 and 2, weak post | 175 | 71 | 32 | 104 | 70 |
| All three, weak post | 194 | 100 | 116 | 109 | 111 |

**These counts hold for a short hob and early dishes;** section "When people live otherwise" shows what longer and later costs.

**Recommendation:** steps 1 and 2 now, step 3 as soon as that is settled. **A separate reader's own model by the minute gives the same: 204, 126 and 235 with steps 1 and 2; 207, 152 and 259 with all three, the last 5% taking three hours** (Denver, Minneapolis, Seattle). **Step 3 matters for people:** with 1 and 2 alone 33 nights a year in Minneapolis and 48 in Seattle pass at 20:00 and fail at 22:00, so people leave late; with it 1 and 0. **A good 30 A post is enough; keep 50 A out of the design.**

## Is the guides' count right?

Yes. `sim/controls/evening_mark.py` was run again and gives the same: 70, 8, 0, 79 and 3 nights pass at 20:00 on a good post. The first figures passed on (57, 4, 0) are the nights at 90% at 22:00.

**Why it fails.** Both halves stand full at 95% all afternoon, so charging earlier in the day brings nothing. Half B stays there. **Half A alone falls,** because hot water, sockets, heating and most relays meet on it: 1.5 to 1.7 kW from 18:00 and 1.9 to 2.3 from 19:00, against 1.44 from the post. And from 95% to 90% there are only 0.5 kWh.

## The cures, one by one

Nights at 20:00 / still at 22:00, good post.

| Cure | Denver | Minneapolis | Seattle | Price |
| --- | --- | --- | --- | --- |
| As planned | 70 / 55 | 8 / 4 | 0 / 0 | |
| **2. Showers over by 16:00** | 187 / 149 | 89 / 45 | 75 / 8 | a habit |
| **1. Post shared 14 and 10 A** | 169 / 169 | 68 / 67 | 37 / 32 | a setting |
| **3. Charged to 100%** | 169 / 126 | 65 / 31 | 31 / 4 | maker's word open |
| **1 and 2** | 207 / 200 | 151 / 118 | 259 / 211 | |
| **1, 2 and 3** | **207 / 207** | **152 / 151** | **259 / 259** | |
| Lamps burn 2:00 to 18:00, same light | 86 / 76 | 14 / 9 | 1 / 0 | light and pumps while people sleep |
| 1, 2 and those lamps | 207 / 206 | 152 / 134 | 259 / 254 | the way back if 100% is refused |
| Lamps rest 17:00 to 22:00 | 86 / 76 | 14 / 9 | 1 / 0 | 5 of 16 lamp hours lost; grams uncounted |
| Garden unit helps earlier (2 points apart) | 70 / 59 | 8 / 4 | 0 / 0 | little gained: it rests while the hob is on |
| Sockets on half B | 180 / 180 | 79 / 79 | 56 / 54 | wires; half B has two of the six roof panels, so days on own power change |
| 2 and sockets on half B | 207 / 207 | 151 / 137 | 259 / 254 | the same |
| Heater rests 17:00 to 22:00, with 1 and 2 | 207 / 207 | 152 / 151 | 259 / 259 | **refused:** the tank cools under 55 °C and the germ lock (SAF-12) shuts the hot tap for about 4 h every evening (separate reader, `gas_and_heater.py`) |
| Water heater on half B | 205 / 191 | 128 / 93 | 245 / 90 | refused by wiring: it meets the hob, 2.55 kW on an inverter of 2.4 |
| 50 A post, 20 A for each half | 207 / 207 | 152 / 152 | 259 / 259 | about 6 kg in the house, 5 in the cord, $1,000 (wiring, ASSUMED); many places have only 30 A |

**Food lost by the choice: none.** The garden's lamps, pumps and climate stay untouched. Resting the lamps is among the weakest cures and the only one that costs food.

## When people live otherwise

Nights that pass at 20:00 and 22:00, all three steps, good post:

| | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| As counted | 207 | 151 | 259 | 110 | 136 |
| Dinner at 19:00 | 207 | 151 | 259 | 110 | 136 |
| One of two showers at 19:00 after all | 205 | 130 | 248 | 110 | 134 |
| **House loses half as much heat again** | 189 | **89** | **76** | 106 | 97 |
| **A tool of 0.6 kW every evening, 0.3 counted** | 170 | **63** | **26** | 103 | 59 |

- **A leaky house, a weak post or a strong tool in the evening still sends people away on many nights.** The test finds that out by itself, partly only at 22:00. Rule of thumb: from 17:00 to 22:00 no heater, hair dryer or big tool on the sockets.
- **The hob's length counts as much as its end.** It stands on half B, and 10 A makes a long one worse. Counted by the minute by the separate reader, nights that pass at both times:

| Hob at full power, 1.8 kW | Denver | Minneapolis | Seattle |
| --- | --- | --- | --- |
| Steps 1 and 2: 30 minutes, off by 19:30 | 204 | 122 | 231 |
| 40 minutes, off at 19:30 | 175 | 77 | 102 |
| **60 minutes, off at 19:30** | **0** | **0** | **0** |
| The same with 12 and 12 A | 132 | 28 | 5 |
| All three steps, 60 minutes from 18:30 | 192 | 97 | 135 |

- **Dishes after dinner,** water heated from 19:30 to 20:00: 192, 98 and 111 with steps 1 and 2; 207, 144 and 258 with all three. The row "dinner at 19:00" above moves only hob and hood.
- **On nights that passed, the lower half stayed at 89.5% or more until 7:00** in every case counted, so the siren at 80% stays silent.
- **On a weak post many passes are close.** The separate reader found 49 of 172 in Seattle within one point (counted with the resting heater). A meter that reads 2 points high lets such nights through; the night siren at 80% stays as the second line. On a good post with such a meter 197, 106 and 157 nights truly hold 90% with steps 1 and 2, and 207, 150 and 259 with all three.

## What it costs elsewhere

- **Half B gets less from the post in deep cold.** Its lowest level in Minneapolis falls from 73% to about 40% on a good post, from 32 to 28% on a weak one, where 8 kWh a year of lamp light and extra fresh air are lost. Those are nights on which nobody is aboard.
- **14 A must be set back on a 15 A outlet, where 12 A is the most.** Today's 12 A happens to suit it, 14 would overload it: this is the one protection the change weakens. **Wiring's stop** ([section 5](wiring-program-wires.md)): 12 and 12 stay stored in the inverters; the program raises them to 14 and 10 only while two things agree: the panel has been told "30 A", and half B gets power from the post, which by wire needs the 30 A cord's coding pin (lines 308 and 309). Every loss of the outlet's voltage takes the person's word back, and a dead program leaves 12. An adapter on the 30 A cord would fool the pin; the person's answer and the rule "no adapters" stand against that. That the inverters follow the program over their data line is ASSUMED until a trial. One inverter alone and 20 A outlets have their own settings in `system.yaml`. 10 A lies close to the least of 9.5 A that the maker allows (wiring).

## Asked of others

- **Wiring:** 14 and 10 A, the stop and half B's minutes are done; how long the battery may stand full is open.
- **Control program:** 14 and 10 A only under wiring's two conditions, else 12 and 12; `charge to` as a setting that stays at 95% until that word is read; then up from 13:00 at the latest and held until 22:00, on a post when the night's forecast is under 10 °C. From 15:00 is too late: 130 nights in Minneapolis in place of 146, the showers' water takes half A's spare power.
- **Guides:** card 4 and the winter page: "Cold night: showers done by 4 pm, dishes before 7 pm, hob at most 30 minutes and off by 7:30 pm, no big tool from 5 to 10 pm." The test itself stays word for word.

## Unproven

- Two separate readers (Claude). The first found the germ lock and the late hob in the first version. The second built a model of its own for this version: the core holds, seven findings, all worked in above; those mends are read by their author only. Hourly loads and habits come from the same house model in both.
- Hourly means, one course of the day (ASSUMED), no sun counted; the tool of 0.3 kW on the sockets is a guess and decides much (table above). Trial: a week of cold evenings on a real post with nobody staying, meters read every minute.
- Battery's real charge at 95 to 100% is slow; the 100% rows let it run at full speed, so they are the best case.

Rerun: `sim/controls/evening_cures.py` (two minutes), results in `evening_cures.json`; `tests/test_evening_cures.py`.
