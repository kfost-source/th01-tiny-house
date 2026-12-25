#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-or-later
# Router start. First everything is shut, the router itself included; it opens only when the whole rules file is in force.
# If the file does not load, the house has no internet and no screens, and the router answers only at its service socket, so that it can be repaired.
# If the firewall program itself fails, every cable and radio port except the service socket is switched off.
set -u
rules="${1:-/etc/th01/router.nft}"
off() { for f in /proc/sys/net/ipv4/ip_forward /proc/sys/net/ipv6/conf/all/forwarding; do [ ! -e "$f" ] || echo "$1" > "$f"; done; }
chain() { nft list chain inet th01 "$1" 2>/dev/null | grep -q 'policy drop'; }
off 0
# handed over as words, not through a file or a pipe: a small router may lack /dev/stdin, and the first lock must not hang on that
shut='table inet th01_shut; delete table inet th01_shut; table inet th01_shut {
  chain input { type filter hook input priority -10; policy drop; iifname "lo" accept; iifname "service" tcp dport { 22, 443 } accept; iifname "service" udp dport 67 accept; iifname "service" icmpv6 type { nd-neighbor-solicit, nd-neighbor-advert } accept; }
  chain forward { type filter hook forward priority -10; policy drop; }
}'
if ! nft "$shut"; then
  for d in /sys/class/net/*; do d=${d##*/}; case $d in lo|service|p-service) ;; *) ip link set "$d" down;; esac; done
  echo "NO FIREWALL: all ports are off except the service socket" >&2; exit 2
fi
if nft -f "$rules" && chain input && chain forward; then off 1; nft delete table inet th01_shut; echo "rules in force"
else nft delete table inet th01 2>/dev/null; echo "RULES DID NOT LOAD: nothing is passed on, and the router answers only its service socket" >&2; exit 1; fi
