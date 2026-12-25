#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-or-later
# Runs the network lab in a small virtual machine, for a computer whose own kernel has no IPv6. Needs qemu, busybox-static, cpio and a Linux kernel with its modules.
# The machine sees this computer's files read-only, writes to memory, has no network card, and hands back only what the lab prints and its results file.
set -eu
here=$(cd "$(dirname "$0")" && pwd); rel=$(ls /lib/modules | tail -1); w=$(mktemp -d); mkdir -p "$w/r/bin" "$w/r/m" "$w/out"
cp /bin/busybox "$w/r/bin/"; list="9p 9pnet_virtio virtio_pci overlay veth bridge br_netfilter tun nf_tables nft_ct nft_chain_nat nft_masq nft_fib_inet nft_limit nft_log nf_log_syslog nf_log_ipv4 nf_log_ipv6 nf_conntrack_netlink"
for m in $list; do modprobe -S "$rel" --show-depends "$m" 2>/dev/null | awk '$1=="insmod"{print $2}'; done | awk '!s[$0]++' > "$w/mods"
i=100; while read -r f; do i=$((i+1)); case $f in *.zst) zstd -qdc "$f" > "$w/r/m/$i.ko";; *) cp "$f" "$w/r/m/$i.ko";; esac; done < "$w/mods"
cat > "$w/r/init" <<I
#!/bin/busybox sh
/bin/busybox --install -s /bin; mkdir -p /proc /sys /ro /rw /new; mount -t proc p /proc; mount -t sysfs s /sys; mount -t devtmpfs d /dev 2>/dev/null || { mkdir -p /dev; mount -t devtmpfs d /dev; }
for m in /m/*.ko; do insmod \$m 2>/dev/null; done
mount -t 9p -o trans=virtio,version=9p2000.L,ro,cache=loose,msize=512000 host /ro; mount -t tmpfs t /rw; mkdir /rw/u /rw/w
mount -t overlay -o lowerdir=/ro,upperdir=/rw/u,workdir=/rw/w o /new; for d in proc sys dev; do mount --move /\$d /new/\$d; done
mount -t tmpfs t /new/tmp; mount -t tmpfs t /new/run; mkdir -p /new/tmp/out /new/run/lock; mount -t 9p -o trans=virtio,version=9p2000.L out /new/tmp/out
chroot /new /bin/sh -c 'export PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin HOME=/tmp; cd "$here/../.."; e=0; for part in ${*:-reach ports}; do LAB_SLOW=8 python3 -B sim/network/lab.py \$part || e=1; cp sim/network/results-ipv6*.json /tmp/out/; done; echo "exit \$e" > /tmp/out/exit'
poweroff -f
I
chmod +x "$w/r/init"; (cd "$w/r" && find . | cpio -o -H newc 2>/dev/null | gzip -1) > "$w/i.gz"
accel=tcg,thread=multi; [ -w /dev/kvm ] && accel=kvm
qemu-system-x86_64 -accel $accel -cpu max -smp "$(nproc)" -m 3G -nic none -nographic -no-reboot -kernel "/boot/vmlinuz-$rel" -initrd "$w/i.gz" -append "console=ttyS0 quiet panic=-1" \
  -virtfs local,path=/,mount_tag=host,security_model=none,readonly=on,multidevs=remap -virtfs local,path="$w/out",mount_tag=out,security_model=none
cp "$w"/out/results-ipv6*.json "$here/" 2>/dev/null || true; cat "$w/out/exit"; grep -q 'exit 0' "$w/out/exit"
