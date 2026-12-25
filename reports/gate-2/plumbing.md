# Plumbing of the shorter gooseneck: frost, scalding, germs

2026-12-25. Concept, on paper. Nothing bought, built, tested or put into CAD; nobody contacted.

**Question:** can every water pipe be laid so that it empties before it freezes, and no hot tap can burn anyone, without letting germs grow? (SAF-12, 18, 22, 34)

**Answer:**

- **Frost:** on paper, yes. Every drinking pipe falls to a drain and has air at its top (CALCULATED). About 0.5 L stays in pump, filter and mixers; **they may still crack.**
- **Heater drain:** the Truma frost valve, on the heater's cold side. Truma uses it that way on its own 10 L water heater. The ThermOmegaTech valve is not suitable here.
- **Scalding:** two mixers in a row and **two separate wired trips** keep the taps at 48 °C, also when the cold water goes away while one part is already dead (30 of 30 cases, CALCULATED). **SAF-18 is not met until tried with real parts.**
- **Germs:** the tank stays at 65 °C. Behind the central mixer stands at most 1.1 L at 45 °C, flushed by itself after a day without use. A German rule allows 3 L; the American advice is stricter. **A water specialist must decide.**
- **Draining the drinking water takes one person about 8 minutes, tank included and without power.** The minutes of hand work are ASSUMED, nobody has tried it. SAF-22 allows 10 minutes for **all** water; with grey and waste tanks it is about 19, so that rule is not met.
- **Two drains for used water are not solved:** kitchen sink and garden tray (see the end).

![All pipes](../../water/plumbing/plumbing.svg)

## What changes against the water study

| Before | Now | Why |
| --- | --- | --- |
| Pipes without heights | Each pipe has a height, length, bore and fall | Only then can one see whether it empties |
| One drain, one air inlet per section | One low point per section, **and an air inlet at every closed top, 12 in all** | Without one, up to 1.1 m of water hangs under a shut valve, as in a drinking straw |
| Air inlet on the pump's suction side | None there | The pump would suck air through it |
| Filter behind the quick valve | Before it | Its bowl then drains to the pump's drain, and unfiltered water has no way round the filter |
| Tap mixers at 43 °C, one at 45 °C | The same, and two wired trips | Both mixers share one cold pipe, so one loss of cold water defeats both |
| Tank empties through a small frost valve | The same, and a 25 mm hand valve beside it | The frost valve alone needs about 49 minutes for 200 L (its bore is ASSUMED) |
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
| 4. Two mixers in a row, 45 and 43 °C | 4 of 7 | 65 °C | 1.1 L at 45 °C | Better, not enough |
| **5. The same with two wired trips** | **12 of 12** | **48 °C** | 1.1 L at 45 °C, flushed daily | **Chosen, provisional** |
| 6. Tank at 46 °C, one hour at 60 °C each night | 6 of 6 | 46 °C | **15 L all day where germs grow** | Best against scalding, weakest against germs, and the night valve can hide a fault. No hot water for 7 to 9 hours a night |
| 7. Heat kept in a closed store at 48 °C, drinking water warmed only on its way to the tap | 4 of 4 | 46 °C | No stored hot drinking water at all | **Best idea on paper,** saves about 0.4 kWh a day and needs no heater drain. But no product found, 7.7 kW through a small exchanger that must also survive frost, and 1.4 to 1.5 showers in a row. Worth its own study |

**Why two trips.** The cold water goes away at every power cut, leak alarm, empty tank or pump stop. That is ordinary, not a fault. So way 5 was tried in **every such state with every single dead part**, with pipes warm or cooled to 20 °C, at 6 and 9 L/min: 30 of 30 cases stay at 48 °C or less. A first version with one trip failed this test; the reviewer found it.

- **Trip A:** a probe behind the central mixer cuts the hot valve XV-105 and the house valve XV-102 at 48 °C. Nothing pushes any more.
- **Trip B:** its own probe and relay cut a second hot valve, XV-106, at the end of a 4 m coil of 1/2 in pipe. It holds the hot water whoever pushes.
- Both work by wire, without software. A power cut or broken probe shuts them. While the house valve is shut, the hot valves get no power either.
- **It holds only if the probes answer within 1 second** (time constant). Then at most 0.65 L slips past and there are 0.74 L before the nearest tap. At 1.5 seconds it fails. Relay and valve, 0.5 s each, are ASSUMED.
- **Six pairs of dead parts still scald at 65 °C,** always one from each trip. So hidden faults must be found: the two probes are compared all the time (2 K apart for 10 s trips both), and once a week the purge into the drain shuts each valve in turn and the flow meter or probe must show it. No hands under water. This test is a proposal for controls, not written.
- **Reset after a trip:** taps shut. The button first runs the purge valves with the hot valves still shut, until both probes read under 40 °C. Only then may the hot valves open.
- **Nuisance:** a mixer may run 2 K over its setting, 47 °C, only 1 K under the trip. False trips are likely until it is tuned on a bench.
- **Two separate check valves,** each with a test port, before the heater, and one more in the central mixer's cold feed. If both in a row leak, no mixer helps.
- **Cut-out at 80 °C, reset by hand.** The [heater's own](https://manuals.online/isotemp/water-heater/slim-square-601631q000003/user-manual/1qlf9) opens at 95 °C and its thermostat is fixed at 75 °C (read for the 16 L model); the mixers stand 85. So our own probes switch it at 65 °C.
- **Mixers in summer:** Caleffi allows cold water up to 29 °C. A warm tank must not go above that; SAF-12 already asks for 25.
- **Shower valve:** still no American type (ASSE 1016) found with a stated pressure as low as ours. The Rada fits by its numbers, with a British approval only.

## Germs in the dead ends

| Place | Water | What renews it |
| --- | --- | --- |
| Hot main, central mixer to taps | 0.7 L to basin and shower, 1.1 L to the kitchen | Use. After 24 h without it QV-1, QV-3 and QV-4 run about 1.5, 1 and 1 L into the drains, through open air |
| Three tap mixers | 0.05 L each | The same flush runs through them |
| Cold pipe to the kitchen | 0.2 L | Use, or QV-2 |
| Cold pipe to the bath | 0.7 L | Toilet cup and garden feed hang at its end and draw every day |
| Basin, main pipe to spout | hot 1.3 m, over the 1 m of SAF-12 | QV-4 flushes 1.0 m of it; the last 0.35 m only use |
| Pressure tanks AC-101 and AC-102 | about 1.6 and 2 L | **Open:** a type that water flows through was not found |
| Last piece to spout and shower head | 0.35 to 0.95 m | Use only; the shower riser stays open to the air |

- The German rule [W 551](https://www.weilheim-schongau.de/media/5621/09-arbeitsblatt-w-551.pdf), 5.5.2, allows 3 L between a central mixer and the farthest tap. That is the source for this layout.
- The [CDC](https://www.cdc.gov/control-legionella/php/toolkit/potable-water-systems-module.html) wants mixers as close to the taps as possible and circulating hot water at 49 °C or more, and names 25 to 45 °C as the range germs like best. **Our 45 °C pipe is at the edge of that range.** It is a compromise between two dangers.
- No bypass for a 60 °C flush is drawn: it would be a way for scalding water. If the specialist wants one, all three taps need shut valves first.
- Under 55 °C in the tank the hot valves stay shut (SAF-12).
- A house left alone for three days is drained, not flushed.

## Draining it, one person, no power needed

| Step | Hands, min (ASSUMED) |
| --- | --- |
| 1. Send everyone 2 m away from the outlets under the house: **up to 65 °C.** Heater and water breakers off; every spring valve shuts by itself | 0.5 |
| 2. Water bay: lever of the tank valve HV-101, then four knobs half a turn | 0.75 |
| 3. Heater bay: knobs DV-103 and DV-107 | 0.5 |
| 4. Open kitchen, basin and shower, leave them open | 0.75 |
| 5. Hand levers of the four purge valves | 0.75 |
| 6. Toilet: flush until cup and pressure tank are empty, block the flap open | 1.5 |
| 7. Shower pan: bail out, wipe dry | 1 |
| 8. From the side, with a lamp: all outlets have run and stopped. Hang up the EMPTY tag | 1 |
| **Done** | **8.2 with waiting** |

| Runs out alone, CALCULATED | Litres | Minutes |
| --- | --- | --- |
| Drinking tank through HV-101 | 200 | 5.9 |
| Heater and its vessel | 17 | 3.9 |
| Pump, filter bowl, pressure tank | 2.3 | 0.6 |
| Cold pipes / hot main / coil / suction | 1.2 / 0.7 / 0.5 / 0.2 | 0.2 or less each |

- **Likely range 7 to 12 minutes.** If the hands need half as long again as assumed, the 10 minutes are missed. A trial with a stopwatch decides, not this sum. The service study (`reports/gate-4/service-access.md`, branch gate4/service-access) counts 19 minutes: 10 of them for the grey and waste tanks at a sewer. Without those it has 9, for nearly the same steps; it also counts feed tank and garden tanks. **So the drinking water fits in 10 minutes on paper, all water does not.**
- **Two places, seven knobs and levers, not one:** the heater stands at the front wall, its pipes at the other end from the tank. One common drain at the far end would need a longer, lower pipe under the floor, the coldest place. A cable that turns all knobs of one bay together would save perhaps half a minute.
- **No hot water can reach the taps in step 4,** because both hot valves are shut without power. Hot water is used up at the sink only before step 1, never after.
- **The heater time hangs on an assumed 8 mm bore** of the frost valve. With 6 mm it takes 7 minutes, and the job about 10.
- **Without any person** the frost valves empty everything, the tank in about 49 minutes. Pump, wet filter and mixers keep about 0.5 L.
- **Blowing out is no part of this:** the Truma valves cannot be shut below about 7 °C, so the air would leave through them. It is for travel or storage, in a warm house. The place of the port is not drawn.
- **Frost with the power still on:** a wired thermostat in each bay cuts heater, pump and main valve at 5 °C, before the frost valves open at 3. Otherwise the pump would empty the tank and the heater could run dry. Low pressure and low level cut them too, each with its own relay.
- **Outlets:** SAF-22 wants them 2 m from steps and exits. Their places are not set; layout and trailer must do it. Whether a 0.2 m hose ices shut in deep cold needs a trial.
- **"In one action" is not met.** Garden loops, dosing machine, feed, grey and waste tanks are not in this time and may not go on the ground.
- Afterwards the pipes must be disinfected before anyone drinks (SAF-12). No method is chosen yet.

### What can still crack after draining

| Part | Water left, L (ASSUMED) | What protects it | If it cracks |
| --- | --- | --- | --- |
| Pump | 0.10 | Nothing but warmth. Carry it in, or blow it out in a warm house | Pump head, about $150 |
| Wet filter | 0.25 | The bowl is empty, so ice has room | Change the cartridge; it is due anyway |
| Three tap mixers and shower valve | 0.10 | Taps and purge valves open; a little stays between their check valves | About $122 each, shower valve about £770 |
| Central mixer and the nipple to the hot valve | 0.03 | Little water in brass; not shown | About $122 |
| Lamp and flow meter | 0.02 | Stand upright, drain through | Lamp window |
| Two check valves | 0.01 | Little water; not shown | About $95 |

Not looked at here: toilet, garden pumps, dosing machine, grey and waste valves, trough of the climate units. **SAF-22's "no cracks at -20 °C" is not shown.** Every part above needs a leak test before the first use after frost.

## What can travel empty

| Item | Empty on the road | Counted empty already? | New saving |
| --- | --- | --- | --- |
| Drinking tank | 200 kg | 170 of it | **30 kg** |
| Water left in pipes and low points | about 4.5 of 5 kg, after blowing out | no | **about 4 kg** |
| Garden tanks and loops | 156 kg | 131 of it | **up to 25 kg, garden must say** what keeps roots alive |
| Heater, vessels, filter bowl, pipes | 22 kg | yes | 0 |
| Toilet cup and flush tank | 6 kg | not stated, please check | 0 to 6 kg |
| Feed tank for caught water | 25 kg | not stated, please check | 0 to 25 kg |
| Grey and waste tank | 240 kg | yes | 0 |

- **34 kg can be claimed, 59 with the garden's 25.** The first 30 L are back three minutes after arrival at 10 L/min; the whole tank takes 20.
- The 12 L of sealed reserve water ride in the truck's cab (SAF-43) and count there.
- **Not water, but heavy:** the shower loop is locked off until its germ tests pass. Leaving it out saves 9.6 kg, and it can be added later.
- Water sits low. Taking it away lifts the centre of gravity a little and moves load on the hitch; the trailer work must look at it.

## Parts

[parts.csv](../../water/plumbing/parts.csv) has each valve with link, price and limits. **About 26.7 kg, against about 21 kg for the same things in the water study: at most 5.7 kg more.** Prices found: $3,859, €1,062 and £770, together roughly $6,100 at guessed exchange rates, without main valve, vessels, pipe and shipping. Several kinds of valve show no American drinking water certificate.

**A doubt to clear first:** the house valve XV-102 needs 0.55 bar "operating pressure". If that means a loss across the valve, the taps would go weak.

## What does not fit or is not settled

1. **The kitchen drain is not accepted.** It must run 3.9 m under the floor to the toilet's waste tank, past the battery box. With a 2% fall it enters 90 mm below the tank's top, and loses nearly all its fall when the house stands 1° out of level. **Sewage would stand in it, in the frost.** I recommend a small lift pump under the sink, entering the tank from above. Layout, trailer and plumber.
   **The garden tray must not join it:** sewage could reach the food plants. It needs its own line with a backwater valve.
2. **Room behind the shower.** The pipes need 35 to 40 mm at the front wall and the sun wall. The shower then has 800 by 806 mm inside: exactly the least the brief allows, less wall thickness.
3. **The garden tank by the wall** (x 1,610 to 1,970) stands in the way: a notch of about 60 by 200 mm costs 4 L.
4. **Under the dosing machine** there are 175 mm of height, and the wheel cover takes the wall side of it.
5. Holes through the stair wall, two bay walls and the dosing machine's side walls.

## For a specialist

| Who | Question |
| --- | --- |
| Water hygiene | Is 1.1 L at 45 °C with a daily flush acceptable next to a tank at 65 °C, or should the pipe be hotter and the scald risk solved otherwise? |
| Water hygiene | How are pipes and tank disinfected after a drain without chlorine? |
| Water hygiene | Is way 7, no stored hot drinking water, better? |
| Plumber | May a Caleffi 521 (ASSE 1070) be the central mixer? Which shower valve is accepted at 1 bar? |
| Plumber | May the Truma valve be used on another maker's heater, and where does the relief water go? |
| Plumber | Kitchen drain, vents and traps in a house that moves |

## Method and checks

- `water/plumbing/plumbing.yaml` holds every pipe. `empties.py` cuts the pipes at each valve as it stands without power, then looks for a missing drain, a sag, a fall under 2.5% and water that hangs under a closed end more than 0.3 m high or 1 m of pipe long (both ASSUMED, for the bench). **37 tests;** taking away any one drain or air inlet is caught.
- **Pressure:** one tap at a time gives 5.5 L/min hot in the kitchen, 6.0 in the shower and 4.3 in the basin before its limiter; wanted are 4, 5 and 2. The water study's pump curve; hand formulas, not EPANET.
- **Bore:** water hangs in tubes under 5.1 mm (CALCULATED); ours are 8.9 or more.
- **Slope:** 2.5% leaves 0.8% with the house 1° out of level.

**Not covered:** surface dirt, scale, hammer, noise, flow through real mixers when draining, freezing trials, the plumbing codes and NFPA 1192 (UNREAD).

**First tests, on a board:** (1) central mixer, probe, valve and coil: shut the cold ten times, also with one trip dead and the pipe cold, fast thermometer at the tap. (2) Fill, cut the power, let it cool to 2 °C, weigh what stays. (3) Freeze the rest to -20 °C and look for cracks.

**Review.** A separate reviewer found 15 points, seven serious: scalding with one dead part, drain steps that needed power, the tank's drain time, frost with the power on, missing relief valves, a probe too slow for cold pipes. All seven are changed above; the changes were tested by the author's own model and **not reviewed again.** Still open from the review: vessels, outlet places, blow-out port, both used-water drains.

**Files:** `water/plumbing/`, `tests/test_plumbing.py`, [DEC-041](../../decisions/DEC-041.md).
