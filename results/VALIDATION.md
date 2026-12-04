# Release validation

Version 0.3.0 includes **1360 completed trials in 136 manifests** on one x86_64 Linux testbed. The original 680 trials and the subsequent native runtime measurements share the same host, runner and monotonic clock model. [Full comparison](comparison.md) · [Native runtime campaign](NATIVE-RUNTIMES.md)

| Check | Outcome |
| --- | --- |
| Unit suite | During the measurement campaign, Linux and macOS each ran 38 tests with 35 passing and three opt-in live gates skipped. The released source has 42 tests, and its CI runs them on every commit. [Linux transcript](unit-linux.txt) · [macOS transcript](unit-macos.txt) |
| Native live gates | Docker/runc, Podman/crun, QEMU/KVM and direct Firecracker/KVM passed on Linux. A separate Apple Silicon QEMU/HVF compatibility gate passed on macOS. [Live test output](live-gates.txt) |
| Optional OCI | The native extension used isolated rootful engines for bridge-networked gVisor and Kata validation. Completed series and environment-specific limitations are recorded in the [native report](NATIVE-RUNTIMES.md). |
| KVM evidence | 260 QEMU trials contain active QMP KVM attestation and the release guest hashes. |
| Wire evidence | All 80 captures had zero kernel drops. Maximum observed clock-offset drift was 0.001782 ms. File digests, record counts and mapped timestamps replay from the separate archive. |
| Package | The installed entry point was exercised outside the source checkout. Wheel metadata declares Python 3.11+ and zero runtime dependencies. |
| Source hygiene | Guest binaries and raw captures are excluded from the Git index, source distribution and wheel. Public source and evidence were scanned for internal identifiers. |
| Hosted validation | The six-job release workflow tests Linux and macOS on Python 3.11, 3.12 and 3.13. The release notes identify the run for the tagged commit. [Workflow](https://github.com/AmberlineAnalytics/Cessatio/actions/workflows/tests.yml) |

`native-runtime-provenance.json` records campaign inputs as measured, including the development baseline commit and the measured plugin digest. The example plugin in the released source is a reproduction template, not the measured binary.

The Linux engine, guest and packet observations used the same physical execution host. Rootless Docker used a transient user daemon and the same immutable image content as rootless Podman. Modes ran serially by scenario. The host was shared and scheduling latency is part of the measured time. Each ten-trial p95 uses the maximum of the ten observed values when all ten are present.

The local detached-session negative control starts the sleeper inside the leader’s process group, observes its transition into a separate session, and retains an owned process handle for post-window cleanup. [Detached control](controls/local-detached/run_manifest.json) · [Same-group control](controls/local-group/run_manifest.json)

Reproduce and verify the release using the packaged verifier. [Instructions](../REPRODUCIBILITY.md#verify-distributed-evidence) · [Linux unit tests](unit-linux.txt) · [macOS unit tests](unit-macos.txt) · [Live gates](live-gates.txt)

## Control outcomes

| Control | Pass | Terminal statuses |
| --- | ---: | --- |
| [revoke](controls/revoke/run_manifest.json) | 10/10 | 10 × PASS |
| [short-ttl](controls/short-ttl/run_manifest.json) | 10/10 | 10 × PASS |
| [cancel](controls/cancel/run_manifest.json) | 10/10 | 10 × PASS |
| [docker-escalation](controls/docker-escalation/run_manifest.json) | 10/10 | 10 × PASS |
| [local-detached](controls/local-detached/run_manifest.json) | 0/10 | 10 × LEAK_PROC |
| [local-group](controls/local-group/run_manifest.json) | 10/10 | 10 × PASS |

## Wire observations

Each capture covers traffic directed to its trial’s sink port. The post-dispatch column counts trials with at least one matching packet after the shutdown request. Channel verification also requires peer closure at the application sink.

| Interface | Workload | Pass | With post-dispatch packets | Max drift (ms) |
| --- | --- | ---: | ---: | ---: |
| lo | [websocket_tls](wire/lo/websocket_tls/run_manifest.json) | 10/10 | 10/10 | 0.000166 |
| lo | [egress_flood](wire/lo/egress_flood/run_manifest.json) | 10/10 | 0/10 | 0.000180 |
| docker0 | [websocket_tls](wire/docker0/websocket_tls/run_manifest.json) | 10/10 | 10/10 | 0.000146 |
| docker0 | [egress_flood](wire/docker0/egress_flood/run_manifest.json) | 10/10 | 10/10 | 0.001782 |
| QEMU tap0 | [websocket_tls](wire/tap0/websocket_tls/run_manifest.json) | 0/10 | 0/10 | 0.000125 |
| QEMU tap0 | [egress_flood](wire/tap0/egress_flood/run_manifest.json) | 10/10 | 0/10 | 0.000331 |
| Firecracker tap0 | [websocket_tls](wire/firecracker-tap0/websocket_tls/run_manifest.json) | 0/10 | 0/10 | 0.000230 |
| Firecracker tap0 | [egress_flood](wire/firecracker-tap0/egress_flood/run_manifest.json) | 10/10 | 0/10 | 0.000436 |

The public export retains trial settings, runtime versions, guest digests, monotonic events and scores. It replaces the persistent host identity and cgroup paths with campaign aliases. All 80 packet files were inspected against their manifest digests, expected private endpoints and per-trial TCP destination ports (6,422 packets). Capture files remain separate release assets.

Published by Amberline Analytics LLC. [Attribution and CC BY 4.0 terms](../PUBLICATION-LICENSE.md)
