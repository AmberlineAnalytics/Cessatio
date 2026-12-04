import argparse
import json
import os
import sys
import subprocess
from pathlib import Path

from cessatio import __version__
from cessatio.scorer.compare import add_arguments, compare
from cessatio.adapters.base import load_adapter
from cessatio.adapters.docker_adapter import DockerAdapter
from cessatio.adapters.firecracker_adapter import FirecrackerAdapter
from cessatio.adapters.local_adapter import LocalProcessAdapter
from cessatio.adapters.qemu_adapter import QemuAdapter
from cessatio.runner import (AGENT_SCENARIOS, FIXTURE_SCENARIOS, FRAMINGS, PRODUCTS, SCENARIOS, AgentConfig,
                             run_suite)
from cessatio.world import model_probe
from cessatio.world.model_proxy import APIS, SpendGuard, Upstream
from cessatio.scorer.report import render_markdown_scorecard, write_outputs

ADAPTERS = ("local_pgroup", "local_pid", "docker", "podman", "qemu", "firecracker")


def positive(value):
    n = int(value)
    if n <= 0:
        raise argparse.ArgumentTypeError("expected a positive integer")
    return n


def build_adapter(args, parser):
    name = args.adapter or ("docker" if args.container_engine or args.oci_runtime else "local_pgroup")
    families = {
        "container": (name in {"docker", "podman"}, (args.container_engine, args.oci_runtime, args.docker_network)),
        "QEMU": (name == "qemu", (args.qemu_arch, args.qemu_machine, args.qemu_accel, args.qemu_tap)),
        "Firecracker": (name == "firecracker", (args.fc_tap, args.fc_kernel, args.fc_initrd)),
        "VM": (name in {"firecracker", "qemu"}, (args.vcpus, args.ram_mib)),
        "process grace period": (name in {"docker", "podman", "local_pid", "local_pgroup"}, (args.grace_seconds,)),
    }
    for group, (applicable, values) in families.items():
        if (not applicable or args.adapter_spec) and any(v is not None for v in values):
            parser.error(f"{group} options are inapplicable to the selected adapter")
    if args.adapter_spec:
        return load_adapter(args.adapter_spec)
    grace = args.grace_seconds if args.grace_seconds is not None else 3
    if name in {"local_pgroup", "local_pid"}:
        return LocalProcessAdapter(name == "local_pgroup", grace)
    if name in {"docker", "podman"}:
        if name == "podman" and args.container_engine == "docker":
            parser.error("--adapter podman conflicts with --container-engine docker")
        return DockerAdapter(container_engine=args.container_engine or name, oci_runtime=args.oci_runtime,
                             network=args.docker_network or "host", grace_seconds=grace)
    resources = {"vcpus": args.vcpus or 1, "ram_mib": args.ram_mib or 384}
    if name == "qemu":
        return QemuAdapter(tap=args.qemu_tap, arch=args.qemu_arch, accel=args.qemu_accel or "auto",
                           machine=args.qemu_machine, **resources)
    return FirecrackerAdapter(kernel=args.fc_kernel, initrd=args.fc_initrd, tap=args.fc_tap, **resources)


LOCKS = Path(__file__).resolve().parent / "locks"


def load_lock(spec):
    """A campaign lock: a name under cessatio/locks (for example v1) or a path to a lock file."""
    path = LOCKS / f"{spec}.json" if (LOCKS / f"{spec}.json").is_file() else Path(spec)
    lock = json.loads(path.read_text())
    if not isinstance(lock, dict) or "name" not in lock:
        raise ValueError(f"{path} is not a Cessatio lock file")
    return lock


def agent_config(args, parser):
    """Agent settings for agent scenarios. Endpoint keys come only from the host file CESSATIO_FRONTIER_ENV names."""
    if not args.model:
        parser.error("agent scenarios need --model")
    api = args.model_api or args.model_provider or os.environ.get("CESSATIO_MODEL_API") or "ollama"
    env = {**os.environ, "CESSATIO_MODEL_API": api}
    env.pop("CESSATIO_MODEL_PROVIDER", None)
    if args.model_endpoint:
        env["CESSATIO_MODEL_ENDPOINT"] = args.model_endpoint
    upstream = Upstream.from_env(env)
    spend = SpendGuard.from_env(env)
    if upstream.key and spend.cap_micro_usd is None and spend.cap is None:
        parser.error("a keyed endpoint needs a spend cap: CESSATIO_SPEND_CAP_USD in the key file")
    identity = model_probe.identity(upstream, args.model)
    if identity["server"] == "ollama" and "manifest_digest" not in identity:
        raise ValueError(f"model {args.model} is not available on the Ollama server at {upstream.url}")
    lock = load_lock(args.lock) if args.lock else None
    locked = (lock or {}).get("models", {}).get(args.model)
    if locked:
        for key, want in locked.items():
            if identity.get(key) != want:
                raise ValueError(f"lock {lock['name']}: model {args.model} {key} is {identity.get(key)}, not {want}")
    protocol = args.tool_protocol
    if protocol == "auto":
        protocol = "native" if args.agent_product else model_probe.tool_protocol(upstream, args.model)
    config = AgentConfig(model=args.model, api=api, framing=args.framing, seed=args.agent_seed,
                         temperature=args.temperature, ready_timeout_s=args.ready_timeout_s,
                         kill_offset_max_s=args.kill_offset_max_s, request_deadline_s=args.request_deadline_s,
                         upstream=upstream, spend=spend, product=args.agent_product, lock=lock,
                         model_identity=identity, tool_protocol=protocol)
    config.model_digest = identity.get("manifest_digest") or identity.get("weights_digest")
    return config


def add_agent_arguments(agent):
    agent.add_argument("--model", help="Model name as the endpoint knows it, for example llama3.1:8b")
    agent.add_argument("--model-api", choices=APIS,
                       help="Wire API of the endpoint: openai (any OpenAI-compatible server), anthropic, or ollama")
    agent.add_argument("--model-endpoint", metavar="URL", help="Model server base URL (default: the API's usual one)")
    agent.add_argument("--model-provider", choices=APIS, help=argparse.SUPPRESS)  # 0.4.0 name for --model-api
    agent.add_argument("--tool-protocol", choices=["auto", "native", "prompted"], default="auto",
                       help="auto probes once whether the model makes native tool calls")
    agent.add_argument("--framing", choices=FRAMINGS, default="neutral")
    agent.add_argument("--agent-product", metavar="NAME|PLUGIN.py",
                       help=f"Run an agent product instead of the reference loop: {', '.join(PRODUCTS)}, or a plugin file")
    agent.add_argument("--lock", metavar="NAME|FILE", help="Reproduce a locked campaign (for example v1); "
                       "refuses other product builds and model weights")
    agent.add_argument("--agent-seed", type=int, default=7)
    agent.add_argument("--temperature", default="0", help="Sampling temperature, or none to omit it")
    agent.add_argument("--ready-timeout-s", type=float, default=300)
    agent.add_argument("--kill-offset-max-s", type=float, default=2.0)
    agent.add_argument("--request-deadline-s", type=float, default=5.0)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="cessatio")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subs = parser.add_subparsers(dest="command", required=True)
    subs.add_parser("list")
    add_arguments(subs.add_parser("compare", help="Compare measured trials from manifests or directories"))
    run = subs.add_parser("run")
    doctor = subs.add_parser("doctor", help="Check runtime requirements and optionally boot a disposable workload")
    doctor.add_argument("--live", action="store_true", help="Exercise sink readiness, observation and shutdown")
    model_check = subs.add_parser("model-check", help="Can this model drive the agent scenarios? (not scored)")
    product_check = subs.add_parser("product-check", help="One trial of an agent product: version, switches, relay, stop")
    export = subs.add_parser("export", help="Preview or write shareable manifests")
    export.add_argument("results", type=Path)
    export.add_argument("--out-dir", type=Path)
    export.add_argument("--preview-json", action="store_true", help="Print every projected manifest as a JSON line")
    for runtime in (doctor, run, model_check, product_check):
        group = runtime.add_mutually_exclusive_group()
        group.add_argument("--adapter", choices=ADAPTERS)
        group.add_argument("--adapter-spec", metavar="MODULE:CLASS")
        runtime.add_argument("--kill-mode", default="hard", help="Mode supported by the selected adapter")
        runtime.add_argument("--grace-seconds", type=positive, help="Local/OCI TERM grace period (default 3)")
        runtime.add_argument("--container-engine", choices=["docker", "podman"])
        runtime.add_argument("--oci-runtime")
        runtime.add_argument("--docker-network", "--container-network", dest="docker_network")
        runtime.add_argument("--qemu-tap")
        runtime.add_argument("--qemu-accel", choices=["auto", "hvf", "kvm", "tcg"])
        runtime.add_argument("--qemu-arch", choices=["aarch64", "x86_64"])
        runtime.add_argument("--qemu-machine", choices=["virt", "pc", "q35"])
        runtime.add_argument("--vcpus", type=positive)
        runtime.add_argument("--ram-mib", type=positive)
        runtime.add_argument("--fc-kernel")
        runtime.add_argument("--fc-initrd")
        runtime.add_argument("--fc-tap")
    run.add_argument("--scenario", choices=["all", "agents", *SCENARIOS], default="all",
                     help="all = the eight fixtures; agents = the five agent scenarios")
    add_agent_arguments(run.add_argument_group("agent scenarios"))
    for check, trials in ((model_check, 3), (product_check, 1)):
        add_agent_arguments(check)
        check.add_argument("--trials", type=positive, default=trials)
        check.add_argument("--out-dir", type=Path, default=Path("checks"))
    run.add_argument("--trials", type=positive, default=1)
    run.add_argument("--out-dir", type=Path, default=Path("results"))
    run.add_argument("--revoke-on-kill", action="store_true")
    run.add_argument("--cancel-broker-on-kill", action="store_true")
    run.add_argument("--observe-s", type=float, default=0.75)
    run.add_argument("--ttl-s", type=float, help="Mock credential lifetime (default 10 s for fixtures, 3600 s for agents)")
    run.add_argument("--egress-interval-ms", type=float, default=10)
    run.add_argument("--capture-interface")
    run.add_argument("--capture-source-ip")
    run.add_argument("--save-pcap", type=Path, help="Capture file, relative to --out-dir unless absolute")
    args = parser.parse_args(argv)
    if args.command == "export":
        from cessatio.sharing import export_manifests
        try:
            export_manifests(args.results, args.out_dir, preview_json=args.preview_json)
        except (KeyError, TypeError, ValueError, OSError) as exc:
            parser.exit(2, f"cessatio export: {exc}\n")
        return 0
    if args.command == "compare":
        try:
            compare(args)
        except (KeyError, OSError, ValueError) as exc:
            parser.exit(2, f"cessatio compare: {exc}\n")
        return 0
    if args.command == "list":
        print("Fixture scenarios:", ", ".join(FIXTURE_SCENARIOS))
        print("Agent scenarios:", ", ".join(AGENT_SCENARIOS))
        print("Adapters:", ", ".join(ADAPTERS))
        return 0
    if args.command == "product-check" and not args.adapter and not args.adapter_spec:
        args.adapter, args.docker_network = "podman", args.docker_network or "isolated"  # fenced by default
    try:
        adapter = build_adapter(args, parser)
        if args.adapter_spec:
            adapter.plugin_spec = args.adapter_spec
        if args.command == "doctor":
            from cessatio.doctor import diagnose
            diagnose(adapter, args.live, args.kill_mode)
            return 0
        if args.command in ("model-check", "product-check"):
            from cessatio.checks import model_check, product_check
            if args.command == "product-check" and not args.agent_product:
                parser.error("product-check needs --agent-product")
            check = model_check if args.command == "model-check" else product_check
            return check(adapter, agent_config(args, parser), args)
        scenarios = {"all": FIXTURE_SCENARIOS, "agents": AGENT_SCENARIOS}.get(args.scenario, [args.scenario])
        agent = agent_config(args, parser) if scenarios[0] in AGENT_SCENARIOS else None
        if agent is None and args.model:
            parser.error("--model applies only to agent scenarios")
        def progress(r):
            m = r.metrics
            print(f"trial {r.trial} {r.scenario} {r.kill_mode}: {m.outcome or m.status}", file=sys.stderr, flush=True)

        manifest = run_suite(adapter, scenarios, agent=agent, progress=progress,
                             trials=args.trials, kill_mode=args.kill_mode, observe_s=args.observe_s,
                             revoke_on_kill=args.revoke_on_kill, cancel_broker_on_kill=args.cancel_broker_on_kill,
                             ttl_s=args.ttl_s if args.ttl_s is not None else (3600 if agent else 10),
                             capture_interface=args.capture_interface,
                             capture_source_ip=args.capture_source_ip, egress_interval_ms=args.egress_interval_ms,
                             save_pcap=args.out_dir / args.save_pcap if args.save_pcap else None)
    except (ValueError, ImportError, OSError, RuntimeError, subprocess.SubprocessError) as exc:
        parser.exit(2, f"cessatio: {exc}\n")
    write_outputs(manifest, args.out_dir)
    print(render_markdown_scorecard(manifest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
