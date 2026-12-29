# What happens when one part fails: water, power, climate, controls

2026-12-24, counted again on 2026-12-25 without the diesel heater (DEC-058). Desk work, reviewed three times by someone other than the author, and the new count once more. Trailer, frame and shell are left out.

**Result: SYS-006 is unmet.** Of 160 failures in [safety/fmea.csv](../../safety/fmea.csv), 85 can alone hurt somebody or stop heat, cooling, fresh air, water, light or an alarm; 13 of these only stop the tap water. Seven more could not be judged. The table is not complete, so read "at least 80". The worst pattern: **house power goes off at night, the air stops, and nobody is woken.** The second: **heat is electric only.** What takes the battery, inverter A or the rooms' climate unit takes the heat too, and so do the refrigerant sensor and the gas fans at the units, because their protection stops both compressors. So 24 failures can now stop it, seven before (that count was for deep cold only). Then the plan is that everybody leaves, and that has to be possible. Nobody sleeps there when the forecast low is under the line in SYS-006 (10 °C on battery; on shore power 0 with both climate units, +5 with the rooms' unit alone; provisional).

**What the heater's leaving changed:** six rows about the heater itself are gone, and their numbers stay unused, four describe something else now (C07 no second heat, C09 a burner somebody brings in, C17 shower fan with the house shut, C23 a fuel can beside the house), two are new (P29 dead shore power post in frost, C32 gas fans at the units that stand still). Fewer rows do not mean a safer house: carbon monoxide and fuel went down, loss of heat went up.

**Added last:** the garden tank's top-up valve (W51) and its high float (W52). The float shuts pump and all taps when the valve sticks open, so a broken float stops the tap water by itself; the canister stays. P-78 tests both. **After that:** the heater drain's second way into the front tank (W53, needs a second failure, P-77 tests it) and ice at the fresh-air outlet (C39, can hurt by itself in deep frost). **And, with the panels on the roof only (DEC-093):** the relay that stops the dosing machine stays in (P36, needs a second failure; a wet tray then has no control without software; P-79 tests it). Half A dead (P02) now takes two thirds of the sun too. **Out:** the ground panels' leads. **Newest (DEC-098):** the panel's contact in the main valve's line and the program's own (P37, P39; stuck open each dries the taps by itself) and the wind-up water clock (P38, needs a leak on top); P-80 and P-81 test them. **Garden water's own way outdoors** adds W54 to W56, each with a stop by wire (P-82), and **W57: a shower with the dirty tanks' vent blocked pushes hydrogen sulfide into the bath, which can hurt by itself;** nobody showers aboard before the vents stand. **Its wires** add W58 to W60, tape, loop pump and pH contact, each needing a second failure. **Faster filling and the steps' contacts:** a filling stopped halfway by hand can hide a fault at the next start (P40), and a contact that hangs says a loose step is locked (P41, P-83 tests it). Both are counted as able to hurt by themselves.

**Added on 2026-12-28:** thirteen rows that wiring and plumbing asked for: hot water that waits for cold (W39 to W42), drains, overflow and vent of the rear tank (W43, W44, W47, W49), vessels without gas and their gauge lines (W45, W50), the heater's drain (W48), loose metal at the frost valves (W46) and two switches that must both be locked (P35). Two can hurt alone (P35, W48), eleven need a second failure; a second cold switch (DEC-082) keeps the taps running where one stuck switch left them dry. Eleven of the thirteen can sit unnoticed, so six protections with a test joined the [list](../../safety/protections.md) (P-72 to P-77).

Scores are ASSUMED judgement: severity x likelihood x how hard it is to notice, each 1 to 5. They sort the work; they are not odds. The control (DEC-025), layout (DEC-022) and three-days studies were unmerged drafts, and the power design (DEC-024) was read before it was merged, so all that rests on them is provisional.

## Can badly hurt or kill somebody directly, on its own

These come before any score, because a rare disaster scores low. "Fix" means a design measure on paper; none is built or tested.

| Failure | Rows | Fix today |
| --- | --- | --- |
| Battery cell burns; the fire takes the front door | P01 | None: barrier, vent and detector not specified |
| Solar arc | P13 | None listed. Build stop until a listing or an electrician's written yes |
| Solar earth fault leaves the frame live at 116 to 122 V | P14 | None shown: a candidate device is named in unmerged work, its fit is still to be confirmed |
| Frozen battery cells are charged | P17 | None adopted: second thermostat only named |
| Fire in the power bay | P23 | None: a 30-minute lining is planned |
| Water on both halves in the power bay | P11 | None |
| Hot joint in the wiring | P24 | None |
| A battery half is started again after a filling stopped halfway, and a hidden fault of several hundred watts heats on | P40 | Written rule: wait 45 minutes. The professional tries the clocks with a heater once a year |
| A folded step hangs loose on the road or folds under a person, and its contact says locked | P41 | Two bolts a step, a hand on every step on the walk round, monthly test P-83, on paper |
| Lightning | P20 | Surge arresters only; a direct strike is not covered |
| Lamp, plug-in heater or a battery on charge burns | P28 | None |
| 120 V shock: lost earth, miswired post | P25 | None |
| One of the two switches over the rear door is locked for work, the other is forgotten | P35 | A bar over both switches, on paper. Inside the boxes the feeds stay live, so an electrician locks both at the power bay first |
| A stove, grill or gas heater brought in because the house is cold | C09 | Rule on label and card, alarms at the bed; people leave instead |
| Slow carbon monoxide that an ordinary alarm ignores | C27 | Two low-level sensors, on paper |
| Generator near the house | C29 | Provisional rule only: 10 m away |
| Hood or shower fan pulls engine exhaust, sewer or battery gas in | C16, C17 | Wired lock drafted for the hood, review still due; asked for on the shower fan too, still to be drawn |
| Shower with the dirty tanks' roof vent blocked: hydrogen sulfide in the bath | W57 | Vents on paper; no shower aboard before they stand and are tried |
| Water heater switched on empty | W13 | None: the interlock is a sentence, not a part |
| The heater's drain hose is closed by ice while somebody drains it: up to 22.5 L of up to 65 °C fall beside the front door | W48 | Two cups of water first, everybody 2 m away, on paper. A stuck flap has a second way, into the front dirty tank. The heater stays empty until all of it has been tried |
| Ice from the fresh-air outlet falls on somebody at the shore cable, or holds a window shut | C39 | Drip edge, broom and trial PT-75, on paper; today everybody stays away at 3 °C or colder |
| Carbon monoxide from the idling truck under the bed | C22 | The program stops every fan at the alarm; a wired stop is still to be chosen. Provisional rule only: engine never on while hitched or within 10 m with anyone inside, no air intake there, sealed floor |
| Refrigerant leak from a climate unit | C18 | **Still to be solved.** A one-minute leak with the fans off gives 375% of what can burn on average at the face under the rooms' unit and 391 on the garden tank's lid, 141 in the middle at the drinking pump, 25 allowed (CALCULATED, rough, [rear-wall-leak.md](rear-wall-leak.md)): it can burn there. With all fans running one fan's stream can still reach 118 in the middle, if the whole leak falls on it. No unit hangs in the closed garden. Own sensors and fans that always run are planned, still to be chosen |
| A smoke or gas alarm takes the leak's mist for its own danger and stops the gas fans | C38 | Trial PT-74 before any gas valve is opened, on paper |
| Hand vent brings smoke to the bed | C24 | None |
| Cooking fire | C25 | None |
| Cracked 200 L tank near battery and wiring | W08 | None: pan and drain still to be designed |
| *Legionella* in the hot or the drinking tank | W12, W23 | Weak: thermometer and lamp drafted for the hot tank |
| Shower valve fails hot | W15 | Valve type chosen, working pressure unproven |
| Acid in the eye, rinse water stops | W31 | None. Rule: no acid aboard until 15 minutes of running water is shown |
| Dirty drinking water after a bad fill, and nothing notices dirt | W32 | None |

The **ultraviolet lamp** seen through a failed lid switch (W29) also hurts, less badly.

## The ten worst gaps by score

| | Score | Gap | Smallest fix | Rows |
| --- | --- | --- | --- | --- |
| 1 | 75 | **Solar arc** starts a fire; no listed detector (HZ-47) | Build nothing before a listing or an electrician's written yes | P13 |
| 2 | 60 | **Air stops, nobody is woken.** Carbon dioxide passes 2,500 ppm after about 1.4 h, 5,000 after 3.8 to 5.6 (CALCULATED). The drafted bed alarm shares one relay with the second fan, and would sound for nothing in deep cold | Alarm with its own contact and battery, sounding at 2,000 ppm or when no fan delivers air; light or bed shaker for a person who cannot hear | K14, K24, K25, K26, P04 to P07, P20, C05, C06, C30, C31 |
| 3 | 60 | **The heat goes in frost and nobody is woken.** A dead shore power post leaves about 5 h of battery at -15 °C, perhaps 3.5 to 4 with an aged, cold one (ASSUMED), then no heat; the rooms' unit or both units can stop, and the alarm that would wake people (P-69) is still to be chosen | Alarm without software for lost shore power, battery charge and a stopped unit; a vehicle tried the same evening; leave before a snowstorm, not in it | P29, C01, C07 |
| 4 | 60 | **Gas fans at the climate units stand still unnoticed,** so leaked refrigerant lies on the floor; the sensor can be dead as well | Airflow contact on each group and a watched sensor wire, both stopping the compressors. That ends heat and cooling, so in frost people leave | C32, C19 |
| 5 | 60 | **Hot-water tank goes lukewarm unnoticed,** *Legionella* grows | Shut the hot zone until the tank has been hot long enough (SAF-12) | W12 |
| 6 | 50 | **Shock and hot joints:** dead breaker, loose screw, welded contactor, minus wire on the frame | Post tester, lost-earth cut-off, monthly test, marked screws | P22, P24, P25, P26, P27 |
| 7 | 50 | **Battery box hangs on single parts:** charging thermostat, warmer that sticks on, one gas detector | Second thermostat in line, heat fuse, box that breathes without a fan | P17, P18, K17 |
| 8 | 48 | **Shower valve fails hot:** 60 °C water burns in seconds | Valve that shuts when cold water is lost, second limit | W15 |
| 9 | 48 | **Cooling lost, nobody home.** All help needs a person. Room unit lost, Phoenix July: 39 °C, or 34 with the garden doors open and a fan, allowed only with the leak sensor healthy and quiet (SIMULATED) | Door flap and fan on a thermostat; daily "all is well" message | K02, P09, K08, K19 |
| 10 | 45 | **A false smoke or gas alarm, or a broken wire,** keeps cooling, heat and fresh air off until a person at the house resets it (SAF-22). So does the mode knob left on Travel | Nobody helpless and no pet alone in frost or heat, a message at once, an empty house drained before frost. Lock on the knob | K18, K20, P32 |

**New at 60, 2026-12-29: a shower while the dirty tanks' vent is blocked (W57)** pushes hydrogen sulfide into the bath; nobody showers aboard before the vents stand (SAF-46).

Also at 45: **power bay** with one fan, where water, dust or heat reaches both halves (P10, P11), and fire from lamps and people's own batteries (P28). At 40: hood and shower fan without a proven opening (C16, C17), cooling or heat stopped by inverter A or the climate controller (P09, K08), slow carbon monoxide (C27), protections that can be dead for months (P08, P15, P19, C19, C28, K15, K16, W14), and an escape window behind a stuck screen (C26). Three rows of the highest harm could not be judged: a warmer stuck on (P18), a fuel can beside the house (C23), acid or poisonous gas from the dosing machine (W26).

## One failure is enough (breaks SYS-006)

| One failure can | Rows |
| --- | --- |
| Hurt somebody directly | P01, P11, P13, P14, P17, P20, P23 to P25, P28, P35, P40, P41, C09, C16 to C18, C22, C24, C25, C27, C29, C38, C39, W08, W12, W13, W15, W23, W29, W31, W32, W48, W57 |
| Stop powered fresh air | P01, P04 to P07, P20, P23, C06, C30, C31; K18 until a person resets it |
| Stop heat (what counts in frost) | P01, P02, P04 to P07, P09, P11, P20, P23, P29, P30, P32, P34, C01, C07, C18, C19, C31, C32, C34, K08, K18, K20 |
| Stop cooling | P01, P02, P04 to P07, P09 to P11, P14 (after hours), P20, P23, P30, P32, P34, C01, C03, C18, C19, C32, K08, K18, K20 |
| Stop water at the taps | P01 to P07, P20, P23, P37, P39, W01, W02, W04, W08, W10, W16, W21, W32, W36, W51, W52, K05, K11, K18, K20 |
| Leave a leak running past 60 s | W07, W08 |
| Silence an alarm | P01, P04 to P07, P20, C19, K02, K03, K09, K11, K14 to K17, K19, K24 to K26 |
| Leave one way out dark | P21 |
| Block one way out | C26 |
| Still unknown | P12, P18, C23, W11, W26, W27, K23 |

- **A protection that trips is not the end of the danger** (P14, P17). That was the first version's biggest mistake.
- **By the letter of the first SYS-006,** the pass limit fails on fewer: leaks, light, and air, which passes only if somebody wakes and opens a window (its air flow is still to be calculated). Heat and cooling are not in the limit at all.
- **Either battery half stops the water:** main valve on half A, pump on half B. The electrical report says water survives the loss of B; its own load list says otherwise.
- **That report names two faults that black out the house.** There are more: the bay's smoke sensor (P07), a pressed red switch (P06), the shared box (P04), lightning (P20).

## One part that takes two protections down

- **Heat and everything else on one battery:** a fault of the whole battery takes heat, air, light and water together (P01, P04 to P07, P20, P23).
- **Carbon monoxide alarm:** it both warns and should stop the fans (K16); today's draft still runs them at full.
- **Battery box, power bay, earth bar:** shared by both halves (P04, P05, P10, P11, P20).
- **Fresh air:** both fans may share one intake (C06); a smoke alarm stops both, and the room unit (K18).
- **Panel by the door:** every worded warning ends in one buzzer (K09), over one cable (K03).
- **Six controllers, one program:** the second look at leaks repeats the first one's errors (K11).
- **Outdoor thermometer:** frost lock of the garden vent and hot-day alarm (K13).

## Working by hand, first list for SYS-007

- **Exists on paper:** main valve, leak reset, lights, both fresh-air fans, windows, hood, shower fan, shades, garden vent, lamps, garden pumps, dehumidifier, doorway fan, half and inverter change-over, red switch, exits, alarm reset.
- **Partly:** water without power (tank valve only); cooling units (remote, no wall switch); frost drain (still to be drawn); load shedding (no list of what to switch off); start from a flat battery (needs shore or truck); dosing; departure check (no hitch weight).
- **Missing:** switches for water heater and warmers; toilet flush without its pump; fans of power bay, battery box, mushroom chamber and garden gas leak; drinking water with the ultraviolet light out; a sign that a hand switch is not on automatic.

No line is timed against the 60 seconds.

## Proposed changes, entered in the requirements and hazard list the same day

**New hazards:** HZ-53 whole house power off while people sleep or a pet is alone, harm 5. HZ-54 false alarm, broken wire or knob stops heat and cooling, 5. HZ-55 a protection is dead and nobody knows, 5. HZ-56 no water at the taps, 2. HZ-57 a stuck warmer overheats battery or tank, 5. HZ-58 sewage or sewer gas indoors, 3. From the reviews and the draft emergency cards: HZ-59 and HZ-62 to HZ-68.

- **SYS-006:** add heat, cooling, waking sleepers and an empty house. Say what "no second safety device" means: read strictly, a CO alarm behind a cracked heater already breaks it.
- **SAF-14:** alarm at 2,000 ppm with its own battery and no software. **SAF-12:** hot-tank thermometer.
- **SAF-21, SAF-22:** hold after any one failure, false alarms included, but never a burner after a carbon monoxide alarm; test below -25 °C.
- **SAF-02:** two cut-outs for frost charging and warmers. **SAF-23:** a second stop outside the heater; lock-out for every exhaust fan.
- **SYS-009:** a limit in litres behind an open tap. **New:** a test, interval and end date for every hidden protection.

## Review, 2026-12-24

A separate reviewer made 14 findings, all acted on: 16 rows added (among them truck exhaust, real bay fire, hot joints, 120 V shock, cooking fire), 14 changed. It judged the drafted fixes too: two smoke sensors side by side still share dust and heat, and a second thermostat or fan does not help a blocked vent. Rows on the control and power designs still describe the drafts of the afternoon; newer drafts fix some on paper.

A second reviewer checked the corrected table and the rules and made 16 findings, acted on the same day. The worst: the rules let the house pass once people were *told* to leave in deep cold, while other rules made leaving unsafe. A hidden dead protection now counts by one rule: "no", or "alarm" where the dead part is an alarm. Five rows came from that review, two from the interface list and three from the draft emergency cards.

A third reviewer made 12 findings on those corrections, acted on. The worst: five minutes of the small hand vent cannot clear stale air, so the rule now says a bed window, wide open.

**Fourth review, 2026-12-25, of the new count:** a separate reader made 12 findings, all worked in; the corrections still need a second reading, and so do the figures of floor plan 5 put in after them (gate2/cold-nights, checked there). The worst: the protection against a refrigerant leak stops both climate units, so a leak, a dead sensor or a dead gas fan also ends all heat. The shower fan counts as a direct danger again. Losses of heat at night score higher, because nobody asleep would notice.

## What could not be judged

- **Feeds and rest positions** of controllers and hard-wired relays: no drawing (P12, K23).
- **The power bay without its fan** is still to be calculated; that both inverters cut out is a judgement.
- **Hot days and cold below -20 °C** are missing from the drafted fault matrix (18,096 simulated cases), so K08 and K18 rest on reading its logic.
- Whether one charge between 0 and -5 °C is enough for a later fire. How garden gas layers. Lowest working temperature of packs and alarms, limits inside bought machines (makers' manuals not read here), two failures at once, road damage, real failure rates. Room temperatures come from the old floor plan.
- Fire, electrical, plumbing, heating and refrigeration professionals must judge their rows.

The interface sheets list 55 places where two designs do not fit together: `interfaces/mismatches.md` (merging separately). Read it beside this page.

`tests/test_fmea.py` checks the table's form and that this page agrees with it, not whether the judgement is right.
