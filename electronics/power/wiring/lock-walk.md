<!-- written by lock_walk.py, do not edit -->
# The start lock, every order of switching

SIMULATED by `electronics/power/lock_walk.py` on the lines of `wiring.yaml`. A way past means: the box can be started by its button although a trip, a refusal or a danger lies behind and nobody has turned the key since.

Circuit and program: `2cfac24d2245cfcd`. The first and the last row try every single fault; the others the faults between their sensors and the lock, because all the rest is the same.

**What the walk takes for granted**

- The windows of 4 1/2 and 10 minutes end in both ways at the same moment. One that ends earlier leaves BOX dead, because it needs both stop relays (lines 127 and 128).
- One fault at a time. Two faults together are outside the walk.
- The maker's box obeys its interlock loop and its button.
- The proof RUNS opens in the moment the box opens, for whatever reason; two devices a half. Such a proof is still to be found and to be tried with every kind of trip. A closing shorter than about 10 ms, too short for any relay, stays unseen.
- The box's 'allowed' contacts may say anything at any moment. A half that is switched off while both are taken back counts as one that switched itself off.
- A welded contactor of the box holds both proofs closed at once. It is outside this walk and has a test of its own: START is dead, and our own cut-off opens when the box takes back both 'allowed'; in frost only the hand switches, gas and 75 °C open it.
- The key switch has one changeover contact for each way in a block of its own, so 'at rest' and 'turned' are never closed together and one jam reaches one way.
- A box that refuses without closing may be asked again inside the 60 s BOX window, because the first tap clears an old code. Once it has closed, however short, it counts as a start.
- A box that opens inside the second and a half after our own OFF counts as switched off.
- Inside that time nobody switches on again, presses START or turns the key.
- The professional turns the key after the danger has gone and the cause is mended. Turned too early, left turned or turned while the half runs: walked with all parts well. Together with a fault: the professional sees to it that the box's lamp is dark first.

| Danger, buttons | All parts well: states | Way past | Single faults | States | Faults with a way past |
| --- | --- | --- | --- | --- | --- |
| Battery under 45 °C, same probe as 53 °C, half A | 1,280,796 | none | 290 | 208,986,400 | none |
| Battery under 53 °C, own probe a half and way, half A | 1,280,796 | none | 38 | 27,386,232 | none |
| Power bay heat, 75 °C, two switches a half, one a way, half A | 1,249,692 | none | 40 | 27,473,456 | none |
| Battery under 45 °C, same probe as 53 °C, half B | 1,280,796 | none | 38 | 27,386,232 | none |
| Battery under 53 °C, own probe a half and way, half B | 1,280,796 | none | 38 | 27,386,232 | none |
| Power bay heat, 75 °C, two switches a half, one a way, half B | 1,280,796 | none | 38 | 27,386,232 | none |
| Battery gas detector well, no gas | 1,376,764 | none | 38 | 30,499,336 | none |
| No water at the batteries, own tape for each way | 1,280,796 | none | 38 | 27,386,232 | none |
| Wheel heat, four sensors, own set for each board | 1,280,796 | none | 38 | 28,045,112 | none |
| Heat under the house, 60 °C, own loop for each half and board, half A | 1,280,796 | none | 38 | 28,045,112 | none |
| Heat under the house, 60 °C, own loop for each half and board, half B | 1,280,796 | none | 38 | 28,045,112 | none |
| Battery under 45 °C, same probe as 53 °C, half A; buttons outside | 1,280,796 | none | 290 | 208,986,112 | none |
