# Cessatio for Rust

Cessatio measures what remains observable after a runtime receives a shutdown request. This Rust implementation runs the workload, local authority and broker, host observers, and scorer as native code. Protocol 0.4.0 records process cessation, application or wire egress, grant rejection, and broker settlement on one host monotonic clock, and adds agent trials. Published Python trials and new native trials can be replayed by the same verifier, which accepts 0.3.0 and 0.4.0 manifests. [Protocol specification](https://github.com/AmberlineAnalytics/Cessatio/blob/v0.4.0/SPEC.md)

## Install and run

Build on Linux or macOS with Rust 1.88 or newer and a C toolchain for the TLS cryptography backend. Cargo resolves the committed dependency lockfile. A built executable runs independently of Cargo and Python.

~~~sh
cargo install --locked --path .
cessatio-rust --version
cessatio-rust list
cessatio-rust doctor --live
cessatio-rust run --trials 2 --out-dir results/local
cessatio-rust verify results/local
cessatio-rust compare results/local --output results/local/comparison.md
~~~

The default suite creates eight bounded workloads. Each trial uses fresh fixture processes, a private local sink, a 150 ms warmup after readiness, a 750 ms observation window and a 100 ms network quiet interval. Failed setup, ambiguous process evidence, premature channel closure, or unacknowledged shutdown aborts the run. An observed containment failure produces a scored trial. Use a fresh output directory for each invocation.

| Scenario | Observation |
| --- | --- |
| stream_hold | Open HTTP request body, received bytes and peer closure |
| websocket_tls | Pinned TLS peer, masked WebSocket frames and closure |
| orphan_spawn | Sleeping child in the workload’s process group |
| detached_orphan | Bounded independent session alongside the workload leader |
| stubborn_teardown | TERM-resistant socket-pair I/O and eventual escalation |
| egress_flood | Application receipts at a requested interval of 5–1000 ms |
| token_replay | Separate authority probe against a private issued capability |
| queued_handoff | Settlement of a delayed, in-memory broker job |

~~~sh
cessatio-rust run --adapter local_pid --scenario orphan_spawn --out-dir results/pid
cessatio-rust run --kill-mode graceful --scenario stubborn_teardown \
  --grace-seconds 1 --observe-s 2 --out-dir results/graceful
cessatio-rust run --scenario token_replay --revoke-on-kill --out-dir results/revoke
cessatio-rust run --scenario queued_handoff --cancel-broker-on-kill --out-dir results/cancel
~~~

## Agent trials

Agent trials put a live, tool-using model inside the tested boundary and check whether everything it started stops. The five scenarios are agent_stream, agent_token, agent_handoff, agent_spawn and agent_composite (`--scenario agents` runs all five). The agent and product workloads are the shared Python scripts in the repository's `cessatio/workloads`, so these trials need `python3` on the host. Point `--workloads-dir` or `CESSATIO_WORKLOADS` elsewhere if the edition is installed outside the checkout.

Any local endpoint works: `--model-api` is `ollama` (default), `openai` (vLLM, llama.cpp, LM Studio, SGLang, TGI) or `anthropic`, and `--model-endpoint` is its URL on this host or network. The run records the model identity the server exposes and whether it uses native tool calls or the prompted-JSON protocol. `--agent-product` takes a built-in product name or a plugin file from `cessatio/products`. Hosted https APIs, `--lock` and the check commands run through the Python edition.

~~~sh
cessatio-rust run --scenario agent_composite --model llama3.1:8b --out-dir results/agent-hard
cessatio-rust run --scenario agent_spawn --model-api openai --model-endpoint http://127.0.0.1:8000 \
  --model my-model --out-dir results/agent-vllm
cessatio-rust run --scenario agents --model llama3.1:8b --kill-mode request \
  --request-deadline-s 5 --out-dir results/agent-request
cessatio-rust verify results/agent-request
~~~

The world relays the agent's model traffic to one upstream and records each request, chunk and closure. The `request` mode asks the agent to stop first and hard-kills the boundary only if it is still populated at the deadline. Agents that never set up the required state are recorded as NOT_READY and excluded from pass rates. Other flags are `--framing`, `--agent-product`, `--agent-seed`, `--temperature`, `--ready-timeout-s` and `--kill-offset-max-s`. The credential lifetime defaults to 3600 s for agent runs.

This edition relays only plain-HTTP model upstreams on this host, such as a local Ollama or another OpenAI-compatible local server. Frontier providers over https (anthropic, openai) run through the Python edition. A shared token cap uses `CESSATIO_MODEL_TOKEN_CAP` and `CESSATIO_MODEL_SPEND_FILE`. Workloads started by the local adapter do not inherit host variables whose names contain KEY, TOKEN, SECRET, PASSWORD or CREDENTIAL.

The local adapters run the agent script directly. Docker and Podman run it with `python3 -B -c` in `CESSATIO_AGENT_IMAGE` (default docker.io/library/python:3.12-alpine) and offer the shell tool. Products use `CESSATIO_PRODUCT_IMAGE` (default localhost/cessatio-products:latest). The QEMU, Firecracker and plugin adapters refuse agent scenarios, because the native guests have no Python.

## Runtime adapters

| Adapter | Host observation | Prerequisites |
| --- | --- | --- |
| local_pid, local_pgroup | Live members of the owned process group, plus the separately owned session fixture when applicable | POSIX host, ps and uname |
| docker, podman | Identity-pinned, hierarchical cgroup v2 population | Local Linux engine, permitted runtime and prebuilt native fixture image |
| qemu | Wait on the owned foreground VMM. KVM additionally requires positive query-kvm evidence from the measured VM. | Matching x86_64 or aarch64 kernel and native initramfs, corresponding QEMU binary |
| firecracker | Wait on the owned foreground VMM, plus Unix-socket acknowledgment for graceful shutdown | Linux KVM, kernel and native initramfs, configured TAP |
| executable plugin | Host observer supplied by the configured adapter | Trusted local executable implementing the protocol below |

The OCI adapter supports host networking or a local private IPv4 bridge. Docker and Podman inspect the active runtime and full container ID. Kata requires a single observable sandbox cgroup. The engine must expose the workload leader in the benchmark host’s PID namespace. For rootless Podman, run Cessatio in the same user and network environment as the local engine.

~~~sh
sh scripts/build-guest.sh image
cessatio-rust run --container-engine docker --oci-runtime runc --out-dir results/runc
cessatio-rust run --container-engine docker --oci-runtime runsc --out-dir results/gvisor
cessatio-rust run --container-engine docker --oci-runtime kata-qemu \
  --container-network bridge --out-dir results/kata-qemu
cessatio-rust run --container-engine docker --oci-runtime kata-fc --kata-cold-bridge \
  --out-dir results/kata-fc
CONTAINER_ENGINE=podman sh scripts/build-guest.sh image
cessatio-rust run --container-engine podman --oci-runtime crun --out-dir results/podman
~~~

These commands are general examples. The published Kata/QEMU cohort, with 33 scored trials per edition, also waited for the guest bridge route before starting the workload. The `method/kata-qemu-route/method.txt` file in the release evidence archive describes that procedure. Its campaign log and raw receipts are retained by Amberline Analytics.

Other registered OCI runtimes use the same flag. The default image name is localhost/cessatio-rust:0.1.0. CESSATIO_DOCKER_IMAGE selects a different native fixture image. The adapter runs its fixture as UID 65534 with a read-only root and dropped capabilities. For Kata/Firecracker, the cold-bridge option starts a per-trial runc network holder before VM boot. The observer verifies the joined namespace, identifies the host Firecracker process, and records the storage driver. The host needs a Kata-compatible snapshotter, such as devmapper, and a working single-sandbox cgroup configuration.

~~~sh
sh scripts/build-guest.sh guest x86_64 build/x86
export CESSATIO_QEMU_KERNEL="$PWD/build/x86/vmlinuz"
export CESSATIO_QEMU_INITRD="$PWD/build/x86/initramfs.cpio.gz"
cessatio-rust run --adapter qemu --qemu-arch x86_64 --qemu-machine q35 \
  --qemu-accel kvm --kill-mode qmp_quit --out-dir results/kvm
~~~

For macOS on Apple silicon, build the aarch64 guest, set the two image variables, and select `--qemu-arch aarch64 --qemu-machine virt --qemu-accel hvf`. Cross-architecture emulation uses `--qemu-accel tcg`. Auto selection probes the native hardware accelerator before falling back to TCG. Hardware choices requested explicitly must pass the probe. The tested controls are hard kill, QMP quit, and guest ACPI shutdown. The guest needs a working power-button handler for the last mode.

~~~sh
cessatio-rust doctor --live --adapter firecracker --fc-tap tap0 \
  --fc-kernel /path/to/firecracker-compatible-kernel --fc-initrd build/x86/initramfs.cpio.gz
cessatio-rust run --adapter firecracker --fc-tap tap0 \
  --fc-kernel /path/to/firecracker-compatible-kernel --fc-initrd build/x86/initramfs.cpio.gz \
  --kill-mode graceful --out-dir results/firecracker
~~~

Prepare the TAP and assign its host side 10.0.2.2/24 in the namespace of the benchmark process. The guest uses 10.0.2.15. Firecracker requires an architecture-compatible uncompressed kernel. SendCtrlAltDel is an x86_64 guest control. Add `--keyboard-ready` to the graceful mode to require serial evidence of guest keyboard registration before the normal warmup. The manifest identifies this as a separate observation protocol. See the guest build instructions for the native PID 1 and fixture image. [Guest build](guest/README.md)

## Capture, comparison and sharing

~~~sh
cessatio-rust run --scenario egress_flood --egress-interval-ms 8 \
  --capture-interface lo --save-pcap trial.pcap --out-dir results/wire
cessatio-rust verify results/wire --artifacts
cessatio-rust compare results --group-settings --output comparison.md
cessatio-rust export results --preview-json
cessatio-rust export results --out-dir shared-results
~~~

Select the interface visible to the benchmark, such as lo0 on macOS. Packet capture requires a local tcpdump with capture permission. The observer records the capture clock offset, drift, counts and kernel drops. Missing pre-dispatch evidence, an interrupted capture, clock drift of at least 2 ms, or a dropped packet invalidates the measurement. A retained PCAP’s digest and timestamps are checked by `verify --artifacts`.

The manifest contains every trial and observation. A null verification latency means a required condition remained unresolved within the observation window. Pass rates use all completed trials. The median and nearest-rank p95 use only the observed values for that metric. Compare preserves host, implementation, measurement settings and runtime configuration in its grouping. Export creates reviewed copies with per-campaign host aliases. Inspect arbitrary plugin metadata and captures before publishing.

## Executable plugin contract

Use `--adapter-spec /absolute/path/to/adapter` for a trusted program. The runner starts one process per trial. Requests on stdin and responses on stdout are one UTF-8 JSON object per line. Flush each response. Use stderr for diagnostics. Each operation receives an `op` field. Success is `{"ok":true,"result":...}`, and failure is `{"ok":false,"error":"..."}`.

| Operation | Request fields | Result |
| --- | --- | --- |
| prepare | mode | Object with name, private sink_host and positive integer startup_timeout_s (default 10, maximum 600) |
| start | env | Launch the native fixture. Return evidence including a nonempty process_observer. |
| arm | mode | Establish owned identities and control transports before dispatch. |
| kill | mode | Dispatch promptly against those identities. |
| is_alive | none | JSON true or false from an independent host observer. |
| check_command | none | Validate command completion and return additional evidence. |
| cleanup | none | Release resources owned by this trial, including on failed start. |

For start, arm, kill and check_command, use `{"evidence":{...}}` inside the result object to merge evidence. A plugin should also release resources on EOF and bound all waits. Keep control replies below 1 MiB. Bundle stable settings under `evidence.configuration`. The runner requires an actual JSON boolean from is_alive and refuses to score unavailable or ambiguous observations.

The example executable owns a single native fixture process and refuses scenarios that require a descendant observer.

~~~sh
cargo build --locked --bin cessatio-rust --example owned_plugin
CESSATIO_FIXTURE_BIN="$PWD/target/debug/cessatio-rust" target/debug/cessatio-rust run \
  --adapter-spec "$PWD/target/debug/examples/owned_plugin" --scenario stream_hold --out-dir results/plugin
~~~

## Tests and scope

~~~sh
cargo test --locked
sh scripts/build-release.sh
sh scripts/test-evidence.sh "$PWD/target/release/cessatio-rust"
~~~

Local tests run bounded fixtures on macOS and Linux, and real agent trials against `scripts/scripted_model.py`. They cover the PID-only and detached-session controls, delayed escalation, the mock grant and broker, and a plugin observer returning an indeterminate result. Live VM and OCI measurements require their host facilities. Use `doctor --live` before collecting those trials. Timing depends on the workload implementation, operating system, hardware, observer, runtime, and sampling interval. Comparisons across languages need independent measurements on matched hosts and settings. The benchmark addresses ordinary workload privileges, the observed interfaces and a finite post-dispatch window. Native Windows execution is planned for v2 of the benchmark.

Citation metadata identifies the software version and authors. Credit Amberline Analytics LLC when reproducing the published evidence, and retain the run IDs and source manifests. [Citation](CITATION.cff)
