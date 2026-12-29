# Wires for the garden's water on its way outdoors, sheet E10

> 2026-12-29. Plumbing's way out ([garden-water-out.md](../gate-3/garden-water-out.md), on `gate3/plumbing-draft13`) as relays and contacts. **On paper; an electrician still has to judge it. FORBIDDEN until all of it is built and tried with clean water: garden or dosing water out of this house by any way.** Data: `electronics/power/wiring.yaml`, lines 438, 444 and 960 to 989.

## In short

1. **One button indoors sends one loop outdoors.** Selector on the loop, press, done. It ends by itself.
2. **Water stops as soon as one thing is missing:** hose, room in the funnel, dry pan, right pH, parking, power, 20 minutes, water in the loop.
3. **Every single broken wire, welded contact, stuck relay and frozen sensor on the sheet was tried** with each stop, for the leaves, for sun wall and roots together, and for the can: the water stops each time (SIMULATED, `tests/test_wiring.py`). Three devices exist once only, so their own fault is the exception: tape unit, parking contact, the garden controller's pH.
4. **Each loop pump runs for the plants only with its valve at the plants' side,** and the program hears every pump that has lost its power.
5. **Weight: 1.4 kg** (ASSUMED), on top of plumbing's 3.35. Nine more small relays, with their clocks in a box of their own beside the garden's controllers: the power bay's relay leaves have no room left. Half A carries 0.4 W more, 5 Wh a night; 43 of 77 Wh stay to spare, so the 95% at bedtime holds.

## 1. How a person uses it

1. Hose on, with the shore plug out (plumbing's page).
2. Indoors: selector on LEAVES, SUN WALL, ROOTS, or SUN WALL AND ROOTS. Press WATER OUT.
3. The loop's valve turns, its pump runs until the loop is empty. Clean water poured in for rinsing starts the pump again while the 20 minutes run.
4. Selector to 0. The valve turns back by its spring, the pump feeds the plants again.
5. For the machine's can: selector on CAN, press. The lamp at the port burns: the hand pump may work. Soda, stirring and a strip at 7 or more come first, as always.

A stop holds until somebody presses again. A held or jammed button gives two seconds and is then spent.

## 2. How it holds

| Danger | What stops it by wire |
| --- | --- |
| Hose off | Two contacts of different make, one in each way. Water needs both ways |
| A hose contact that hangs on "seated" | Each is one change-over with one feed: only its "empty" throw pulls in the proof relay, only its "seated" throw feeds the way. Welded, it stays without proof after the next move. Until then the second contact stops the water |
| Funnel full, hose kinked or frozen | Two floats, a relay each. **They stop every loop pump, the plants' too,** as plumbing asks |
| Pan wet | Tape unit of its own, the same effect |
| A valve that hangs outward | Its pump stands. The other loops run on |
| Dosing machine fills a loop that is running out | Feed pump off by wire; the level unit gets "way shut" and orders nothing while it is dark, also with a cut wire |
| Clock fails | One clock in each way |
| Refrigerant leak, garden's floor wet | The pumps' common feed goes, and with it both ways |
| Acid in a loop | pH contact in the feed of the three valves: they turn back at once |
| On the road, or half B without power | Everything out. **The hose has to come off and go on once more, shore plug out** |

**What stays a rule or a look:** the hose's far end at the sewer; soda and strip for the can; no pH contact stands in the can's line, so an acid loop with a dead pump may go there only after the strip.

## 3. What the program hears

| Name | Open or dark means |
| --- | --- |
| `leaf_runs`, `wall_runs`, `root_runs` | that loop's pump is without power: plants on a thin film wilt within hours, **call within 15 minutes** |
| `pan_dry`, `funnel_free` | all three pumps stand: **call at once** |
| `loop_valves` | a valve is away from the plants' side |
| `way_shut` | water goes out, or the wire is cut: order no water for the loops. Over 21 minutes: call |
| `garden_hose_on`, `garden_hose_off` | both open: one contact hangs. Leaving needs `garden_hose_off` closed |
| `hose_proof_out` | has to be closed on the road |
| `can_valve_shut` | open while `way_shut` is closed: the valve hangs open, hands off the hand pump |
| `water_button` | closed for over 5 seconds: start relay sticks |

A pump with power and a jammed rotor looks well to all of these. Only a flow switch in each loop shows that: **garden decides.**

## 4. What the separate reader found

Ten points on the first version, among them: the hose proof tested another contact than the one it guards; a held button started the water again once the funnel had sunk; a pump could stand unheard; the clock was drawn nowhere; the machine could refill a loop on its way out. Mended in the lines: all but the flow switch and the can's pH above, and the selector's timing, which is a condition for buying. The mends themselves were tried by simulation and read by their author only.

## 5. To buy, asked of others

- **Selector** with an open place between any two, six places. **Clocks** that give one pulse of 20 minutes and stay out while the start stays in. **Hose contacts:** change-over, two poles each. **Can valve** with an end switch.
- **Garden:** one contact a loop "water over the pump", a relay for pH and acid alarm that is open without power; flow switch yes or no; places of selector, button and the relay box (200 x 200 x 90 mm, ASSUMED).
- **Plumbing:** may the plants' pumps run while a can is emptied? The sheet lets them, since their water stays at the plants. End switch for the can valve.
- **Control program:** the names of section 3, and P-501 stands while garden water goes out.
- **Supply B** with all of its own machines at once now draws 19.6 of 20 A ("at the limit" in [faults.md](../../electronics/power/wiring/faults.md)). The converter holds its own current at 21 to 27 A, so no fuse blows; the next machine has to go to supply A.

## 6. Trial with clean water

Each stop of section 2 by hand while water runs; every contact pulled in turn; button held; selector turned fast; then half B off and on: the button has to stay dead until the hose has been off.
