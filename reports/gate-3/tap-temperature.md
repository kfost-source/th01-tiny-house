# SAF-18: how hot can the water at the taps get, and what stops it

2026-12-25. Desk study. One separate review, 7 findings, acted on in this text; the corrections still need a second review, and the script still holds the first version of the change. Hand sums from published limits; everything is still to be bought, tested and measured.

**Result: today's design does not meet SAF-18.** At the shower 17 of 18 single events do not pass, at the basin 14 of 18. Two reasons stand out. **49 °C is the setting, but also the limit.** A mixer may drift 2 °C (SOURCED), so a 49 °C setting can give 51. **When the cold water stops, hot water does not.** The heater has its own pressure vessel. It still pushes out about 1.2 L, or 15 seconds of shower (CALCULATED).

**No change is shown to pass yet.** The best one found has all taps at 43 °C, one more mixer at 45 °C for the whole hot side, and small changes listed below. In the script it passes every single fault, but only with the tank at 60 °C and with two guesses about how the mixer shuts. At 54 °C in the tank, which SAF-12 allows for up to 2 hours, four events at the shower are open again. 12 of 124 pairs of faults at the shower fail even in the script's version. **The loop shower heater does not pass with one stuck switch; leave it out,** as already planned.

Run it: `python sim/safety/tap_temperature.py`. Every row is in [tap_temperature.txt](../../sim/safety/tap_temperature.txt), every input with its source in `tap_temperature.yaml`. Facts come from **W** = `gate1/dark-days` at 9877817 (newest water draft, unmerged) and **M** = this branch at 67f9761. The rule "60 minutes at 60 °C every time" is in `interfaces/status.md` on M (M-20), review still due.

## How fast it burns

| Water | Adult, deep burn | Child, deep burn |
| --- | --- | --- |
| 49 °C | about 10 min (CALCULATED); [CPSC](https://www.cpsc.gov/s3fs-public/5098-Tap-Water-Scalds_0.pdf) says 5 min (SOURCED) | about 2.5 min (CALCULATED) |
| 60 °C | 5 s (SOURCED) | [1 s](https://www.sa.gov.au/topics/energy-and-environment/safe-energy-use/hot-water-safety) (SOURCED) |
| 70 °C and more | 1 s or less (SOURCED) | 1 s or less (ASSUMED) |

Adults: Moritz and Henriques 1947, read [second hand](https://pmc.ncbi.nlm.nih.gov/articles/PMC11076053/). Children: a [quarter of the adult time](https://www.canada.ca/en/public-health/services/water-temperature-burns-scalds.html). That is a rule of thumb; the first source says no such figures were ever established for children. We count 5 s to get away (ASSUMED). **So 60 °C burns before a person can react. SAF-18 allows 5 seconds after losing the cold; that is too long for a child.**

## What happens today

All CALCULATED. "Not shown" means outside what a maker promises, or no product chosen; full hot water is then counted. It does not mean it will happen.

| Event | Shower | Basin | What stops it | Noticed |
| --- | --- | --- | --- | --- |
| Thermostat stuck on, 20 to 39 min later | 88 °C, still to be shown | 88 °C, still to be shown | Nothing for sure: mixers are made for 85 °C at most | Nobody |
| Mixer stuck on hot, or its check valve leaks | 60 °C, **fails** | 60 °C, **fails** | Nothing | The person under it |
| Leak alarm, frost valve or pump stop during use | 60 °C for 15 s, still to be shown | 60 °C for 36 s, **fails** | Vessel runs empty | The person |
| Cold zone valve of the shower shuts | 60 °C without end, still to be shown | not shown (the script says 48.9, but this mixer already gives 51 in normal use) | A mixer that shuts; none chosen for the shower | The person |
| Drinking tank empty, pump pushes air (ASSUMED) | 60 °C, up to 15 L, still to be shown | still to be shown, the same | The same | Sputtering |
| Top-up valve stuck open, kitchen on | 60 °C, still to be shown | 60 °C, still to be shown | Flow under the mixer's minimum | Weak stream |
| Thin stream | 60 °C, still to be shown | 60 °C, still to be shown | The same | Nobody |
| Limit stop moved up | 52 °C, **fails** | 52 °C, **fails** | Nothing | Nobody |
| Normal use, hottest setting | 51 °C, **fails** | 51 °C, **fails** | The setting is too high | Nobody |

Losing the hot water only gives a cold shower. The kitchen behaves like the basin, except that it keeps enough flow with a stuck top-up valve. SAF-18 sets a figure for shower and basin only.

- **A normal action takes away the cold.** At 95% in the grey tank W shuts shower and basin. The only zone valves drawn are on the cold side. Hot water keeps its pressure.
- **Hot water can also come through the cold pipe.** W draws no check valve at the heater's cold inlet, and does not say where the vessel sits. When the main valve shuts, the vessel can push tank water back into the cold pipes. **No mixer can cool that.** This is why the basin fails with a sound mixer. Worst reading, ASSUMED.
- **The worry about 60 °C hot and 49 °C mixed is right, but close.** The [Caleffi 521342A](https://s3.amazonaws.com/s3.supplyhouse.com/product_files/Caleffi-521359A-Install.pdf) promises to shut only if the hot water is 10 K hotter than the mixed. We have 11 K. At 58 °C in the tank the promise is gone. At 43 °C it holds down to 53 °C (SOURCED limits, CALCULATED).

## The change

| Step | Why | Weight, price |
| --- | --- | --- |
| Set shower, basin and kitchen to **43 °C** | 45 to 46 °C at worst | none |
| **One more Caleffi 521342A at 45 °C,** right behind the hot valve XV-105 | If a tap's mixer sticks, 48 °C at most. If this one sticks, the tap's mixer still works | about 0.6 kg (ASSUMED, a third of W's 1.8 kg for three), $121.63 (SOURCED, `bom/replacements.md`) |
| Check valve at the heater's cold inlet; two in a row in the new mixer's cold pipe | No hot water in the cold pipes | not searched |
| Hand-reset heater cut-out at **80 °C or less** | Mixers are made for 85 °C at most. The maker's own switch opens near 88 | W counts the part, without a setting |
| Basin, kitchen and shower valves that are open or shut, 2.5 L/min or more | No warm stream too thin for a mixer | not searched |
| Top-up valves held to about 1.5 L/min | Leaves the shower 3 L/min if one sticks | small orifice, not searched |
| Leak alarm, frost stop and grey-tank stop shut **XV-105 first**, by wire | Not counted in the sums, a free extra | none |

In the script 21 of 21 single events then pass at shower and basin. **That is not enough to say the change works:**

- **The new mixer needs hot water of 55 °C or more** to shut (10 K over 45), the Rada 55 °C too. The tank may be at 50 to 55 °C after a second shower. **So the hot valve XV-105 must also shut below about 57 °C, without software.** Not in the script.
- **"48.9 °C at most" and "shuts completely" are guesses,** taken from the test form for shower valves. The maker of the Caleffi gives neither. If it lets 60 °C pass for 2 to 5 s, a child is burnt. If a trickle of 1.9 L/min stays, as that form allows, five events fail at every tap.
- **The tap mixers then work outside their maker's range:** they ask for 49 °C hot water and get 45, with 2 K where shutting needs 10. In normal use the new mixer alone protects; the tap mixer helps only when hotter water arrives.
- **Frost:** the new mixer has check valves in both inlets. They keep 0.75 L in the hot pipes from draining back, and so does shutting XV-105 first. A drain and an air inlet on the hot side are needed; none is drawn.
- **The heater's vessel and relief valve must sit on the heater's side of the new check valve,** or the water has no room to expand (SAF-34).
- **Type:** a mixer at the heater is usually ASSE 1017, one near the tap 1070 ([ASSE guide](https://iapmo.org/media/pbfltxqk/asse_guidelines_for_temp_control_devices.pdf)). Ask a plumber which this one may be.

**A second choice, a limiter behind each mixer:** [Cash Acme 24718](https://zoro.com/cash-acme-inline-hot-water-shut-off-12in-145-psi-24718/i/G6154872), $52.15, trips at 47 °C ± 1, works from [0.1 bar](https://bim.rwc.com/item/thermostatic-mixing-valves-tmv/tmv-tafr-lf/24718) (SOURCED). It keeps the hot pipes at 60 °C, which is better against Legionella. But it may take 5 s and then leaves a trickle of up to 0.95 L/min at any temperature. Three single faults end in that trickle, so it does not meet SAF-18 as written.

## A shower valve for low pressure

- **ASSE 1016 type with a stated low working pressure: still to be found.** The [Powers e700](https://watts.com/dfsmedia/0533dbba17714b1ab581ab07a4cbb521/36441-source/es-p-e700) is ASSE 1016 and takes 88 °C hot water and only 5.5 K difference. It needs 3.8 L/min, so the 3.5 L/min head is out. Its sheet names no lowest pressure and was rated at 3.1 bar. Ask the maker.
- **Nearest by numbers: [Rada 215 T3 C](https://www.radacontrols.com/media/55124/p5714_1_rada_215_t3_c.pdf):** from 0.15 bar and 3 L/min, hot water to 85 °C, 12 K difference, 2.36 kg (SOURCED). Stated to shut [within 2 s](https://www.showerspares.com/downloads/rada_215-t3_dk_1.0.407.06.3.pdf) if either side fails. [£769.67](https://tapsempire.co.uk/product/rada-215-t3-c-thermostatic-mixing-valve). **It has British TMV3 approval, not ASSE 1016,** so an inspector here may refuse it. The sums use it.

## The loop shower heater

One pass at 1.7 kW warms 8 L/min by 3 °C, 4 L/min by 6 °C and 2 L/min by 12 °C (CALCULATED). No heater is chosen; its size (0.5 L), stored heat and delays are ASSUMED.

| Event | Peak at the hand shower | Stopped by |
| --- | --- | --- |
| Screen clogs to 2 L/min / pump stops, then runs | 42 / 48 °C | Flow switch |
| **Flow switch stuck, pump stops, then runs** | **55 °C for 2 s** | 45 °C cut-out, too late for the water inside |
| **Cut-out stuck, water cools 2 K a round instead of 3** | **51 °C and rising** | Nothing |
| Hot cleaning run with stuck cut-out / both stuck, screen clogged | 71 / 68 °C and rising | Nothing |

**W names no thermostat.** The hand-reset cut-out would then trip in normal showers, after about 4 minutes if the water cools only 2 K. A 42 °C thermostat of its own and a heater holding 1.5 L pass both single faults (45.6 °C at worst, CALCULATED).

## Conflicts

- **SAF-12, Legionella:** the pipes behind the new mixer hold 0.75 L at 45 °C or less. The CDC figure in the water report asks for more than 49 °C in hot pipes, and these can no longer be flushed with 60 °C water. A water specialist must choose between this and the trickle. The tank itself keeps its 60 °C for 60 minutes.
- **SAF-34** allows the cut-out up to 90 °C. The mixers need 80. If thermostat and cut-out both stick, 99 °C water reaches the taps and nothing is promised.
- **SAF-18 itself:** it allows hot water for 5 s, and says nothing about a trickle. ASSE 1016 lets [1.9 L/min](https://iapmo.org/media/huwj3vcz/lerf-1016-2017.pdf) keep running after the cold is lost. Proposal: 49 °C at all times, with a trickle limit of 0.12 L/min as in the [British site test](https://www.radacontrols.com/media/pv4d5qj0/rada-a-kohler-company-tmv3-requirements.pdf).
- **Plumbing code:** a mixer further back does not replace the shower valve. It is the second barrier here, not the first. **M-32:** the heater's own vessel solves that one and causes the 1.2 L here; keep it.

## Test by one person, about 5 minutes each (SAF-41; times ASSUMED)

Use a fast digital thermometer in a cup, never a hand. Every 6 months (ASSUMED; [Rada](https://www.showerspares.com/downloads/rada_215-t3_dk_1.0.407.06.3.pdf) asks for a setting check every 6 and a full test every 12), after frost, and after any work on the pipes.

| Part | Test | Good |
| --- | --- | --- |
| Setting, shower and basin | Hottest setting, 1 minute | 43 °C, 45 at most |
| New mixer | Warm water on, shut its cold lever | Stream stops within 5 s, never over 49 °C |
| Shower and basin mixer | Set to 35 °C, open the kitchen tap, then turn to coldest | Stays within 2 °C, then runs cold |
| Check valves | After an hour at rest run only cold: no warm water. Then shut the main valve and XV-102, open only cold at the basin | Stops; less than 0.5 L comes |
| Heater cut-out | Test button if the part has one | Clicks, needs a reset. Otherwise a replacement date (SAF-41) |

**The new mixer hides a stuck tap mixer:** 45 °C arrives instead of 43. Only this test finds it. The new mixer needs a lever on its cold pipe, which no drawing has.

## Weak points

- Real mixers are still to be tested at 1.0 to 1.8 bar. All limits come from makers' sheets and blank test forms; the ASSE standards themselves are UNREAD.
- The sum has no heat loss, no pipe delay and no mixing in the pipe. Vessel charge, air pushing the tank empty, and all loop heater data are ASSUMED.
- **First test to do:** one tank, one pump, two mixers, shut the cold, fast thermometer, ten times at 1.0 and 1.8 bar.
