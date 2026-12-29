# Plumbing of the shorter gooseneck: frost, scalding, germs

> **Floor plan 5 changed this:** drinking tank 165 L, new places. [Plumbing in floor plan 5](plumbing-plan-5.md) counts where the two differ.
>
> **Since 2026-12-29 (SAF-46): the dosing machine's water and the garden's loop water are forbidden in every drain of the house.** Lines below that pour them into the rear tank describe the older way; [the new one](../gate-3/garden-water-out.md) leads straight outdoors.

2026-12-25. Concept, on paper. Nothing bought, built, tested or put into CAD; nobody contacted.

**Question:** can every water pipe be laid so that it empties before it freezes, and no hot tap can burn anyone, without letting germs grow? (SAF-12, 18, 22, 34)

**Answer:**

- **Frost:** on paper, yes. Every drinking pipe falls to a drain and has air at its top (CALCULATED). About 0.5 L stays in pump, filter and mixers; **they may still crack.**
- **Heater drain:** the Truma frost valve, on the heater's cold side. Truma uses it that way on its own 10 L water heater. The ThermOmegaTech valve is not suitable here.
- **Scalding:** one central mixer at 43 °C and **two separate wired trips at 46 °C** keep the taps under 49 °C, also when the cold water goes away while one part is already dead (45 of 45 cases, 30 of them hard, highest 48.5, CALCULATED). **SAF-18 is unmet until tried with real parts:** probe within 1 second, relay and valve together within 2.
- **Germs:** the tank stays at 65 °C. Behind the mixer stands at most 1.8 L at 43 °C, flushed by itself after a day without use. A German rule allows 3 L; the American advice is stricter, and 43 °C is worse than 45 for this. **A water specialist must decide.**
- **Draining the drinking water takes one person about 8 minutes, tank and pump included and without power.** The minutes of hand work are ASSUMED. For **all** water aboard the service study counts about 38 minutes, so SAF-22 as written is unmet. New wording [below](#the-10-minute-rule).
- **No sewage stands in any pipe any more:** every fixture drains into the tank below it. Four of the seven drains first run up to 0.8 m above the floor, none under it.
- **Weight: about 33 kg more than the water study counted** (13 of them stronger tank straps and feet, more inner walls and steeper floors, 2026-12-25), and about 24 kg more once the shower that reuses its water is left out: 8.2 kg for pipes, valves and guards, 24.9 kg for tanks, trays and drains, less 9.6 for that shower, plus 0.6 to prepare for it. An earlier version said 7 and minus 2; **the fourth review showed that its tank stand did not fit over the wheel cover and that the tank floors were not carried.**

![All pipes](../../water/plumbing/plumbing.svg)

## What changes against the water study

| Before | Now | Why |
| --- | --- | --- |
| Pipes without heights | Each pipe has a height, length, bore and fall | Only then can one see whether it empties |
| One drain, one air inlet per section | One low point per section, two for the pipes that climb over the glass door, **and an air inlet at every closed top, 14 in all** | Without one, up to 1.1 m of water hangs under a shut valve, as in a drinking straw |
| Air inlet on the pump's suction side | None there | The pump would suck air through it |
| Filter behind the quick valve | Before it | Its bowl then drains to the pump's drain, and unfiltered water has no way round the filter |
| Tap mixers at 43 °C behind one at 45 °C | One central mixer at 43 °C, lever taps, two wired trips. The shower keeps its own thermostat valve | All mixers share one cold pipe, so one loss of cold water defeats them all. The trips do the work; two mixers less save 1.8 kg |
| Kitchen to the toilet's tank, shower to the tank at the other end | Each to the tank right under it | No pipe under the floor, nothing stands in it, nothing freezes |
| Tank empties through a small frost valve | The same, and a 38 mm hand valve with a hose beside it | The frost valve alone needs about 48 minutes for 200 L (its bore is ASSUMED) |
| Pipe to the kitchen: open | **Over the rear glass door,** not through the floor ([why](#new-floor-plan-2026-12-25)) | The floor would be the lowest and coldest place, and a pipe on it would lie across a way out |

## New floor plan, 2026-12-25

Checked against layout's second version (`gate2/interior-short`, af72790, review still due). Three things did not fit any more:

| What | Why | Now |
| --- | --- | --- |
| Kitchen pipes on the rear wall | A glass door down to the floor stands there, and it is a way out | They climb behind the dosing machine, cross over the door at 2.09 m and come down in the corner. **Two more frost drains (DV-108, 109) and two more air inlets.** 1.78 L behind the central mixer instead of 1.52, of 3 allowed; the kitchen still gets 5.1 L/min hot. About 1.4 kg and $480 more (weights and the drain's price from the parts list, rest ASSUMED) |
| Rear dirty tank, y 820 to 1,723 | Dosing machine and garden tray stand at y under 620. Their drains would lie across the floor before the glass door, up to 70 mm high: something to fall over on a way out | **Tank wider to the sun side: x 3,760 to 4,435, y 500 to 1,723.** Then the kitchen drains straight down and the other two run hidden under the dosing machine |
| Water heater's box, 550 mm wide | Only 508 mm under the stairs | 50 mm of wool on the two long sides, 75 elsewhere: 680 x 500 x 330. Costs 0.02 kWh a day and saves 0.5 kg (CALCULATED) |

- **Rear tank, since DEC-055 at x 3,775 to 4,435 with four inner walls: 61 L, 2.9 days** ([under the floor](under-the-floor.md)). Before: 65 L to the stop, 3.1 days; the drinking water lasts 2.8. Two walls at y 860 and 1,290 made three parts of 322, 426 and 395 mm. They are uneven so that their water does not swing in step. In layout's box as it stands, without walls, water would swing 0.4 to 0.6 times a second when the tank is half full to full, close to the house's own 0.5 (CALCULATED); in these parts 0.8 to 1.3. An almost empty tank swings slowly in any case, but then holds little.
- **For layout:** 40 mm for the two riser pipes with foam between the machine's side wall and the rear wall (30 are drawn); the same in the corner beside the door, clear of the hole for the refrigerant pipes at y 1,520 to 1,600; the caught-water tank over the heater 50 mm higher; front tank 25 mm deeper than drawn, to z -370; the rear tank's box as above.
- **Floor holes that differ from the plan:** kitchen drain x 4,340 y 1,635 (drawn at 4,430 / 1,720, on the tank's edge); one hole for the garden tray at 4,190 / 590 (still to be drawn); the drawn battery cable hole at 3,820 / 1,530 opens onto the rear tank.
- **Open: two new frost drains empty under the sink, beside the glass door.** SAF-22 wants outlets 2 m from steps and exits, so each needs a hose under the floor, past the rear tank, to a safe point.
- **Does the pipe over the door drain and stay warm?** On paper it falls both ways from its air inlet, 2.9%, each side to its own drain, and the test now fails if that slope is lost (CALCULATED). The air inlets stand at y under 620, behind the shelves, where there is room for them, with a drip edge. The pipes run on the room side of the door's frame, never behind the leaf's edge, open to the room, with the third frost sensor at that spot. How cold it gets there is still to be shown; the cold test must measure it.
- **For the garden:** the tray's outlet at its rear end, about x 3,560, y 600.
- **Battery notches: SUPERSEDED by the [floor battery](under-the-floor.md), kept as a record.**  x 4,133 to 4,823 in both long sides, taken as 400 mm deep from the outer wall and from 445 mm under the floor to 550 above it, plus 41 mm of fire wall.** That is y under about 304 and over about 1,842 inside (hand sum from `sim/battery-box/units_on_board.py`, df263a9, side walls of 137 mm). What of the plumbing is there:

| Part | In the way? | Change |
| --- | --- | --- |
| Rear dirty tank, y 500 to 1,723 | No. About 120 mm to the kitchen side's notch, 200 to the other | None |
| **Kitchen sink's trap and pipe, x 4,456, y 1,866** | **Yes** | Trap above 591 mm or in front of y 1,842; only about 256 mm of cupboard depth is left low down |
| **Frost drains DV-108, 109 with their linked handle, purge valve QV-1, tap valves** | **Yes, if they stay at the back of the cupboard** | In front of y 1,842 |
| Kitchen pipes, low run and riser behind the dosing machine | Only if they run at y under 304 | Keep them at y 310 to 600 |
| Garden tray's drain, y 590 to 600 | No | None |
| **Rear tank's outlet hose** | **Yes, to either side** | Dump connection at the rear edge beside the glass door, or ahead of the notch behind the wheels; still to be drawn. It must not lie on the way out |
| **Hoses of DV-108, 109** (OLD: see [plan 5](plumbing-plan-5.md)) | **Yes, to either side** | Under the middle of the house toward the axles, 1.7 m falling 2.5%, so the water ends 2 m from the glass door and never beside a battery. Freezing shut is still to be shown |
| Drinking tank, front tank, heater, garden tanks | No | None |

  **Also:** the notch's roof stands under sink and pipes, so it must be watertight and needs its own leak sensor. The floor hole of the kitchen drain (x 4,340, y 1,635) is about 200 mm from the notch and must be sealed gas-tight, or battery gas comes in there. No relief valve or frost drain may end near a battery.
- **Review of this change:** one separate reviewer, 10 points. The worst: the check had become too easy and passed a missing valve or a level pipe; corrected, with tests that fail on both. These corrections still need a second review.
- **Still to be checked:** whether a cross beam of the frame lies where the rear tank grows.

- **Water zones:** none that shut by themselves any more. One house valve, XV-102, shuts all taps; each tap has its hand stop. The four and five zone valves of the earlier water design are gone (M-21).
- **The used-water sum counts the dosing machine's rinse water,** 4.2 L a day into the rear tank (M-12). Since DEC-057 a person carries it there in a small can. **A cleaning day brings up to 45 L of the tank's 61: empty the tank before it.**
- **Kitchen pipes make way for that can** (x 4,250 to 4,590, y 50 to 530): behind the wheel cover they run along the sun wall at y under 50, one above the other, middles at z 120 and 155 with 9 mm of foam, then along the rear wall back to their riser. 0.55 m longer each; they still empty with 2.5% of fall, 1.78 L behind the mixer, of 3 allowed (CALCULATED). **Tight: 34 mm of pipe and foam in 45.** Still to be drawn with the machine's platform.

## Heater drain

Need: 3.0 bar, 65 °C, opens without power, lets all 15 L out.

| Valve | Stands it | Opens | Empties the heater | Verdict |
| --- | --- | --- | --- | --- |
| **[Truma FrostControl](https://manualslib.es/manual/168111/Truma-Frostcontrol.html?page=10)**, €149 | Pump 2.8 bar; lets pressure go at 4.5 bar at most. Water temperature unstated, but it belongs to [Truma's heater](https://www.manualslib.com/manual/2181019/Truma-Combi-E.html?page=15), which heats to about 60 °C | About 3 °C in the air round it | **It stays open** until a person shuts it above 7 °C | **Chosen.** Must sit [on the cold side](https://manualslib.com/manual/1481167/Truma-Frostcontrol.html?page=12), with an air valve on the hot side |
| [ThermOmegaTech HAT/FP](http://thermomegatech.com/wp-content/uploads/2026/04/HATFP.pdf), $347 | 20.7 bar, 85 °C | 1.7 °C | **No.** Once water runs, it feels the water and shuts at 4.4 °C. The heater is still warmer than that about 3 days after the power fails (CALCULATED) | Out. "Some valves" have a drinking water certificate; the sheet does not say which |
| [Caleffi 108](https://www.caleffi.com/en-int/node/13847) | 5 bar, 90 °C | 3 °C, shuts at 4 °C | **No,** it drips | Out |

**Is 1.7 °C early enough?** Only if no pipe of that section is more than 1.7 K colder than the valve. With 3 °C the room is 3 K. The kitchen pipe over the glass door can easily be colder than a valve in the middle of the house, so 1.7 is too tight. Freezing solid takes time, though: a bare 9 mm pipe needs about 9 hours in air of -2 °C and 3.6 hours at -5 °C (CALCULATED). **Rule for the house:** the kitchen pipe is foamed on the wall side only, open to the room, on the room side of the door's frame and never inside it, and may never be more than 2 K colder than valves DV-102, 105, 108 and 109. To be measured in the cold test.

**Open with the Truma valve:** the maker names only its own heaters; 65 °C is 5 K more than its heater needs to stand; flow, weight and an American drinking water listing are still to be found. It must sit in the heated room, or it may open by itself.

## Seven ways against scalding

Tank 65 °C, 6 L/min. **When the cold water fails no mixer is counted on,** because makers promise to shut only under conditions this house does not always meet. "Passes" means 49 °C or less at the tap.

| Way | Single events passed | Highest | Germs | Verdict |
| --- | --- | --- | --- | --- |
| 1. One mixer per tap, 49 °C | 0 of 5 | 65 °C | Hot pipes stay hot | Out |
| 2. One mixer per tap, 43 °C | 2 of 5 | 65 °C | The same | Out |
| 3. And a self-shutting limiter | 2 of 5 | 65 °C, then a trickle | The same | Out |
| 4. Two mixers in a row, 45 and 43 °C | 4 of 7 | 65 °C | 1.5 L at 45 °C | Better, not enough |
| **5. One central mixer at 43 °C and two wired trips** | **17 of 17** | **47 °C** | 1.8 L at 43 °C, flushed after a day without use | **Chosen, provisional** |
| 6. Tank at 46 °C, one hour at 60 °C each night | 6 of 6 | 46 °C | **15 L all day where germs grow** | Best against scalding, weakest against germs, and the night valve can hide a fault. No hot water for 7 to 9 hours a night |
| 7. Heat kept in a closed store at 48 °C, drinking water warmed only on its way to the tap | 4 of 4 | 46 °C | No stored hot drinking water at all | **Best idea on paper,** saves about 0.4 kWh a day and needs no heater drain. But no product found, 7.7 kW through a small exchanger that must also survive frost, and 1.4 to 1.5 showers in a row. Worth its own study |

**Why two trips.** The cold water goes away at every power cut, leak alarm, empty tank or pump stop. That is ordinary, not a fault. So way 5 was tried in **every such state with every single dead part**, with pipes warm or cooled to 20 °C, at 6 and 10 L/min, and with probes that read 1 K too low. All 42 cases stay at 48 °C or less; in 14 of them the cold water is there and nothing much is asked.

- **Trip A:** its probe cuts the hot valve XV-105 and the house valve XV-102 at 46 °C. Nothing pushes any more.
- **Trip B:** its own probe of another type, own relay, own fuse and another make of controller and valve cut a second hot valve, XV-106, at the end of a 7.2 m coil of 1/2 in pipe. It holds the hot water whoever pushes. The probes sit 0.3 m and 0.6 m behind the mixer, where hot and cold have mixed.
- **A limiter of 10 L/min** sits before them, because shower and kitchen together could draw about 13. **It may fail too:** with the earlier 5.5 m coil that alone gave 51 °C (found by the fifth review), so the coil grew to 7.2 m. Once a month the flow meter checks the limiter with both taps open.
- Both work by wire, without the home server or the house controller; the limit controllers themselves are small electronics. A power cut or broken probe shuts them. While the house valve is shut, the hot valves get no power either.
- **Limits for the parts:** probe 1 second (time constant), **relay and valve together 2 seconds.** Then at most 0.78 L slips past at 10 L/min, about 1.0 at 13, and there are 1.04 L before the nearest tap. At 2.5 seconds, or with a probe of 1.5 seconds, it fails. One maker's page for the hot valve gives 0.1 to 0.2 s; for the house valve and the relays no figure was found.
- **Hot water running backwards to a cold tap.** When the cold water is gone, the heater's vessel could push up to 2 L out of the hot main through the by-pass or the mixer's cold port, past no probe at all. So the by-pass branches off behind check valve CV-102 and has a check of its own, CV-103; two or three parts must fail together. The hot valves also shut as soon as the pressure drops. Once a month: cold taps open, house valve shut, by-pass held; nothing may run.
- **Seven pairs of dead parts still scald at 65 °C,** and so do two leaking check valves in a row. So hidden faults must be found. The two probes are compared all the time (2 K apart for 10 s trips both). Once a week the purge into the drain shuts each valve in turn, and the flow meter or probe must show it. Once a month a resistor in place of each probe plays 47 °C and the closing time is measured. Once a year real warm water does it. A proposal for controls, not written.
- **Reset after a trip,** all taps shut. **First send everyone 2 m away from the outlets under the house:** up to 0.6 L at 65 °C comes out.
  1. Knob DV-107 open. First button: house valve on, toilet and garden valves locked shut, so that the meter counts only this water. Hold the cold by-pass HV-102 until 2 L have run and **three** probes read under 40 °C: the two trips and one more at the end of the coil.
  2. Knob still open: let the by-pass go for 10 seconds, XV-105 without power. If any probe rises, XV-105 leaks or sticks open, and the reset is refused.
  3. Hold the by-pass again, shut the knob, by-pass **still held**. The second button works only when steps 1 and 2 are done, by wire. It opens XV-106 and the purge valves for 1.5 L: the main behind runs cold too.
  4. By-pass let go. Only then XV-105 can open. A switch on knob DV-107 keeps both hot valves without power while it is not shut, also after a power cut halfway. After any power cut the reset starts again at step 1.
  The mixer cannot do this rinse: with no hot water it shuts its cold side. Only cold water runs in the by-pass as long as its two checks hold.
- **Filling after a drain:** heater off, its hand vent open until water comes. Then coil and main through the by-pass, each tap until no air has come for 10 seconds; a button lets the pump run 4 minutes past its low-pressure guard. Only then the hot valves.
- **Nuisance:** the mixer may run 2 K over its setting, 45 °C, only 1 K under the trip. A cold mixer may also pass hot water for a moment at the first draw. False trips are likely until it is tuned on a bench.
- **Two separate check valves,** each with a test port, before the heater, and one more in the central mixer's cold feed.
- **Cut-out at 80 °C, reset by hand.** The [heater's own](https://manuals.online/isotemp/water-heater/slim-square-601631q000003/user-manual/1qlf9) opens at 95 °C and its thermostat is fixed at 75 °C (read for the 16 L model); the mixers stand 85. So our own probes switch it at 65 °C.
- **Mixers in summer:** Caleffi allows cold water up to 29 °C. A warm tank must not go above that; SAF-12 already asks for 25.
- **Shower valve:** still no American type (ASSE 1016) found with a stated pressure as low as ours. The Rada fits by its numbers, with a British approval only.

## Germs in the dead ends

| Place | Water | What renews it |
| --- | --- | --- |
| Hot main, central mixer to taps | 1.1 to 1.2 L to shower and basin, 1.8 L to the kitchen | Use. After 24 h without it QV-1 runs 2.0 L and QV-3 1.7 L into the drains, through open air |
| Shower valve | 0.05 L | The same flush runs through it |
| Cold pipe to the kitchen | 0.45 L | Use, or QV-2, 0.6 L each time |
| Cold pipe to the bath | 0.7 L | Toilet cup and garden feed hang at its end and draw every day |
| Basin, main pipe to tap | 0.9 m each, under the 1 m of SAF-12; the spout is 0.35 m more | Use only |
| Pressure tanks AC-101 and AC-102 | about 1.6 and 2.0 L | **Found, a candidate:** [Reflex Refix DD, 8 L](https://completepumpsupplies.co.uk/reflex-8-litre-flow-through-potable-expansion-vessel), 70 °C, 2.7 kg, £140 each. Water passes through it by its T-piece. 206 mm across and 335 high, larger than the 5 L drawn. The heater's one then sits **in** the cold feed, not on a side pipe. Still to be shown: US listing, whether it empties, how much really passes |
| Last piece to spout and shower head | 0.35 to 0.95 m | Use only; the shower riser stays open to the air |

- The German rule [W 551](https://www.weilheim-schongau.de/media/5621/09-arbeitsblatt-w-551.pdf), 5.5.2, allows 3 L between a central mixer and the farthest tap. That is the source for this layout.
- The [CDC](https://www.cdc.gov/control-legionella/php/toolkit/potable-water-systems-module.html) wants mixers as close to the taps as possible and circulating hot water at 49 °C or more, and names 25 to 45 °C as the range germs like best. **Our 43 °C pipe lies inside that range.** It is a compromise between two dangers.
- No bypass for a 60 °C flush is drawn: it would be a way for scalding water.
- **The germ guard TS-108 has two probes,** one in the lowest water under the element, one at the top; the colder counts. Under 55 °C for 2 hours it shuts the hot valves, by wire. They open only after both have read 60 °C or more for 60 minutes without a break (SAF-12). The drawing had one probe and only the 55 °C. Water under a real element may stay cool: [a study of 151 L tanks](https://pmc.ncbi.nlm.nih.gov/articles/PMC11731276/) found that. **First bench test: the temperature at the very bottom while heating.**
- A house left alone for three days is drained, not flushed.

## Draining the drinking water, one person, no power needed

| Step | Hands, min (ASSUMED) |
| --- | --- |
| 1. Send everyone 2 m away from the outlets under the house: **up to 65 °C.** Heater and water breakers off; every spring valve shuts by itself | 0.5 |
| 2. Water bay: lever of the tank valve HV-101, then four knobs half a turn | 0.75 |
| 3. Heater bay: knobs DV-103 and DV-107 | 0.5 |
| 4. Two knobs under the sink; open kitchen, basin and shower, leave them open | 1 |
| 5. Hand levers of the three purge valves | 0.5 |
| 6. Toilet: flush until cup and pressure tank are empty, block the flap open | 1.5 |
| 7. Shower pan: bail out, wipe dry | 1 |
| 8. Water bay: undo two couplings and the filter bowl, carry pump and cartridge to the truck | 1 |
| 9. From the side, with a lamp: all outlets have run and stopped. Hang up the EMPTY tag | 1 |
| **Done** | **7.8** |

| Runs out alone, CALCULATED | Litres | Minutes |
| --- | --- | --- |
| Drinking tank through HV-101 and 2.5 m of 38 mm hose | 200 | 2.1 |
| Heater and its vessel | 18 | 4.2 |
| Pump, filter bowl, pressure tank | 2.3 | 0.6 |
| Cold pipes / hot main / coil / suction | 1.4 / 0.9 / 1.0 / 0.2 | 0.2 or less each |

- **Likely range 6 to 12 minutes.** If the hands need a third longer than assumed, the 10 minutes are missed. A trial with a stopwatch decides.
- **Three places, not one lever:** the heater stands at the front wall, tank and pump on the sun side, two knobs sit under the sink. One common drain would be a long, low pipe in the coldest place.
- **No hot water can reach the taps in step 4:** both hot valves are shut without power.
- **The heater's time hangs on an assumed 8 mm bore** of the frost valve. With 6 mm it takes 7 minutes; the whole job then takes about 10.
- **The tank needs a small sump at its valve.** With the house 1° out of level several litres stay in it otherwise.
- **Without any person** the frost valves empty the same pipes, the tank in about 48 minutes. The heater's 18 L may then still be hot enough to scald, with nobody warned: its outlet needs a guard under the house, and the alarm sounds at 5 °C, before it opens.
- **Frost with the power still on:** three wired sensors, one in each bay and one on the kitchen pipe's coldest place, cut heater, pump and main valve at 5 °C. **They stay off until a person resets them with all drain knobs shut.** Otherwise the pump would start again into open drains.
- **Blowing out** is only for storage, in a warm house: the frost valves cannot be shut below about 7 °C.
- **Relief valves:** 4 bar on the heater's cold side, 99 °C and pressure on its top. Both drop through open air into a funnel in the heater bay. From there a metal pipe with a dry trap (D7) runs 0.4 m to the front tank's **grey side**, not to the toilet chamber right below, so no end lies in the frost. Water of 99 °C softens the tank's plastic; it arrives only if thermostat and cut-out are both dead. At most 1.2 L of water an hour boils off at 750 W, so any 1/2 in valve is large enough (CALCULATED); the valve is still to be chosen and must carry 1,440 W or more. A stuck pump switch gives 4.14 bar and makes the 4 bar valve drip where one sees it.
- **A dry heater** needs two guards, because with the house valve shut the pressure switch still sees pressure (found by the safety sums on `gate4/run-tests-2`). So besides the level sensor a second one sits on the metal at the heating element, with its own contact.
- **Heater's vessel: 5 L instead of 3,** away from the heater's warmth: 3.1 bar when it heats from 8 to 65 °C instead of 3.4, of 3.5 allowed. If its air warms up or its charge is lost it passes 3.5, so the charge is checked twice a year.
- **Outlets:** SAF-22 wants them 2 m from steps and exits. Their places are not set. Whether a 0.2 m hose ices shut in deep cold needs a trial.
- Afterwards the pipes must be disinfected before anyone drinks (SAF-12): [the method without chlorine](water-after-a-move.md), on paper only.

### What can still crack after draining

| Part | Water left, L (ASSUMED) | What protects it | If it cracks |
| --- | --- | --- | --- |
| Pump | 0.10 | **Two quick couplings and a plug: out in a minute, into the truck.** Nobody there: it stays and may crack | Pump head, about $150 |
| Wet filter | 0.25 | Out with its bowl in the same minute. Else the ice has room | Change the cartridge |
| Two lever taps and shower valve | 0.08 | Taps and purge valves open; a little stays at their check valves | Shower valve about £770 |
| Central mixer and the nipple to the hot valve | 0.03 | Little water in brass; still to be shown | About $122 |
| Lamp and flow meter | 0.02 | Stand upright, drain through | Lamp window |
| Two check valves | 0.01 | Little water; still to be shown | About $95 |

Not looked at here: toilet, garden pumps, dosing machine, grey and waste valves, trough of the climate units. **SAF-22's "no cracks at -20 °C" is still to be shown.** No place in the house stays warm for 24 hours without heat, so a "warm core" does not help. Every part above needs a leak test before the first use after frost.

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

**The front tank now lasts as long as the drinking water,** 2.8 days, because it may go 25 mm deeper (trailer and coordinator, 2026-12-25). It is narrower than first drawn: 1,380 mm at most, ending at x 760.

| Tank | Takes | Holds to its 90% stop, L | Lasts, days |
| --- | --- | --- | --- |
| Front, toilet chamber | Toilet only | 33 | 2.8 at 12 L/day, 4.1 at the likely 8 |
| Front, grey side | Shower, basin, relief funnel, flushes of the hot main | 89 | 2.8 |
| Rear | Kitchen, dosing machine, old plant water, tray | 65 | 3.1 |

- **Full walls part toilet and shower water,** each side with its own dump valve, vent and level stop. The front tank's two vents join at the ceiling, far above the highest water. If a wall cracks, sewage could reach the shower pan. The dry trap and the 90% stop stand between; the walls must be welded in and tested with water on one side.
- **They must empty below 5 L (SAF-05):** floors fall 4% across and 2% along the house's width in the front tank, 3 and 1.5 in the rear one, to a low point at each valve. With the house 1° out of level at most 0.3 L stay, at 2° up to 2.0 (CALCULATED, [tanks run dry](tanks-run-dry.md)); with level floors it was about 7.
- **The emergency rinse (SAF-46) gets its own 25 L container.** This tank has no 25 L to keep free: it would then last 2 days instead of 2.8.
- **Drain places corrected (fifth review):** the kitchen pipe met the rear tank's wall, and four others left no room for a flange, because the test looked only at the middle of each pipe. Every pipe now has 25 mm round it: kitchen x 4,340 y 1,635, basin x 670 y 870, shower y 470, garden tray x 4,190 y 590 (4,340 before the can), relief funnel y 1,680 (places of the new floor plan). The front tank's two walls moved 20 mm for the toilet's flange.
- **Runs above the floor,** at 2%: kitchen sink 0.35 m, basin 0.5 m between shower and toilet, garden tray 0.65 m, under the machine (outlet ASSUMED), relief funnel 0.4 m. All fit under 175 mm. Holes in cabinets and walls are for layout.
- **Two walls run lengthwise through each dirty tank,** for the day somebody drives off with water in it. The sway study found that with one wall a half full tank swings at the house's own rate (its runs with two are going, review still due). Rule stays: **empty before driving, the drinking tank too.**
  - **Front:** full walls at y 945 and 1,300, toilet water between them, grey water on both sides. Widths about 530, 355 and 430 mm. Two 40 mm tubes, welded through the toilet chamber at floor and top, join the grey sides, so two dump valves stay enough.
  - **Rear:** walls at y 860 and 1,290, widths about 322, 426 and 395 mm, each with a 40 mm hole at the floor and one at the top.
  - **Weight:** about 0.5 kg for each front wall and 0.3 for each rear one, counted.
  - **Cleaning still works, with two demands:** each of the six cells needs its own rinse nozzle from above, and the sink a strainer, or food blocks the lower hole. The toilet chamber has no holes at all, only a tube along one side that must not trap paper. To be tried with clean water.
- **Empty before driving, a reading to trust:** the departure check believes "empty" only when these agree: pressure at the lowest point, a sensor strip on **every** part between two inner walls, a tilt of 1° or less while draining, and the count of litres that went in since the dump valve last stood open for 3 minutes. A dead sensor counts as "not empty". **A blocked hole in an inner wall can hide up to 40 L** from the probe and the count ([tanks run dry](tanks-run-dry.md)); only the strips see that. They are still to be drawn or tested.
- **The garden tray** has its own hand valve, then a capped funnel standing up for the dosing machine's can, then backwater valve, dry trap and its own hole in the floor. **The cap must be gas-tight and stay on.** The worst that could come up is kitchen water, not sewage. Its rim must be 50 mm instead of 35 (sway study).
- **Changes for others:** front tank 640 x 1,380 x 230 instead of 620 x 1,200 x 205 mm, rear tank 675 instead of 900 mm long. Rinse water of the dosing machine goes to the rear tank by hand (DEC-057).

## Trays, straps and drains

![Trays, straps and drains](../../water/plumbing/supports.svg)

Every tank is taken **full**, although it travels empty: somebody will forget. Loads from SAF-06: 3 g up and down, 0.8 g braking, 0.5 g sideways, more than the 0.4 g stop asked for. Aluminium up to 160 MPa.

**A plastic tank must lie on its whole floor.** [Den Hartog](https://www.denhartogindustries.com/frequently-asked-questions/) says so, and between the bars drawn before the floors would have sagged 12 to 25 mm over the years (the reviewer's sum), more than their fall. **Now the 30 mm of foam that each tank needs anyway gets an aluminium skin of 0.5 mm on both sides and becomes its tray.** Because the floors fall, the foam is cut to that slope, 30 mm at its thinnest; on flat foam up to 18 mm of air would have stood under the high side (fifth review).

| | Full, kg | Held by | Worst stress or load (CALCULATED) | Weight, kg |
| --- | --- | --- | --- | --- |
| Front tank | 139 | Tray, hung by an edge angle and four hangers on each long side; corner stops | At 3 g: skins 16 MPa, foam 0.05 MPa of shear, edge 32 MPa. Sag at rest 0.5 mm | 6.2 |
| Rear tank | 75 | The same | 10, 0.03 and 15 MPa; 0.4 mm | 5.9 |
| Drinking tank | 219 | Tray with sides as high as the tank, on two rows of legs; 4 [ratchet straps](https://airgas.com/product/Tools-and-Hardware/MRO-%26-Plant-Maintenance/Material-Handling-Pulling-Lifting-%26-Leveling/p/L446A101) of 700 lb (3.1 kN; the page also says 1k, to be asked), end and side stops | 19 and 0.07 MPa, edge of the row beside the wheel cover 118 MPa, straps 78% with one lost, 3 g and 1.5 (SAF-08) | 17.5 |
| Garden tanks | 180 | 4 of the same straps, floor rings, stops | Straps 93% with one lost | 4.0 |
| Vessels, feed tank, flush cup | | Clips and one strap | | 0.8 |
| **All of these** | | | | **35.4, was 15** |
| **Drains, traps, vents** | | [Pipe by its sheet](https://www.westlakepipe.com/sites/default/files/PL-LC-001-US-EN-0522.1_D1785-D2665.pdf), vents in thin 32 mm pipe | | **8.7, was 11** |
| **Dirty tanks** and a second dump valve | | 18.1 and 10.0 kg with four inner walls each, by wall area | | **28.9, was 22.4** |
| **Together** | | | | **+24.9** |

- **The drinking tank steps over the wheel cover.** The old stand would have stood inside it. Now 0.5 m of the tank's width goes down to 150 mm above the floor and 0.2 m lies over the cover with 5 mm of air. Top still at 500 mm, 200 L (corners ASSUMED). It is a tank made to order.
- **Straps (corrected 2026-12-25, by SAF-08):** two straps side by side at each of two places, x 2,330 and 2,430, 2,990 and 3,090, so that one may be lost: 2.4 kN on each end. Three single straps would not do, because with an end strap gone the middle one carries everything (4.8 kN). They run OUTSIDE the leak tray and end on the beams that carry it (y 262 and 760), so the tray gets no slots and the floor no rings over the battery; the feet then hold 9.7 kN upward together. **No foot stands on the wheel cover:** the beams stand on three cross ties lying on the floor (aluminum, y 262 to 760, x 2,270, 2,725 and 3,055, 4.8 kg; places from the garden's drawing of two long floor plates), each held at two places **by two bolts a place** (y 355 and 415, 610 and 670), 12 in all. The first is a box 40 x 40 x 4, the other two are solid bars 60 x 25 with sunk bolts, **because the tank's drain pipe passes over them; a tie 40 high would have hit it.** With 3.2 kN on each foot a place holds 3.2 kN, tie 63 MPa. The tank reaches 225 mm past the last tie: its beams see 77 MPa there, of 160. **Size every bolt for 5 kN:** a separate reviewer showed that with one bolt a place a lost one makes the tie pry on the floor and its neighbour takes 4.6 to 7.7 kN (floor stiffness ASSUMED). The pair with one lost is still to be worked out by itself. **The end stops stand on the two long beams, not on a tie,** because a tie 40 mm wide would tip and pull about 10 kN on a bolt; all six legs then share the push of 2.6 kN, 19 MPa in each if both its ends are stiff (CALCULATED). So the stops need no floor points of their own. Blind bolts over the battery; whether the two long plates carry it is for shell (`reports/gate-3/floor-under-garden.md` on `gate3/garden-safe-food`). One stop left at the end must hold 2.6 kN, at the side 1.6.
- **Garden tanks: straps nearly settled** (2026-12-25). The tanks become 40 mm narrower at the glass front (garden agrees), so floor rings find room there. With one of two straps lost the other carries 2.9 kN, 93% of its rating. Places and shared floor plates: `reports/gate-3/floor-under-garden.md` on `gate3/garden-safe-food`; the narrow tank's rings at x 2,020 and 2,062, y 235 and 775; the long tanks' at x 1,700 and 1,900, y 775. **Still to be solved:** what holds the long tanks' back edge down.
- **Narrow garden tank, stops along the road:** 0.6 kN along, 0.4 across (51 kg, factor 1.5; the straps run across the road and hold that way only by the wall and rings, not summed). Two U-shaped aluminum strips 60 x 8 under the tank, y about 290 and 700, turned up 80 mm at both ends, x 1,970 to 2,158, bolted to the garden's long floor plate; one alone holds, 47 MPa. It was needed anyway, because tank and drinking tank had 8 mm between them where a stop of 24 was drawn: **the narrow tank becomes 20 mm shorter along the road (x 1,978 to 2,150, about 4 L less), the drinking tank's front stop 10 mm thick (x 2,160 to 2,170).** 0.9 kg (CALCULATED, review still due).
- **Water vessels, 48 kg:** 0.57 kN along the road, 0.35 across, with factor 1.5, all points together.
- **Its tray is also the leak tray of SAF-35:** sides as high as the tank, so a hole in the side cannot spray past; a 40 mm drain through the floor; a sensor at each end that shuts the main valve. Sizes from the safety sums on `gate4/run-tests-2`, which must be run again for the stepped tray. Where the drain comes out is open: not over the battery.
- **So the saving hoped for here is not there.** The first drawing hung the tanks on straps that could not have carried them.
- **Still to be proven:** glue between foam and skin after years of frost, bumps and stones from the wheels; foam strength from memory (0.2 MPa, ASSUMED); water in the foam. A stone guard is left out of the count.
- Flat steel straps were tried first and dropped: to carry a flat tank they must sag, and 10 mm of sag pulls with about 5 kN on the frame.
- Foam round the dirty tanks is in layout's "heated covers", not here.
- **Still to be checked:** bolts, hangers and the frame they hang on, thousands of bumps, water swinging, a crash. Drawn for the road, not for an accident.

## The 10-minute rule

**Newer:** [the same job in gloves, with linked handles, and a newer wording](quick-frost-drain.md).

SAF-22 asks one person to drain **all** water in 10 minutes. The service study counts about 38 minutes, with a sewer needed for the dirty tanks. The rule itself lets waste, grey and garden water stay if the tanks survive freezing solid, or stay above 0 °C for 24 hours without heat. So I calculated that (`water/plumbing/freeze.py`). Dirty tanks start at 2 °C, the least their heaters hold; indoors starts at 18 °C.

| Hours to 0 °C, then ice after 24 h | -20 °C outside | -37 °C outside |
| --- | --- | --- |
| Front tank, full / half / nearly empty, 30 mm foam | 6 / 3 / 1 h; 7 / 17 / 95% | 3 / 2 / 0.3 h; 16 / 34 / 100% |
| Rear tank, the same | 4 / 2 / 0.4 h; 12 / 27 / 100% | 2 / 1 / 0.2 h; 24 / 51 / 100% |
| Garden 155 L, bare tanks | 18 h; 8% | 13 h; 27% |
| **Garden 155 L, 30 mm foam and lids** | **over 24 h** | **over 24 h** |
| Garden 25 L, bare / foam and lids | 8 / 16 h; 100 / 15% | 5 / 11 h; 100 / 40% |

- **Dirty tanks cannot stay above 0 °C for 24 hours,** also not with 60 mm of foam. Holding both at 2 °C takes about 160 W at -37 °C. **So they must survive freezing solid.** Stopped at 90% they have room for all their ice, 2% to spare; at the old 95% stop they would not. Whether ice that closes at the top first still cracks them, only a freezer shows. The dump valves and their stubs are the weakest part.
- **Garden:** with 30 mm of foam and lids the full tanks stay above 0 °C for 24 hours. **The room falls below 0 °C after 3 to 5 hours, and the plants would die long before their water freezes.** About 1.5 kg (ASSUMED), not in the sums above. Pumped low for a move, they do not last 24 hours.
- **Not covered:** dosing machine, pumps and lines of the garden loops, wind, wet foam. The house's own heat store (1.2 MJ/K) is ASSUMED.

**Proposed wording, not applied.** Only the 10 minutes change; the rest of SAF-22 stays:

> One person, without power, drains **all drinking water, the heater and the flush water included,** in 10 minutes or less, and after that nothing cracks in 24 hours, at -37 °C outside and under the floor and -20 °C indoors, toilet valve, flush pump and cup included. Waste, grey, garden and dosing machine water may stay aboard: those tanks, with their valves and pumps, survive freezing solid, shown full to the stop, half full and nearly empty, or stay above 0 °C for 24 hours without burner and house power.

**What the owner gives up:** "all water in 10 minutes" becomes "all drinking water". Getting everything out stays a job of about 38 minutes at a sewer, to be done before the house is left alone in frost. And the plants are lost in either case if all heat fails for a night.

### Which tank survives freezing solid?

**No maker was found that shows it with a test.** What they say (read 2026-12-25):

| Tank | What the maker says | Judgement |
| --- | --- | --- |
| **Rigid polyethylene with room for the ice** | [Den Hartog](https://www.denhartogindustries.com/frequently-asked-questions/): frost has no effect on the tank, but "leave sufficient room for expansion"; more risk of cracks when moved in the cold. [Snyder](https://www.snydernet.com/faq): the same; its impact test is asked for at -20 °F and was done at -40 °F (also -40 °C); it advises against moving a small tank with frozen liquid. [Peabody](https://4peabody.com/faqs/) rates its plastic to -20 °F (-29 °C) and calls the fitting in the wall the most likely part to crack | **Chosen, to be proven.** Sold for waste. But those are large tanks, not flat ones, and -37 °C lies below Peabody's figure |
| Flexible bag of polyurethane | [Baytec](https://www.bayteccontainers.com/waterbags.html): "excellent freeze/thaw ability", no figure. Grey water named, sewage not | Only for the grey side, if at all. It cannot be rinsed clean, needs a tray, and may rub through on a road. Kept as the fallback |
| Open tub with sloped walls | No maker's figure found | Ice can rise freely. But a dirty tank must be shut and vented |
| RV antifreeze in an emptied tank | [Thetford](https://www.thetford.com/us/faq/will-my-holding-tank-contents-freeze/) asks for it in both tanks, without an amount | Only an extra, in tanks just emptied. A litre in 5 L of leftover water protects little. **Propylene glycol only, never ethylene glycol;** never in the garden tray or near drinking water |

**What the tank gets because of this:**

- Stop at 90% as above, and at **85% when frost is forecast**: then 7% of the tank stays free after all is ice, instead of 2%.
- Polyethylene, not polypropylene, which turns brittle in the cold. Walls that lean out 3° where the shape allows.
- **No screwed fitting in the wet part.** Outlets are welded stubs; 80 mm of rubber hose, rated below -40 °C, sits between stub and dump valve, to give way when the stub freezes.
- **Never drive with ice in a tank.**
- A vent at the highest corner of each chamber that ice cannot shut first.
- The test comes before any tank is ordered, [below](#the-smallest-test-that-shows-it).

### The smallest test that shows it

**One cell of our own tank, not a whole tank, in a chest freezer. About $600 to $1,200 and four to five weeks, mostly waiting.** So far nothing is bought or ordered; it needs the owner's yes.

| Way | Shows | Cost | Verdict |
| --- | --- | --- | --- |
| **A. Sample cell:** 300 x 400 mm, full height, 5 mm welded polyethylene, one inner wall with both holes, welded stub, rubber hose, real dump valve; about 20 L | Our plastic, our welds, our wall, our valve, the real depth of ice | Sample $250 to $500, valve and hose $60, small chest freezer $200 to $350, thermometers $50, dry ice $50 to $200. All ASSUMED but the [ice, $1 to $3 a pound](https://latestcost.com/dry-ice-cost-per-pound-u-s/) | **Recommended** |
| B. A ready-made tank, [Ronco 15 gallons, 40 x 14 x 8 in](https://www.ntotank.com/15gallon-ronco-rv-holding-tank-x5887929), 1/4 in moulded polyethylene | A flat tank of this height, but without welds or inner walls | $360 and $80 for fittings, and a larger freezer | Only if we buy moulded tanks. Its page allows 54 °C at most |
| C. A rented [climate chamber](https://www.transcat.com/rental-equipment/temperature-chamber-rental) down to -73 °C | The same as A, without dry ice | Price only on request; nobody was asked | If a laboratory does other tests anyway |

1. Fill with dyed water to 90%. Freeze in the chest freezer to the core, about 2 to 3 days (CALCULATED: 20 L give off about 7 MJ), then about 5 kg of dry ice until the wall reads -37 °C for 6 hours. Thaw. Stand 24 hours on white paper.
2. The same at 50% and at 10%, where stub and valve freeze solid. **Three times each, nine rounds.** Begin with 90% and stop at the first crack.
3. Last: a 0.5 kg steel ball from 0.5 m on a wall at -37 °C, for the brittleness of the plastic.

**Passes if** no drop is on the paper after any round, no weld shows a white line, and the valve opens and shuts by hand after each thaw. **It does not show** the whole tank's long floor, hundreds of frosts, or bumps on the road with ice inside; that last is forbidden anyway.
**Danger:** dry ice gives off carbon dioxide and burns skin. Outdoors or in an open garage only, lid never sealed, gloves on.

**If it fails:** drain the dirty tanks before every frost night at a sewer, or heat them with 160 W and leave the house when power runs short.

## The garden's water for a move

Kurt decided on 2026-12-25: storage tanks pumped down to 25 L, roots stay wet, pumps keep running. The garden work has since corrected its figures (`garden/moving-day.md` on `gate3/garden-moving-day`, 0fe62ca, hand sums, reviewed twice there); this follows them.

- **Feeding stops one day before, not three.** On the morning of the move about 45 L are pumped out, up to 75 if the tanks were full.
- **How:** shelves drained, pumps stopped, then each loop's own pump lifts its water through a hose into the kitchen sink, one loop after the other, hose rinsed between, so that no disease passes. The hose ends below the sink's rim; afterwards sink, tap and hose are rinsed and washed with dish soap, because food is prepared there. The shelf pump gives 12 L/min, the other two 3: **15 to 20 minutes** (CALCULATED, the split is ASSUMED). The rear tank holds 65 L, so it is done **at a sewer with its dump valve open,** otherwise kitchen water could come up at the lowest opening. No new pipes.
- **How low:** 12 L in the shelf loop, 8 in the sun wall loop, 5 in the root loop. A float stops each pump there.
- **Pump inlets:** a well with small holes at its foot round each inlet, 2 L for the shelves, 1.5 L for the others. **Its size is open again:** the newest floor plan gives the garden tanks only 360 and 192 mm along the road, so depths and wells must be worked out anew with layout. Perforated plates that lift out may calm the water or swing in step with the trailer: for the sway study.
- **Shelves and long root trays drain at both ends:** an open gutter there, an outlet in each corner, no lip. With one drain a road slope of 3% would hold back up to 40 L. Only the three high shelves over the dosing machine, the leaf tray and the root trays are on the loops; the low shelves across the walkway are watered by hand.
- **Return pipes:** one for each shelf end, 32 mm inside, open to the air at the top, joined only at the tank, 15% of fall or more, no dip, ending near the tank's floor. Outlets 25 mm with a strainer that lifts out. Not drawn here; their weight belongs to the water study's 10 kg for the garden loops.
- **Over the dosing machine** (15 mm of air) the far return runs in one piece, without a joint, in a larger open sleeve that falls past the machine's edge and drips into the floor tray, where the leak sensor feels it. Better still: both returns down at the machine's garden side, if the shelves leave room.
- **On the road:** short pulses every 5 minutes, also at stops, never a steady run. The next one only when the level, read in the middle of the tank over 30 seconds, is back within 1 L. Overflow pipes need plugs, or a hard stop throws water into them.
- **On arrival:** 5 L of plain drinking water by hand into each tank. **The next morning 130 to 160 L more: most of a drinking tank, and almost twice what the rear tank holds** if much of it is let out again. So a move ends at a place with a tap and a sewer, or the garden waits with its lamps off.

## What can travel empty

| Item | Empty on the road | Counted empty already? | New saving |
| --- | --- | --- | --- |
| Drinking tank | 200 kg | 170 of it | **30 kg** |
| Water left in pipes and low points | about 4.5 of 5 kg, after blowing out | no | **about 4 kg** |
| Garden tanks | down to 25 L | yes | 0 |
| Toilet cup, flush tank, feed tank | 31 kg | unstated, please check | 0 to 31 kg |
| Heater, vessels, dirty tanks | 260 kg | yes | 0 |

- The weight plan "mild" already has the drinking water filled on arrival, so the 30 kg may be in it. **Do not count them twice.**
- The 12 L of sealed reserve water ride in the truck's cab (SAF-43).
- **Not water, but heavy:** the shower that reuses its water, 9.6 kg, now left out ([below](#the-shower-that-reuses-its-water)). An American type of shower valve could save about 1.4 kg more, if a plumber finds one for our low pressure.

## The shower that reuses its water

**Left out of the first version (provisional, can be reversed), but prepared for.** It was locked off anyway until its germ tests pass. The brief asks for it, so **that wish is unmet until it is fitted.**

![Prepared, not fitted](../../water/plumbing/loop.svg)

| | Litres a day, two people | 200 L of drinking water last | Grey side lasts |
| --- | --- | --- | --- |
| **Now: 12 L each, 2.4 to 3.4 minutes** | 24 | 2.8 days | 2.8 days |
| With the loop: 12 L each, 8 minutes | 24 | 2.8 days | 2.8 days |
| 8 minutes without the loop, 5 L/min | 80 | **1.6 days** | **1.0 day** |

- **What is lost is time under the water, not litres:** short showers use the same 12 L. Who showers 8 minutes anyway shortens the stay by more than a day.
- **Built now, 0.6 kg (ASSUMED):** a second, capped outlet in the pan, a dry 1/2 in return pipe in the shower's wall with both ends capped, a capped port for the hand shower, an empty conduit and a free breaker place for 1.7 kW.
- **Under the shower tray:** about 70 mm between its underside and the floor. The dry trap stands upright, mostly inside the 140 mm floor (its length, about 190 mm, is ASSUMED: [the maker](https://cdn.shopify.com/s/files/1/0398/5411/2925/files/HepvO-US-RV-Plumbing-Applications-June-2021.pdf) allows it upright but prints no length). A tee above the trap would need about 160 mm.
- **Kept free:** about 400 x 250 x 400 mm near the shower, outside the wet area (ASSUMED). Layout has to name the place.
- **Fitting it later adds 9.6 kg** and about 2 L of water. The weight check must be repeated first, so the kilograms are only borrowed.
- **Before it runs:** germ tests, and all burn and shock protections of the water study.

## Parts

[tanks.md](../../water/plumbing/tanks.md) has every tank with litres, walls, slope, drain and weight; when layout's redraw is ready only the lengths in `plumbing.yaml` change. [parts.csv](../../water/plumbing/parts.csv) has each valve with link, price and limits. **28.7 kg, against about 21 kg for the same things in the water study.** Prices found: $3,934, €1,360 and £1,050, together roughly $6,900 at guessed exchange rates, without main valve, pipe, straps and shipping. Several kinds of valve show no American drinking water certificate.

**A doubt to clear first:** the house valve XV-102 needs 0.55 bar "operating pressure". If that means a loss across the valve, the taps would go weak.

## What does not fit or is still to be settled

1. **Tanks:** the front tank grows by 180 x 20 mm and 25 mm in depth, the rear one is 675 long and 1,223 wide. Layout, trailer and sway must agree, also on where the trays hang. The toilet's outlet at x 300, y 1,227 is ASSUMED.
2. **Shower valve, riser and head sit on the front wall** (moved 2026-12-25): the sun wall there holds the bath window, a way out in a fire. Pipes on that wall stay below 360 mm. The shower's drain is at x 430, y 470, 20 mm further in than the floor plan has it, so that its flange fits the tank, straight down into the tank. **Room behind the shower.** The pipes need 35 to 40 mm at the front wall and the sun wall. The shower then has 800 by 806 mm inside: exactly the least the brief allows, less wall thickness.
   - **The battery's place is open.** The place under the neck, outside the front wall, was ruled out by the fire review, so the two pipes may pass on the room side of that wall as drawn. No pipe goes through it.
3. **The garden tank by the wall** (x 1,610 to 1,970) stands in the way: a notch of about 60 by 200 mm costs 4 L.
4. **Under the dosing machine** there are 175 mm of height, and the wheel cover takes the wall side of it.
5. **The basin's tap** moves to the end away from the bath window (y about 800), because that window is a way out. Its two pipes then run slanting through the linen cabinet, 0.9 m each, under the 1 m of SAF-12, and still drain. The cabinet loses its low rear corner.
6. **Garden tanks:** 30 mm of frost foam inside layout's two boxes would cut 162 L to 102. It has to go outside them.
7. Holes through the stair wall, two bay walls and the dosing machine's side walls.

## For a specialist

| Who | Question |
| --- | --- |
| Water hygiene | Is 1.8 L at 43 °C with a daily flush acceptable next to a tank at 65 °C, or should the pipe be hotter and the scald risk solved otherwise? |
| Water hygiene | How are pipes and tank disinfected after a drain without chlorine? |
| Water hygiene | Is way 7, no stored hot drinking water, better? |
| Plumber | May a Caleffi 521 (ASSE 1070) be the central mixer? Which shower valve is accepted at 1 bar? |
| Plumber | May the Truma valve be used on another maker's heater, and where does the relief water go? |
| Plumber | May lever taps hang on one central mixer? Shower water and toilet water in one tank with a wall between? Vents and dry traps in a house that moves |

## Method and checks

- `water/plumbing/plumbing.yaml` holds every pipe. `empties.py` cuts the pipes at each valve as it stands without power, then looks for a missing drain, a sag, a fall under 2.5% and water that hangs under a closed end more than 0.3 m high or 1 m of pipe long (both ASSUMED, for the bench). **Tests in `tests/test_plumbing.py`;** taking away any one drain or air inlet is caught.
- **Pressure:** one tap at a time gives 5.1 L/min hot in the kitchen, 5.7 in the shower and 4.2 in the basin before its limiter; wanted are 4, 5 and 2. The water study's pump curve; hand formulas, not EPANET.
- **Bore:** water hangs in tubes under 5.1 mm (CALCULATED); ours are 8.9 or more.
- **Slope:** 2.5% leaves 0.8% with the house 1° out of level.

**Not covered:** surface dirt, scale, hammer, noise, flow through real mixers when draining, freezing trials, the plumbing codes and NFPA 1192 (UNREAD).

**First tests, on a board:** (1) central mixer, both probes, valves, limiter and coil: shut the cold ten times, also with one trip dead and the pipe cold, fast thermometer at the tap. (2) Fill, cut the power, let it cool to 2 °C, weigh what stays. (3) Freeze the rest to -20 °C and look for cracks.

**Reviews.** Five by separate reviewers, 60 findings. The first three (15, 12 and 10) found among others: scalding with one dead part, drain steps that needed power, a reset that did not rinse, the toilet dropping into the shower's side, a weight saving that was not there. The fourth, 12 points, looked at the last changes and found four serious ones: hot water running backwards through the by-pass, a reset that could be passed without rinsing, a tank stand inside the wheel cover, tank floors without support. All 12 were acted on. **The fifth** (11 points, with the [hot water study](hot-water-power.md)) confirmed the by-pass, volumes and tray sums, and found three serious ones: a kitchen drain that missed its tank, a germ guard that was not specified, and water behind the mixer that no heating reaches. All are acted on above; **these last corrections were tested, second review still due.** Still open: room for the larger vessels, outlet places, how fast house valve and relays are, frame bolts, the glued trays.

**Files:** `water/plumbing/`, `tests/test_plumbing.py`, [DEC-041](../../decisions/DEC-041.md).
