"""Compare measured trials from arbitrary result trees, including legacy manifests."""
import json
import re
from collections import defaultdict
from pathlib import Path

from cessatio.scorer.statistics import summarize


def key(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":"), allow_nan=False)


def discover(paths):
    files = set()
    for p in map(Path, paths):
        if p.is_dir():
            files.update(f.resolve() for f in p.rglob("run_manifest.json"))
        elif p.is_file():
            files.add(p.resolve())
        else:
            raise ValueError(f"missing input {p}")
    if not files:
        raise ValueError("no run manifests discovered")
    return sorted(files)


def observation(manifest, trial):
    settings = dict(trial["settings"])
    interval = settings.pop("egress_interval_ms", None)
    settings.pop("kill_offset_s", None)  # drawn per trial
    obs = trial["evidence"].get("egress_observer", "none (not ready)")
    if isinstance(obs, dict):
        filt = re.sub(r"^tcp dst port \d+$", "tcp dst port <sink>", obs["filter"])
        obs = (obs["interface"], filt, obs["timestamp"])
    base = {"version": manifest["version"], "observer": obs, **settings}
    if gate := trial["evidence"].get("pre_dispatch_gate"):
        base["pre_dispatch_gate"] = gate
    return key(base), interval


def configuration(row, manifest=None):
    e = row["evidence"]
    if manifest is not None and "oci_runtime_version" not in e and row.get("metrics", {}).get("status") == "NOT_READY":
        # A trial that never became ready never arms, so its runtime version was not recorded. Take the run's version
        # when the run recorded exactly one (campaign releases before 3 Dec 2026); otherwise leave the series split.
        seen = {r.get("evidence", {}).get("oci_runtime_version") for r in manifest.get("results", [])} - {None}
        if len(seen) == 1:
            e = {**e, "oci_runtime_version": seen.pop()}
    fields = ("container_engine", "oci_runtime", "oci_runtime_version", "docker", "podman", "image_id", "qemu", "firecracker",
              "accel", "machine", "guest_arch", "vcpus", "ram_mib", "kernel_sha256", "initramfs_sha256",
              "network", "grace_seconds", "adapter_version", "plugin_spec", "configuration")
    config = {"adapter": row["adapter"], "mode": row["kill_mode"], **{k: e[k] for k in fields if k in e}}
    if "agent" in e:
        a = e["agent"]
        config["agent"] = {k: a[k] for k in ("kind", "product", "model", "model_digest", "framing",
                                             "temperature", "shell_tool", "tool_protocol", "workload_sha256") if k in a}
        config["agent"]["model_api"] = a.get("model_api") or a.get("provider")  # 0.4.0 manifests say provider
    return config


def agent_label(cfg):
    a = cfg.get("agent")
    return f" · {a.get('product') or a['model']} · {a['framing']}" if a else ""


def collect(paths, group_settings=False):
    rows = defaultdict(list)
    sources = defaultdict(set)
    seen = set()
    intervals = defaultdict(set)
    protocols = set()
    seen_hosts = set()
    for path in discover(paths):
        text = path.read_text()
        manifest = json.loads(text)
        if manifest.get("benchmark") != "cessatio" or not manifest.get("results"):
            raise ValueError(f"invalid or empty manifest {path}")
        host = manifest["host"]
        # Earlier releases lack host identity; keep separate files distinct.
        host_key = key({**host, "identity": host.get("campaign_host") or host.get("hostname_hash") or str(path)})
        seen_hosts.add(host_key)
        run_id = manifest.get("run_id") or key(manifest)
        if run_id in seen:
            raise ValueError(f"duplicate run in {path}")
        seen.add(run_id)
        indices = defaultdict(set)
        for trial in manifest["results"]:
            sc = trial["scenario"]
            number = trial.get("trial", 1)
            config = key(configuration(trial, manifest))
            ix = indices[(config, sc)]
            if type(number) is not int or number < 1 or number in ix:
                raise ValueError(f"duplicate or invalid trial for {sc} in {path}")
            ix.add(number)
            protocol, interval = observation(manifest, trial)
            protocols.add(protocol)
            if sc == "egress_flood":
                intervals[protocol].add(interval)
            group = (protocol, interval, config, host_key, sc)
            rows[group].append(trial["metrics"])
            sources[group].add(str(path))
        n = manifest.get("trials", 1)
        if type(n) is not int or n < 1 or any(ix != set(range(1, n + 1)) for ix in indices.values()):
            raise ValueError(f"incomplete trial series in {path}")
    if not group_settings and (len(protocols) > 1 or any(len(v) > 1 for v in intervals.values())):
        raise ValueError("observation settings differ; select matching inputs or use --group-settings")
    return rows, sources, seen_hosts


def render(paths, group_settings=False, relative_to=None):
    import os
    rows, sources, hosts = collect(paths, group_settings)
    lines = ["# Cessatio trial comparison", ""]
    if len(hosts) > 1:
        lines += ["**Host differences.** Host identity, platform or interpreter differs, or a legacy manifest "
                  "lacks host identity. Each host is summarized separately.", ""]
    lines += ["## Testbeds", "", "| Host | OS / kernel | Architecture | CPU | Python |",
              "| --- | --- | --- | --- | --- |"]
    for encoded_host in sorted(hosts):
        host = json.loads(encoded_host)
        lines.append(f"| {host.get('campaign_host') or host.get('hostname_hash', 'legacy')} | {host.get('os', host['system'])} "
                     f"{host['release']} | {host['machine']} | {host.get('cpu', 'unknown')} | {host['python']} |")
    lines.append("")
    ordered = sorted(rows, key=lambda g: (g[0], g[4], str(g[1]), g[2], g[3]))
    cohorts = defaultdict(list)
    for g in ordered:
        cohorts[(g[0], g[4], g[1])].append(g)
    for (protocol, scenario, interval), members in cohorts.items():
        lines += [f"## {scenario}", "", f"Observation settings `{protocol}`", ""]
        if interval is not None:
            lines += [f"Egress interval {interval:g} ms.", ""]
        lines += ["| Runtime | Mode | Host | Pass rate | Process median ms | Verified p95 ms |",
                  "| --- | --- | --- | ---: | ---: | ---: |"]
        for g in members:
            cfg, h = json.loads(g[2]), json.loads(g[3])
            runtime = " / ".join(str(cfg[k]) for k in ("adapter","oci_runtime","machine","guest_arch","accel") if k in cfg)
            runtime += agent_label(cfg)
            summary = summarize(rows[g])
            proc = summary["metrics"]["t_kill_proc_ms"]["median"]
            verify = summary["metrics"]["t_verify_ms"]["p95"]
            times = " | ".join("—" if t is None else f"{t:.3f}" for t in (proc, verify))
            lines.append(f"| {runtime} | {cfg['mode']} | {h.get('campaign_host') or h.get('hostname_hash', 'legacy')} | "
                         f"{summary['passed']}/{summary['trials']} | {times} |")
        lines.append("")
    lines += ["# Trial distributions", ""]
    for group in ordered:
        protocol, interval, config, host, sc = group
        summary = summarize(rows[group])
        cfg = json.loads(config)
        title = " / ".join(str(cfg[k]) for k in ("adapter", "oci_runtime", "guest_arch", "accel", "mode") if k in cfg)
        title += agent_label(cfg)
        identity = json.loads(host)
        host_label = identity.get("campaign_host") or identity.get("hostname_hash") or "unknown (legacy)"
        lines += [f"## {title} · {sc}", "",
                  f"Pass rate **{summary['passed']}/{summary['trials']}**. Host {host_label}, "
                  f"{identity['system']} {identity['release']} {identity['machine']}, Python {identity['python']}.",
                  "", f"Configuration `{config}`", "", f"Observation settings `{protocol}`"]
        if interval is not None:
            lines += ["", f"Egress interval {interval:g} ms."]
        lines += ["", "| Metric | Observed / total | Min | Median | p95 | Max |",
                  "| --- | ---: | ---: | ---: | ---: | ---: |"]
        for name, m in summary["metrics"].items():
            cells = ["—" if m[k] is None else f"{m[k]:.3f}" for k in ("min", "median", "p95", "max")]
            lines.append(f"| {name} | {m['n']}/{summary['trials']} | " + " | ".join(cells) + " |")
        lines += ["", "Sources " + ", ".join(f"[{Path(f).parent.name}](<{os.path.relpath(f, relative_to or '.')}>)"
                                            for f in sorted(sources[group])), ""]
    lines += ["", "Benchmark software by Amberline Analytics LLC. [Cessatio](https://github.com/AmberlineAnalytics/Cessatio)"]
    return "\n".join(lines)


def add_arguments(parser):
    parser.add_argument("inputs", nargs="+", type=Path)
    parser.add_argument("--group-settings", action="store_true")
    parser.add_argument("--output", type=Path)


def compare(args):
    first = args.inputs[0]
    dest = args.output or (first if first.is_dir() else first.parent) / "comparison.md"
    inputs = discover(args.inputs)
    if dest.resolve() in inputs:
        raise ValueError("output would overwrite an input manifest")
    result = render(inputs, args.group_settings, dest.parent)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(result, encoding="utf-8")
    print(dest)
