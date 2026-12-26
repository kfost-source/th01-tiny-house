# Can the eight ground panels work on wet and dewy grass?

2026-12-25. For HZ-71, HZ-50, DEC-037. A desk study: nothing bought, built, tested or asked of a maker. Sums: [wet.md](../../electronics/ground-panels/wet.md), CALCULATED for the coldest morning, body 500 ohm, bare feet on wet topsoil. Builds on [loose-panels.md](loose-panels.md) and [ground-panel-safety.md](ground-panel-safety.md).

## Answer

**There is now a way on paper that stays under 30 V outdoors after any single failure looked at.** Each board carries two 24 V panels side by side and has its own lead to a small isolated converter in a box at the house. Nothing has to switch off in time.

- **What is new:** the converter that was missing. [Hoymiles HiFlow Pro HMS-500](https://www.hoymiles.com/uploadfile/1/202607/b4a49b26c0.pdf): starts at 22 V, works down to 16, isolated, follows the sun, makes 120 V, 1.8 kg, [$165](https://ussolarsupplier.com/products/hoymiles-hiflow-pro-lv-500w-120v-plug-in-wifi-microinverter-hms-500-1wm-lv).
- **Price of it:** about a third less power into the battery, 2.1 to 2.2 kW instead of 3.3. 16 kg more with the lightest panels, for which no US seller was found, 52 more with [Renogy 200 W](https://solarpowerpicks.com/solar-panels/reviews/renogy-200w-flexible-solar-panel/) ones, which are on sale. About $7,100 to 9,200 with panels, leads and backs (corrected; [is it worth it?](ground-panels-worth.md)).
- **Still to be solved:** nobody has shown this converter behind our Victron inverters, and it could harm the 48 V side when the battery drops out in full sun.
- **The rule stays: no ground panels connected outdoors** until electrical accepts it, both tests below are passed and a licensed electrician agrees. **Electrical accepts way 1 for a bench test only, not for connecting.**
- **30 V is the milder of two limits.** Under the stricter one, 15 V, way 1 fails too: next section.

## Which wet limit holds, 30 V or 15 V?

Both exist. The number 15 stands for two different things. All read as quotes in other papers, not in the standards.

| Rule | Direct current, wet | Alternating current, wet |
| --- | --- | --- |
| US wiring rules, "low-voltage contact limit", [Article 680, pools](https://pacodealliance.com/wp-content/uploads/2023/12/Article-680-Swimming-Pools-by-Mike-Holt.pdf) | **30 V if it is continuous; 12.4 V peak if it is chopped 10 to 200 times a second** | 15 V |
| International, [IEC 61140 and 60364-7-716](https://www.ieee802.org/3/ad_hoc/PDCC/public/2021/ES1_LPS_SELV_1_0821.pdf) | **15 V** ("in all others" than dry places) | still to be looked up |

**Neither is written for a panel lead on grass.** The pool rule is borrowed: it is the nearest US rule for wet skin.

**Does our 29 V stay smooth in every fault? Still to be shown.** The panel itself gives smooth direct current. The converter can chop it:

- A failed converter that starts, trips and starts again pulls the lead up and down. At 10 to 200 times a second the limit falls to 12.4 V.
- A converter that makes 120 V draws its power in 120 pulses a second. Good capacitors smooth that; worn ones let more through (general knowledge, no figure from the maker).
- With the converter pulled off or dead and open, the lead is smooth again, at the full 29 V.

**What way 1 becomes:**

| Reading | Way 1 |
| --- | --- |
| 30 V, smooth current shown on the bench, also with a converter failed on purpose | Passes with 0.8 V to spare; 30.7 V with the harsher temperature figure does not pass |
| 30 V, but the current is chopped after a failure | **Fails** |
| **15 V (stricter)** | **Fails, by a factor of two.** Panels for it would need half the voltage: double the amperes, about four times the copper for the same loss, and a converter that starts at about 11 V. None was looked for |

**My advice:** design to the stricter reading until a licensed electrician says in writing which one holds. **So way 1 may go on the bench, but on wet ground it is not a solution yet.** On dry ground a cut lead can still end up in wet grass the next morning, so the ban makes no exception for dry days.

## Four ways

DC is direct, AC alternating current. **AC is far worse:** a hand locks on from about 10 mA AC against 40 DC, and 100 mA AC for a second can stop a heart (AC figures from memory).

| | **1. Low voltage to the house** | 2. Converter under each board | 3. Today's string, watched, switched at the panel | 4. Portable power station outdoors |
| --- | --- | --- | --- | --- |
| How | two 24 V panels side by side, own lead, isolated converters in a box at the house | microinverter under the board, 120 V lead with earth-fault trip | two in a row, sensor, shutdown units | panels charge a separate battery; the house takes 120 V from it like from a post |
| Volts on the lead | **29 DC, joined to nothing** | 120 AC | 122 DC, minus joined to the house | 120 AC |
| One wire bared, touched on wet grass | **next to nothing** | 233 mA AC for up to 30 ms | up to 237 mA DC; cut at the house after 0.1 to 0.25 s, at the panel after up to 30 s | as 2 |
| Lead cut through | **45 mA DC** from one end, 58 with both held. Stays, painful, may lock a hand on | trips; then the other core still gives **186 mA AC for 1 to 2 s.** Live and neutral held: 240 mA AC, no device sees it. **Can kill** | 189 to 244 mA DC, stays. **Can kill** | as 2 |
| Cracked panel on wet grass | **45 mA DC, 58 at most** | 75 to 97 mA DC; with today's panels 94 to 122. No device sees it | up to 244 against the house | by its panels |
| A protection dead as well | isolation broken **and** a wire bared: up to 120 V AC, behind the same earth-fault trip as a socket | 120 V stays on a bared lead | 122 V stays | as 2 |
| Within SAF-09, 30 V after one fault | **yes, if the current stays smooth: 29.2 V;** 30.7 with the harsher temperature figure; not within 15 V | **no** | **no** | no |
| Amperes, lead weight, loss | 16 A in each of eight leads, 20 kg, 8% | 13 A in two leads, 8 kg, 2% | 21 A, 7 kg, as today | short |
| kW on the 120 V side / into the battery (today 3.05 / 3.28) | 2.3 / 2.1 | 3.0 / 2.8 | as today | less, two more conversions |
| kg against today | +16 (Sunman), +52 (Renogy) | -2 (folding), +18 (today's) | +3 to +10 | +60 to +90, ASSUMED |
| USD without panels | 2,200 to 4,300 | 2,000 to 3,800 | 700 to 1,500 | 3,000 and more, ASSUMED |
| Verdict | **choice to work out** | only if electrical and an electrician waive the 30 V in writing | out | out: weight, and a second battery that can burn |

**My first version chose way 2,** because it brings more power. The reviewer turned it round: after a trip a cut lead does not float, two trip devices in a row can fail for the same reason, and 120 V on wet grass kills where 29 V hurts.

**Between the two:** way 2 with two 24 V panels under each board. A crack then shows 29 V, 2.5 kW, but the 120 V lead stays.

## Way 1, what it needs

1. **Boards:** two panels of 24 V class side by side, **never in a row** (58 V). Plugs that fit only the house, not each other.
2. **Eight leads,** 15 m, two times 6 mm², double jacket. The converter's sheet is silent about long leads; another maker allows only 3 m. **To ask, with Kurt's yes.**
3. **Box at the house, 1 m up,** eight converters, plugs that cannot be touched live, a cover that switches off first. The 120 V stays in the box.
4. **An insulation tester on the panel side:** it finds a broken isolation or a bared wire before the start. What the converter joins to earth inside is still unknown, so "joined to nothing" must be measured.
5. **An earth-fault trip on the 120 V side** that also works with power flowing backwards. UL [asks for such devices](https://www.wisconsindr.org/library/presentations/PIPV%20Presentation%20Deck%209%20July%202026.pdf) and says old types may be damaged; **none with a part number was found.** Here it is the second line, in way 2 it would be the first.
6. **A cracked panel** is laid face down, covered and stays out. Look at each one before connecting.
7. **Hot restart:** the converter starts at 22 V. Above about 55 °C in the cells the panels give less. It starts in the cool morning and then runs down to 16 V; only a restart at noon may wait.

**More power later:** one converter for each panel, sixteen in all, would end the 16 A limit: about 2.8 kW instead of 2.4 for the Renogy panels, for $1,100 and 20 kg more (rough).

## Does it go with our Victron inverters?

True for ways 1 and 2 alike.

- **Size:** [Victron's rule](https://www.victronenergy.com/live/ac_coupling:start): solar power at most the inverter's VA, 3,000 for ours (confirms electrical's figure), and about 4.8 kWh of lithium for each 1.5 kW. Four boards on a half give 1.2 to 1.3 kW, half the planned battery is 13.5 kWh. Both fit. Never both groups on one half.
- **Battery drops out in full sun: the worst open point.** Four boards push 1.3 kW into a bus without a battery; in 20 ms it rises from 57 to about 76 V (CALCULATED, 20 mF ASSUMED). Planned stops must cut the converters first. For unplanned ones a fast voltage trip or a clamp is needed: still to be designed.
- **Full battery:** Victron slows such converters by raising the frequency, once a setting is loaded. Users report that Hoymiles units [shut off instead](https://community.victronenergy.com/t/will-hoymiles-microinverters-work-in-off-grid-mode-with-a-multiplus-ii/30828). So the controls drop them in steps before the battery is full.
- **On a hookup they are off,** or surplus flows into the campsite's post. Shore power may close only after contacts prove both converter contactors open; one welded contactor must not get past that.
- **Red switch, frost stop, missing earth wire or missing neutral-earth joint:** all open the same contactors, held closed by power. The red switch ends the 120 V; the leads keep 29 V in daylight, under SAF-09's 30.
- **The two inverters may be out of step.** Each group stays with its own half, own breaker, and the own/other switch opens the converters first. The panel needs a bus for shore and solar together, about 41 A.
- **They cannot wake a dead house.** The six roof panels can.

## What it would bring

**Newer days are in [ground-panels-worth.md](ground-panels-worth.md): four boards are the better buy.** The older ones: six roof panels alone leave 98 / 159 / 167 / 77 / 121 days a year with a need for a hookup, without a garden (Denver, Minneapolis, Seattle, Phoenix, Atlanta; the twin, by the coordinator). With eight of today's panels in any weather 28 / 92 / 74 / 0 / 6. **Way 1 lies between:** its 2.1 kW into the battery is 64% of today's 3.3. The twin must rerun it: 2.3 kW on the 120 V side, 0.93 into the battery, off on a hookup, in frost charging stops and in strong wind.

## Before anybody connects one

**Must be there first** (electrical and its reviewer, 2026-12-25):

- **"Stop charging" also opens the converters' contactors.** They charge past the solar controllers, so today's stop does not reach them.
- **An earth-fault device that works in both directions exists,** with a part number. None was found.
- **The bench has shown what the 120 V does when the inverter stops while the converters still feed.**
- **An insulation test before each start.** No good result, no start.
- **Fuses at the wet plugs,** about 27 A for each half (electrical's figure).
- **The wet limit is settled in writing** by a licensed electrician.

The two tests:

1. **Bench, about $900 for one MultiPlus-type test with one converter and two panels, if an inverter can be borrowed (ASSUMED):** battery full; battery cut off in full sun; load dropped; shore plugged and pulled; red switch; one contactor welded; **the inverter stopped while the converters feed; a converter failed on purpose, with a scope on the panel lead.** Pass: the lead stays smooth, no chopping between 10 and 200 times a second; 48 V side never above 60 V, nothing flows out of the inlet, no voltage on a pulled plug.
2. **Wet grass, a resistor of 500 ohm in place of a person:** wire bared, lead cut with a spade, panel cracked, isolation bridged. Pass: 30 V or less everywhere, and 2 mA or less with one bare wire. Repeat with 1,000, 2,000 and 10,000 ohm for the 120 V trip.
3. Electrical accepts it, then a licensed electrician.

**Next step I recommend:** electrical judges way 1 and the battery drop-out; the twin reruns the days. Only if both are good is a bench test worth Kurt's money.

## Still to be proven

Power behind long leads; the panel's volts (24 V panels' figures come from a review page and a sheet without temperature data); weight of boards and box; leakage of the converters; that any insurer, inspector or maker accepts it. All makers' papers were read as text through a tool, not the drawings.

**Checked:** one separate electrical review, 12 findings, worked in; it changed the choice from way 2 to way 1. The corrected version, and the section on 15 or 30 V, still need a second review.

Files: `electronics/ground-panels/wet.py`, `wet.yaml`, `wet.md`, `tests/test_ground_panels_wet.py`.
