# Plumbing of the shorter gooseneck: frost, scalding, germs

2026-12-25. Concept, on paper. Nothing bought, built, tested or put into CAD; nobody contacted.

**Question:** can every water pipe be laid so that it empties before it freezes, and no hot tap can burn anyone, without letting germs grow? (SAF-12, 18, 22, 34)

**Answer:**

- **Frost:** on paper, yes. Every drinking pipe falls to a drain and has air at its top (CALCULATED). About 0.5 L stays in pump, filter and mixers; **they may still crack.**
- **Heater drain:** the Truma frost valve, on the heater's cold side. Truma uses it that way on its own 10 L water heater. The ThermOmegaTech valve is not suitable here.
- **Scalding:** one central mixer at 43 °C and **two separate wired trips at 46 °C** keep the taps at 48 °C or less, also when the cold water goes away while one part is already dead (30 of 30 cases, 20 of them hard, CALCULATED). **SAF-18 is not met until tried with real parts:** probe within 1 second, relay and valve together within 2.
- **Germs:** the tank stays at 65 °C. Behind the mixer stands at most 1.3 L at 43 °C, flushed by itself after a day without use. A German rule allows 3 L; the American advice is stricter, and 43 °C is worse than 45 for this. **A water specialist must decide.**
- **Draining the drinking water takes one person about 8 minutes, tank and pump included and without power.** The minutes of hand work are ASSUMED. For **all** water aboard the service study counts about 38 minutes, so SAF-22 as written is not met. New wording [below](#the-10-minute-rule).
- **No sewage stands in any pipe any more:** every fixture drops straight into the tank below it.
- **Weight: about 7 kg more than the water study counted,** not less: 3.9 kg for pipes, valves and guards, 3.4 kg for tanks, stand and drains. Leaving out the locked-off shower loop would save 9.6 kg.

![All pipes](../../water/plumbing/plumbing.svg)

## What changes against the water study

| Before | Now | Why |
| --- | --- | --- |
| Pipes without heights | Each pipe has a height, length, bore and fall | Only then can one see whether it empties |
| One drain, one air inlet per section | One low point per section, **and an air inlet at every closed top, 12 in all** | Without one, up to 1.1 m of water hangs under a shut valve, as in a drinking straw |
| Air inlet on the pump's suction side | None there | The pump would suck air through it |
| Filter behind the quick valve | Before it | Its bowl then drains to the pump's drain, and unfiltered water has no way round the filter |
| Tap mixers at 43 °C behind one at 45 °C | One central mixer at 43 °C, lever taps, two wired trips. The shower keeps its own thermostat valve | All mixers share one cold pipe, so one loss of cold water defeats them all. The trips do the work; two mixers less save 1.8 kg |
| Kitchen to the toilet's tank, shower to the tank at the other end | Each to the tank right under it | No pipe under the floor, nothing stands in it, nothing freezes |
| Tank empties through a small frost valve | The same, and a 38 mm hand valve with a hose beside it | The frost valve alone needs about 49 minutes for 200 L (its bore is ASSUMED) |
| Pipe to the kitchen: open | Along the rear wall, not through the floor | The floor would be the lowest and coldest place |

## Heater drain

Need: 3.0 bar, 65 °C, opens without power, lets all 15 L out.

| Valve | Stands it | Opens | Empties the heater | Verdict |
| --- | --- | --- | --- | --- |
| **[Truma FrostControl](https://manualslib.es/manual/168111/Truma-Frostcontrol.html?page=10)**, €149 | Pump 2.8 bar; lets pressure go at 4.5 bar at most. Water temperature not stated, but it belongs to [Truma's heater](https://www.manualslib.com/manual/2181019/Truma-Combi-E.html?page=15), which heats to about 60 °C | About 3 °C in the air round it | **It stays open** until a person shuts it above 7 °C | **Chosen.** Must sit [on the cold side](https://manualslib.com/manual/1481167/Truma-Frostcontrol.html?page=12), with an air valve on the hot side |
| [ThermOmegaTech HAT/FP](http://thermomegatech.com/wp-content/uploads/2026/04/HATFP.pdf), $347 | 20.7 bar, 85 °C | 1.7 °C | **No.** Once water runs, it feels the water and shuts at 4.4 °C. The heater is still warmer than that about 3 days after the power fails (CALCULATED) | Out. "Some valves" have a drinking water certificate; the sheet does not say which |
| [Caleffi 108](https://www.caleffi.com/en-int/node/13847) | 5 bar, 90 °C | 3 °C, shuts at 4 °C | **No,** it drips | Out |

**Is 1.7 °C early enough?** Only if no pipe of that section is more than 1.7 K colder than the valve. With 3 °C the room is 3 K. The rear wall pipe to the kitchen can easily be colder than a valve in the middle of the house, so 1.7 is too tight. Freezing solid takes time, though: a bare 9 mm pipe needs about 9 hours in air of -2 °C and 3.6 hours at -5 °C (CALCULATED). **Rule for the house:** the kitchen pipe is foamed on the wall side only, open to the room, and may never be more than 2 K colder than valves DV-102 and DV-105. To be measured in the cold test.

**Open with the Truma valve:** the maker names only its own heaters; 65 °C is 5 K more than its heater needs to stand; flow, weight and an American drinking water listing were not found. It must sit in the heated room, or it may open by itself.

## Seven ways against scalding

Tank 65 °C, 6 L/min. **When the cold water fails no mixer is counted on,** because makers promise to shut only under conditions this house does not always meet. "Passes" means 49 °C or less at the tap.

| Way | Single events passed | Highest | Germs | Verdict |
| --- | --- | --- | --- | --- |
| 1. One mixer per tap, 49 °C | 0 of 5 | 65 °C | Hot pipes stay hot | Out |
| 2. One mixer per tap, 43 °C | 2 of 5 | 65 °C | The same | Out |
| 3. And a self-shutting limiter | 2 of 5 | 65 °C, then a trickle | The same | Out |
| 4. Two mixers in a row, 45 and 43 °C | 4 of 7 | 65 °C | 1.3 L at 45 °C | Better, not enough |
| **5. One central mixer at 43 °C and two wired trips** | **12 of 12** | **47 °C** | 1.3 L at 43 °C, flushed daily | **Chosen, provisional** |
| 6. Tank at 46 °C, one hour at 60 °C each night | 6 of 6 | 46 °C | **15 L all day where germs grow** | Best against scalding, weakest against germs, and the night valve can hide a fault. No hot water for 7 to 9 hours a night |
| 7. Heat kept in a closed store at 48 °C, drinking water warmed only on its way to the tap | 4 of 4 | 46 °C | No stored hot drinking water at all | **Best idea on paper,** saves about 0.4 kWh a day and needs no heater drain. But no product found, 7.7 kW through a small exchanger that must also survive frost, and 1.4 to 1.5 showers in a row. Worth its own study |

**Why two trips.** The cold water goes away at every power cut, leak alarm, empty tank or pump stop. That is ordinary, not a fault. So way 5 was tried in **every such state with every single dead part**, with pipes warm or cooled to 20 °C, at 6 and 10 L/min, and with probes that read 1 K too low. All 30 cases stay at 48 °C or less; in 10 of them the cold water is there and nothing much is asked.

- **Trip A:** its probe cuts the hot valve XV-105 and the house valve XV-102 at 46 °C. Nothing pushes any more.
- **Trip B:** its own probe of another type, own relay, own fuse and another make of controller and valve cut a second hot valve, XV-106, at the end of a 5 m coil of 1/2 in pipe. It holds the hot water whoever pushes. The probes sit 0.3 m and 0.6 m behind the mixer, where hot and cold have mixed.
- **A limiter of 10 L/min** sits before them, because shower and kitchen together could draw about 13.
- Both work by wire, without the home server or the house controller; the limit controllers themselves are small electronics. A power cut or broken probe shuts them. While the house valve is shut, the hot valves get no power either.
- **Limits for the parts:** probe 1 second (time constant), **relay and valve together 2 seconds.** Then at most 0.78 L slips past, and there are 0.84 L before the nearest tap. At 2.5 seconds, or with a probe of 1.5 seconds, it fails. One maker's page for the hot valve gives 0.1 to 0.2 s; for the house valve and the relays no figure was found.
- **Six pairs of dead parts still scald at 65 °C,** and so do two leaking check valves in a row. So hidden faults must be found. The two probes are compared all the time (2 K apart for 10 s trips both). Once a week the purge into the drain shuts each valve in turn, and the flow meter or probe must show it. Once a month a resistor in place of each probe plays 47 °C and the closing time is measured. Once a year real warm water does it. A proposal for controls, not written.
- **Reset after a trip,** all taps shut, hot valves held shut by the trips. (1) Knob DV-107 open, first button opens the house valve, the person holds the cold by-pass HV-102: cold water pushes the coil out **under the house** until the flow meter has counted 2 L and both probes read under 40 °C. (2) Knob shut, second button opens XV-106 and the purge valves alone for 1.5 L: the main behind it runs cold too. (3) Only then XV-105. The mixer cannot do this rinse: with no hot water it shuts its cold side. Only cold water runs in the by-pass, so it cannot scald.
- **Filling after a drain:** heater off, its hand vent open until water comes. Then coil and main through the by-pass, each tap until no air has come for 10 seconds; a button lets the pump run 4 minutes past its low-pressure guard. Only then the hot valves.
- **Nuisance:** the mixer may run 2 K over its setting, 45 °C, only 1 K under the trip. A cold mixer may also pass hot water for a moment at the first draw. False trips are likely until it is tuned on a bench.
- **Two separate check valves,** each with a test port, before the heater, and one more in the central mixer's cold feed.
- **Cut-out at 80 °C, reset by hand.** The [heater's own](https://manuals.online/isotemp/water-heater/slim-square-601631q000003/user-manual/1qlf9) opens at 95 °C and its thermostat is fixed at 75 °C (read for the 16 L model); the mixers stand 85. So our own probes switch it at 65 °C.
- **Mixers in summer:** Caleffi allows cold water up to 29 °C. A warm tank must not go above that; SAF-12 already asks for 25.
- **Shower valve:** still no American type (ASSE 1016) found with a stated pressure as low as ours. The Rada fits by its numbers, with a British approval only.

## Germs in the dead ends

| Place | Water | What renews it |
| --- | --- | --- |
| Hot main, central mixer to taps | 0.9 L to basin and shower, 1.3 L to the kitchen | Use. After 24 h without it QV-1 and QV-3 run about 1.5 L each into the drains, through open air |
| Shower valve | 0.05 L | The same flush runs through it |
| Cold pipe to the kitchen | 0.2 L | Use, or QV-2 |
| Cold pipe to the bath | 0.7 L | Toilet cup and garden feed hang at its end and draw every day |
| Basin, main pipe to tap | 0.9 m each, under the 1 m of SAF-12; the spout is 0.35 m more | Use only |
| Pressure tanks AC-101 and AC-102 | about 1.6 and 1.2 L | **Open:** a type that water flows through was not found |
| Last piece to spout and shower head | 0.35 to 0.95 m | Use only; the shower riser stays open to the air |

- The German rule [W 551](https://www.weilheim-schongau.de/media/5621/09-arbeitsblatt-w-551.pdf), 5.5.2, allows 3 L between a central mixer and the farthest tap. That is the source for this layout.
- The [CDC](https://www.cdc.gov/control-legionella/php/toolkit/potable-water-systems-module.html) wants mixers as close to the taps as possible and circulating hot water at 49 °C or more, and names 25 to 45 °C as the range germs like best. **Our 43 °C pipe lies inside that range.** It is a compromise between two dangers.
- No bypass for a 60 °C flush is drawn: it would be a way for scalding water.
- Under 55 °C in the tank the hot valves stay shut (SAF-12).
- A house left alone for three days is drained, not flushed.

## Draining the drinking water, one person, no power needed

| Step | Hands, min (ASSUMED) |
| --- | --- |
| 1. Send everyone 2 m away from the outlets under the house: **up to 65 °C.** Heater and water breakers off; every spring valve shuts by itself | 0.5 |
| 2. Water bay: lever of the tank valve HV-101, then four knobs half a turn | 0.75 |
| 3. Heater bay: knobs DV-103 and DV-107 | 0.5 |
| 4. Open kitchen, basin and shower, leave them open | 0.75 |
| 5. Hand levers of the three purge valves | 0.5 |
| 6. Toilet: flush until cup and pressure tank are empty, block the flap open | 1.5 |
| 7. Shower pan: bail out, wipe dry | 1 |
| 8. Water bay: undo two couplings and the filter bowl, carry pump and cartridge to the truck | 1 |
| 9. From the side, with a lamp: all outlets have run and stopped. Hang up the EMPTY tag | 1 |
| **Done** | **7.5** |

| Runs out alone, CALCULATED | Litres | Minutes |
| --- | --- | --- |
| Drinking tank through HV-101 and 2.5 m of 38 mm hose | 200 | 2.0 |
| Heater and its vessel | 17 | 3.9 |
| Pump, filter bowl, pressure tank | 2.3 | 0.6 |
| Cold pipes / hot main / coil / suction | 1.2 / 0.7 / 0.7 / 0.2 | 0.2 or less each |

- **Likely range 6 to 12 minutes.** If the hands need a third longer than assumed, the 10 minutes are missed. A trial with a stopwatch decides.
- **Two places, not one lever:** the heater stands at the front wall, tank and pump on the sun side. One common drain would be a long, low pipe in the coldest place.
- **No hot water can reach the taps in step 4:** both hot valves are shut without power.
- **The heater's time hangs on an assumed 8 mm bore** of the frost valve. With 6 mm it takes 7 minutes; the whole job then takes about 10.
- **The tank needs a small sump at its valve.** With the house 1° out of level several litres stay in it otherwise.
- **Without any person** the frost valves empty the same pipes, the tank in about 49 minutes. The heater's 17 L may then still be hot enough to scald, with nobody warned: its outlet needs a guard under the house, and the alarm sounds at 5 °C, before it opens.
- **Frost with the power still on:** three wired sensors, one in each bay and one on the kitchen pipe's coldest place, cut heater, pump and main valve at 5 °C. **They stay off until a person resets them with all drain knobs shut.** Otherwise the pump would start again into open drains.
- **Blowing out** is only for storage, in a warm house: the frost valves cannot be shut below about 7 °C.
- **Relief valves:** 4 bar on the heater's cold side, 99 °C and pressure on its top. Both drop through open air into a funnel in the heater bay and on into the front tank, so no end lies in the frost. At most 1.2 L of water an hour boils off at 750 W, so any 1/2 in valve is large enough (CALCULATED). A stuck pump switch gives 4.14 bar and makes the 4 bar valve drip where one sees it.
- **Outlets:** SAF-22 wants them 2 m from steps and exits. Their places are not set. Whether a 0.2 m hose ices shut in deep cold needs a trial.
- Afterwards the pipes must be disinfected before anyone drinks (SAF-12). No method is chosen yet.

### What can still crack after draining

| Part | Water left, L (ASSUMED) | What protects it | If it cracks |
| --- | --- | --- | --- |
| Pump | 0.10 | **Two quick couplings and a plug: out in a minute, into the truck.** Nobody there: it stays and may crack | Pump head, about $150 |
| Wet filter | 0.25 | Out with its bowl in the same minute. Else the ice has room | Change the cartridge |
| Two lever taps and shower valve | 0.08 | Taps and purge valves open; a little stays at their check valves | Shower valve about £770 |
| Central mixer and the nipple to the hot valve | 0.03 | Little water in brass; not shown | About $122 |
| Lamp and flow meter | 0.02 | Stand upright, drain through | Lamp window |
| Two check valves | 0.01 | Little water; not shown | About $95 |

Not looked at here: toilet, garden pumps, dosing machine, grey and waste valves, trough of the climate units. **SAF-22's "no cracks at -20 °C" is not shown.** No place in the house stays warm for 24 hours without heat, so a "warm core" does not help. Every part above needs a leak test before the first use after frost.

## Kitchen drain and the garden tray

The first drawing sent the sink 3.9 m under the floor into the toilet's tank. Sewage would have stood in that pipe. By the layout's plan the floor is 140 mm thick and the tanks hang right below it, so **no pipe under the floor can enter a tank from above.** That ruled out the shower's old pipe as well.

| Way | Standing water | If something fails | Weight against the first drawing (ASSUMED) |
| --- | --- | --- | --- |
| Lift pump under the sink | None in the long pipe if it drains back | Pump dead: no sink. Its check valve leaks: sewage under the sink | about +2.5 kg |
| Same pipe, more fall | Yes, above half full: only 60 mm of fall can be won | Blocks and freezes | 0 |
| Sink 150 mm higher | Yes: the tank's height decides, not the sink's | The same | 0 |
| Own small tank for the kitchen | None | One more tank to empty | about +4 kg |
| **Each fixture into the tank right under it** | **None** | Tank full: level stop shuts the tap | about -4 kg of pipe, +5 kg for the larger, divided tanks |

**Chosen:** the tank behind the wheels, until now for shower water, lies right under kitchen, dosing machine and garden. The tank in front lies right under toilet, shower and basin.

| Tank | Takes | Holds to its 90% stop, L | Lasts, days |
| --- | --- | --- | --- |
| Front, toilet chamber | Toilet only | 33 | 2.8 at 12 L/day, 4.1 at the likely 8 |
| Front, grey side | Shower, basin, flushes of the hot main | 86 | 2.7 |
| Rear | Kitchen, dosing machine, old plant water, tray | 71 | 3.4 |

- **Full walls part toilet and shower water,** each side with its own dump valve, vent and level stop. If a wall cracks, sewage could reach the shower pan. The dry trap and the 90% stop stand between; the walls must be welded in and tested with water on one side.
- **A wall runs lengthwise near the middle** (y 1,000), for the day somebody drives off with a full tank: the sway study asks for it. On the grey side it has two 40 mm holes, so that side still empties as one. Whether the holes spoil its effect is for the sway study.
- **Empty before driving, a reading to trust:** the departure check believes "empty" only when three things agree: pressure at the lowest point, a sensor strip outside the wall, and the count of litres that went in since the dump valve last stood open for 3 minutes. A dirty or dead sensor then reads "not empty", never the other way.
- **The garden tray has its own line** into the rear tank: hand valve, dry trap, backwater valve. The worst that could come up is kitchen water, not sewage. Its rim must be 50 mm, not 35 (sway study).
- **Changes for others:** front tank 670 x 1,450 instead of 620 x 1,200 mm, rear tank 675 instead of 900 mm long. Rinse water of the dosing machine now goes to the rear tank, and its level stop with it: one full emptying of 33 L fits only below 38 L.

## Bars, straps and drains

![Bars, straps and drains](../../water/plumbing/supports.svg)

Every tank is taken **full**, although it travels empty: somebody will forget. Loads from SAF-06: 3 g up and down, 0.8 g braking, 0.5 g sideways, more than the 0.4 g stop asked for. Aluminium up to 160 MPa.

| | Full, kg | Held by | Worst stress or load (CALCULATED) | Weight, kg |
| --- | --- | --- | --- | --- |
| Front tank | 136 | 5 aluminium angles 40 x 40 x 3 below it, hung at both ends; corner stops | Bars 54 MPa; the tank's 5 mm floor 2.8 MPa at rest, 8.5 at 3 g | 4.2 |
| Rear tank | 80 | 4 of them | 40 MPa; 4 mm floor 3.7 and 11.1 MPa | 3.5 |
| Drinking tank | 219 | Stand of 50 x 50 x 3 angle, 3 [webbing straps](https://uline.com/Product/Detail/H-5565/Cargo-Control/LiftAll-Endless-Cam-Buckle-Style-Tie-Downs-1-x-15-1000-lb-Capacity) of 1.3 kN, end and side stops | Bars 72 MPa, straps 54%, floor 4.0 MPa at rest | 7.2 |
| Garden tanks | 180 | 4 webbing straps, floor rings, stops | Straps 33% | 1.7 |
| Vessels, feed tank, flush cup | | Clips and one strap | | 0.8 |
| **All of these** | | | | **17.4, was 15** |
| **Drains, traps, vents** | | [Pipe by its sheet](https://www.westlakepipe.com/sites/default/files/PL-LC-001-US-EN-0522.1_D1785-D2665.pdf), vents in thin 32 mm pipe | | **6.9, was 11** |
| **Dirty tanks** and a second dump valve | | 17.2 and 9.5 kg, by wall area | | **27.5, was 22.4** |
| **Together** | | | | **+3.4** |

- **So the saving hoped for here is not there.** The drains give 4 kg, but tanks held properly and a longer, divided front tank take 7.5. Straps and drains alone: 1.7 kg less.
- Flat steel straps were tried first and dropped: to carry a flat tank they must sag, and 10 mm of sag pulls with about 5 kN on the frame.
- Foam round the dirty tanks is in layout's "heated covers", not here.
- **Not checked:** bolts, hangers and the frame they hang on, thousands of bumps, water swinging, a crash. Drawn for the road, not for an accident.

## The 10-minute rule

SAF-22 asks one person to drain **all** water in 10 minutes. The service study counts about 38 minutes, with a sewer needed for the dirty tanks. The rule itself lets waste, grey and garden water stay if the tanks survive freezing solid, or stay above 0 °C for 24 hours without heat. So I calculated that (`water/plumbing/freeze.py`). Dirty tanks start at 2 °C, the least their heaters hold; indoors starts at 18 °C.

| Hours to 0 °C, then ice after 24 h | -20 °C outside | -37 °C outside |
| --- | --- | --- |
| Front tank, full / half / nearly empty, 30 mm foam | 6 / 3 / 1 h; 8 / 18 / 100% | 3 / 2 / 0.3 h; 17 / 36 / 100% |
| Rear tank, the same | 4 / 2 / 0.4 h; 12 / 26 / 100% | 2 / 1 / 0.2 h; 24 / 50 / 100% |
| Garden 155 L, bare tanks | 18 h; 8% | 13 h; 27% |
| **Garden 155 L, 30 mm foam and lids** | **over 24 h** | **over 24 h** |
| Garden 25 L, bare / foam and lids | 8 / 16 h; 100 / 15% | 5 / 11 h; 100 / 40% |

- **Dirty tanks cannot stay above 0 °C for 24 hours,** also not with 60 mm of foam. Holding both at 2 °C takes about 170 W at -37 °C. **So they must survive freezing solid.** Stopped at 90% they have room for all their ice, 2% to spare; at the old 95% stop they would not. Whether ice that closes at the top first still cracks them, only a freezer shows. The dump valves and their stubs are the weakest part.
- **Garden:** with 30 mm of foam and lids the full tanks stay above 0 °C for 24 hours. **The room falls below 0 °C after 3 to 5 hours, and the plants would die long before their water freezes.** About 1.5 kg (ASSUMED), not in the sums above. Pumped low for a move, they do not last 24 hours.
- **Not covered:** dosing machine, pumps and lines of the garden loops, wind, wet foam. The house's own heat store (1.2 MJ/K) is ASSUMED.

**Proposed wording, not applied.** Only the 10 minutes change; the rest of SAF-22 stays:

> One person, without power, drains **all drinking water, the heater and the flush water included,** in 10 minutes or less, and after that nothing cracks in 24 hours, at -37 °C outside and under the floor and -20 °C indoors, toilet valve, flush pump and cup included. Waste, grey, garden and dosing machine water may stay aboard: those tanks, with their valves and pumps, survive freezing solid, shown full to the stop, half full and nearly empty, or stay above 0 °C for 24 hours without burner and house power.

**What the owner gives up:** "all water in 10 minutes" becomes "all drinking water". Getting everything out stays a job of about 38 minutes at a sewer, to be done before the house is left alone in frost. And the plants are lost in either case if all heat fails for a night.

## The garden's water for a move

Kurt decided on 2026-12-25: storage tanks pumped down to 25 L, roots stay wet, pumps keep running. Agreed with the garden work, by hand sums, not reviewed.

- **Usually nothing has to be pumped.** If feeding stops three days before the move, the plants drink the tanks down from about 93 to 25 L by themselves.
- **For a sudden move:** each loop's own pump lifts its water through a hose into the kitchen sink, one loop after the other, hose rinsed between, so that no disease passes. The shelf pump gives 12 L/min, the other two 3: **about 70 L take roughly 15 to 20 minutes** (CALCULATED from the garden's figures; the split is ASSUMED). The rear tank holds 71 L, so it is done at a sewer with its dump valve open, otherwise kitchen water could come up at the lowest opening. No new pipes. An earlier idea, draining by gravity, needs 0.7 m of new pipe under the floor and was dropped.
- **How low:** about 12 L in the shelf loop, 8 in the vine loop, 5 in the root loop. A float stops each pump there.
- **Pump inlets:** a well of 150 x 150 mm with small holes at its foot round each inlet. At 0.4 g the water's surface tips 22° and would leave the inlet dry; 1.5 L last the shelf pump about 8 seconds, a full stop from 55 mph about 6. Perforated plates that lift out against sloshing; no foam, slime lives in it. To be tried on a tilting table.
- **On the road** overflow pipes need plugs, or a hard stop throws water into them.
- **Back in:** 70 L at 5 L/min take about 14 minutes, plus plant food.

## What can travel empty

| Item | Empty on the road | Counted empty already? | New saving |
| --- | --- | --- | --- |
| Drinking tank | 200 kg | 170 of it | **30 kg** |
| Water left in pipes and low points | about 4.5 of 5 kg, after blowing out | no | **about 4 kg** |
| Garden tanks | down to 25 L | yes | 0 |
| Toilet cup, flush tank, feed tank | 31 kg | not stated, please check | 0 to 31 kg |
| Heater, vessels, dirty tanks | 260 kg | yes | 0 |

- The weight plan "mild" already has the drinking water filled on arrival, so the 30 kg may be in it. **Do not count them twice.**
- The 12 L of sealed reserve water ride in the truck's cab (SAF-43).
- **Not water, but heavy:** the shower loop is locked off until its germ tests pass. Leaving it out saves 9.6 kg, and it can be added later. **That is the largest saving left in the water system.** An American type of shower valve could save about 1.4 kg more, if a plumber finds one for our low pressure.

## Parts

[parts.csv](../../water/plumbing/parts.csv) has each valve with link, price and limits. **24.9 kg, against about 21 kg for the same things in the water study.** Prices found: $3,444, €1,062 and £770, together roughly $5,700 at guessed exchange rates, without main valve, vessels, pipe, straps and shipping. Several kinds of valve show no American drinking water certificate.

**A doubt to clear first:** the house valve XV-102 needs 0.55 bar "operating pressure". If that means a loss across the valve, the taps would go weak.

## What does not fit or is not settled

1. **Tanks:** the front tank grows by 250 x 50 mm, the rear one shrinks by 225. Layout, trailer and sway must agree, also on where the bars hang. The toilet's outlet at x 300, y 1,227 is ASSUMED.
2. **Room behind the shower.** The pipes need 35 to 40 mm at the front wall and the sun wall. The shower then has 800 by 806 mm inside: exactly the least the brief allows, less wall thickness.
3. **The garden tank by the wall** (x 1,610 to 1,970) stands in the way: a notch of about 60 by 200 mm costs 4 L.
4. **Under the dosing machine** there are 175 mm of height, and the wheel cover takes the wall side of it.
5. Holes through the stair wall, two bay walls and the dosing machine's side walls.

## For a specialist

| Who | Question |
| --- | --- |
| Water hygiene | Is 1.3 L at 43 °C with a daily flush acceptable next to a tank at 65 °C, or should the pipe be hotter and the scald risk solved otherwise? |
| Water hygiene | How are pipes and tank disinfected after a drain without chlorine? |
| Water hygiene | Is way 7, no stored hot drinking water, better? |
| Plumber | May a Caleffi 521 (ASSE 1070) be the central mixer? Which shower valve is accepted at 1 bar? |
| Plumber | May the Truma valve be used on another maker's heater, and where does the relief water go? |
| Plumber | May lever taps hang on one central mixer? Shower water and toilet water in one tank with a wall between? Vents and dry traps in a house that moves |

## Method and checks

- `water/plumbing/plumbing.yaml` holds every pipe. `empties.py` cuts the pipes at each valve as it stands without power, then looks for a missing drain, a sag, a fall under 2.5% and water that hangs under a closed end more than 0.3 m high or 1 m of pipe long (both ASSUMED, for the bench). **Tests in `tests/test_plumbing.py`;** taking away any one drain or air inlet is caught.
- **Pressure:** one tap at a time gives 5.3 L/min hot in the kitchen, 5.7 in the shower and 4.2 in the basin before its limiter; wanted are 4, 5 and 2. The water study's pump curve; hand formulas, not EPANET.
- **Bore:** water hangs in tubes under 5.1 mm (CALCULATED); ours are 8.9 or more.
- **Slope:** 2.5% leaves 0.8% with the house 1° out of level.

**Not covered:** surface dirt, scale, hammer, noise, flow through real mixers when draining, freezing trials, the plumbing codes and NFPA 1192 (UNREAD).

**First tests, on a board:** (1) central mixer, both probes, valves, limiter and coil: shut the cold ten times, also with one trip dead and the pipe cold, fast thermometer at the tap. (2) Fill, cut the power, let it cool to 2 °C, weigh what stays. (3) Freeze the rest to -20 °C and look for cracks.

**Reviews.** Three by separate reviewers. The first found 15 points, seven serious: scalding with one dead part, drain steps that needed power, the tank's drain time, frost with the power on, missing relief valves. The second looked at those changes, 12 points: a reset that did not rinse, two taps at once, probes that read low, guards that started again by themselves. The third looked at the tanks, frost and straps, 10 points: the toilet dropping into the shower's side, tanks starting too warm, a stand with nothing sideways, a weight saving that was not there. The serious ones are changed above; **the last changes were tested, not reviewed again.** Still open: vessels, outlet places, how fast house valve and relays are, frame bolts.

**Files:** `water/plumbing/`, `tests/test_plumbing.py`, [DEC-041](../../decisions/DEC-041.md).
