# Updates, and the way back

**Concept. The logic below is tested as a model, never on a real controller.** Code: [release.py](release.py) (sign, check, may we now?), [device.py](device.py) (how a controller takes a program and finds back).

## Three kinds, three ways

| What | How it is updated | Way back |
| --- | --- | --- |
| **Six controllers and the gateway** | **By a person, by cable, one at a time.** Never over the network, the bus or by itself | Old program stays on board; a spare controller lies ready |
| Home server | Offered on the screen, a person taps. At home, not before a trip | Two system places, falls back by itself after failed starts, typically three ([Home Assistant](https://developers.home-assistant.io/docs/operating-system/update-system)) SOURCED. Backup before each update for the rest |
| Router, dish, bought machines | Maker's signed file. Security fixes within a month | Router: settings are one file; keep the last maker's file on the stick |

Options for the controllers: **by cable** (chosen: nothing that is on the network can touch them, and it happens once or twice a year), through the bus behind a key switch (handier, but then a hijacked server is one stuck switch away), or by Wi-Fi (fails a must).

## What makes a release

`manifest.json` with a number that only goes up, the size and SHA-256 of each controller's program, the hardware it is for, and the version of the bus language. One signature covers all of it.

- **Two keys.** The daily one and a spare, each on its own stick, with a password, kept apart, never on a computer that is online. Every controller trusts both, so losing one is not the end. If one is stolen, a release signed with the other names it, and each controller strikes it off once a person has confirmed that release.
- **Every builder makes their own keys.** This project's key is not in the repository, and a house built from these files must not trust ours.
- **The chip matters.** The original ESP32 can hold **one** key only and needs chip version 3 ([Espressif](https://docs.espressif.com/projects/esp-idf/en/v5.2/esp32/security/secure-boot-v2.html)). Newer ones such as the ESP32-C3 hold three, and a stolen one can be struck off ([Espressif](https://docs.espressif.com/projects/esp-idf/en/v5.3.6/esp32c3/security/secure-boot-v2.html)) SOURCED. The first candidate, the DFRobot Edge101, has an original ESP32; its version is not given. **So with that board the spare key does not work in the chip's own check.** Choose a board with a newer chip, or accept that a lost key means new boards.
- The chip checks with RSA-3072, the model here with Ed25519. Both signatures go into a real release.

## Putting it in

**Before:** knob on Maintenance, house parked, no alarm, no latch set, battery over half, -10 to 32 °C outdoors, somebody at the panel, nobody asleep, spare controller at hand. `not_now()` lists what is missing, and an unknown answer counts as missing.

**Order: TRV, gateway, GDN, PWR, CLM, WTR, then a week later PNL.** The panel looks a second time at leaks and at the departure list. If both had the new program on the same day, one mistake could sit in both. New programs keep speaking the old bus language until all have them.

For each controller:

1. Plug in the cable. The tool checks signature, hardware and file; the controller checks them again by itself.
2. The new program is written beside the running one. Pulling the plug here changes nothing.
3. Restart. Its relays rest at the hard-wired default meanwhile, about as when it is dead: with WTR the water is off, with CLM fan 1 runs.
4. **The new program is only on trial.** Do the test on the card: starve the watchdog, see the relays drop, press its button, read its line on the panel.
5. Confirm at the controller. **No yes within an hour, or two starts without one: the old program returns by itself.**
6. Watch it for a day before the next one.

**Back again by hand:** cable, "old program". Works until the next update overwrites it, or a dangerous fault has raised the oldest number allowed. **A program that nobody ever confirmed is never used as the way back,** neither by hand nor by itself. If one of the two places is damaged, the controller runs the other and the next update repairs the first.

## When something is broken

| What you see | Do this | Meanwhile |
| --- | --- | --- |
| Screens dark, house normal | Nothing urgent. Restart the server. If it stays dark: new unit, load last backup, about an hour (ASSUMED) | All runs. No messages except the heat alarm |
| Panel names one controller as silent | Alarm reset once. If it returns: old program by cable. If not: swap in the spare, with that controller's program and its label | Table "outputs when it is dead" in the control system's README |
| Both programs in one controller damaged | It stays off, relays at their hard-wired rest. Put in a signed program by cable, or swap the controller | Table "outputs when it is dead" |
| Two or more silent after an update | Stop. Old program into each, last one first | Hand switches. In frost or heat: people first, leave if the alarm card says so |
| No internet, home Wi-Fi works | Nothing for 30 days | Messages wait. Heat alarm's own link: press its test button |
| No Wi-Fi at all | Restart router. Then: reset, load the settings file through the service socket. No file: leave it offline, do not run it with factory settings | House runs. Server refuses strangers by its own lock |
| **Something strange:** modes that change by themselves, unknown device, screens that disagree with the panel | **1. Believe the panel, not the screens. 2. Turn the knob off AUTO. 3. Internet switch off. 4. Pull the gateway cable at the server.** Then new passwords from a clean phone, server from a backup older than the trouble | House runs as with no server |
| Phone lost | Strike it off: server login, tunnel, message service. New home Wi-Fi password if the phone had no lock | |
| Signing key lost | Use the spare key, next release brings a new second one | |
| Signing key stolen | New release signed with the other key, which strikes the stolen one off when confirmed. Old programs signed with the stolen key then no longer start, so do one controller at a time. Until then a thief can sign any number, but must bring it by cable, inside the house | |

**Kept in the house on a stick, in the paper folder:** the running release and the one before, router settings, the server's last backup, this page printed. The stick holds passwords in the backup, so it is encrypted and the password is not on it.

## Backups

Server: every night onto its own card, once a month onto the stick, by hand. Try one each year: a backup that was never loaded is a hope. The controllers have nothing to back up: their settings are part of the signed program.

## For the makers of the real program

- Same tests as `tests/test_update.py`: plug pulled after every write, damaged and swapped files, wrong hardware, not confirmed, both places damaged.
- Latches (leak, smoke, carbon monoxide) live outside both program places, and an update may neither clear nor misread them.
- Outputs stay off until the start code has checked the program. Both places bad: outputs stay off, the watchdog relay stays dropped.
- Radio left out of the program. The chip's debug port shut for good after the trial months, not before.
