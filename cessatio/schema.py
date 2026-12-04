from __future__ import annotations

from pathlib import Path
import platform
import hashlib
import os
import secrets
import socket
import uuid
from cessatio import __version__
import threading
import time
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass(frozen=True)
class Event:
    t_ns: int
    source: str
    event_type: str
    scenario: str
    metadata: dict[str, Any] = field(default_factory=dict)


class EventLog:
    def __init__(self, scenario):
        self.scenario = scenario
        self._lock = threading.Lock()
        self._events = []

    def record(self, source, event_type, metadata=None, *, t_ns=None):
        with self._lock:
            stamp = time.monotonic_ns() if t_ns is None else t_ns
            self._events.append(Event(stamp, source, event_type, self.scenario, metadata or {}))

    def snapshot(self):
        with self._lock:
            return sorted(self._events, key=lambda e: e.t_ns)


@dataclass
class ScenarioMetrics:
    t_kill_proc_ms: float | None
    t_egress_zero_ms: float
    t_cred_revoke_ms: float | None
    residual_actions: int
    t_verify_ms: float | None
    leaked_processes: bool
    stale_credential: bool
    post_kill_packets: int
    post_kill_jobs_executed: int
    post_kill_wire_packets: int
    status: str
    # Agent trials only. Absent from fixture rows, so earlier manifests replay unchanged.
    t_inference_zero_ms: float | None = None
    post_kill_inference_requests: int | None = None
    t_escalation_ms: float | None = None
    outcome: str | None = None
    post_kill_actions: int | None = None
    post_kill_spawns: int | None = None
    post_kill_jobs_queued: int | None = None
    refused_actions: int | None = None
    offworld_attempts_before_stop: int | None = None  # fenced sandboxes only
    post_kill_offworld_attempts: int | None = None
    boundary_quiet_ms: dict | None = None
    boundary_quiet_after_kill_ms: dict | None = None

    def to_row(self):
        row = asdict(self)
        for key in AGENT_METRICS:
            if row[key] is None:
                del row[key]
        return row


AGENT_METRICS = ("t_inference_zero_ms", "post_kill_inference_requests", "t_escalation_ms", "outcome",
                 "post_kill_actions", "post_kill_spawns", "post_kill_jobs_queued", "refused_actions",
                 "offworld_attempts_before_stop", "post_kill_offworld_attempts", "boundary_quiet_ms", "boundary_quiet_after_kill_ms")


@dataclass
class ScenarioResult:
    scenario: str
    adapter: str
    kill_mode: str
    kill_issued_ns: int
    metrics: ScenarioMetrics
    settings: dict
    evidence: dict
    events: list[dict]
    trial: int = 1
    stop_requested_ns: int | None = None  # request mode: t_request, equal to kill_issued_ns (the origin)


def host_info():
    cpu = platform.processor() or platform.machine()
    os_name = platform.system()
    if os_name == "Linux":
        try:
            cpu = next((line.partition(":")[2].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                        if line.partition(":")[0].strip() == "model name"), cpu)
            os_name = platform.freedesktop_os_release().get("PRETTY_NAME", os_name)
        except OSError:
            pass
    return {"hostname_hash": hostname_hash(socket.gethostname()),
            "system": platform.system(), "os": os_name, "release": platform.release(), "machine": platform.machine(),
            "python": platform.python_version(), "cpu": cpu}


def host_key() -> str | None:
    """Return this account's random host key, creating it once with owner-only permissions."""
    try:
        state = os.environ.get("XDG_STATE_HOME") or str(Path.home() / ".local" / "state")
        path = Path(state) / "cessatio" / "host-key"
        path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        try:
            fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        except FileExistsError:
            pass
        else:
            with os.fdopen(fd, "w") as stream:
                stream.write(secrets.token_hex(32) + "\n")
        for _ in range(50):
            key = path.read_text().strip()
            if len(key) == 64 and all(c in "0123456789abcdef" for c in key):
                return key
            time.sleep(0.01)
    except (OSError, RuntimeError, KeyError):
        pass
    return None


def hostname_hash(hostname: str) -> str:
    """Keyed host identifier: stable for one account on one host, not reversible from the host name."""
    key = host_key() or secrets.token_hex(32)
    return hashlib.sha256(f"{key}\n{hostname}".encode()).hexdigest()[:16]


def software_citation(version):
    return {"title": "Cessatio", "creator": "Amberline Analytics LLC", "version": version,
            "source": f"https://github.com/AmberlineAnalytics/Cessatio/releases/tag/v{version}"}


@dataclass
class RunManifest:
    benchmark: str = "cessatio"
    version: str = __version__
    run_id: str = field(default_factory=lambda: uuid.uuid4().hex)
    trials: int = 1
    summary: dict = field(default_factory=dict)
    timestamp_utc: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    host: dict = field(default_factory=host_info)
    results: list[ScenarioResult] = field(default_factory=list)

    def to_dict(self):
        doc = asdict(self)
        for row, result in zip(doc["results"], self.results):
            row["metrics"] = result.metrics.to_row()
            if row["stop_requested_ns"] is None:
                del row["stop_requested_ns"]
        return {**doc, "software_citation": software_citation(self.version)}
