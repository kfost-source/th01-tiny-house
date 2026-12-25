# Digital twin, first version

**Status: PROVISIONAL. Everything here is SIMULATED from ASSUMED inputs. Nothing is measured, and nothing here says the house is safe.** Run 25 December 2026 on main 1275b2c, controls 4b0e56b, water list 9877817. `sim/twin/`.

## Question and answer

**Does the house work as a whole, hour by hour, in the six stories of the brief (6.4) and in VT-10, VT-12 and VT-23?**

**Not yet. In the model, carbon dioxide stays within its limits in every story while there is power. Power, humidity, cooling and water do not hold.** Some failures only show when the parts run together.

| Story or test | Result | Main numbers, shorter gooseneck. The bumper-pull differs little |
|---|---|---|
| Plain weekday, Atlanta in April | **Misses humidity** | In the band 83% of the time, 95% asked. Battery half B 24% at lowest |
| Controller dies at 3 a.m. | **Holds from a well-filled battery, not in the cold from a low one** | Rooms keep 18 °C at -19 °C outside, and 27 °C in a hot Phoenix night, with everything dead |
| Coldest week, snow stays on the panels | **Fails after two days** | No power at all after 47 h. Then stale air (over 3,000 ppm after 50 h), tanks freezing after about 52 h |
| Six at dinner, wet evening | **Air good, humidity fails** | 1,395 ppm; 84% humidity at 22 °C outside, 73% from a full battery; 100% and wet walls at 6 °C outside |
| Heat wave, nobody home | **Fails** | 31 °C on day 4 with everything working, 35 °C when the room unit dies |
| 300 km and set-up in the dark | **Works, with cold rooms and a low battery** | 17 °C on arrival, 18 °C after 64 minutes. Half B at 14% next morning |
| VT-10, damp after showers and dinner | **Fails in warm rain. Passes in cold rain only from a full battery** | 94 minutes instead of 60 with the hood on; bumper-pull 131. With the shower fan alone 39 |
| VT-12, 14 days of water | **Fails** | 2.8 days in normal use. 10.9 days even on 12 L a day for both, no showers |
| VT-23, SYS-016, clear 15 °C day | **Passes in the model** | 24.5 °C against 26 °C at every heading, both trailers |
| VT-23, SYS-017, any heading | **Comfort passes if power never runs out. Lost cooling fails at every heading** | North instead of south costs 1.2 to 1.8 kWh/day with full crops. 38 °C in Phoenix with cooling lost at noon, 39 °C on a 50 °C day |

![Battery halves and rooms in three stories](../../sim/twin/twin.svg)

## What the joined simulation found

1. **The two battery halves empty very unevenly.** The room unit is on half A, the dryer, garden unit, hob and most lamps on half B. In spring B runs down while A is well filled; in heat A runs down while B stays above 72%. In the heat wave 7.5 kWh of sun a day is lost because half B is full. *What if they were one battery:* the weekday rises from 83% to 93% of the time in the humidity band, and the heat wave stays at 27 °C. The halves are apart for good safety reasons, so the answer is to move loads or panels, not to join them.
2. **When half B gets low, the dryer stops but half A's lamps go on.** The plants keep giving off water, and the rooms go to 75%. With power that never runs out the old floor plan stays in the band 97 to 100% of four test weeks (`compare.csv`).
3. **A hot battery box can stop the cooling.** Under the floor in Phoenix the box is above 45 °C most of the week, and reaches 52 °C. SAF-02 allows 45, but the control code stops charging only at 50. Then another 5.6 kWh of sun a day is refused, half A empties, and at night the room unit is switched off. **This hangs on one assumed number,** the 30 W the packs heat themselves: with 0 W the box peaks at 45 °C and the rooms at 29 °C; with 60 W at 57 °C, all power is gone after 67 h and the rooms reach 43 °C.
4. **Switching the room unit to half B by hand is no way out.** B loses its inverter after about three days and the rooms reach 37 °C. The control code also keeps watching half A for the unit's staged shedding and its warnings; it uses the switch's position only to block the hob.
5. **The diesel heater starts at 12 °C in normal running** (17 °C in the strict saver). SAF-22 asks for 18 °C on that heater. Below -25 °C the room unit stops, and the rooms fall to 12 °C before the heater starts, even with clear panels. It is a setting (`backup_start`).
6. **The hood makes a wet warm evening worse; the shower fan helps.** The hood draws in 95 L/s (ASSUMED) of air that is wetter than the rooms. Warm rain: 94 minutes with both fans, 93 with the hood only, 58 with neither, 39 with the shower fan only. In cold rain both help: 55% humidity at the peak, 77% without them.
7. **The pump runs the tank down to 6 L;** the agreed reserve is 12 L.
8. **A full waste tank shuts off all water.** With no showers and nobody emptying, that comes after 3.8 days, before the drinking tank is empty.

## Broken safety rules and requirements

| Rule | Where | How badly |
|---|---|---|
| SAF-22 warmth and frost | Coldest week, snow | 8 °C at lowest. Battery cells at -13 °C, tanks at 0 °C after 52 h |
| SAF-14 air at the bed | Coldest week, after 47 h without power | Over 3,000 ppm in the rooms after 50 h. People must have left before |
| SAF-21 heat | Heat wave; cooling lost at noon | Above 28 °C for 42 h, above 30 °C for 6 h. Cooling lost: 30 °C after 34 to 63 minutes, 38 °C at worst, 39 °C on a 50 °C day. The rule allows 35 °C. Its wet-bulb limit was not judged |
| SAF-02 battery temperature | Phoenix, every daytime run | up to 52 °C against 45 in the heat wave, 46 to 48 °C in single hot days |
| SAF-12 drinking water at 25 °C or less | Phoenix, every long run; just over in Atlanta in May | 29 °C; 34 °C when the room unit fails; 25.6 °C in Atlanta |
| Battery floor of 20% | Coldest week, heat wave, morning after the move | 5% (cut off) at worst. The 72 hours of SYS-003 itself were not run here |
| SYS-004 humidity | Most stories. Below 40% in Minneapolis, over 60% in Atlanta | see above |

Kept in all runs that had power: carbon dioxide at the bed at most 1,255 ppm, and 1,470 with half A cut off (1,500 allowed), hood and diesel heater never together, no charging of frozen cells, the 2,200 W of each inverter. In the 3 a.m. runs a message went out within 10 seconds when the climate or panel controller or everything died. The loss of the home server, or of the power, water, garden or travel controller, sent no message to people outside.

## Each story

**Weekday.** 27.7 kWh used a day, 25.9 of 26.6 kWh of sun taken. The plants got 84% of their planned light. Range over the variations: in the humidity band 28 to 93%. Worst without ground panels (10.9 kWh used, most lamps off, half A at 15%); aged battery 72%; plants that drink 30% less 93%.

**3 a.m.** 32 runs: nothing failing, each of six controllers, the server, all together, and all hanging, in three nights. From 80% at midnight the rooms at 7 a.m. are 18.0 °C (Minneapolis) and 27.0 °C (Phoenix) with everything dead, against 19.1 and 24.9 °C with everything alive. If the battery is as low as the day before left it, the dead controllers shed nothing, half A is cut off after 4.5 to 7 hours in Minneapolis, and the rooms fall to 13 °C by 7 a.m. The Phoenix night still holds 27 °C.

**Coldest week.** Minneapolis 28 January to 3 February 2023, mean -20 °C, lowest -33.5 °C. Our own rule forbids sleeping there below -20 °C without shore power; the run shows why.

| Case | Half cut off after | Lowest room | Diesel in 7 days |
|---|---|---|---|
| Snow stays | 28 h, all power 47 h | 8 °C | 10 L |
| Snow stays, battery aged to 80% | 22 h, all power 38 h | 8 °C | 9 L |
| Snow stays, Energy saver at once | 54 h, all power 63 h | 8 °C | 10 L |
| Panels cleared | never | 12 °C | 12 L; 16 L with a shell 15% leakier |
| Snow, 1,500 W from a post | never | 12 °C | 5 L |
| Nobody there, knob on Away | 44 h, all power 46 h | -9 °C once the 5 L are gone | 5 L |
| Denver, its coldest week | 44 h, all power 60 h | 8 °C | 6 L |

**Dinner.** Six people reach 1,395 ppm because both fans go to full by themselves; with the rear window open 1,010. Half B was near 40% when the guests came and fell to 21%, so the dryer stopped in the middle of the evening. Two people alone that evening: 83%.

**Heat wave.** Phoenix 15 to 21 July 2023, up to 47.5 °C. People away get the first message after 31 h, about 2 days before the rooms first pass 28 °C. With the battery aged to 80%, 35 °C; with ground panels put away, 35 °C.

**The move.** 150 km, 45 minutes of charging, 150 km. The READY lamp stayed lit all the way. In Phoenix the rooms are 34 °C on arrival. Half B is low because it was low before leaving and there is no sun until next morning. The 20 minutes of SYS-002 were not tested: the steps have fixed times here.

**VT-10** with the battery full at 17 h, so that it tests the air. From the battery as the day left it, the rooms did not come back under 60% that evening, in warm or in cold rain. "Rain" is damp air here; the weather file has no rain. That hood and shower fan catch 70% of the steam is ASSUMED.

**VT-12.** 184 usable litres at 64.5 L a day. With dirty water emptied: 4.5 days without showers, 10.9 days on 12 L a day for both. The garden takes up to 4 L a day once the dryer stops for lack of power; if it never dries, 12 L a day lasts 9.3 days. Quality: drinking water stayed at 25.0 to 25.1 °C at most in Atlanta, at the limit, and reached 36 °C in Phoenix once the cooling failed. Germs, salt and the ultraviolet lamp are **not** in the model.

**VT-23.** SYS-016 passes with windows open at 80 L/s, which is ASSUMED. It holds with dryer and lamps running and with the lamps off. Whole years use the house model with ideal controls and endless power: 18 to 27 °C in over 99.9% of hours at all headings in five cities, with full crops all year and with few crops in winter. Humidity is in the band 95% of the hours or more, except 94.97% in one case (Atlanta, few winter crops). Condensation (SYS-005) was not judged. The sun through the glass saves 4 to 9.5 kWh of heat a day in winter in Denver, Minneapolis and Seattle, but only 0.1 to 0.7 kWh of electricity, because waste heat of lamps and dryer would do most of it anyway. Needed in Phoenix: 32 kWh a day; the panels give 28 before losses.

## Method

Half-minute steps, 5 to 10 seconds around events. The real control code and its hard-wired layer (`software/control`, `sim/controls`) run a house with the heat and moisture model of `sim/moisture`, the loads of `electronics/power` and the shared numbers. The FMI standard of the brief is not used: every model is Python, so files between them would only add work. Inputs: `sim/twin/inputs.yaml`, `sim/twin/bodies/`; weather is NASA POWER for 2023 to 2025.

## Checks

| Check | Result |
|---|---|
| Hand sums | 13, all within 15%, `sim/twin/hand.csv`. **They prove less than that sounds.** The 3 a.m. and carbon dioxide lines use the twin's own settings, the move and VT-10 take figures from the run. For SYS-016 the hand sum gives 26.5 °C, over the limit, against 24.9 °C: it leaves out the heat that walls and furniture store. So that pass is not certain |
| Against the older house model, battery endless | `compare.csv`, old floor plan, four weeks. Electricity within 2% in Atlanta, Denver and Seattle, 10% lower in Phoenix, where the twin splits the cooling over two machines |
| Step size | Weekday 10, 30 and 60 s: the same 83%; water a day 61, 65 and 73 L because taps open for whole steps. Coldest week: half A off after 28 h in all |
| Energy balance of the battery | closes in every run. It checks the bookkeeping, not the physics |
| A measured case | **Not done.** The heat model was compared with EnergyPlus earlier (`sim/moisture/energyplus_check.csv`). That is another program, not a measurement |
| Separate reviewer | 9 points, all acted on. The largest: with the room unit on half B the first version went on cooling from a dead battery and hid 37 °C behind a harmless 27 °C. Also corrected: drying charged to the wrong half, heat from devices without power, hood and shower fan judged together. The main findings stood. The corrected version was tested and rerun, not reviewed again |
| Own errors found | The READY lamp first stayed dark all the way, from number types; two trailers got mixed in the yearly runs. Both fixed |

## Left out, and which way it errs

| Left out | Makes the result look |
|---|---|
| The diesel heater's own small battery, which lasts 16 to 30 h without charging. The twin lets it run for days | **too good** after the power is gone |
| The bed over the truck as a room of its own. Rooms are one zone | **too good** for the sleeper |
| Wind, rain, wet ground, frost on machines and glass | **too good** |
| Damp heat (wet-bulb) in SAF-21 | not judged, so **too good** |
| Defrosting and wear of the climate units | **too good** |
| Noise of real sensors, and people doing the wrong thing | **too good** |
| Ice in tanks takes long to form | too bad, by hours |
| People would leave, plug in or start the truck | too bad |
| Two fixed 1.25 kW heaters on shore power | too bad in the shore power run |
| Germs, smoke, gas, food | not judged |

Places of glass and size of both bodies are ASSUMED from the layout branch. The climate and battery files are still being corrected; a rerun picks them up.

## Next

| What | Who |
|---|---|
| Balance the two halves: move the dryer or lamps, or panels between them. Then rerun | electrical, with climate |
| Stop all garden lamps when the dryer stops | controls |
| Let the protection follow the room unit's switch | controls |
| Find out how much heat the packs make, then keep the box under 45 °C at 50 °C outside. Bring the code's 50 °C and SAF-02's 45 °C together | electrical, shell, controls |
| Diesel heater start at 16 to 18 °C when it is the main heat, and its fuel | climate, controls |
| Hood low or off when outdoor air is wetter than the rooms; keep the shower fan | controls, climate |
| VT-12: decide what 14 days means, since 200 L does not reach it in any run | water, requirements |
| Rerun with the chosen trailer and the corrected files | twin |
