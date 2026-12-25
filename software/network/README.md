# Network of the house

**Concept. Everything is still to be bought and built.** The plan is one file, [plan.yaml](plan.yaml). [firewall.py](firewall.py) turns it into the rules of the router ([router.nft](router.nft)) and of the home server ([server.nft](server.nft)). Who might attack and how: [threat-model.md](../../safety/threat-model.md). Results: [network-security.md](../../reports/gate-3/network-security.md).

## Picture

```text
 Starlink (bypass) ──┐                     no port open to the outside
 Phone network ──────┤
                  ROUTER ── home ───── phones, laptops ──────► screens on the server, internet
                     ├───── guest ──── visitors ─────────────► internet only
                     ├───── things ─── cameras, wall screens ► message broker on the server only
                     ├───── server ─── HOME SERVER ──────────► outgoing HTTPS only
                     ├───── service ── a socket, normally empty: the router is set up only from here
                     └───── tunnel ─── a phone far away ─────► one page to look at. Off unless switched on

 HOME SERVER ══ one serial cable ══ GATEWAY ══ CAN bus ══ six controllers      (no address, no radio)
                                    in:  HOME, SAVER, WINTER. Nothing else
                                    out: everything the controllers report
 Hard-wired alarms, relays, thermostats: joined to none of this
```

## Six small networks

| Network | Internet | Reaches inside | Why |
| --- | --- | --- | --- |
| home | yes | Screens on the server | A phone can be infected too, so it gets one door, not the whole house |
| guest | yes | Nothing, not even other guests | VT-18 |
| things | **no** | Message broker | A camera that cannot call its maker cannot leak. No name service either: names asked of the outside can carry data out |
| server | HTTPS out only | Camera pictures | A hijacked server must not reach people's laptops |
| tunnel | no | [look.py](look.py), a page of its own that only shows | Far away you see, you do not switch |
| service | no | The router's own settings | Nobody can change the router from Wi-Fi |

**The controllers are on none of them.** They have no network address. This is stronger than any firewall rule, because there is nothing to send a packet to.

Two locks: the router's rules and, on the server itself, a second set. If the router is reset to factory settings, visitors still do not get into the server.

## The one door to the controllers

A small controller of its own between the server's serial cable and the bus. It has no network and is updated like the other six, by cable and by hand. [gate.py](gate.py) is the proposal: three words, at most one change in 15 minutes and 12 a day (ASSUMED). It asks the controls design to drop AWAY from its list, and to put the limit in. The knob always wins.

## Phone messages

- **People's safety does not hang on them.** The separate heat alarm has its own thermometer, battery and phone link (DEC-025).
- **One way.** The house sends, and no answer can do anything. No commands by text message.
- **Fixed words,** [messages.py](messages.py): no names, places or pictures, because the app's messages can be read by the company that carries them ([Home Assistant](https://companion.home-assistant.io/docs/notifications/notification-details/): contents are not encrypted on Google's service) SOURCED.
- **Held while the internet is away,** then sent with danger first and "it began 118 min ago".
- **Silence is the alarm.** Every 5 minutes the server sends a sign of life to a watcher outside. After 20 minutes without one, the watcher tells people. The server stays silent too when it no longer hears the controllers. Planned quiet hours, as in the strict saver, are announced first.
- Watcher, first choice: Healthchecks, 20 checks free ([price page](https://healthchecks.io/pricing)) SOURCED. It would be a new account, so the owner decides.

## Looking in from far away

| Option | Who else is needed | Main problem | Score |
| --- | --- | --- | --- |
| Open a port to the server | nobody | Starlink shares addresses between customers, so it does not work on IPv4 ([Twingate](https://www.twingate.com/blog/starlink-cgnat)) SOURCED, and it puts the server on the open internet | fails a must |
| Cloud of the server's maker | one company, monthly fee | They carry the login page to the internet | 2.8 |
| Own WireGuard tunnel over IPv6 | nobody | One open port, a changing address, and no use where the phone has only IPv4 | 3.0 |
| Own WireGuard tunnel through a rented server | a hosting company, monthly fee | One more computer to keep safe | 3.1 |
| **WireGuard tunnel built by Tailscale, with its device lock** | one company, free for 6 people | They see when devices are online. With the lock on, they cannot add a device by themselves ([Tailscale](https://tailscale.com/docs/features/tailnet-lock.md)) SOURCED | **3.9** |
| No remote access, messages only | nobody | You cannot look | **works today, and the setting the house starts with** |

Scores ASSUMED: safety 40%, works from anywhere 25%, upkeep 20%, cost 15%.

**So:** messages only at first. The tunnel is a switch that is off, goes off again after 24 hours, and lights a lamp on the panel's page. Its far end is the router, which lets it reach one page and nothing else, whatever the tunnel company does.

**Why a page of its own.** An owner's account in Home Assistant may do everything, and an account that may only look is not something it promises firmly ([its own notes](https://developers.home-assistant.io/docs/auth_permissions)) SOURCED. So the tunnel never reaches the real screens. [look.py](look.py) answers one request, "show", and has no way to ask the house for anything.

**Not ready for Tailscale yet.** These rules expect the far phone at 10.41.50.x. Tailscale gives it an address of its own, from 100.64.0.0/10 ([maker](https://tailscale.com/docs/reference/reserved-ip-addresses.md)), and may put the router's address in its place ([maker](https://tailscale.com/docs/reference/troubleshooting/network-configuration/disable-subnet-route-masquerading.md)) SOURCED. As they stand, the rules would refuse it: shut, not open. The tunnel's range in `plan.yaml` and that setting must be fitted, and the scan repeated, before it is used. **Do not open more to make it work.**

**Never reachable from outside, tunnel on or off:** valves, pumps, heaters, fans, battery, chargers, inverters, alarm resets, READY, the mode, dosing, controller programs, the router's settings, the message broker, cameras directly, any locks added later.

## Without the internet

| | Goes on | Stops |
| --- | --- | --- |
| Heat, air, water, alarms, garden, READY list | yes | |
| Screens and history at home | yes, over home Wi-Fi | |
| Sensors, wall screens, cameras | yes | |
| Heat alarm's message to people who are out | yes, own phone link, if there is coverage | |
| Weather forecast | | Outside screens and warnings then use the house's own thermometer |
| Messages, looking in | | held, then sent |

For 30 days without help:

- **No login may need the internet.** Accounts live on the server.
- **Clock:** the brief of SYS-008 is 1 minute in 30 days, which is 23 parts per million (CALCULATED). An ordinary clock crystal, 20 ppm (ASSUMED), uses 52 s of the 60. A DS3231, 2 ppm at room temperature ([maker](https://www.analog.com/media/en/knowledge-bundles/ds3231.md)) SOURCED, uses 5 s. So one such clock sits in the gateway and gives the time to all. The Home Assistant Green needs its coin cell fitted, or it wakes without a clock ([maker](https://support.nabucasa.com/hc/en-us/articles/25141580918941-Why-is-there-an-optional-CR2032-battery-Do-I-need-to-add-one)) SOURCED.
- **Certificate of the screens:** made at home and valid for a year. Public ones shrink from 90 days to 45 by 2028 ([Let's Encrypt](https://letsencrypt.org/2025/12/02/from-90-to-45)) SOURCED, too close to a month offline. Each phone installs ours once. To be tried on real phones.

## Router

| | Open files | Power at 24 V | Phone modem | Sockets | Way back | Score |
| --- | --- | --- | --- | --- | --- | --- |
| Starlink's own box | no | in the dish | no | 1 | maker | fails a must: no such rules |
| **Teltonika RUTX11** | partly, built on OpenWrt | straight, 9 to 50 V | yes | 4 | maker's file by cable | **3.8** |
| OpenWrt One | yes, board too | needs a USB-C converter | no, extra box | 2, needs a switch | second start chip, cannot be spoilt by an update | 3.5 |
| Teltonika RUT241 | partly | straight, 9 to 30 V | yes | 2 | maker's file | 2.9 |

RUTX11: 456 g, 115 x 95 x 44 mm ([datasheet](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/8871/rutx11-datasheet.pdf)), 3.5 W idle to about 12 W ([maker's table](https://wiki.teltonika-networks.com/view/RUTX11_Power_Consumption)), $366 at [one shop](https://gridconnect.com/products/teltonika-rutx11-cat6-industrial-cellular-router-with-dual-sim-and-wi-fi) SOURCED. The [OpenWrt One](https://www.cnx-software.com/2024/10/02/buy-openwrt-one-wifi-6-router-filogic-820-soc/) was $89 at launch SOURCED. Scores ASSUMED: rules 30%, few boxes 25%, way back 20%, open 15%, cost 10%. **Still to be bought, and these rules still have to run on either.** Whether RutOS takes an nftables file as it is, is UNKNOWN: if it does not, take the OpenWrt One with a switch and a phone modem.

**Power (SOURCED parts, CALCULATED sum):** server 1.7 to 3 W ([datasheet](https://green.home-assistant.io/resources/Green_v1.1_Datasheet.pdf)), router 3.5 to 12, Starlink Mini 25 to 40 ([sheet](https://starlink.com/public-files/specification_sheet_mini.pdf)): 30 to 55 W. The electrical design counts 45 W for server and Starlink. **The router was missing there.** Switching Starlink off from 23 to 6 h saves about 0.23 kWh a day (7 h at 32 W); the phone network carries the messages meanwhile. The newer Mini 2 is given as 19 W on average ([sheet](https://starlink.com/public-files/specification_sheet_mini2.pdf)) SOURCED.

**Weight:** 2.8 kg for server, router, dish with stand and one spare controller (SOURCED parts), plus about 2 kg of cable and covers (ASSUMED), inside the 12 kg already counted.

## Setting it up

1. `python3 software/network/firewall.py` writes the rules; `--check` fails if somebody changed only one side.
2. Router: load [start.sh](start.sh) at start. **Everything is shut, the router itself too, until the whole file is in force.** If the file fails, only the service socket answers, for repair. If the firewall program itself fails, all ports but that socket are switched off. Needs nftables with the log, fib and connection-tracking parts.
3. No port forwarding, no UPnP, no WPS, no maker's cloud. Guests kept apart from each other in the Wi-Fi settings.
4. Server: load `server.nft`; broker with [broker.conf](broker.conf) and [broker.acl](broker.acl); `look.py ADDRESS 8080 FILE` under a user of its own that can read that one file and nothing else. Sensors are given the server's address, not a name.
5. Run the checks of the report again on the real router. A rule that was right in the lab proves nothing about a box that reads it differently.
