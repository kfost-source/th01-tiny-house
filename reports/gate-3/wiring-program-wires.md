# Wires the control program asked for, and the post's current shared 14 to 10

> 2026-12-29. Answers the wiring list in the control program's eighth round ([controls.md](../gate-1/controls.md), "Open from this round") and climate's page `cold-evenings.md` (branch gate3/cold-evenings). **On paper; an electrician still has to judge it.** Data: `electronics/power/wiring.yaml`, lines 444, 905, 910, 911, 931 to 947; tests in `tests/test_wiring.py`.

## In short

**If the control program stops, the taps run dry. Wind the clock in the water bay, and water runs for 15 minutes.**

1. **A leak that only the program sees now shuts the main valve by wire.** The program and the panel each get a contact in line 905, and the pump stops with the valve.
2. **A dead program leaves the main valve shut.** The clock goes past program and panel only; leak tapes, road lock, tap lock and water lamp hold as before.
3. **The garden's rest costs nobody a reset:** the top-up valve has a contact of its own, and the five-minute clock goes back to zero while it is open.
4. **Seventeen new lines of signal wires** (946 alone has 19 wires) tell the program what the relays do: water lock, rinse, garden tank, drain knobs, front corner, alarm test. They feed inputs only.
5. **A 30 A post is shared 14 A for half A and 10 A for half B.** With the garden unit's help, frost nights on which the 80% mark would wake people fall from 83 to 26 a year in Minneapolis and from 39 to 2 in Denver (SIMULATED, good post, counted whether people are aboard or away). **The setting counts only while a person has confirmed a 30 A post;** otherwise 12 and 12.
6. **Weight: 1.4 kg more** (ASSUMED). No new relay on the sheets.

## 1. Main valve, line 905

| Contact | Who moves it | Program or panel dead |
| --- | --- | --- |
| MAINV | water controller, `main_valve` | open: valve shut |
| PNLW | panel, `water_ok`; pulls in to stop | stays closed: the panel takes nothing away |
| HANDW | a wind-up clock, 15 minutes, needs no power | works |

MAINV and PNLW stand in a row, HANDW beside both. In a row with all three as before: night switch, TAPS, first relay of the water lock, road lock.

- **The pump follows by the valve's own end switch** (XVO, already in line 911). So a valve that is told to shut leaves no pump running against it for 30 s, which would trip the water lock.
- **For a leak the program opens MAINV and TAPS together.** Then main valve, house valve and pump go, and no single stuck part leaves both valves open: the event "The program finds a leak" stands in the sheets' fault search. MAINV alone leaves the pressure tank's litres behind the house valve.
- **A leak that only the panel sees** hangs on its one contact, and the house valve stays open, so the pressure tank's litres still run out. Line 947 shows both controllers whether the valve has really shut. After 10 s without that, the program shuts it over its own contact and opens TAPS, and the panel says "shut the tank's lever by hand".
- **A jammed clock** would hide the program's contact. Line 943 tells the program that the clock runs; over 20 minutes means jammed, call.

## 2. Garden's top-up, line 910

It waits for the main valve to be really open (second contact of XVO) and for `zone_garden` (ZGR, open with a dead program: water by hand then fills no garden tank that may be split). FEEDT counts only while the valve has current and goes back to zero without it. The high float LS502 stays the guard against overfilling. **The program's own limit of 300 s for one draw is as long as this clock,** so it has to come down to about 270 s; one filling takes 222 s.

## 3. Signal wires

| Line | Signal of the program | A cut wire reads |
| --- | --- | --- |
| 931, 932 | each relay of the water lock is in (new: `chain_1`, `chain_2`) | lock waits for a person |
| 933, 934 | `rinsing`, `rinse_half` | no rinse |
| 935, 936, 937 | `bypass_shut`, `probes_cool`, `btn_rinse2` | open, warm, let go |
| 938, 939 | `feed_24`, `garden_drain_shut` | lower, open |
| 444 | `feed_runs`: across the pump's own terminals, behind the level unit's contact (DELIV, now drawn), so it is on only during a delivery. It says "the pump has power"; the float says that water comes | rests. The next refill then looks like a split tank: the call has to say "wire or tank" |
| 940, 941 | `water_drained`, one contact for each controller: every drain knob, the tank's DRAIN lever and the heater's lever stand OPEN. The ways out are open; the tank's level has to say that the water is gone | holds water |
| 942 | front corner over 8 °C (new: `front_cool`) | warning |
| 943 | water by hand runs (new: `water_by_hand`) | rests |
| 944, 945 | `test_open`, `test_press` | test mode stays shut |
| 946 | `first_alarm`: 19 devices, a wire each, to travel controller and panel; each contact opens when its device senses | this device senses: test mode stays shut |
| 947 | main valve stands open (new: `main_open`), to water controller and panel | shut |

**Line 946 has a condition.** Linked smoke alarms sound together. Their own contact helps only if it answers to their own sensor alone, apart from the link. The type is still to be found; until then the smoke alarms read as one group and the monthly test keeps its long way.

**Leak tape of the heater's closed box (DEC-080):** it belongs to the water lock's tapes (FLOOR), as sheet E9 already lists it. It needs no line of its own.

## 4. Answers

- **Must the house wait for a person after every blackout?** Yes, it stays so. The water lock forgets without power whether a tape was wet, so it wakes up shut. One dead half or one dead 24 V supply leaves it in: both feed the bar. Only the loss of everything asks for the reset, and lines 931 and 932 let the panel say so.
- **Do the cold night alarm's wires wake at 80% every night on a post?** Yes, in every sleeping position on a post (lines 701, 702, 708, 710). The mark stays 80%; section 5 brings the number down.
- **`post_lock`** ("only half A hangs on the post at night"): falls away. Both halves stay on the post, shared as below.
- **Still open on the sheets:** contacts at the travel places and steps, the alarm box's own word on heat (`box_cool_1`), a tilt sensor, humidity outdoors.

## 5. A 30 A post, 14 and 10

The post carries 24 A for hours. Hot water, sockets, heating and most relays meet on half A in the evening, so it gets 14 A and half B 10. It is a setting on the inverters; the maker's least is 9.5 A (SOURCED).

SIMULATED, `electronics/power/post_hour.py`, three weather years, worn batteries, garden unit helps, good post:

| | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| Lowest level, half A, %: 12 and 12 | 63 | 50 | 54 | 67 | 66 |
| **14 and 10** | **65** | **66** | **68** | **80** | **77** |
| Lowest level, half B, %: 12 and 12 | 85 | 73 | 92 | 92 | 92 |
| **14 and 10** | **80** | **40** | **89** | **90** | **90** |
| Frost nights at or under 80%: 12 and 12 | 39 | 83 | 6 | 0 | 5 |
| **14 and 10** | **2** | **26** | **0** | **0** | **0** |
| The same on a weak post (108 V): 12 and 12 | 77 | 116 | 11 | 0 | 17 |
| **14 and 10** | **23** | **70** | **1** | **0** | **3** |

- **The price:** half B falls to 40% in Minneapolis' deepest cold, on days colder than 3 °C, when nobody stays aboard under today's rule. The frost nights in the table are counted as if people were aboard, for the time after the outdoor trays have passed their cold test. On a weak post half B goes down to 28%, and 8 kWh a year of lamp light and extra fresh air are lost there.
- **Single minutes on half B with 10 A:** hob 1.8 kW, hood and warm tray 0.3: 2.1 kW from an inverter good for 2.4. The post gives 1.2, the battery 0.9. In 23 minutes of cooking that is about 0.4 kWh, 4 points of a worn half; in an hour 10 points (CALCULATED). Climate counted the same by the minute: 30 minutes of hob until 19:30 hold with charging to 95%, 60 minutes fail on every night. So on cold nights: hob off by 19:30, half an hour at most, until charging to 100% is in.
- **Charging to 100% on cold afternoons: yes, by what the maker writes.** Its data sheet recommends 56.4 V, 3.525 V a cell; its control box calls a cell "charged" from 3.52 V and evens the cells out from 3.375 V. So a full charge is this battery's planned way (SOURCED: [data sheet](https://downloads.mgenergysystems.eu/api/v1/resources/232f487f-84dd-46da-ac12-a6ba2c848fde?inline=true), manual 1.2, tables 13 and 18). The one word against it is on storage: 50 to 70% ages it least. Both documents are silent on how long it may stand full, so: full only for a cold night, back to 95% otherwise.

### Keeping the 14 A away from a 15 A outlet

Such an outlet may carry 12 A for hours, by one inverter alone. **Chosen: a stop that asks nobody to remember.** 12 and 12 stay stored in the inverters. The program raises them to 14 and 10 only while two things agree: a person has told the panel "30 A" (a step the shore page already has), and half B's inverter gets power from the post. That second one needs the 30 A cord with its coding pin (lines 308 and 309). Every loss of the outlet's voltage takes the person's word back. So a move to another outlet always starts at 12, and a dead program leaves 12. The price: after a power cut at the site someone answers the panel again, and until then the night is as on the old setting.

- That the inverters take this limit over their data line, and return to the stored one when the line goes silent, is ASSUMED until the maker's manual is read and it is tried.
- On a 15 or 20 A outlet half B's inverter stays off by wire, because another cord lacks the coding pin. An adapter on the 30 A cord would fool the pin; the person's answer and the rule "no adapters" stand against that.

## 6. Asked of others

- **Control program:** the new names above; 14 and 10 only while the panel holds "30 A" and half B has power from the post, else 12 and 12; `zone_garden` counts as open with a dead program; the garden's draw limit at about 270 s; "house may go cold" only with `water_drained` and an empty tank; open TAPS with MAINV at a leak; `first_alarm` arrives as 19 yes/no inputs, so the program finds the first and "several" by itself. `pump` has no contact of its own on the sheets: the pump follows main valve, house valve and low-pressure guard. Shut `main_valve` where the program wants the pump to rest.
- **Climate:** `evening_cures.py` rewrites `walk()` as text and will stop at the new one. `walk()` now takes `share=` and `full=`, so the rewriting can go.
- **Plumbing, garden:** a place for the wind-up clock in the water bay, a third float at 24 L, a sensor line from the level unit's contact, a third contact at HV-106 and HV-107, a second thermostat beside TS-107 in the front corner, two-way switches at the drain knobs, the tank's DRAIN lever and the heater's lever.
- **Guides, once built:** "Water by hand: look for a leak first, then wind the clock, 15 minutes." And on the shore page: "Nobody sets amperes by hand. Tell the panel the outlet's number: 30, 20 or 15. The house takes 12 A on 15 and 20, and 14 plus 10 on 30."

## 7. Unproven

Everything here is on paper. Bench trials: valve and pump with a dead program, a jammed clock, the 14 and 10 A setting on a real post, every input with its wire pulled. The weight is an estimate: 200 m of thin wire, two input boxes, dial, clock, float and thermostat.
