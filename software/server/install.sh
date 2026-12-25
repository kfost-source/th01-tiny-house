#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-or-later
# Puts the home server's files in place on a small computer with Debian 13. Run as root from the unpacked set:  ./install.sh
# Again later: brings newer files, keeps passwords, accounts, history and settings. --root DIR only lays the files out below DIR, for a test.
set -eu
here=$(cd "$(dirname "$0")" && pwd); R=""; [ "${1:-}" = --root ] && R=$(cd "$2" && pwd)
live() { [ -z "$R" ]; }
need="ca-certificates python3 python3-yaml python3-paho-mqtt python3-cryptography mosquitto podman nftables openssl"
if live; then
  [ "$(id -u)" = 0 ] || { echo "run as root" >&2; exit 1; }
  # shellcheck disable=SC2086
  dpkg -s $need >/dev/null 2>&1 || { apt-get update && apt-get install -y --no-install-recommends $need; }
  for u in th01-bridge th01-look; do id "$u" >/dev/null 2>&1 || useradd --system --no-create-home --shell /usr/sbin/nologin "$u"; done
  [ -e /srv/th01/home/ha/.storage ] && [ -e /etc/th01/backup.key ] && systemctl start th01-backup.service      # a fresh backup before anything changes
fi
own() { if live; then chown "$1" "$2"; fi; }
umask 022
E=$R/etc/th01; H=$R/srv/th01/home; S=$H/secrets; mkdir -p "$E" "$S" "$H/ha/tls" "$H/broker" "$R/srv/th01/backup" "$R/etc/systemd/system/mosquitto.service.d" "$R/etc/mosquitto/conf.d" "$R/etc/udev/rules.d" "$R/media/th01-stick"
chmod 700 "$R/srv/th01/backup"; own root:th01-bridge "$E"; chmod 750 "$E"
# programs: the new folder is made whole first, then takes the old one's place
rm -rf "$R/opt/th01.new"; mkdir -p "$R/opt"; cp -r "$here/th01" "$R/opt/th01.new"; rm -rf "$R/opt/th01.old"; [ ! -d "$R/opt/th01" ] || mv "$R/opt/th01" "$R/opt/th01.old"; mv "$R/opt/th01.new" "$R/opt/th01"
# passwords made here, once. Nobody has to know them, except the backup's: write that one on paper
secret() { [ -s "$1" ] || (umask 077; openssl rand -base64 24 | tr -d '/+=\n' > "$1"); }
secret "$S/broker-gateway.pw"; secret "$S/broker-app.pw"; secret "$S/broker-screen.pw"; secret "$E/backup.key"      # all but the last travel in the backups, so that a restored server still fits its phones and sensors
B=$H/broker; if [ ! -s "$B/broker.passwd" ]; then (umask 077; for u in gateway app screen; do printf '%s:%s\n' "$u" "$(cat "$S/broker-$u.pw")"; done > "$B/new"; mosquitto_passwd -U "$B/new"; mv "$B/new" "$B/broker.passwd"); fi
cp "$here/th01/network/broker.acl" "$B/broker.acl"
# certificates: our own small authority, whose certificate each phone installs once, and one for this server, valid a year
TH01_ROOT=$R sh "$here/system/th01-server" cert >/dev/null
sed "s|^password_file .*|password_file /srv/th01/home/broker/broker.passwd|; s|^acl_file .*|acl_file /srv/th01/home/broker/broker.acl|; s|^certfile .*|certfile /srv/th01/home/broker/broker.crt|; s|^keyfile .*|keyfile /srv/th01/home/broker/broker.key|; /^persistence /d" "$here/th01/network/broker.conf" > "$R/etc/mosquitto/conf.d/th01.conf"
# Home Assistant's own files: ours are replaced, everything it wrote itself stays
for f in configuration.yaml ui-lovelace.yaml; do cp "$here/ha/$f" "$H/ha/$f"; done; mkdir -p "$H/ha/packages" "$H/ha/www"; cp "$here"/ha/packages/house.yaml "$here"/ha/packages/th01_signals.yaml "$H/ha/packages/"
rm -rf "$H/ha/www/house"; cp -r "$here/ha/www/house" "$H/ha/www/house"; cp "$here/ha/blind.js" "$H/ha/www/blind.js"; [ -e "$H/ha/packages/people.yaml" ] || cp "$here/ha/packages/people.yaml" "$H/ha/packages/"; cp "$H/ha/tls/ca.crt" "$H/ha/www/house/house-authority.crt"; [ -e "$H/ha/secrets.yaml" ] || cp "$here/ha/secrets.example.yaml" "$H/ha/secrets.yaml"
# encrypted page on 443 from the first second, ten wrong passwords shut a device out (undo: its line in ip_bans.yaml, then restart)
if [ ! -e "$H/ha/.storage/http" ]; then mkdir -p "$H/ha/.storage"; chmod 700 "$H/ha/.storage"; cp "$here/ha/http.json" "$H/ha/.storage/http"; chmod 600 "$H/ha/.storage/http"; fi
[ -e "$E/bridge.yaml" ] || cp "$here/system/bridge.yaml" "$E/bridge.yaml"; own root:th01-bridge "$E/bridge.yaml"; chmod 640 "$E/bridge.yaml"; cp "$here/th01/network/server.nft" "$E/server.nft"
[ -e "$R/etc/udev/rules.d/90-th01.rules" ] || cp "$here/system/90-th01.rules" "$R/etc/udev/rules.d/"
cp "$here"/system/*.service "$here"/system/*.timer "$R/etc/systemd/system/"; cp "$here/system/mosquitto.conf" "$R/etc/systemd/system/mosquitto.service.d/th01.conf"; cp "$here/system/th01-server" "$R/opt/th01/th01-server"; chmod 755 "$R/opt/th01/th01-server"
chmod 700 "$B"; chmod 600 "$B"/*; chmod 750 "$S"; if live; then /opt/th01/th01-server owners; fi
live || { echo "files laid out below $R"; exit 0; }
podman image exists localhost/th01-ha:now || /opt/th01/th01-server fetch "$(cat "$here/system/ha-version")"
systemctl daemon-reload; udevadm control --reload; mkdir -p /etc/systemd/timesyncd.conf.d; printf '[Time]\nNTP=10.41.40.1\n' > /etc/systemd/timesyncd.conf.d/th01.conf; systemctl try-restart systemd-timesyncd
# from here on only encrypted connections leave this computer, so Debian's own updates must use them too
for f in /etc/apt/sources.list /etc/apt/sources.list.d/*; do [ ! -f "$f" ] || sed -i -E 's#http://(deb|security)\.debian\.org#https://\1.debian.org#' "$f"; done
systemctl enable mosquitto th01-firewall th01-bridge th01-look th01-ha th01-watch th01-backup.timer; systemctl restart th01-firewall; systemctl restart mosquitto th01-bridge th01-look th01-ha th01-watch; systemctl start th01-backup.timer
echo "Installed. Write /etc/th01/backup.key on paper and keep it in the house, not on the stick. First time: /opt/th01/th01-server accounts"
