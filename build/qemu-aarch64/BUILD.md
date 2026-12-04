# aarch64 QEMU guest

The kernel and gzip-compressed newc initramfs target aarch64. The release image uses Alpine linux-lts 6.18.66 and the Python 3.12 Alpine userspace. From the project root, rebuild with `scripts/build_qemu_rootfs.sh build/qemu-aarch64 aarch64`. The script uses the Docker engine, runs build containers for the selected target architecture, and exports the two boot files. BuildKit supports multi-platform builds. An x86_64 Docker host building arm64, or the reverse, also needs foreign-architecture container execution support. Subsequent package resolution may produce different bytes.

`SHA256SUMS` identifies the exact supplied image. Run `shasum -a 256 -c SHA256SUMS` from this directory. The kernel and userspace components retain their upstream licenses. [Alpine package sources](https://gitlab.alpinelinux.org/alpine/aports) · [Python image sources](https://github.com/docker-library/python)

PID 1 configures the guest link at 10.0.2.15/24 and runs the client as UID/GID 65534. The host sink is 10.0.2.2. Guest input events handle the machine power button. On an arm64 virt guest lacking a kernel GPIO-key input driver, PID 1 listens for the declared KEY_POWER line using its device-tree phandle and the Linux GPIO character device.

The 0.3.0 archive updates the bounded client in the verified Alpine initramfs. Both architecture-specific pairs have release checksums. The publication matrix uses the x86_64 pair.

The matching source for the distributed guest binaries is the `cessatio-0.3.0-guest-sources.tar` asset on the same release page. It includes the kernel base and stable patch, Alpine package recipes, build configuration and source archives.
