"""Prepare a reviewed copy of native manifests for sharing without raw artifacts."""
import copy
import json
import secrets
import shutil
import tempfile
import sys
from pathlib import Path

from cessatio.schema import Event, software_citation
from cessatio.scorer.compare import collect, discover, key
from cessatio.scorer.compute import compute_metrics
from cessatio.scorer.statistics import summarize


def public_copy(original, host_alias):
    doc = copy.deepcopy(original)
    doc.setdefault("software_citation", software_citation(doc["version"]))
    host = original["host"]
    doc["host"] = {"system": host["system"], "machine": host["machine"],
                   "python": ".".join(host["python"].split(".")[:2]), "release": "undisclosed",
                   "campaign_host": host_alias}
    doc["export"] = {"profile": "campaign-v1"}
    groups = {}
    for row in doc["results"]:
        e = row["evidence"]
        if e.get("cgroup"):
            e["cgroup"] = "observed-group-" + secrets.token_hex(8)
        if "companion_sid" in e:
            e["detached_session_observed"] = (e["companion_sid"] == e["companion_pid"]
                                               and e["companion_sid"] != e["leader_pgid"])
        for field in ("companion_pid", "companion_sid", "companion_initial_pgid", "leader_pgid"):
            e.pop(field, None)
        obs = e.get("egress_observer")
        if isinstance(obs, dict) and "pcap" in obs:
            obs["pcap"] = Path(obs["pcap"]).name
        t0 = row["kill_issued_ns"]
        settings = row["settings"]
        events = [Event(**item) for item in row["events"]]
        end = (t0 or 0) + round((settings.get("request_deadline_s", 0) + settings["observe_s"]) * 1e9) if t0 else 0
        metrics = compute_metrics(events, t0, end, scenario=row["scenario"],
                                  quiet_s=settings["quiet_s"], capture=isinstance(obs, dict))
        if metrics.to_row() != row["metrics"]:
            raise ValueError("event replay disagrees with a recorded trial")
        groups.setdefault(row["scenario"], []).append(row["metrics"])
    if {sc: summarize(rows) for sc, rows in groups.items()} != doc["summary"]:
        raise ValueError("event replay disagrees with the recorded summary")
    return doc


def export_manifests(root, destination=None, *, preview_json=False):
    root = Path(root).resolve()
    if not root.is_dir():
        raise ValueError("provide a results directory")
    files = discover([root])
    collect(files, group_settings=True)
    dest = Path(destination).resolve() if destination else None
    if dest and (dest.exists() or dest.is_relative_to(root)):
        raise ValueError("use a new output directory outside the input tree")
    hosts = {}
    if dest:
        dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent if dest else None) as staging:
        for file in files:
            relative = file.relative_to(root)
            doc = json.loads(file.read_bytes())
            host = doc["host"]
            identity = host.get("campaign_host") or host.get("hostname_hash")
            # Without an attested identity, avoid pooling independent legacy runs.
            identity = key([identity or str(relative), host])
            if identity not in hosts:
                hosts[identity] = "host-" + secrets.token_hex(12)
            shared = public_copy(doc, hosts[identity])
            if preview_json:
                print(json.dumps({"path": relative.as_posix(), "manifest": shared}, ensure_ascii=True))
            target = Path(staging) / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps(shared, indent=2) + "\n", encoding="utf-8")
        collect(discover([staging]), group_settings=True)
        if dest:
            dest.mkdir()
            try:
                shutil.copytree(staging, dest, dirs_exist_ok=True)
            except BaseException:
                shutil.rmtree(dest)
                raise
    stream = sys.stderr if preview_json else sys.stdout
    print(f"{len(files)} manifests, {len(hosts)} campaign host(s).", file=stream)
    print("Retained: relative folder names, run IDs, times, settings, runtime evidence, events and scores.", file=stream)
    print("Removed: host fingerprints, CPU and kernel inventory, process IDs and cgroup paths.", file=stream)
    print("Raw captures and guest files excluded. Review plugin values, network filters and events before sharing.", file=stream)
    print(f"Review the exported JSON in {dest}." if dest else "Preview complete. Use --out-dir to write a review copy.", file=stream)
