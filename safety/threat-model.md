# Threat model: who could reach the house through a wire, a radio or an update

**Concept. Nobody qualified in security has looked at it, and everything is still to be built.** Design: [software/network/README.md](../software/network/README.md). Updates and recovery: [software/update/README.md](../software/update/README.md). Tests: [network-security.md](../reports/gate-3/network-security.md). Decision: DEC-033.

## What must hold, whatever happens

1. **Nobody gets hurt.** Alarms, water shut-off, fresh air, heat and the ways out never need the network, the server or an update.
2. **From outside, nothing in the house can be started, stopped, opened, reset or silenced.**
3. What people do at home, when they are out, and where the house stands stays private.
4. The house keeps running for 30 days without the internet (SYS-008).

## What is worth protecting

| What | Worst use of it |
| --- | --- |
| Six controllers on the CAN bus | Water, heat, air and charging do the wrong thing |
| Their programs | The same fault in all six at once |
| Settings of chargers, climate units and other bought machines | Battery charged wrongly, cooling off on a hot day |
| Home server: history, cameras, phone links | Shows when nobody is home. Says "all is well" when it is not |
| Router | The way to everything else |
| Signing key | Lets a false program look like ours |

## Who, how, and what stops it

L and H from 1 to 5, ASSUMED: how likely it is that somebody tries, and the harm if nothing stopped them.

| Who | Way in | L | H | What stops it | Tried? | What is left |
| --- | --- | --- | --- | --- | --- | --- |
| Scanner on the internet | Any open port | 5 | 4 | No port is open to the outside, on either line, IPv4 or IPv6. The tunnel is opened from inside | Lab, all TCP ports | Holes in the router's own software. Updates |
| Neighbor on the provider's network | Sends straight to our inside addresses | 2 | 4 | Dropped before anything else | Lab | |
| Visitor with an infected phone | Guest Wi-Fi | 4 | 4 | Guests reach the internet only, not each other | Lab | They can fill the line; set a speed limit |
| Our own infected phone or laptop | Home Wi-Fi | 4 | 3 | It reaches one page of the server, with a login. The router is set up only from a socket that is normally empty | Lab | **It can do what its owner can do on the screens.** The server's login matters |
| Hijacked home server | Hole in an app or add-on | 3 | 4 | Gateway passes a few words, a person's knob beats them, no program of a controller goes this way | Simulated house | **It can lie on the screens and in messages.** See "What a hijacked server can do" |
| Camera, plug or sensor with bad software | Its maker's cloud | 4 | 2 | No internet at all for things; no name service either; they may only talk to the message broker under their own name | Lab | Pictures: a switch cuts the camera's power |
| Someone nearby with a phone | **Bluetooth or Wi-Fi of bought machines** | 3 | 4 | Rules below, machine by machine | **No** | Open until each machine is chosen and tried |
| Someone nearby with a jammer | Wi-Fi, phone network, satellite | 2 | 3 | Nothing that matters uses radio, except messages to people who are out | Lines cut in the lab | A jammed phone network silences the heat alarm's message. The siren still sounds |
| Thief or guest indoors, or at an outside locker | Plugs into the bus, the server or a controller | 2 | 4 | No bus or network socket outdoors or in the guest's reach. Controllers and gateway behind a screwed cover | No | **CAN has no passwords.** Whoever is inside with tools can do anything, as with any house |
| Bad or false update | Swapped file, stolen account, our own mistake | 3 | 5 | Signature, one controller at a time, trial start, way back, panel last | Test, plug pulled at each step | A mistake that we sign ourselves. The hard-wired layer |
| Maker who closes a cloud or changes an app | Forced update | 4 | 2 | Nothing we need uses a maker's cloud. Remote access and messages are the only outside services | Lab, both lines cut | |
| Lost or stolen phone | Its login and tunnel key | 3 | 2 | Phone lock; both are struck off in one minute (recovery list); far away it can only look, at a page that has no buttons | Page: test | |
| Whoever runs the message or tunnel service | Reads or fakes traffic | 2 | 3 | Messages use fixed words with no name or place. The tunnel is encrypted from end to end, and new devices need a signature of ours | Words: test. Tunnel service: **no** | They see that a house exists, and when it is online |

## What a hijacked server can do (SIMULATED)

The controls draft lets the server ask for HOME, AWAY, SAVER or WINTER with the knob on AUTO. No rule of the simulated house breaks in any of the attacks tried. Two things are still not good:

- **AWAY while people sleep there:** taps dead, rooms down to 10 °C at -15 °C outdoors, up to 29.8 °C on hot days. So the server should lose that word. AWAY is set by hand when leaving.
- **A new mode every 5 seconds:** thousands of starts a day asked of the room unit. So the gateway should pass one change in 15 minutes and 12 a day.

With both, the worst is SAVER: 15 °C in hard frost, 27 °C in heat, water running, and up to 151 starts a day asked of the room unit in frost, against 15 when left alone. A person turns the knob and it is over.

**It can also lie.** So danger must never be shown on the server's screens only (already so in DEC-025), and people who are out get their heat message from the separate alarm.

## Bought machines with a radio or a network plug

A rule for each before it is switched on. Kept as a list, because one forgotten default password undoes the rest.

| Machine | What it has | Rule |
| --- | --- | --- |
| Solar controllers, if Victron SmartSolar | Bluetooth. PIN on the sticker, or **000000 if none is printed, and again after a reset** ([maker](https://www.victronenergy.com/media/pg/VictronConnect_Manual/en/connecting.html)) SOURCED | Own PIN, then Bluetooth off. It can be switched on again by cable |
| Truck charger Orion-Tr Smart | Bluetooth | Set it up, then off. **For good: on this one it cannot be switched on again** ([maker](https://www.victronenergy.com/media/pg/VictronConnect_Manual/en/application-overview.html)) SOURCED. So own PIN first, and off only after the trial weeks |
| Solar controllers, if MidNite Classic | Ethernet socket with web access and Modbus on port 502 ([manual](https://cdn.shopify.com/s/files/1/0079/6003/5417/files/classic_manual_Rev_1933E.pdf)) SOURCED. Whether it asks for a password is UNKNOWN | No cable in it. A plug with a cover |
| Inverters, batteries | Service ports. Whether these batteries have a radio is UNKNOWN | Read the manual before buying. No cloud box |
| Climate units | Wi-Fi for the maker's app, on many of this kind | Never join it to a network. Take the radio stick out if there is one |
| Six controllers, first candidate DFRobot Edge101 | Wi-Fi, Bluetooth, Ethernet ([maker](https://www.dfrobot.com/product-2934.html)) SOURCED | Radio left out of the program, nothing in the Ethernet socket |
| Dosing machine's own screen computer | A page that takes commands (ICD-01) | Never on any network: no cable, radio off |
| Router | Knows its place by satellite | Position off, or used for the clock only |
| Separate heat alarm | Phone link to its maker's service | Good password. It can only report. Test each month |
| Starlink | Knows where the house is | Cannot be avoided. Account with a second factor |
| Cab warning, if by radio | Can be jammed or faked | **Use the wire in the trailer plug** |

## Rules for people

- Every password is our own and different; the router, server, tunnel and Starlink accounts have a second factor where the maker offers one.
- Wi-Fi names say nothing about the house or its people. The guest password is changed after a visit.
- Cameras are optional. They look outdoors or at the garden, never at the bed or bath, and a real switch cuts their power. No microphone.
- No real name, address, key or password goes into the public repository. Each builder makes their own keys.

## Not covered

Attacks on the chips themselves, on the truck, on card or shopping accounts, and somebody with time and tools inside the house. No outside test has been made; one belongs in Gate 6, on the real router and server.
