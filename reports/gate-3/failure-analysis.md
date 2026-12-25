# What happens when one part fails: water, power, climate, controls

2026-12-24. Desk work, reviewed once by someone other than the author; the corrections were not reviewed again. Trailer, frame and shell are left out.

**Result: SYS-006 is not met.** Of 106 failures in [safety/fmea.csv](../../safety/fmea.csv), 57 can alone hurt somebody or stop heat, cooling, fresh air, water, light or an alarm; 8 of these only stop the tap water. Seventeen more could not be judged. The table is not complete, so read "at least 57". The worst pattern: **house power goes off at night, the air stops, and nobody is woken.**

Scores are ASSUMED judgement: severity x likelihood x how hard it is to notice, each 1 to 5. They sort the work; they are not odds. The control (DEC-025), layout (DEC-022) and three-days studies were unmerged drafts, and the power design (DEC-024) was read before it was merged, so all that rests on them is provisional.

## Can badly hurt or kill somebody directly, on its own

These come before any score, because a rare disaster scores low. "Fix" means a design measure on paper; none is built or tested.

| Failure | Rows | Fix today |
| --- | --- | --- |
| Battery cell burns; the fire takes the front door | P01 | None: barrier, vent and detector not specified |
| Solar arc | P13 | None listed. Build stop until a listing or an electrician's written yes |
| Solar earth fault leaves the frame live at 116 to 122 V | P14 | On paper: a device that cuts plus and minus itself and stays off until reset; one question on whether it fits is open |
| Damaged ground lead in wet grass | P16 | None |
| Frozen battery cells are charged | P17 | None adopted: second thermostat only named |
| Water, fire or hot joints in the power bay and wiring | P11, P23, P24 | None, a 30-minute lining is planned |
| 120 V shock: dead breaker, lost earth, miswired post | P25 | None |
| Carbon monoxide from the heater | C08, C09 | None: second stop and second alarm only required |
| Carbon monoxide from the idling truck under the bed | C22 | Provisional rule only: engine off with anyone inside, no air intake there, sealed floor |
| Refrigerant leak in the closed garden | C18 | In work: two openings that cannot be shut, 19 to 25% of what can burn (not reviewed) |
| Fans or hand vent bring smoke to the bed | C24 | None |
| Cooking fire | C25 | None |
| Cracked 200 L tank near battery and wiring | W08 | None: pan and drain not designed |
| *Legionella* in the hot or the drinking tank | W12, W23 | Weak: thermometer and lamp drafted for the hot tank |
| Shower valve fails hot | W15 | Valve type chosen, working pressure unproven |

The **ultraviolet lamp** seen through a failed lid switch (W29) also hurts, less badly.

## The ten worst gaps by score

| | Score | Gap | Smallest fix | Rows |
| --- | --- | --- | --- | --- |
| 1 | 75 | **Solar arc** starts a fire; no listed detector (HZ-47) | Build nothing before a listing or an electrician's written yes | P13 |
| 2 | 60 | **Air stops, nobody is woken.** Carbon dioxide passes 2,500 ppm after about 1.4 h, 5,000 after 3.8 to 5.6 (CALCULATED). The drafted bed alarm shares one relay with the second fan, and would sound for nothing in deep cold | Alarm with its own contact and battery, sounding at 2,000 ppm or when no fan delivers air; light or bed shaker for a person who cannot hear | K14, K24, K25, P04 to P07, P20, C05, C06 |
| 3 | 60 | **Hot-water tank goes lukewarm unnoticed,** *Legionella* grows | Shut the hot zone until the tank has been hot long enough (SAF-12) | W12 |
| 4 | 50 | **Shock and hot joints:** dead breaker, loose screw, welded contactor, minus wire on the frame | Post tester, lost-earth cut-off, monthly test, marked screws | P22, P24, P25, P26 |
| 5 | 50 | **Battery box hangs on single parts:** charging thermostat, warmer that sticks on, one gas detector | Second thermostat in line, heat fuse, box that breathes without a fan | P17, P18, K17 |
| 6 | 48 | **Shower valve fails hot:** 60 °C water burns in seconds | Valve that shuts when cold water is lost, second limit | W15 |
| 7 | 48 | **Cooling lost, nobody home.** All help needs a person. Room unit lost, Phoenix July: 39 °C, or 34 with doors open and a fan (SIMULATED) | Door flap and fan on a thermostat; daily "all is well" message | K02, C01, P09, K08, K19 |
| 8 | 45 | **Power bay:** only one fan is described, and water, dust or heat reaches both halves | Two fans, heat alarm, splash wall, smoke sensors in different places | P10, P11 |
| 9 | 45 | **A false smoke or gas alarm, or a broken wire,** keeps cooling and heat off until a person resets it. So does the mode knob left on Travel | Cooling, and heat that burns nothing, return once two of three sensors are clear. **Never the burner after a carbon monoxide alarm.** Lock on the knob | K18, K20 |
| 10 | 40 | **Backup heater stops only through its own electronics.** Lock-outs for hood and shower fan are drafted | Separate fuel valve closed by the CO alarm; fuel tap in reach | C08, C09, C13, C16, C17 |

Also at 40: protections that can be dead for months (P08, P15, P19, C19, K15, K16, W14) and an escape window behind a stuck screen (C26). At 36: below -25 °C one diesel heater is the only heat (C07, C11, K22).

## One failure is enough (breaks SYS-006)

| One failure can | Rows |
| --- | --- |
| Hurt somebody directly | P01, P11, P13, P14, P16, P17, P23 to P25, C08, C09, C18, C22, C24, C25, W08, W12, W15, W23, W29 |
| Stop powered fresh air | P01, P04 to P07, P20, P23, C06; K18 for 30 minutes |
| Stop heat below -25 °C | C07, C11, C12, K18, K20, K22 |
| Stop cooling | P01, P02, P04 to P07, P09 to P11, P14 (after hours), P20, P23, C01, C03, K08, K18, K20 |
| Stop water at the taps | P01 to P07, P20, P23, W01, W02, W04, W08, W10, W16, W21, K05, K11, K18, K20 |
| Leave a leak running past 60 s | W07, W08 |
| Silence an alarm | P01, P04 to P07, P20, C19, K02, K03, K09, K11, K14, K16, K17, K19 |
| Leave one way out dark | P21 |
| Not known yet | P12, P18, P22, P26, C10, C13, C17, C23, C26, W11, W13, W26, W27, K15, K23 to K25 |

- **A protection that trips is not the end of the danger** (P14, P17). That was the first version's biggest mistake.
- **By the letter of the first SYS-006,** the pass limit fails on fewer: leaks, light, and air, which passes only if somebody wakes and opens a window (its air flow is not calculated). Heat and cooling are not in the limit at all.
- **Either battery half stops the water:** main valve on half A, pump on half B. The electrical report says water survives the loss of B; its own load list says otherwise.
- **That report names two faults that black out the house.** There are more: the bay's smoke sensor (P07), a pressed red switch (P06), the shared box (P04), lightning (P20).

## One part that takes two protections down

- **Heater's stop loop:** CO, smoke, windows and thermostat all end in one electronic board (C08). The CO alarm both warns and stops (K16).
- **Battery box, power bay, earth bar:** shared by both halves (P04, P05, P10, P11, P20).
- **Fresh air:** both fans may share one intake (C06); a smoke alarm stops both, and the room unit (K18).
- **Panel by the door:** every worded warning ends in one buzzer (K09), over one cable (K03).
- **Six controllers, one program:** the second look at leaks repeats the first one's errors (K11).
- **Outdoor thermometer:** frost lock of the garden vent and hot-day alarm (K13).

## Working by hand, first list for SYS-007

- **Exists on paper:** main valve, leak reset, lights, both fresh-air fans, windows, hood, shower fan, shades, garden vent, lamps, garden pumps, dehumidifier, doorway fan, half and inverter change-over, red switch, exits, alarm reset.
- **Partly:** water without power (tank valve only); cooling units (remote, no wall switch); frost drain (not drawn); load shedding (no list of what to switch off); start from a flat battery (needs shore or truck); dosing; departure check (no hitch weight).
- **Missing:** fuel tap for the backup heater; switches for water heater and warmers; toilet flush without its pump; fans of power bay, battery box, mushroom chamber and garden gas leak; drinking water with the ultraviolet light out; a sign that a hand switch is not on automatic.

No line is timed against the 60 seconds.

## Proposed changes, entered in the requirements and hazard list the same day

**New hazards:** HZ-53 whole house power off while people sleep or a pet is alone, harm 5. HZ-54 false alarm, broken wire or knob stops heat and cooling, 5. HZ-55 a protection is dead and nobody knows, 5. HZ-56 no water at the taps, 2. HZ-57 a stuck warmer overheats battery or tank, 5. HZ-58 sewage or sewer gas indoors, 3. From the reviews: HZ-59 and HZ-62 to HZ-67.

- **SYS-006:** add heat, cooling, waking sleepers and an empty house. Say what "no second safety device" means: read strictly, a CO alarm behind a cracked heater already breaks it.
- **SAF-14:** alarm at 2,000 ppm with its own battery and no software. **SAF-12:** hot-tank thermometer.
- **SAF-21, SAF-22:** hold after any one failure, false alarms included, but never a burner after a carbon monoxide alarm; test below -25 °C.
- **SAF-02:** two cut-outs for frost charging and warmers. **SAF-23:** a second stop outside the heater; lock-out for every exhaust fan.
- **SYS-009:** a limit in litres behind an open tap. **New:** a test, interval and end date for every hidden protection.

## Review, 2026-12-24

A separate reviewer made 14 findings, all acted on: 16 rows added (among them truck exhaust, real bay fire, hot joints, 120 V shock, cooking fire), 14 changed. It judged the drafted fixes too: two smoke sensors side by side still share dust and heat, and a second thermostat or fan does not help a blocked vent. Rows on the control and power designs still describe the drafts of the afternoon; newer drafts fix some on paper.

## What could not be judged

- **Feeds and rest positions** of controllers and hard-wired relays: no drawing (P12, K23).
- **The power bay without its fan** was never calculated; that both inverters cut out is a judgement.
- **Hot days and cold below -20 °C** are missing from the drafted fault matrix (18,096 simulated cases), so C07, K08 and K18 rest on reading its logic.
- Whether one charge between 0 and -5 °C is enough for a later fire. How garden gas layers. Lowest working temperature of packs and alarms, limits inside bought machines (makers' manuals not read here), two failures at once, road damage, real failure rates. Room temperatures come from the old floor plan.
- Fire, electrical, plumbing, heating and refrigeration professionals must judge their rows.

The interface sheets list 25 places where two designs do not fit together: `interfaces/mismatches.md` (merging separately). Read it beside this page.

`tests/test_fmea.py` checks the table's form and that this page agrees with it, not whether the judgement is right.
