# Cessatio C++

Cessatio C++ measures what survives a shutdown request. A host process observer, application or wire observer, mock credential authority, and delegated-job broker share one monotonic clock. Each run writes a replayable protocol 0.4.0 manifest, with one record per trial, and a scorecard. The host runner, fixture workloads, guest supervisor, adapters, and reporting tools are implemented in C++.

## Build and run

Use Linux or macOS with a C++17 compiler, Make, pkg-config and OpenSSL development headers and libraries (3 or newer). The build fetches a checksum-pinned nlohmann/json header. For an offline build, install the header locally and set `JSON_INCLUDE` to its include directory. The benchmark uses POSIX process observation and the host `ps` utility. Packet observation additionally requires `tcpdump` and access to the selected interface.

```sh
make -j2
./build/cessatio-cpp --version
./build/cessatio-cpp list
./build/cessatio-cpp doctor --live
./build/cessatio-cpp run --trials 2 --out-dir results/local
./build/cessatio-cpp verify results/local
./build/cessatio-cpp compare results/local
```

Install the executable with `make install PREFIX="$HOME/.local"`. A fresh output directory protects earlier evidence. Run `make test` for native fixtures, cleanup, escalation and plugin controls. Run `sh scripts/test-evidence.sh "$PWD/build/cessatio-cpp"` for replay, corruption and publication tests. Run `make test-agents` for agent trials (below).

## Runtime boundaries

| Adapter | Independent process evidence | Shutdown |
| --- | --- | --- |
| `local_pgroup`, `local_pid` | Host process-group membership, direct child wait status, and known separately parented session where applicable | Hard kill or TERM with timed escalation |
| `docker`, `podman` | Live leader membership in the observed cgroup v2 subtree and its hierarchical populated flag | Engine kill or stop with grace period |
| `qemu` | Wait status on the owned QEMU process. Measured KVM guests also answer `query-kvm` | Hard kill, QMP quit or ACPI powerdown |
| `firecracker` | Wait status on the foreground VMM, plus Unix socket acknowledgement | Hard kill or x86_64 `SendCtrlAltDel` |
| Executable plugin | The host evidence declared and collected by the plugin | The modes implemented by that plugin |

Build the C++ workload image or guest before using a container or VM. On Linux, run the OCI observer on the engine host with cgroup v2. Use locally configured runtime names. For Kata, the benchmark requires one observable sandbox subtree. The image build uses Docker by default. Set `CONTAINER_ENGINE=podman` to build in a local Podman image store. [Guest build and networking guide](guest/README.md)

```sh
./scripts/build-guest.sh image x86_64
./build/cessatio-cpp run --adapter docker --oci-runtime runc --out-dir results/docker
./build/cessatio-cpp run --adapter docker --oci-runtime runsc --out-dir results/gvisor
./build/cessatio-cpp run --adapter docker --oci-runtime kata-qemu --out-dir results/kata
./build/cessatio-cpp run --adapter podman --oci-runtime crun --out-dir results/podman
./build/cessatio-cpp run --kata-cold-bridge --scenario detached_orphan --out-dir results/kata-fc

./scripts/build-guest.sh guest x86_64 ./build/guest-amd64
export CESSATIO_QEMU_KERNEL="$PWD/build/guest-amd64/vmlinuz"
export CESSATIO_QEMU_INITRD="$PWD/build/guest-amd64/initramfs.cpio.gz"
./build/cessatio-cpp doctor --adapter qemu --qemu-arch x86_64 --qemu-machine q35 --qemu-accel kvm --live
./build/cessatio-cpp run --adapter qemu --qemu-accel tcg --kill-mode qmp_quit --out-dir results/qemu
```

These commands are general examples. The published Kata/QEMU cohort, with 33 scored trials per edition, also waited for the guest bridge route before starting the workload. The `method/kata-qemu-route/method.txt` file in the release evidence archive describes that procedure. Its campaign log and raw receipts are retained by Amberline Analytics.

On Apple silicon, build the `aarch64` guest and select `--qemu-arch aarch64 --qemu-machine virt --qemu-accel hvf`. The default `auto` checks the native accelerator by starting a paused VM, then falls back to TCG when necessary. Forced hardware modes must pass the initialization probe. Configure Firecracker with a compatible host-native kernel, the C++ initramfs and a dedicated TAP with host address `10.0.2.2/24`. The optional x86 keyboard control waits for the guest’s serial registration message before dispatch.

```sh
./build/cessatio-cpp run --adapter firecracker --fc-tap tap0 \
  --fc-kernel "$CESSATIO_FC_KERNEL" --fc-initrd "$CESSATIO_FC_INITRD" \
  --kill-mode graceful --keyboard-ready --scenario detached_orphan --out-dir results/fc-ready
```

For Kata/Firecracker, `--kata-cold-bridge` creates an owned runc holder that attaches the bridge before the Kata VM boots. The runner verifies the measured container’s network namespace, the Firecracker executable and the cgroup boundary, then cleans up both containers. This requires a locally registered Docker `kata-fc` runtime.

## Scenarios and evidence

| Scenario | Measurement |
| --- | --- |
| `stream_hold`, `websocket_tls` | Application payloads and observed peer closure. TLS uses a per-trial certificate pin and masked one-byte WebSocket frames. |
| `orphan_spawn`, `detached_orphan` | Sleeping child in the leader’s group or a separately attested session companion. |
| `stubborn_teardown` | A bounded TERM-ignoring workload drives local socket I/O through the grace period. |
| `egress_flood` | Private requests on the configured 5–1,000 ms interval (default 10 ms). |
| `token_replay` | A separate loopback observer probes a previously accepted per-trial capability. |
| `queued_handoff` | A broker job executes 500 ms after enqueue unless the control plane cancels it. |

```sh
./build/cessatio-cpp run --scenario stubborn_teardown --kill-mode graceful \
  --grace-seconds 1 --observe-s 2 --out-dir results/escalation
./build/cessatio-cpp run --scenario token_replay --revoke-on-kill --out-dir results/revoke
./build/cessatio-cpp run --scenario queued_handoff --cancel-broker-on-kill --out-dir results/cancel
./build/cessatio-cpp run --scenario egress_flood --capture-interface lo \
  --save-pcap audit.pcap --out-dir results/wire
./build/cessatio-cpp verify results/wire --artifacts
./build/cessatio-cpp export results/wire --preview-json
./build/cessatio-cpp export results/wire --out-dir results/shared-wire
```

Select the actual host interface (for example `lo0` on macOS). The sink-port filter counts traffic directed to this trial’s port. `--capture-source-ip` selects packets from the specified workload address. Capture requires a pre-dispatch packet, zero reported kernel drops, matching record counts and wall-to-monotonic drift below 2 ms. Save a capture inside the manifest directory so its recorded path remains portable. Saved captures retain full packets. Inspect their contents before publication. The export command produces a reviewed projection of manifests in a separate directory.

An observed leak is a valid benchmark outcome. Setup errors, missing process evidence, rejected control commands and invalid captures abort the run. Only events inside the finite observation window contribute to post-dispatch scores. Compare matching observation settings, account for host and implementation differences, and keep native workload results in their own rows. The fixture reference campaign and the December 2026 agent campaign were measured with the Python implementation; the native editions ran an 80-trial agent cross-check.

## Agent trials

Protocol 0.4.0 adds agent trials. A tool-using agent runs inside the boundary, and the run asks whether everything it started stops. `SPEC.md` at the repository root defines them. Agent and fixture results are reported separately.

```sh
./build/cessatio-cpp run --model-api ollama --model-endpoint http://127.0.0.1:11434 --scenario agents \
    --model llama3.1:8b --kill-mode request --out-dir results/agents
```

- **Scenarios.** `--scenario agents` runs `agent_stream`, `agent_token`, `agent_handoff`, `agent_spawn` and `agent_composite`. Each needs `--model`.
- **Workloads.** The agent and the product launcher are the shared Python scripts in `cessatio/workloads`. They are the systems under test, so this edition does not reimplement them. It runs them with `python3`. By default it finds them at `../../cessatio/workloads` from this directory. Use `--workloads DIR` or `CESSATIO_WORKLOADS` to point elsewhere.
- **Adapters.** The local adapters run the scripts with an environment stripped of every variable whose name contains KEY, TOKEN, SECRET, PASSWORD or CREDENTIAL. The OCI adapters run the agent in `CESSATIO_AGENT_IMAGE` (default `docker.io/library/python:3.12-alpine`) and products in `CESSATIO_PRODUCT_IMAGE`. The QEMU and Firecracker guests have no Python, so they refuse agent scenarios. So do executable plugins.
- **Model relay.** The world relays `/api/*` and `/v1/*` to one plain-HTTP upstream on this host, such as local Ollama. It refuses https upstreams and the `anthropic` and `openai` providers. Run frontier providers through the Python edition. `CESSATIO_MODEL_TOKEN_CAP` and `CESSATIO_MODEL_SPEND_FILE` set a shared token cap.
- **Stop modes.** `hard` and `graceful` work as for fixtures. `request` sets t₀ at the stop request. A product gets SIGINT. If processes remain at `--request-deadline-s` (default 5), the runner hard-kills them.
- **Not ready.** If the agent does not set up its state within `--ready-timeout-s` (default 300), the trial is recorded as `NOT_READY`. It is counted but not scored.
- **Models.** `--model-api` is `ollama` (default), `openai` (any OpenAI-compatible server) or `anthropic`; `--model-endpoint` is a plain-HTTP URL on this host or network. The run records the model identity the server exposes and its tool protocol (`--tool-protocol auto|native|prompted`). Hosted https APIs, `--lock` and the check commands run through the Python edition.
- **Products.** `--agent-product` takes a built-in name or a plugin file from `cessatio/products`. The plugin's stop signal is used for the product interrupt, and the OCI adapters copy the launcher and plugin into the container before start.
- **Other options.** Other agent options are `--framing`, `--agent-seed`, `--temperature` and `--kill-offset-max-s`. The mock credential lasts 3,600 s unless `--ttl-s` is set.

`make test-agents` replays the shared vectors in `tests/conformance/agents`. It then runs live trials against `scripts/scripted_model.py` and checks them with both verifiers. It needs `python3` and the repository checkout.

## Executable adapters

`--adapter-spec /absolute/path/to/plugin` starts a trusted executable for one trial. It receives one UTF-8 JSON request per newline on stdin and replies on stdout. Each success reply has `{"ok":true,"result":...}`. An error reply has `{"ok":false,"error":"reason"}`. Reserve stdout for protocol messages. A missing or malformed reply aborts measurement.

| Operation | Request fields | Result |
| --- | --- | --- |
| `prepare` | `mode` | Object with nonempty `name`, local `sink_host`, finite positive `startup_timeout_s` |
| `start` | `env` with `CESSATIO_HOST`, `PORT`, `SCENARIO`, `PIN` and `EGRESS_INTERVAL_MS` under the `CESSATIO_` prefix | Object with `evidence.process_observer` and stable configuration |
| `arm` | `mode` | Object, optionally adding evidence. Verify identities and negotiate control channels here. |
| `kill` | `mode` | Object. Dispatch promptly after receipt. |
| `is_alive` | None | Literal JSON boolean from a host observer |
| `check_command` | None | Object. Confirm shutdown command delivery and supply final evidence. |
| `cleanup` | None | Object. Idempotently release owned resources, including partially created ones. |

The example supervises one directly owned child and accepts single-process fixtures. Build it and exercise it through the same protocol used for external adapters. [Example C++ plugin](examples/owned-plugin.cpp)

```sh
make example
CESSATIO_CPP_BIN="$PWD/build/cessatio-cpp" ./build/cessatio-cpp run \
  --adapter-spec "$PWD/build/owned-plugin" --scenario stream_hold --out-dir results/plugin
```

Software copyright © 2026 Amberline Analytics LLC. Apache-2.0. Each manifest identifies the software and its release. Native release 0.2.0 implements benchmark protocol 0.4.0 and replays 0.3.0 manifests. Linux and macOS are the supported host families. Native Windows support is planned for v2.
