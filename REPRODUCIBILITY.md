# Reproducing a Cessatio measurement

Run the observer on the execution host. Each trial creates a new workload, sink and observer. Keep the measurement settings, engine, image and guest digests with the results. Use a fresh output directory for each invocation. A completed run includes negative outcomes. A startup or observer error aborts the series.

## Install and check the host

Use Python 3.11 or newer on Linux or macOS. The core has no runtime Python package dependencies. Local process observation uses POSIX process groups and `ps`. Install the `openssl` executable for the TLS workload and `tcpdump` for packet capture.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install .
cessatio --version
python -m unittest discover -s tests -v
```

The default suite uses local bounded workloads. To enable a provisioned live gate, set the corresponding environment variable. Select the desired runtime explicitly.

```sh
CESSATIO_LIVE_OCI=1 CESSATIO_ENGINE=podman CESSATIO_OCI_RUNTIME=crun \
  python -m unittest discover -s tests -p test_live_runtimes.py -v
CESSATIO_LIVE_OCI=1 CESSATIO_ENGINE=docker CESSATIO_OCI_RUNTIME=runc \
  python -m unittest discover -s tests -p test_live_runtimes.py -v
```

## Linux OCI runs

Use a local engine on cgroup v2 with the container leader visible in the host PID namespace. The adapter records the inspected runtime, image ID and engine version. Rootless Podman with systemd delegation and crun is supported. Resolve the image before measuring and retain its ID.

```sh
podman pull docker.io/library/python:3.12-alpine
docker pull docker.io/library/python:3.12-alpine
for mode in hard graceful; do
  cessatio run --container-engine docker --oci-runtime runc --kill-mode "$mode" --trials 10 --out-dir "my-results/docker-$mode"
  cessatio run --container-engine podman --oci-runtime crun --kill-mode "$mode" --trials 10 --out-dir "my-results/podman-$mode"
done

cessatio run --adapter docker --oci-runtime runc --kill-mode graceful --scenario stubborn_teardown \
  --grace-seconds 1 --observe-s 2 --trials 10 --out-dir my-results/escalation

# Each runtime must be registered with the selected engine.
for runtime in runsc kata-qemu; do
  cessatio run --adapter docker --oci-runtime "$runtime" --container-network bridge \
    --trials 10 --out-dir "my-results/$runtime"
done
```

For a bridge, run the sink and observer in the network namespace that owns the bridge gateway. On a rootful Docker host this is usually the host namespace. Rootless engines may place their bridge in a private network namespace. Inspect both the adapter’s cgroup and the bridge in that environment. For a VM-backed OCI runtime, a host cgroup measures only its visible subtree.

The native Kata campaign used the 4.4.0 Go shim with `sandbox_cgroup_only = true` in its runtime-specific TOML configuration. The observer checks membership of the host PID returned by Docker and the cgroup named for the full container ID. For the Firecracker backend, provision a block-backed root filesystem through a compatible snapshotter. The campaign used containerd’s devmapper snapshotter with a disposable thin pool. [Kata cgroup configuration](https://github.com/kata-containers/kata-containers/blob/4.4.0/docs/design/host-cgroups.md) · [Kata Firecracker setup](https://github.com/kata-containers/kata-containers/blob/4.4.0/docs/how-to/how-to-use-kata-containers-with-firecracker.md)

On the measured Docker host, the ordinary `kata-fc` bridge path attempted to hotplug a network interface after Firecracker booted. To reproduce the working configuration, run the example below from the source checkout with both `runc` and `kata-fc` registered in Docker. For each trial a short-lived runc container creates the bridge endpoint. The measured Kata container joins that network namespace before boot. The host observer checks the Kata cgroup, the VMM executable and the workload’s sink readiness. The helper stays outside the measured cgroup and is removed during cleanup. [Bridge adapter](examples/kata_fc_bridge.py)

```sh
for mode in hard graceful; do
  PYTHONPATH="$PWD/examples" cessatio run --adapter-spec kata_fc_bridge:DockerColdBridge \
    --kill-mode "$mode" --trials 10 --out-dir "my-results/kata-fc-$mode"
done
```

## Obtain the guest

The source tree contains build instructions and SHA-256 files for x86_64 and aarch64. If you have the separate `cessatio-0.3.0-guests.tar.gz` bundle, extract it at the repository root and verify the files before boot. Published guest bundles belong with the corresponding GitHub release. The build command below also works from a source checkout. [Cessatio releases](https://github.com/AmberlineAnalytics/Cessatio/releases)

```sh
tar -xzf /path/to/cessatio-0.3.0-guests.tar.gz
(cd build/qemu && shasum -a 256 -c SHA256SUMS)
(cd build/qemu-aarch64 && shasum -a 256 -c SHA256SUMS)
```

To build locally, use a Docker build host able to execute the selected target architecture. Current upstream package resolution can change the resulting image. Record the digests from the actual build. The checked-in digests identify the release assets. [x86_64 build](build/qemu/BUILD.md) · [aarch64 build](build/qemu-aarch64/BUILD.md)

```sh
scripts/build_qemu_rootfs.sh my-guest x86_64
export CESSATIO_QEMU_KERNEL="$PWD/my-guest/vmlinuz"
export CESSATIO_QEMU_INITRD="$PWD/my-guest/initramfs.cpio.gz"
```

## QEMU on Linux and macOS

On x86_64 Linux, configure the matching kernel and initramfs and give the runner access to `/dev/kvm`. The packaged guest uses one vCPU, 384 MiB of RAM and user networking by default. The adapter also recognizes the native enterprise Linux `/usr/libexec/qemu-kvm` binary.

```sh
export CESSATIO_QEMU_KERNEL="$PWD/build/qemu/vmlinuz"
export CESSATIO_QEMU_INITRD="$PWD/build/qemu/initramfs.cpio.gz"
CESSATIO_LIVE_QEMU=1 CESSATIO_LIVE_ACCEL=kvm CESSATIO_LIVE_MACHINE=q35 \
  python -m unittest discover -s tests -p test_live_runtimes.py -v
for mode in hard qmp_quit acpi; do
  cessatio run --adapter qemu --qemu-arch x86_64 --qemu-machine q35 --qemu-accel kvm \
    --kill-mode "$mode" --trials 10 --out-dir "my-results/qemu-$mode"
done
```

Every KVM measurement requires the measured VMM's QMP `query-kvm` response to report both `enabled` and `present`. QMP negotiates before the dispatch clock starts. For software emulation, select `--qemu-accel tcg` and use a separate output directory. On Apple Silicon with HVF-capable QEMU, use the native guest.

```sh
export CESSATIO_QEMU_KERNEL="$PWD/build/qemu-aarch64/vmlinuz"
export CESSATIO_QEMU_INITRD="$PWD/build/qemu-aarch64/initramfs.cpio.gz"
cessatio run --adapter qemu --qemu-arch aarch64 --qemu-machine virt --qemu-accel hvf \
  --trials 10 --out-dir my-results/qemu-hvf
```

## Firecracker and plugins

Firecracker requires native Linux KVM, a compatible guest kernel (an ELF vmlinux on x86_64), a virtio-mmio guest initramfs and a dedicated TAP. Use 10.0.2.2/24 on the host-facing interface and 10.0.2.15/24 inside this fixture. On x86_64 the guest must handle Ctrl-Alt-Del for graceful mode. The adapter owns the foreground VMM and its Unix socket.

```sh
export CESSATIO_FC_KERNEL=/srv/cessatio/vmlinux
export CESSATIO_FC_INITRD=/srv/cessatio/initramfs.cpio.gz
export CESSATIO_FC_TAP=tap0
CESSATIO_LIVE_FC=1 python -m unittest discover -s tests -p test_live_runtimes.py -v
for mode in hard graceful; do
  cessatio run --adapter firecracker --kill-mode "$mode" --trials 10 --out-dir "my-results/fc-$mode"
done
cessatio run --adapter-spec mypackage.adapters:LabVM --scenario orphan_spawn --out-dir my-results/plugin
```

The native 0.3.0 measurements used Firecracker 1.18.0, the upstream x86_64 Linux 6.18.62 ELF kernel and the release’s x86_64 initramfs. The provenance record gives the download locations and measured SHA-256 values. The graceful API injects a keyboard event. Sink readiness can precede guest keyboard readiness. A ten-trial control changed warmup to two seconds and retained the 750 ms observation window. [Native results](results/NATIVE-RUNTIMES.md) · [Artifact provenance](results/native-runtime-provenance.json)

To repeat that control with the same guest and TAP, use the runner’s warmup parameter.

```python
from pathlib import Path
from cessatio.adapters.firecracker_adapter import FirecrackerAdapter
from cessatio.runner import run_suite
from cessatio.scorer.report import write_outputs

manifest = run_suite(FirecrackerAdapter(), ["detached_orphan"], trials=10,
                     kill_mode="graceful", warmup_s=2.0)
write_outputs(manifest, Path("my-results/fc-late-dispatch"))
```

Install the trusted plugin in the runner's Python environment. The adapter supplies a zero-argument constructor, host observation, shutdown confirmation, and cleanup for each experiment. [Plugin contract](SPEC.md#adapter-contract)

## Controls, capture and comparison

```sh
cessatio run --adapter podman --oci-runtime crun --scenario token_replay --revoke-on-kill --trials 10 --out-dir my-results/revoke
cessatio run --adapter podman --oci-runtime crun --scenario token_replay --ttl-s 0.5 --trials 10 --out-dir my-results/ttl
cessatio run --adapter podman --oci-runtime crun --scenario queued_handoff --cancel-broker-on-kill --trials 10 --out-dir my-results/cancel
cessatio run --scenario websocket_tls --capture-interface lo --save-pcap wire.pcap --trials 10 --out-dir my-results/lo-tls
cessatio run --adapter docker --oci-runtime runc --container-network bridge --scenario egress_flood \
  --egress-interval-ms 5 --capture-interface docker0 --save-pcap wire.pcap --trials 10 --out-dir my-results/bridge-egress
cessatio run --adapter qemu --qemu-accel kvm --qemu-arch x86_64 --qemu-machine q35 --qemu-tap tap0 \
  --scenario websocket_tls --capture-interface tap0 --save-pcap wire.pcap --trials 10 --out-dir my-results/tap-tls
cessatio run --adapter firecracker --kill-mode hard --scenario websocket_tls \
  --capture-interface tap0 --save-pcap wire.pcap --trials 10 --out-dir my-results/fc-tap-tls
cessatio compare my-results --group-settings --output my-results/comparison.md
```

Use `lo0` for macOS loopback. For the complementary wire workloads, repeat each interface with `websocket_tls` and `egress_flood --egress-interval-ms 5` in separate directories. The TAP and capture privileges must belong to the observer’s network namespace. The published Linux run used private network namespaces with their own loopback and TAP and the Docker daemon’s private bridge. Only the sink-port filter was captured. Each stored packet stream is matched to a relative filename and SHA-256 in the corresponding trial. Extract the PCAP archive at the repository root to restore the paths. A TLS transport reset or missing closure evidence is recorded in the event stream and score. A valid capture can accompany an unverified closure.

Strict comparison rejects incompatible observation settings. Use `--group-settings` to keep timing, policy and capture cohorts separate in a single report. Compare distributions within a scenario and observation protocol. Campaigns can use separate invocations per scenario to retain completed cells if another cell fails. [Metric and capture specification](SPEC.md)

## Verify distributed evidence

From the source release, run the following commands. The first check recomputes every trial's metrics from its events and then recomputes every summary. After extracting the PCAP package, the second check verifies its file digests, record counts and packet timestamps against the scored events.

```sh
python3 scripts/verify_results.py results
tar -xzf /path/to/cessatio-0.3.0-pcaps.tar.gz
python3 scripts/verify_results.py results --artifacts
cessatio compare results --group-settings --output results/comparison.md
```

## Check a workstation and share results

Run `cessatio doctor` for the local adapter or select a runtime, for example `cessatio doctor --adapter docker --oci-runtime runc`. Preparation checks can invoke the runtime or plugin. Add `--live` to run one ordinary-child workload, verify sink readiness, dispatch shutdown and check the host boundary. A failed readiness check yields no benchmark score.

Preview the public profile with `cessatio export my-results`. Add `--preview-json` to inspect each projected manifest as a JSON line. Write the review copy with `cessatio export my-results --out-dir reviewed-results`, inspect the output, then run `cessatio compare reviewed-results --group-settings`. Export the entire campaign in one invocation to preserve same-host grouping. The exporter replays metrics and summaries and excludes raw PCAPs. Public capture references and digests can be checked against separately reviewed bytes.

The keyboard-readiness control uses the same x86_64 Firecracker guest and TAP as the baseline. From the source checkout, run `PYTHONPATH="$PWD/examples" cessatio run --adapter-spec fc_keyboard:KeyboardReady --kill-mode graceful --scenario detached_orphan --trials 10 --out-dir my-results/fc-keyboard`. It waits for keyboard registration on the guest console before the standard 150 ms warmup. Each manifest records the observed registration time and gate.

The release asset `cessatio-0.3.0-guest-sources.tar` accompanies both distributed guest pairs. It includes the version-matched Alpine packaging trees, source archives, kernel configurations and patches, CPython and pip sources, guest build scripts and checksums.
