# The garden's answers for its water outdoors by wire

> 2026-12-29. Answers the four questions of [wiring's page](garden-water-wires.md), sheet E10. **On paper. FORBIDDEN until all of it is built and tried with clean water: garden or dosing water out of this house by any way.** Places are read from the house model; parts, weights and prices are ASSUMED.

## Result

1. **Relay box: in the entrance cupboard, top compartment, on the side toward the garden.** Dry, right under the control cabinet, clear of every way out and every tank lid.
2. **Selector and button: on the garden's upper beam at the front post,** at 1.9 m, in reach from the aisle.
3. **Water over the pump: yes, a float at 4 L in each loop.** The move needs a second, higher mark, or the button would take the plants' road water too.
4. **pH relay: yes, two contacts in one chain.** It holds the reading taken at the start, since a falling tank uncovers its probe.
5. **Flow switch in each loop: yes,** without moving parts, read by the program only, from supply A.

## 1. Places

| Part | x | y | z | Free in the model |
| --- | --- | --- | --- | --- |
| **Relay box 200 x 200 x 90** | 1,460 to 1,550 | 380 to 580 | 1,750 to 1,950 | yes |
| Garden's own controller box, 200 x 180 x 90 (its place was open) | 1,460 to 1,550 | 180 to 360 | 1,750 to 1,950 | yes |
| Cable gland through the cupboard's side into the garden | 1,550 to 1,560 | 420 to 540 | 1,690 to 1,730 | yes |
| **Selector, button, switch MOVE / CHANGE,** one housing 120 x 50 x 80, closed against spray | 1,606 to 1,726 | 852 to 902 | 1,868 to 1,948 | yes; 6 clear of the sliding leaf, on spacers of 8 on the beam's face at y 844 |
| Lamp at the port | 1,617 to 1,633 | 844 to 856 | 556 to 572 | yes, on the lower beam, so it stays when the cover is lifted off |

| Three ways for the box | For | Against |
| --- | --- | --- |
| In the garden | shortest wires | wet air, spray, drips |
| Inside or before the control cabinet | one place for all | its door needs the space before it; room inside is unknown |
| **Entrance cupboard, top compartment** | dry, wires go straight up into the cabinet and sideways into the garden | things are stored there; the box needs a guard |

**Conditions for it:**

- Closed steel box, 24 V only, a fuse for each feed. Cables enter from below and hang in a loop on the garden's side, lowest point under the gland, so that drops fall off there. The gland is gas-tight: it goes through the garden's end wall.
- The compartment is 325 wide, 733 deep and 410 high. **The laptops' steel box moves to x 1,225 to 1,430;** bedding and straw stay out of the top compartment. A bar at x 1,445 keeps things off both boxes on the road.
- Service: rolling front up, a step to stand on, 163 mm behind the front. The boxes stay clear of the front's roller (y 661 to 741).
- **Weight on the cupboard: 1.4 kg of wiring's and about 2.4 of ours (ASSUMED).** Its fixing FP-14 holds 40 kg; 36 are packed for the road. **That makes 39.8, 0.2 to spare,** so the label for the road falls from 40 to 36 kg of contents.
- **Fire has to say yes:** a relay box in a cupboard with straw below, beside the front door. Until then the place is provisional.

## 2. Water over the pump, and a mark for the move

**The float at 4 L** stands beside the pump, closed while it is wet, so a cut wire stops the pump. The pump's reach ends at about 3 L. In the two long tanks 4 L stand 34 mm deep, in the narrow root tank 51 (CALCULATED); 1° of lean moves that by 4 mm between tank middle and pump. The last 4 L go by the hand pump through the port, after the strip.

**One mark is too few.** Before a move the tanks keep 12, 8 and 5 L for the plants' road pulses. With the float alone the button takes them down to 4 L. So:

| Switch | The loop's pump outward runs until |
| --- | --- |
| **MOVE,** its resting place | our controller's contact for that loop opens at 12 L (leaves), 8 (sun wall), 5 (roots) |
| **CHANGE** | the float opens at 4 L |

- **For wiring:** in lines 971, 974 and 977 `LLO` in series with [`LMV` or switch on CHANGE], one `LMV` contact a loop. A dead controller opens `LMV`, and the pH relay with it.
- `LMV` opens after 3 seconds under its mark and closes again 1 L above it. Channels that drain late lift the level, so the pump trims once more by itself while the 20 minutes run.
- `LMV` reads the level sensor. A sensor stuck high lets the pump run on down to 4 L. **So before leaving a person reads the three level strips; short of water means pouring in clean water by hand.**
- The program reminds after 30 minutes on CHANGE, and leaving asks for MOVE.

## 3. The pH relay

**Closed only while all of this holds:**

1. each of the three probes has answered within 60 seconds and shows between 5.0 and 8.5, five minutes long, with the loop's pump running;
2. no acid alarm stands. An alarm is kept through a power cut, and only a person clears it, after strip and hand meter have both shown 5 or more;
3. the dosing machine's state is heard, or its 24 V switch is off. Silent with its switch on counts as an alarm;
4. the monthly check of the probes is less than 35 days old.

**While water goes out the reading of the start counts** for the chosen loops, for 21 minutes at most, because the probe there may stand in air. An acid alarm, or a valid reading under 5.0 for 10 seconds from any other loop, opens the relay at once. After a change the probes must be under water again within the hour, or in their caps.

**Two contacts in series:** the controller's own watchdog and the pH relay. Once a day the pH relay opens for 2 seconds and reads its own second contact, so a welded one is found.

**It is a second look; strip and hand meter stay the rule.** The machine reports its alarms through its screen computer only ([ICD-01](../../interfaces/ICD-01-dosing-machine.md)). One sick loop holds all three back: right for a move, and a healthy loop's change can wait a day.

## 4. Flow switch: yes

`garden/moving-day.md` already asks for one in each loop for the lamp in the cab; the parts list had left it out.

| Ways | Jammed pump | Blocked line, valve half over | In plant water |
| --- | --- | --- | --- |
| Current of the pump | likely seen | unclear | outside the water, needs trying for each pump |
| Paddle or turbine | seen | seen | roots and slime jam it |
| **By heat, no moving part** | seen | seen | slime slows it; wiped at each loop change |

- In the loop's line between pump and valve, so it watches both ways. Closed while water flows: a cut wire calls.
- **Signal to the program only.** In the pump's own wire a slimy sensor would stop a healthy pump.
- Parked: power on the pump and 60 seconds without flow, call within 15 minutes. On the way outdoors: 20 seconds without flow, call. On the road: two pulses in a row.
- **To buy: an answer within 8 seconds,** since the leaves' pulse lasts 20.
- Together 0.45 kg, 3 W, about $180. **From supply A,** because B is at 19.6 of 20 A. 3 W all day are 0.07 kWh; they may rest with the pump.

## 5. Two things the sheet still lacks

1. **The road pulses and the fill rest.** Lines 972, 975 and 978 give every loop pump current without a break. Our [wiring rule](../gate-3/garden-open-points.md) has one change-over contact a loop, pump or feed valve, resting on the pump, and on the road the pump works in pulses of 20 to 30 seconds. **Asked of wiring: that contact in each of the three lines.** Without it a tank can be filled while its pump runs and overflow when it stops.
2. **All three pumps stand when the funnel is full or the pan wet.** Agreed, because a leaking valve would go on filling it. The leaves on wet mats last about a day, vines without a mat about 3 hours in heat. So `funnel_free` and `pan_dry` call at once, day and night, and the first step on the screen is: look, wipe, press.

## 6. Next tasks, for whoever picks this up

The project was wound down on 2026-12-29, right after this page was written. **It is read by its author only; a separate reader comes first.** Then, in this order:

1. Fire: yes or no to both boxes in the entrance cupboard. If no, look inside the control cabinet for room.
2. Wiring: `LMV` contacts and the MOVE / CHANGE switch on sheet E10, the change-over contact for pulses and filling (section 5), flow switches on supply A; then every single fault tried again.
3. CAD: draw the places of section 1. Shared numbers: 0.9 kg and 5.5 W more for sensors and relays, plus wiring's 1.4 kg.
4. Program of the garden's controller for sections 2 and 3; chemical specialist reads [acid in a loop](../gate-3/dosing-rejects.md#acid-in-a-loop-or-on-the-gardens-floor).
5. Trials, before any loop is filled: what hangs on FP-14 weighed; the flow switch in used plant water for a month; float and marks with clean water, pumps running, house 1° off level; pH relay with each probe pulled.
