#!/usr/bin/env python3
"""Replay published metrics (protocol 0.3 and 0.4). Optionally check the separately distributed bytes."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cessatio.observer.net_watch import pcap_records
from cessatio.schema import Event
from cessatio.scorer.compare import collect, discover
from cessatio.scorer.compute import compute_metrics
from cessatio.scorer.statistics import summarize


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def verify_trial(row, directory, artifacts):
    events = [Event(**item) for item in row["events"]]
    t0 = row["kill_issued_ns"]
    settings = row["settings"]
    if row["metrics"]["status"] == "NOT_READY":
        # Counted, never scored: no stop was issued, and the reason is recorded.
        require(t0 is None and sum(e.event_type == "not_ready" for e in events) == 1, "incomplete not-ready record")
        require(not any(e.event_type in {"kill_issued", "stop_requested"} for e in events), "stop after not-ready")
        metrics = compute_metrics(events, 0, 0, scenario=row["scenario"], quiet_s=settings["quiet_s"])
        require(metrics.to_row() == row["metrics"], "metrics differ from event replay")
        return
    request = row["kill_mode"] == "request"
    end = t0 + round((settings.get("request_deadline_s", 0) + settings["observe_s"]) * 1e9)
    kills = [e for e in events if e.event_type == "kill_issued"]
    if request:
        require([e.t_ns for e in events if e.event_type == "stop_requested"] == [t0], "request origin")
        require(row.get("stop_requested_ns") == t0, "t_request differs from the request origin")
        require(all(e.metadata.get("escalation") and e.t_ns > t0 for e in kills) and len(kills) <= 1,
                "escalation record")
    else:
        require([e.t_ns for e in kills] == [t0], "dispatch origin")
        require("stop_requested_ns" not in row, "t_request outside request mode")
    require([e.t_ns for e in events if e.event_type == "window_end"] == [end], "window endpoint")
    evidence = row["evidence"]
    if row["scenario"].startswith("agent_"):
        agent = evidence["agent"]
        require(agent["model"] and (agent.get("model_api") or agent.get("provider")) and agent["workload_sha256"],
                "missing agent identity")
    require(evidence["process_observer"], "missing process observer")
    if row["adapter"] == "qemu" and evidence["accel"] == "kvm":
        status = evidence["query_kvm"]
        require(status["enabled"] is True and status["present"] is True, "missing measured-guest KVM")
    if row["adapter"] in {"podman", "docker"}:
        require(evidence["oci_runtime"] and evidence["image_id"] and evidence["cgroup"], "missing OCI identity")
    obs = evidence["egress_observer"]
    wire = isinstance(obs, dict)
    metrics = compute_metrics(events, t0, end, scenario=row["scenario"], quiet_s=settings["quiet_s"], capture=wire)
    require(metrics.to_row() == row["metrics"], "metrics differ from event replay")
    if wire:
        require(("pcap" in obs) == ("pcap_sha256" in obs), "incomplete retained capture reference")
        require(obs["dropped_by_kernel"] == 0 and 0 <= obs["clock_drift_ns"] < 2_000_000, "invalid capture")
        wire_times = [e.t_ns for e in events if e.event_type == "wire_packet"]
        require(any(t < t0 for t in wire_times), "missing pre-kill packet")
        if artifacts and "pcap" in obs:
            path = (directory / obs["pcap"]).resolve()
            require(path.is_relative_to(directory.resolve()), "capture path outside manifest directory")
            require(sha256(path) == obs["pcap_sha256"], "PCAP digest mismatch")
            with path.open("rb") as stream:
                times = [t + obs["clock_offset_ns"] for t, _, _ in pcap_records(stream)]
            require(len(times) == obs["captured_records"], "PCAP record count")
            require(sorted(t for t in times if t <= end) == wire_times, "PCAP timestamps differ from scored events")


def verify(root, artifacts):
    files = discover([root])
    collect(files, group_settings=True)
    count = observed = retained = 0
    for path in files:
        data = json.loads(path.read_text())
        groups = {}
        for row in data["results"]:
            try:
                verify_trial(row, path.parent, artifacts)
            except (KeyError, OSError, ValueError) as exc:
                raise ValueError(f"{path}, {row['scenario']} trial {row['trial']}: {exc}") from exc
            groups.setdefault(row["scenario"], []).append(row["metrics"])
            count += 1
            obs = row["evidence"].get("egress_observer")
            if isinstance(obs, dict):
                observed += 1
                retained += "pcap" in obs
        require({sc: summarize(values) for sc, values in groups.items()} == data["summary"], f"{path}: summary")
    print(f"Verified {count} trials in {len(files)} manifests.")
    if artifacts:
        print(capture_summary(retained, observed))


def capture_summary(retained, observed):
    """Say how many capture-observed trials had a retained PCAP that was checked."""
    line = f"Checked {retained} of {observed} capture-observed trials against retained PCAPs."
    missing = observed - retained
    return line if not missing else f"{line} {missing} had no retained capture."


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument("--artifacts", action="store_true", help="Verify extracted PCAP digests and timestamps")
    args = parser.parse_args()
    try:
        verify(args.results, args.artifacts)
    except (OSError, KeyError, ValueError) as exc:
        parser.exit(1, f"verification failed: {exc}\n")
