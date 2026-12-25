# When a battery drops out in full sun, and the ground panels for wet weather

2026-12-25. Hand sums on ASSUMED parts ([dropout.py](../../electronics/power/dropout.py)). **Not reviewed, no product chosen, nothing tested.**

## 1. The voltage peak

A battery that switches itself off in full sun leaves the chargers pushing into an almost empty bus. The inverter's limit is 66 V; we want at most 63. With one battery for each half, one single trip is enough.

| Into the half when its battery leaves | A | No protection, 20 ms, 5 mF | same, 20 mF | Supercapacitors, stop after 50 ms | stop after 500 ms |
| --- | --- | --- | --- | --- | --- |
| roof | 36 | 140 V | 86 V | 58.0 V | 58.6 V |
| roof, wet-ground converters, truck | 75 | 194 V | 109 V | 59.1 V | 60.4 V |
| roof, post, truck | 89 | 209 V | 116 V | 59.5 V | 61.1 V |

Values above 122 V only show that the panels' own highest voltage would be reached.

| Way | For | Against |
| --- | --- | --- |
| Fast switch with a resistor ([first design](electrical-safety.md)) | light, about 1.5 kg a half; no store | must act within 0.05 ms; no product found; can stick; would have to be built and proven |
| **A row of supercapacitors on the bus** | **nothing has to act in time;** works in frost; even half a second of delay stays under 62 V; its size is measured at every start by the time it takes to fill | about 6 kg a half; 5 minutes to fill at 5 A; 41 kJ and about 2,200 A in a short circuit, so its own fuse, balancing and a discharge contactor |
| Second battery on the bus | the same effect | a second lithium battery with its own frost and fire questions |

**Recommendation: the row of supercapacitors, 26 cells of 650 F** (2.2 V each, far below their 2.7). Smaller cells of 350 F peak at 65 V, too close.

What it needs:
- Its place is on the bus **behind** the battery contactor, or it leaves together with the battery.
- **It keeps the bus alive after the red switch.** So a contactor that closes without current puts a resistor across it: under 10 V within about a minute. Two of them, because one that fails to close is not noticed.
- It is filled by a small current-limited converter before the main contactor closes. **After the red switch the house is dark for about 5 minutes.** To be accepted, or a stronger converter.
- The 58.5 V relay still stops all chargers and latches. The capacitors only win time for it.
- A row that has lost a cell fills too fast: then the start is refused.
- Heat ages it. Not beside the clamp, the inverters' outlets or in a sun-heated box.

## 2. Contactors in the power bay, fuses at the pack

Provisional plan, because no clearance for sparking parts above the outdoor climate unit can be shown. **The drawback: the leads from the pack to the bay stay live after the red switch.** What covers it:

1. **The large fuse sits at the pack's terminals,** for each half, and is chosen for the lead: 150 A, class T, for 2/0.
2. **Plus and minus in two separate, insulating pipes,** each lead with double insulation, no joint on the way. A fuse does not see a weak arc between plus and minus; the distance has to prevent it. The halves stay apart too.
3. **Shortest way, up through the floor straight into the bay,** never through the bed space, a wet area or beside the gas pipe. Sealed, padded passages; clamps every 30 cm or so.
4. **The service plug at the pack ends it all,** with an interlock that opens the contactors first. Reached from outside, standing.
5. **Labels** at the red switch, at the bay door and on the pipes: "Battery leads up to here stay live. Pull the service plug." The same line goes on the card for the fire service.
6. If the battery's own controller can be switched off by wire, the red switch does that too, as a second way. It does not count as proof.

The rear wall box goes. The insulation test of section "What a pack in the floor must have" also covers these leads.

## 3. Ground panels in the wet: judgement on way 1

Way 1: two 24 V panels side by side for each board, own lead, isolated converters in a box at the house that make 120 V. **Electrical accepts it for a bench test, not for connecting. The ban on ground panels stays.**

| Question | Answer |
| --- | --- |
| Shock outdoors | The right idea: at most 29 V and nothing that must switch off in time. Whether the converter really isolates must be measured |
| Battery drops out | The study's 76 V at 20 mF is right; with 5 mF it would be 117. The four converters add about 21 A. The capacitor row above holds that as well, about 59 V |
| Size | 1.3 kW a half against the inverter's 3.0: fits |
| On a post | Off. Shore closes only after proof contacts show both converter contactors open; the red switch opens the same ones. Right |
| **Battery may not charge** (frost, heat, full, fault) | **The converters charge through the inverter, past our solar controllers.** So every "stop charging" signal, the 58.5 V relay and the 80% contact must open their contactors too |
| Inverter stops while they still feed | Four converters and the house's small loads alone for a moment: the 120 V may rise. Unknown; first point of the bench test |
| Earth-fault device for both directions | None found. Good enough for a bench; **without one no connection** |
| Shutting off when the battery is full | Acceptable if we drop them in steps by contactor. It costs some sun |
| Live frame | An isolated lead cannot lift the house frame. A real gain over today |

## 4. Sharing between the halves, and larger roof panels

- **Sharing:** never by a converter between the two batteries. What is left is moving loads: the rooms' climate unit by its changeover, dish and water valves fed from both, the third panel pair on the emptier half. The last is already in our year. **So part of the hoped-for days is already counted; more than that is not worth a new danger.**
- **Larger panels, one pair in a row for each controller:** at most **58 V open voltage and 12 A short-circuit current** each, at 25 °C. That gives 142 V in the coldest hour, under the 150 V of controller and earth-fault device. **Better at most 50 V:** today's 122 V is the figure all our shock sums rest on, and a higher one makes them worse. The 12 A come from the shutdown unit at each panel (15 A with a quarter to spare, from memory). Two pairs on one half then give up to 40 A for charging: fine for 280 Ah, but each controller's limit must be set again.
