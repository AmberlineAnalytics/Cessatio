# Building the cessatio-rust fixture

The OCI image and Linux guest contain the same native `cessatio-rust workload` executable. The host runner starts a fresh fixture for every trial. Each Linux guest has a separate native PID 1, which arms the power button and Ctrl-Alt-Del handlers, launches the workload as UID/GID 65534, reaps children and powers off on a supported guest shutdown event. The boot script mounts kernel filesystems and configures the isolated benchmark interface.

From this language directory, build the fixture with a local container engine. Podman users can set `CONTAINER_ENGINE=podman`. To select another repo-local image name, set `CESSATIO_DOCKER_IMAGE` for both build and run.

```sh
./scripts/build-guest.sh image x86_64
./scripts/build-guest.sh guest x86_64 ./build/guest-amd64
```

Use `aarch64` to build an arm64 Linux guest. Cross-architecture builds require an engine that can execute the selected architecture. The guest builder writes a kernel, a gzip-compressed newc initramfs and `SHA256SUMS` to a fresh directory. The fixture target contains the executable and its runtime libraries. The native application and its fixture run independently of a Python installation.

For QEMU, point `CESSATIO_QEMU_KERNEL` and `CESSATIO_QEMU_INITRD` at the matching files. For direct Firecracker, use `CESSATIO_FC_KERNEL` with a Firecracker-compatible kernel, `CESSATIO_FC_INITRD` with the native initramfs, and `CESSATIO_FC_TAP` with an existing dedicated TAP. The guest uses 10.0.2.15/24, with the isolated host sink at 10.0.2.2. With QEMU user networking the host sink listens on loopback. Use a kernel with the appropriate built-in virtio network support or matching guest modules. Record the hashes of the files actually booted.

The guest supervisor recognizes the Linux input power key and the GPIO power button declared by the arm64 virt device tree. Firecracker's graceful Ctrl-Alt-Del action requires an x86_64 guest. A guest can receive the shutdown command before its emulated keyboard is ready. Observe the VMM exit and the other applicable channels through the full measurement window.
