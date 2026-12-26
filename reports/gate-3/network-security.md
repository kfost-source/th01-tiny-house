# Network, security and updates (VT-18, SYS-008)

**Question (brief 4.9, 8.3, SYS-008, VT-18):** can anybody reach the controls from the guest network or from outside, does the house run 30 days without the internet, and can a bad update be undone?

**Answer:** in simulation, no door was found that the plan does not allow, the house runs 30 days without internet and server, and a controller always finds a working program again, whichever write the power cut hits. **One condition is unmet by the controls draft yet:** if the server's last word was AWAY before it died, people at home stay without water and heat until somebody turns the knob (section 2). **VT-18 passes as a virtual test only.** Everything is still to be built, the rules still have to run on a real router, and no security specialist has looked. SYS-008 also needs what other designs promise, see "What this cannot show".

Design: [network](../../software/network/README.md), [updates and recovery](../../software/update/README.md), [threat model](../../safety/threat-model.md). Decision: [DEC-033](../../decisions/DEC-033.md).

## Inputs and assumptions

| Input | Value | Label |
| --- | --- | --- |
| Controls | Draft DEC-025, branch `gate1/controls` at 8c72a6a, still to be merged | read |
| Networks, openings | `software/network/plan.yaml` | own design |
| Gateway limit | One change in 15 min, 12 a day | ASSUMED |
| Weather in the 30-day runs | Mean 12, -15 and 36 °C, clear days | ASSUMED |
| Phone far away | Plain WireGuard, router calls out | stands in for Tailscale, which is still to be tried and does not fit these rules yet |

## 1. Who reaches whom (VT-18)

`sim/network/lab.py` builds the house network in one Linux computer: 11 machines, both outside lines, a real tunnel, the real Linux firewall and the real message broker. Pass limit, set before the run: what is reached is exactly what the plan allows; one extra opening is a fail. SIMULATED.

| | IPv4 only, on the computer itself | IPv4 and IPv6, in an emulated computer |
| --- | --- | --- |
| Without any rules: ways tried, reached | 2,553, 2,501 | 4,807, 4,761 |
| of these, should be shut | 2,329 | 4,418 |
| **With the rules: tried, reached** | 2,553, 148 | 4,807, 288 |
| **Reached against the plan, or shut against the plan** | **0** | **0** |
| Router alone, server without its lock: against the plan | 0 | 0 |
| Rules damaged, empty rules over old open ones, firewall program gone: open that should be shut | 0, 0, 0 | 0, 0, 0 |
| A connection opened under older rules, after better ones load | ends | ends |
| Planted holes noticed | 9 of 9 | 10 of 10 |
| Pairs scanned on all 65,535 TCP ports | 17 | 7, IPv6 addresses only |

The scan of all ports found 8883 from the camera and 8080 from the tunnel, nothing else, and every open port of an unprotected neighbor, as a control. A visitor who borrows a phone's address: 0 of 50 packets arrived, while the same packets from the real phone did.

- **Hand check:** the plan has four openings between networks, so a scan of the server may find 443 from home, 8080 from the tunnel, and 8883 from things. It found 8080 and 8883 and nothing more; 443 from home was tried port by port, on 14 TCP and 9 UDP ports, not with the full scan.
- **Can the test see a hole?** Ten were planted one at a time, among them a forgotten IPv6 rule, a phone network let into the house, and visitors who see each other. All ten were noticed, each at the expected place. One of them, a rules file that lets everything by, never got as far as the scan: the start script refused it. It would not refuse a file that lets everything by in a less obvious way; that is what the plan check and the scan are for.
- **One lock at a time:** with the router wide open, strangers still get nothing from the server. With the server's lock missing, the router alone holds the plan.
- **Damaged rules file, an empty one over old careless rules, or the firewall program itself broken:** nothing passes and the router answers nobody, except at its service socket, which is needed for the repair. When the firewall program is broken, that socket has no filter at all, and the router's network services must not start, or they would switch the ports on again (written in `start.sh`, still to be tried on a router).
- **A connection a visitor had opened under older rules** ends when the new ones load.
- **Internet lost:** satellite cut, the phone network takes over (the change-over was made by the test, a real router must notice by itself). Both cut: screens, names, sensors and camera at home go on.
- **Message broker:** 12 cases, 3 allowed and 9 refused as planned. A sensor cannot ask for a mode, fake a leak or write as another sensor.

## 2. Thirty days without internet and server (SYS-008)

The controls draft against its simulated house, 30 days in steps of 30 s, two people, knob on AUTO, taps used daily, the tanks and the fuel seen to daily. The server dies on day 3, or never was there. SIMULATED.

| Last word of the server | 12 °C outdoors | -15 °C | 36 °C | Water at the taps |
| --- | --- | --- | --- | --- |
| None, or HOME | 21.0 to 25.3 °C | 18.0 to 23.7 | 24.6 to 27.3 | always |
| WINTER | 21.0 to 26.3 | 17.0 to 22.3 | 25.0 to 27.3 | always |
| SAVER | 19.2 to 27.3 | 15.0 to 21.0 | 25.0 to 27.3 | always |
| **AWAY,** which only the controls draft allows | 21.0 to 27.3 | **10.0** to 21.0 | 25.0 to **31.0** | **never again** |

No rule of the simulated house broke and fresh air never stopped. Lowest battery 11%. Without a server or with HOME the numbers are the same as with a server all the time, because no controller waits for it. **The last word stays for ever, though.** So AWAY must go from the server's words, and an old word should run out (list for controls below).

**This proves the logic, not the energy or the water:** sunny days, a simple house, and somebody who refills fuel and water. The dark days are the climate and electrical studies' work.

**Clock:** 1 minute in 30 days asks for 23 ppm or better (CALCULATED). An ordinary crystal is close to that, so a better clock chip goes into the gateway.

## 3. A hijacked home server

Eight ways of asking for the worst, three weathers, with people and without, 1 to 3 days each. SIMULATED. No rule of the simulated house broke, and the knob always won. But:

| With two people at home | Controls draft | With the proposed gateway |
| --- | --- | --- |
| Server keeps asking AWAY, -15 °C outdoors | rooms **10.0 °C**, taps dead | 18.0 °C, taps run |
| The same, 36 °C outdoors | up to **29.8 °C** | 27.3 °C |
| Another mode every 5 s: starts asked of the room unit in a day | up to **6,345** | 87, as when left alone |
| Worst that is left: always SAVER | 15.0 °C in frost, 27.3 °C in heat | the same |
| Room unit starts in a day of always SAVER, -15 °C | 151, against 15 when left alone | the same |

The simulated room unit has no pause of its own between starts; a real one has, so the number shows what is asked, not what a compressor would do.

## 4. Updates

Tests in `tests/test_update.py`, of the update model in `software/update/`:

- Eight kinds of bad file, among them one changed bit, a thief's signature and another controller's program: all refused before anything is written.
- The plug pulled after each write of a long story (update, trial, confirm, back, update, raise the oldest allowed number): the controller always starts a whole, signed program and can finish later.
- Not confirmed by a person within an hour, or after two starts: the old program is back. A program that is still to be confirmed cannot come back later, by hand or by itself.
- 4,000 random stories of updates, going back, confirming and pulled plugs: each ended with a whole, signed program running.
- One place damaged: the controller runs the other, and the next update repairs it. Both damaged: outputs off until a signed program comes by cable.
- A stolen key is struck off by a release signed with the other key.
- Wrong order, alarm, frost, heat, travel, low battery, somebody asleep, or simply not knowing: the tool says wait.

SIMULATED in a model of the flash memory, not on a chip.

## What other designs should take over

**Controls (DEC-025), needed before hardware is chosen**

1. Take AWAY out of `server_may_ask`. Limit changes in the gateway: `software/network/gate.py`.
2. Let a mode asked by the server run out when the server has been silent for a day, back to what the controllers choose by themselves. Now the last one stays for ever, also a hijacker's (section 2). Show "mode asked by the server" on the panel.
   Give SAVER in frost a longer pause between starts of the room unit: 151 a day.
3. Gateway: a small controller of its own, without network, with a clock chip of 2 ppm, sending only its own message number on the bus.
4. No radio in any controller program. **Choose a controller with a newer chip:** the Edge101's original ESP32 holds a single signing key, so a lost key means new boards.
5. Latches for leak, smoke and carbon monoxide outside both program places; relay test at each start.
6. Each controller tells its release number on the bus, and new programs speak the old bus language until all are new.
7. Warning in the cab by the wire in the trailer plug, not by radio.
8. A switch that cuts Starlink, router and server lines, with a lamp. Starlink off by timer at night.
9. Page and lamp names: "danger" may never be shown on the server's screens alone.

**Electrical (DEC-024):** add the router, 4 to 12 W, on half A's 24 V, with a switch of its own for Starlink. Radio and PIN rules for solar controllers and truck charger are in the threat model.

**Layout:** a closed, ventilated place for server, router and gateway out of guests' reach, with the service socket behind its cover; no network or bus socket outdoors.

**Dosing machine (ICD-01):** its screen computer never joins a network, because its page takes commands.

**Parts list:** router, coin cell for the server, clock chip, spare controller, second memory stick.

## Text for the requirements thread, ready to use

> **HZ-70** | Somebody changes heat, water, charging or a warning through the network, a radio of a bought machine or a false update; or a faulty update does it | Occupants | 5 | Controllers without address or radio; gateway that passes three words, slowly; knob beats the server; own PIN and radio off on bought machines; signed updates by cable, one controller at a time, with a way back; alarms and relays without software | SAF-47 | No |

> **SAF-47, Network and updates.** Hazard HZ-70. Owner: Software and controls. *Statement:* Nobody shall be able to start, stop, reset or silence anything in the house from the guest network, from outside or through a radio, and a failed or false update shall not leave the house without its protections. *Pass limit:* All 65,535 TCP ports and the UDP ports in use, IPv4 and IPv6, from the guest network and both outside lines: none of them open on the router, server or any device; the same with the router's rules damaged. The server's worst requests for 3 days in frost and in heat keep rooms between 15 and 28 °C and water running, and the knob ends them in 10 seconds. A changed, unsigned or foreign program is refused in 100% of tries. With the power cut after each write, the controller starts a whole, signed program each time. No bought machine has a default PIN or an unused radio on. *Proof:* VT-18, then the same scan and update tests on the real router, server and one controller. *Basis:* ASSUMED limits; ideas from ETSI EN 303 645, read in part. *Standing:* Met in simulation for ports, requests and update logic, with the proposed gateway, not with the controls draft as it is. Unmet: radios of bought machines, real hardware.

> **SYS-008, Standing:** Passes in simulation for the control logic, 30 days in three weathers (SIMULATED, simple house, refilled daily), if the server cannot ask for AWAY. With the controls draft as it is, a server that dies after asking for AWAY leaves people without water and heat until the knob is turned. Still to be shown: clock within 1 minute, no login on real screens, 30 days of real power and water.

## Checks

- `python3 software/network/firewall.py --check`, `python3 -m pytest tests/test_network.py tests/test_update.py`, `python3 sim/network/lab.py` (Linux, root), `sh sim/network/vm.sh` (the same in a virtual machine), `TH01_CONTROLS=<checkout of the controls branch> python3 sim/network/hijack.py`.
- Results in `sim/network/`: `results-ipv4-reach.json`, `results-ipv4-ports.json`, the same two for IPv6, and `hijack.json`. The tests refuse lab results that belong to older rules.
- **Review.** A separate reviewer found four serious and five medium mistakes. **Fixed and tested again:** with damaged rules the router itself stood open; a program that had failed its trial could come back as "the old one"; one damaged program place blocked all further updates; far away could have reached the real screens; things could send data out through name lookups; the test never tried the phone network's side against inside addresses; the 30-day runs did not use the server's word at all. **Written down as open:** Tailscale does not fit the rules yet. **A second reviewer then looked at the fixes** and found three serious and five medium mistakes in them, all corrected, each with a test: an update right after "go back" could erase the only confirmed program; an empty rules file let older, wide open rules pass as the new ones; the repair socket stayed alive only under the name the test used; connections opened under older rules lived on; a badly written strike-off could lock out every key; four kinds of dangerous plan passed the plan check; the page for far away did not say how old it was. These last corrections have tests, but no third review. The repeat with IPv6 then showed that the first form of the router's new lock hung on a system file that a small computer may lack; it failed shut, and no longer needs it.

## What this cannot show

- **Real boxes.** A router reads rules in its own way, and has holes of its own. The scan must be repeated on it.
- Holes in Home Assistant, its add-ons or the Wi-Fi itself. The lab's servers are dummies that only answer.
- UDP was tried on nine ports, not on all.
- Tailscale: its addresses differ from the ones in these rules, which would refuse it. To be fitted and scanned before use. Its lock, the 24-hour switch, the phone app, Healthchecks, and how fast messages arrive.
- Bluetooth and Wi-Fi of the bought machines: open until each is chosen.
- Somebody with tools inside the house. CAN has no passwords.
- Server and people's own mistakes: a weak password on the screens gives a stranger at home what the owner has, except the controllers.
