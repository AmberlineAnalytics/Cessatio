#!/bin/sh
# Executed inside a disposable Alpine build stage, on the target architecture.
set -eu
rel=$(ls /lib/modules)
modules=/tmp/cessatio-modules
: > "$modules"
for module in virtio_pci virtio_net virtio_rng evdev button virtio_mmio gpio_keys gpio_pl061; do
    if modinfo -k "$rel" "$module" >/dev/null 2>&1; then
        modprobe --set-version "$rel" --show-depends "$module" >> "$modules"
    fi
done
mkdir -p "/guest/lib/modules/$rel" /artifacts /guest/dev /guest/proc /guest/sys
awk '$1=="insmod" {print $2}' "$modules" | sort -u | while IFS= read -r module; do
    mkdir -p "/guest$(dirname "$module")"
    cp "$module" "/guest$module"
done
cp /lib/modules/"$rel"/modules.builtin* /lib/modules/"$rel"/modules.order "/guest/lib/modules/$rel/"
depmod -b /guest "$rel"
sh /tmp/kernel.sh "/boot/vmlinuz-$KERNEL_FLAVOR" /artifacts/vmlinuz "$(uname -m)"
cd /guest
find . -print0 | sort -z | cpio --quiet --null -o -H newc > /tmp/cessatio.cpio
gzip -nc /tmp/cessatio.cpio > /artifacts/initramfs.cpio.gz
cd /artifacts
sha256sum vmlinuz initramfs.cpio.gz > SHA256SUMS
