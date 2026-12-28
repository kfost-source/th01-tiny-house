# Home server

**Concept. Runs beside a simulated house only.** No real server, gateway cable, phone or wall screen has been tried. The house works without this computer: warmth, water, air and every alarm go on when it is off, hangs or lies. It shows, reminds, keeps the history, and may ask for one of three modes. Results: [home-server.md](../../reports/gate-5/home-server.md). Choice: [DEC-045](../../decisions/DEC-045.md).

```text
 controllers == CAN bus == GATEWAY == serial cable == bridge.py == Mosquitto == Home Assistant == phones, wall screens
                           gate.py + link.py: HOME, SAVER, WINTER and the typed forecast in, everything out, waits for nobody
```

| File | What it does |
| --- | --- |
| `signals.yaml` | The 47 values the screens get, with unit and believable range. Names are those of `software/control/signals.csv` |
| `make.py` | Writes Home Assistant's list of values, checks names, builds the set for the installer |
| `link.py` | The line on the serial cable, for both ends |
| `bridge.py` | Checks each report, tells the screens, carries a wish back, holds messages until the internet is there, sends the sign of life |
| `todo.py` | "What to do now": each alarm with its action and card, danger first |
| `may_we.py` | "May we sleep here tonight?", "May we tow today?": No, or no reason found against it. Always "No" or "No reason found against it", a yes is ruled out ([report](../../reports/gate-5/may-we.md)) |
| `read_handbook.py`, `limits.py` | The first reads the limits for both out of the handbook when the set is built, the second checks them on the server. `read_handbook.py --read` after somebody has compared a new rule |
| `ha/` | Home Assistant: screens, automations, history, web page settings |
| `backup.py` | Nightly, encrypted, opened again before it counts. Keeps 7 days, 5 weeks, 12 months, and the one from before the last update |
| `setup_ha.py` | Makes the accounts without clicking, and switches off what would call companies outside |
| `ha/blind.js` | Covers a screen that has lost the server, so that nobody believes old numbers |
| `install.sh`, `system/` | Puts all of it on a Debian 13 computer. **Still to be run on a real one yet** |

**What the automations do, all of them:** send the house's fixed messages to phones, show danger on every screen, say when the knob blocked a mode, a morning and an evening line and a weekly reminder (off as delivered), and ask for Energy saver when the battery lasts under 60 hours (off as delivered). None of them can open, close or switch anything.

## Installing it

You need a small computer with 4 GB of memory and a 64 GB disk or more, Debian 13 on it, a stick for backups, and the internet once.

1. On any computer with this repository: `python3 software/server/make.py --out home-server`. Carry the folder over.
2. Give the server the fixed address 10.41.40.2 (router 10.41.40.1) and its time zone: `timedatectl set-timezone Region/City`.
3. As root: `./install.sh`. It makes its own passwords and certificates. From then on the computer sends out encrypted connections only; the installer changes Debian's own update addresses to `https` for that.
4. **Write `/etc/th01/backup.key` on paper** and keep it in the house, away from the stick. Without it no backup opens.
5. Plug in the gateway's cable. `udevadm info -a /dev/ttyUSB0` shows its two numbers; put them in `/etc/udev/rules.d/90-th01.rules`, then `udevadm control --reload` and `udevadm trigger`.
6. In `/srv/th01/home/ha/secrets.yaml`: `units` (`us_customary` or `metric`) and the same time zone. Then `systemctl restart th01-ha`.
7. `/opt/th01/th01-server accounts` asks for one owner and two residents. The owner's account is for settings only.
8. On each phone: open `https://10.41.40.2/local/house/house-authority.crt`, install it as an authority. It is limited to the house's own addresses. Then sign in at `https://10.41.40.2`.
9. Stick: `mkfs.ext4 -L th01-stick /dev/sdX1` **deletes what is on it**. Then one line in `/etc/fstab`: `LABEL=th01-stick /media/th01-stick ext4 noauto,nofail,noatime 0 2`. The nightly backup looks for it.
10. Start a backup now: `systemctl start th01-backup`, then `/opt/th01/th01-server state`.

**Messages on phones** are off as delivered; they appear on the screens only. With the Home Assistant app on the phones, open `/srv/th01/home/ha/packages/people.yaml`, take away the marks before the last lines, and put in your phones' names. The installer leaves that file alone from then on. The app's makers carry these messages, so only fixed words are sent. In `/etc/th01/bridge.yaml` name one or two addresses in `internet_check`, so that messages wait for the internet, and the watcher's address in `beat_url` if you choose one.

**A weather service** is off as delivered. It would learn where the house stands, and it can only make the answers of the two pages worse; the forecast is typed in by hand anyway. If you want one: add it on the screens as the owner and give its entity the name `weather.house_forecast`.

**Nights on battery.** On a calm one the house cuts this server's power until morning ([DEC-086](../../decisions/DEC-086.md)). It says so 5 minutes before. `bridge.py` tells the phones and puts up the sign `/run/th01-bridge/rest`, `th01-server watch` stops Home Assistant so that the history is on the disk, and starts it again if the sign goes away. The house knows a calm night only from the forecast typed on the page "May we sleep here tonight?".

**A watcher outside** (`beat_url`) hears nothing on such a night and would raise its alarm. Give it a pause from 10 in the evening to 8 in the morning, or leave it off.

## Everyday work: `/opt/th01/th01-server`

| Word | What happens |
| --- | --- |
| `state` | What runs, the last good backup, the last one on the stick, room on the disk |
| `update 2027.1.0` | Backup first, then the new program. It must give two signs of life through its automations within 5 minutes, or the old program and its data come back by themselves |
| *(any of these)* | While the house rests the server for a night on battery they refuse to start: its power goes within minutes. Morning, or outside power first |
| `back` | The program and the data from before the last update. **What happened since is lost from the history** |
| `restore FILE` | Loads a backup and the program version it was made with. The state before is set aside and kept |

- **Updates of Home Assistant:** at home, never before a trip, once or twice a year and when a security hole is known. Try the version with `sim/server/rig.py` first.
- **Updates of Debian:** `apt update && apt upgrade` once a month.
- **Our own files** (`install.sh` again) may be put in at any time: passwords, accounts, phones and history stay.
- **The certificate** renews itself in the nightly backup when under 60 days are left. The phones need nothing new.
- **New computer:** steps 1 to 3, put the paper's key into `/etc/th01/backup.key`, then `th01-server restore FILE`, then steps 5 (another adapter has other numbers), 9 and 10. The phones go on as before.
- **Once a year:** load a backup on a spare computer and look at it. A backup nobody has opened by hand is a hope.

## When something fails

| You see | Do this |
| --- | --- |
| Black page: "This screen has lost the server" | Panel by the door, printed cards. Wait a minute, then pull the server's plug and put it back in |
| The same at night on battery, after the message "The home server and the dish rest" | All is well: the house saves its battery. The screens come back in the morning, with outside power, or after an alarm that calls people out |
| "This screen does not hear the house" | Believe the panel by the door. Look at the cable between server and gateway |
| "The house stays in ..." | The knob is on another setting than AUTO, or the last change was under 15 minutes ago. A wish made off AUTO is thrown away; turning the knob off AUTO ends an old one |
| "The server's disk is full" | `th01-server state`; delete the oldest files in `/srv/th01/backup` |
| A phone is locked out after ten wrong passwords | Delete its line in `ha/ip_bans.yaml`, restart |
