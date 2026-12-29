# Home server

**Question (brief 4.9, SYS-008):** do the screens, reminders, history and backups work without the internet, and what does the house do when this computer is off, hangs, dies at any moment, or sends nonsense?

**Answer:** in simulation the house did exactly the same with a dying server as without one. The screens work without internet, say so when they are blind, and a lost server comes back by itself with its history. **Nothing here has run on a real server computer:** the installer, the ready-made container and the system services are only read and tried with stand-ins, and no phone, wall screen or gateway cable exists.

Files and owner's instructions: [software/server](../../software/server/README.md). Decision: [DEC-045](../../decisions/DEC-045.md).

## How it was tried

`sim/server/rig.py` lays the files out with the real installer script, starts the real Home Assistant 2026.12.3, the real Mosquitto and our bridge, and joins them by a serial line to version 2 of the control logic (gate3/controls-2, 15a19300) in its simulated house. All of it runs in a network that ends nowhere. A twin house without any server runs beside it. House time runs 20 times faster than the clock. SIMULATED.

Limit set before the run: not one step may differ between the two houses, unless a person asked for a mode with the knob on AUTO.

## Results

Figures of the run of 2026-12-28, 23:12 UTC. Repeated on 2026-12-29 after new words in one question: 61 of 61 again, within a few seconds of these, twin 0 of 1,548. The newest figures stand in `sim/server/results.json`.

| Try | Result |
| --- | --- |
| Every value on the screens equals the house's | after 8.6 s |
| A leak, then smoke, on the screens with the right card | 2.0 s, 1.0 s |
| Messages with the internet gone, then the bridge killed, then the internet back | kept, danger included, confirmed after 12.5 s |
| A resident asks for Energy saver, knob on AUTO | 1.0 s |
| The same with the knob on Home, then back to AUTO | nothing happens, also later |
| Bridge hangs for 45 s | the gateway's longest write took 0.25 ms; reports it could not send: 169; the screens say unknown |
| Gateway cable pulled | the screens call themselves blind after 30.4 s |
| Home Assistant hangs, or is killed, with a screen open | numbers covered after 7.2 s, 0.0 s |
| Killed 12 times at random moments: one program, or all three as in a power cut | always back, slowest 18.6 s; history whole |
| Backup while running; one bit changed; restore on an empty place | 88 files, tried, 2.3 MB; refused; old password, screens and history there (3,710 rows before, 3,829 after) |
| **Steps in which the house differed from its twin without a server** | **0 of 1,507** |

## Resting for a night on battery

The control program cuts the server on a calm night on battery, 300 s after it says so (DEC-069, [DEC-086](../../decisions/DEC-086.md)). Tried with the real Home Assistant, the real helper `th01-server watch` with a stand-in for systemd, and a second simulated house at 22:12. SIMULATED, 2026-12-28.

| Try | Result |
| --- | --- |
| Nobody has typed a forecast | the server stays up |
| A calm forecast typed on the page | the word comes after 11.2 s (house time runs 20 times faster) |
| From the word to the message on the screens, and until Home Assistant has ended by itself | 12.3 s, 19 s of the 300; limit set before: 240 |
| Its history | closed properly and whole |
| Outside power comes back before the cut | the screens are right again after 27.8 s, by themselves |
| The word again, then the power is really cut | Home Assistant was down after 15 s |
| Power back | right after 17.0 s; 4,515 rows before, 4,634 after |

A real computer is slower. The count for the worst case is 200 s: 10 s of waiting, 90 for the message, 10 until the helper looks, 90 for the stop. CALCULATED.

**Worked in after a separate reader (12 points), the worst:** an update that met a rest would have rolled itself back while the power went; a Home Assistant started again by somebody stayed on until the cut; a forecast typed at 20:00 ran out at 04:00 and the panel would have woken everybody; a calm forecast that the roof had already proved wrong still went to the controllers. A later reader found two more, mended: a short rest during an update's trial also rolled it back, and a forecast proved wrong went out as good again once the wind had dropped.

**Open:** which warnings end the rest belongs to the control program: its next round adds a leak and carbon monoxide from 9 ppm. Danger messages reach the phones only after the server has started again, minutes later: the alarm boxes and the panel are what counts.

## Nonsense, floods, nothing at all

`sim/server/nonsense.py`, without Home Assistant, 12 days of house time, with a kitchen leak, smoke or battery gas half way. SIMULATED.

| What the server sends | House steps | That differ from a house without server |
| --- | --- | --- |
| Random bytes; one endless line; wrong words in the right form; true words with 1 to 3 flipped bits; the house's own report sent back | 172,800 | 0 |
| Allowed words, 20 every 5 s, knob on Home | 8,640 | 0 |
| The same, knob on AUTO | 8,640 | The mode changes, 11 times in 12 hours, never faster than every 15 minutes |
| Permitted forecasts from calm to absurd, 20 every 5 s | 8,640 | 0 in mode, water and climate unit; the panel warns and calls people out |
| Nothing: server off | 8,640 | 0 |

The other way round, 20,000 lines of nonsense from the house's side: no unfit value got as far as a screen.

**Hand check:** with one change in 15 minutes at most, and 12 a day at most, half a day may show 12 changes. It showed 11, all before the daily limit.

## The list "What to do now" and the new water rules (2026-12-29)

24 advice texts sent people to work that the handbook now forbids: test and empty the dosing can, fill the garden tank, empty a dirty tank with the shore plug in, grit the rear steps, drain before leaving a freezing house. They follow pages 9, 11, 15, 17, 19 and card 14 now. An alarm's own words about emptying and draining are cut from the headlines, because the control program still has the old ones until its round 9. Beside a live frame or a call to leave, all work with plug, hose and acid waits; only the look for acid from the door stays. A separate reader found 10 points; the mends are read by their author only.

## Found on the way

1. **The encrypted page would have been lost after five minutes.** This version of Home Assistant tries new page settings only on trial. The settings are now in place before the first start.
2. **An old wish came true later.** Asked while the knob stood on Home, it changed the mode when somebody turned the knob back to AUTO. Now it is thrown away.
3. **Found on 2026-12-25 with the new controls:** smoke also sent people "cooling lost", and that message took the place of the fire alarm on the screen and would have on the phones, because messages replaced each other by urgency. Now a message replaces only an older one about the same thing.
4. **A shop for foreign programs is on by default** and calls outside. Switched off.
5. **Wrong advice, found by the reviewer:** the help button told people on their phones not to go in; deep frost and wind had weaker words on the screen than on the cards.
6. **An open screen kept its last numbers when the server died.** Now a black page covers them.

## For the controls design to take over

1. **Tell the gateway the knob's place, and the readings marked `sensor: true` in `software/server/signals.yaml`,** on the bus. The simulation hands them over directly. Without the knob the gateway passes no wish at all.
2. Use `link.py` and `gate.py` in the gateway. Take AWAY out of `server_may_ask`.
3. Let a granted wish run out when the server has been silent for a day.
4. When the controls change, `make.py --check` names every signal that is gone, and `tests/test_server.py` every alarm without advice.

## What this cannot show

- **A real installation.** Debian 13, systemd, podman and the ready-made container: the container could not be fetched here. The same version of the program ran from its Python package.
- Phones, the app's messages, a wall screen, months of history on a real disk, power cuts that damage a disk.
- A new controls version (`gate3/controls-2`) is on its way and may change names.
- Whether two tired people understand the screens. Nobody has been asked.
- Danger is never shown here alone. The panel, the wired alarms and the printed cards do not need this computer.

## Checks

- `python3 software/server/make.py --check`, `python3 -m pytest tests/test_server.py`, `python3 sim/server/nonsense.py`, `sudo HASS=... python3 sim/server/rig.py` (Linux, about 11 minutes; `--rests` alone 5; `--pictures DIR` also saves pictures of every screen).
- Results: `sim/server/results.json`, `sim/server/nonsense.json`. A test refuses them when a file has changed since.
- **Review:** a separate reviewer found 8 serious, 10 medium and 2 smaller points. All were corrected, most with a test; those in the installer and the services are traced, still to be run. The corrections still need a second review.
