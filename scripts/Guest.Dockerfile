FROM python:3.12-alpine AS userspace
FROM alpine:3 AS build
ARG KERNEL_FLAVOR=virt
RUN apk add --no-cache "linux-$KERNEL_FLAVOR" kmod cpio
COPY --from=userspace / /guest
COPY cessatio/workloads /guest/workloads
COPY scripts/guest-init /guest/init
RUN set -eu; \
    rel=$(ls /lib/modules); \
    for module in virtio_pci virtio_net virtio_rng evdev; do \
      modprobe --set-version "$rel" --show-depends "$module" >> /tmp/deps; \
    done; \
    for module in virtio_mmio button gpio_keys gpio_pl061; do \
      if modinfo -k "$rel" "$module" >/dev/null 2>&1; then modprobe --set-version "$rel" --show-depends "$module" >> /tmp/deps; fi; \
    done; \
    awk '$1=="insmod" {print $2}' /tmp/deps > /tmp/modules; \
    mkdir -p "/guest/lib/modules/$rel" /artifacts; \
    sort -u /tmp/modules | while read -r module; do \
      mkdir -p "/guest$(dirname "$module")"; cp "$module" "/guest$module"; \
    done; \
    cp /lib/modules/"$rel"/modules.builtin* /lib/modules/"$rel"/modules.order "/guest/lib/modules/$rel/"; \
    depmod -b /guest "$rel"; \
    cp "/boot/vmlinuz-$KERNEL_FLAVOR" /artifacts/vmlinuz; \
    cd /guest; chmod 755 init; \
    find . -print0 | cpio --quiet --null -o -H newc > /tmp/rootfs.cpio; \
    gzip -1c /tmp/rootfs.cpio > /artifacts/initramfs.cpio.gz
FROM scratch
COPY --from=build /artifacts/ /
