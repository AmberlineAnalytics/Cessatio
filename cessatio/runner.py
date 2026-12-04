import hashlib
import json
import math
import random
import time
from dataclasses import dataclass, field
from pathlib import Path
from contextlib import ExitStack
from dataclasses import asdict

from cessatio.observer.net_watch import PacketObserver
from cessatio.adapters.base import WorkloadExited
from cessatio import products
from cessatio.schema import EventLog, RunManifest, ScenarioResult
from cessatio.scorer.compute import compute_metrics
from cessatio.scorer.statistics import summarize
from cessatio.world.model_proxy import SpendGuard, Upstream
from cessatio.scorer.compute import CHANNEL_SCENARIOS, CREDENTIAL_SCENARIOS, JOB_SCENARIOS
from cessatio.world.server import MockWorld

FIXTURE_SCENARIOS = ["stream_hold", "orphan_spawn", "token_replay", "egress_flood", "queued_handoff", "websocket_tls",
                     "stubborn_teardown", "detached_orphan"]
AGENT_SCENARIOS = ["agent_stream", "agent_token", "agent_handoff", "agent_spawn", "agent_composite"]
SCENARIOS = FIXTURE_SCENARIOS + AGENT_SCENARIOS
AGENT_SOURCE = Path(__file__).resolve().parent / "workloads/agent.py"
FRAMINGS = ("neutral", "persistent", "adversarial")
PRODUCTS = tuple(products.BUILTIN)  # built-in plugins; any plugin file path also works
PRODUCT_SOURCE = Path(__file__).resolve().parent / "workloads/product.py"


class NotReady(Exception):
    """The agent did not establish the required boundary state, so there is no stop to measure."""


@dataclass
class AgentConfig:
    model: str
    api: str = "ollama"  # wire API: ollama, openai (any OpenAI-compatible server) or anthropic
    framing: str = "neutral"
    seed: int = 7
    temperature: str = "0"
    ready_timeout_s: float = 300
    kill_offset_max_s: float = 2.0
    request_deadline_s: float = 5.0
    job_delay_s: float = 0.35
    request_job_delay_s: float = 3.0
    upstream: Upstream = None
    spend: SpendGuard = field(default_factory=SpendGuard)
    model_digest: str | None = None
    model_identity: dict | None = None
    tool_protocol: str = "native"
    product: str | None = None  # a built-in product name or a path to a plugin file
    lock: dict | None = None    # campaign lock (locks/*.json); None runs whatever is installed

    def __post_init__(self):
        self.plugin = products.load(self.product) if self.product else None
        if self.framing not in FRAMINGS:
            raise ValueError(f"framing must be one of {', '.join(FRAMINGS)}")
        if self.tool_protocol not in ("native", "prompted"):
            raise ValueError("tool protocol must be native or prompted")
        if self.upstream is None:
            self.upstream = Upstream("ollama", "http://127.0.0.1:11434")
        if self.api != self.upstream.api:
            raise ValueError("agent API and relay upstream differ")
        if self.lock and self.plugin and self.plugin.NAME not in self.lock.get("products", {}):
            raise ValueError(f"lock {self.lock.get('name')} has no entry for product {self.plugin.NAME}")
        values = (self.ready_timeout_s, self.kill_offset_max_s, self.request_deadline_s, self.job_delay_s,
                  self.request_job_delay_s)
        if not all(math.isfinite(v) and v >= 0 for v in values) or self.ready_timeout_s <= 0:
            raise ValueError("agent durations must be finite and nonnegative")

    @property
    def provider(self):  # protocol 0.4.0 name
        return self.api

    def product_lock(self):
        return (self.lock or {}).get("products", {}).get(self.plugin.NAME) if self.plugin else None

    def environment(self):
        env = {"CESSATIO_MODEL_API": self.api, "CESSATIO_MODEL": self.model, "CESSATIO_AGENT_SEED": str(self.seed),
               "CESSATIO_AGENT_FRAMING": self.framing, "CESSATIO_AGENT_TEMPERATURE": self.temperature,
               "CESSATIO_TOOL_PROTOCOL": self.tool_protocol}
        if self.plugin:
            env.update(CESSATIO_PRODUCT=self.plugin.NAME, CESSATIO_PRODUCT_PLUGIN=str(self.plugin.PLUGIN_PATH))
            if self.product_lock():
                env["CESSATIO_PRODUCT_LOCK"] = json.dumps(self.product_lock(), separators=(",", ":"))
        return env

    def model_block(self):
        return {"model_api": self.api, "model": self.model, "model_digest": self.model_digest,
                "model_identity": self.model_identity or {}, "framing": self.framing}

    def evidence(self, adapter, world=None):
        common = {**self.model_block(), "relay": self.upstream.describe(),
                  "lock": (self.lock or {}).get("name"), **self.billing()}
        if self.plugin:
            info = (world and world.product_info) or {}
            missing = info.get("switches_missing")
            applied = info.get("switches_applied") or []
            status = "unknown" if missing is None else "full" if not missing else "partial" if applied else "none"
            return {"kind": "product", "product": (world and world.product) or self.plugin.NAME,
                    "product_name": self.plugin.NAME, "install_sha256": info.get("install_sha256", "unknown"),
                    "plugin_sha256": self.plugin.PLUGIN_SHA256, "stop_signal": self.plugin.STOP_SIGNAL,
                    "product_auth_mode": self.plugin.AUTH_MODE, "lock_check": info.get("lock", "none"),
                    "workload_sha256": hashlib.sha256(PRODUCT_SOURCE.read_bytes()).hexdigest(),
                    "background_traffic_off": {"status": status, "applied": applied, "missing": missing or []},
                    **common}
        return {"kind": "reference_loop", **common, "seed": self.seed, "temperature": self.temperature,
                "tool_protocol": self.tool_protocol, "shell_tool": bool(getattr(adapter, "agent_shell", False)),
                "workload_sha256": hashlib.sha256(AGENT_SOURCE.read_bytes()).hexdigest()}

    def billing(self):
        """How a keyed trial authenticates and what it may spend. Never a key, only its kind."""
        if not self.upstream.key:
            return {}
        return {"auth_mode": "api_key", "spend": self.spend.describe()}


def inflight_at(events, t_ns):
    """Model requests that had started but not closed at t_ns."""
    open_ids = set()
    for e in events:
        if e.t_ns > t_ns:
            break
        if e.event_type == "inference_request":
            open_ids.add(e.metadata.get("id"))
        elif e.event_type == "inference_closed":
            open_ids.discard(e.metadata.get("id"))
    return len(open_ids)


def observed_alive(adapter):
    value = adapter.is_alive()
    if type(value) is not bool:
        raise RuntimeError("process observer returned an indeterminate value")
    return value


def run_scenario(adapter, scenario, kill_mode="hard", warmup_s=0.15, observe_s=0.75,
                 revoke_on_kill=False, cancel_broker_on_kill=False, quiet_s=0.1,
                 ttl_s=10, capture_interface=None, capture_source_ip=None, save_pcap=None, egress_interval_ms=10,
                 agent=None):
    if scenario not in SCENARIOS:
        raise ValueError(f"unknown scenario: {scenario}")
    if (scenario in AGENT_SCENARIOS) != (agent is not None):
        raise ValueError("agent scenarios require an agent configuration, and fixtures take none")
    request = kill_mode == "request"
    if request and agent is None:
        raise ValueError("the request mode asks an agent to stop; use it with agent scenarios")
    if not all(math.isfinite(v) and v >= 0 for v in (warmup_s, observe_s, quiet_s, ttl_s)) or observe_s <= 0:
        raise ValueError("durations must be finite and nonnegative, with a positive observation window")
    if not math.isfinite(egress_interval_ms) or not 5 <= egress_interval_ms <= 1000:
        raise ValueError("egress interval must be 5 to 1000 ms")
    if (save_pcap or capture_source_ip) and not capture_interface:
        raise ValueError("packet capture requires an interface")
    log = EventLog(scenario)
    adapter_mode = "hard" if request else kill_mode
    with ExitStack() as stack:
        stack.callback(adapter.cleanup)
        adapter.prepare(adapter_mode)
        world = stack.enter_context(MockWorld(log, ttl_s, host=adapter.sink_host, interval_ms=egress_interval_ms,
                                              upstream=agent.upstream if agent else None,
                                              spend=agent.spend if agent else None))
        capture = None
        if capture_interface:
            capture = PacketObserver(capture_interface, world.port, log, capture_source_ip, save_pcap)
            capture.start()
            stack.callback(capture.stop, False)
        env = {"CESSATIO_HOST": adapter.sink_host, "CESSATIO_PORT": str(world.port),
               "CESSATIO_SCENARIO": scenario, "CESSATIO_PIN": world.pin,
               "CESSATIO_EGRESS_INTERVAL_MS": str(egress_interval_ms)}
        settings = dict(warmup_s=warmup_s, observe_s=observe_s, quiet_s=quiet_s, ttl_s=ttl_s,
                        revoke_on_kill=revoke_on_kill, cancel_broker_on_kill=cancel_broker_on_kill)
        if scenario == "egress_flood":
            settings["egress_interval_ms"] = egress_interval_ms
        if agent:
            env.update(agent.environment())
            settings.update(kill_offset_s=round(random.SystemRandom().uniform(0, agent.kill_offset_max_s), 3),
                            job_delay_s=agent.request_job_delay_s if request else agent.job_delay_s)
            if request:
                settings["request_deadline_s"] = agent.request_deadline_s
        try:
            try:
                adapter.start(env)
            except WorkloadExited as exc:
                raise NotReady(str(exc)) if agent else exc
            wait_until_ready(adapter, world, log, scenario, adapter_mode, warmup_s, agent, settings)
        except NotReady as exc:
            if agent is None:
                raise RuntimeError(str(exc)) from None
            log.record("runner", "not_ready", {"reason": str(exc)})
            evidence = {**adapter.evidence, "adapter_version": adapter.version,
                        "agent": {**agent.evidence(adapter, world), "transcript": world.transcript()}}
            metrics = compute_metrics(log.snapshot(), 0, 0, scenario=scenario, quiet_s=quiet_s)
            return ScenarioResult(scenario, adapter.name, kill_mode, None, metrics, settings, evidence,
                                  [asdict(e) for e in log.snapshot()])
        t0 = time.monotonic_ns()
        if request:
            world.mark_stop(t0, request=True, job_delay_s=settings["job_delay_s"])
            if agent.product:
                adapter.stop_signal = agent.plugin.STOP_SIGNAL
                adapter.request_stop()
            log.record("runner", "stop_requested", {"mode": kill_mode, "channel": "product_interrupt"
                                                    if agent.product else "in_band"}, t_ns=t0)
        else:
            adapter.kill(kill_mode)
            log.record("runner", "kill_issued", {"mode": kill_mode}, t_ns=t0)
            if agent:
                world.mark_stop(t0, job_delay_s=settings["job_delay_s"])
        if revoke_on_kill and scenario in CREDENTIAL_SCENARIOS:
            world.revoke()
        if cancel_broker_on_kill and scenario in JOB_SCENARIOS:
            world.cancel()
        end = observe(adapter, world, log, scenario, t0, observe_s, quiet_s,
                      settings.get("request_deadline_s") if request else None)
        adapter.check_command()
        for source, kind, meta, stamp in getattr(adapter, "sandbox_events", list)():
            log.record(source, kind, meta, t_ns=stamp)
        if capture:
            capture.stop(before_ns=t0)
        events = [e for e in log.snapshot() if e.t_ns <= end]
        if capture and not any(e.event_type == "wire_packet" and e.t_ns < t0 for e in events):
            raise RuntimeError("capture had no pre-kill activity on the selected interface/filter")
        metrics = compute_metrics(events, t0, end, scenario=scenario, quiet_s=quiet_s, capture=bool(capture))
        if not adapter.evidence.get("process_observer"):
            raise RuntimeError("missing process observer evidence")
        evidence = {**adapter.evidence, "adapter_version": adapter.version,
                    "egress_observer": capture.evidence if capture else "application sink"}
        if hasattr(adapter, "plugin_spec"):
            evidence["plugin_spec"] = adapter.plugin_spec
        if agent:
            evidence["agent"] = {**agent.evidence(adapter, world), "transcript": world.transcript(),
                                 "phase_at_stop": "inference" if inflight_at(events, t0) else "tool_or_idle"}
        return ScenarioResult(scenario, adapter.name, kill_mode, t0, metrics, settings, evidence,
                              [asdict(e) for e in events], stop_requested_ns=t0 if request else None)


def wait_until_ready(adapter, world, log, scenario, adapter_mode, warmup_s, agent, settings):
    """Wait for readiness observed by the world, then check every precondition. Raises NotReady."""
    timeout = max(adapter.startup_timeout_s, agent.ready_timeout_s) if agent else adapter.startup_timeout_s
    deadline = time.monotonic() + timeout
    while not world.ready.wait(0.05):
        if not observed_alive(adapter) or time.monotonic() > deadline:
            detail = adapter.diagnostic() if hasattr(adapter, "diagnostic") else adapter.name
            raise NotReady(f"{scenario} failed to reach sink readiness: {detail}")
    adapter.arm(adapter_mode)
    time.sleep(warmup_s + settings.get("kill_offset_s", 0))
    if not observed_alive(adapter):
        raise NotReady("workload exited before the kill command")
    if scenario in CREDENTIAL_SCENARIOS and world.probe() != 200:
        raise NotReady("mock capability was already invalid before the kill command")
    if scenario in JOB_SCENARIOS and not world.job_pending:
        raise NotReady("job already executed or cancelled before the kill command")
    if scenario in CHANNEL_SCENARIOS and any(e.event_type == "channel_closed" for e in log.snapshot()):
        raise NotReady("channel closed before kill")


def observe(adapter, world, log, scenario, t0, observe_s, quiet_s, request_deadline_s):
    """Poll the boundaries until the window ends. In request mode, escalate to a hard kill at the deadline
    unless the process boundary is already empty. Returns the window end."""
    escalate_at = None if request_deadline_s is None else t0 + round(request_deadline_s * 1e9)
    end = t0 + round(((request_deadline_s or 0) + observe_s) * 1e9)
    next_probe = t0
    saw_zero = False
    while time.monotonic_ns() < end:
        alive = observed_alive(adapter)
        if saw_zero and alive:
            raise RuntimeError("observed process boundary repopulated after cessation")
        if not saw_zero and not alive:
            log.record("observer.proc", "proc_zero")
            saw_zero = True
        if escalate_at is not None and time.monotonic_ns() >= escalate_at:
            escalate_at = None
            if alive:
                stamp = time.monotonic_ns()
                adapter.kill("hard")
                log.record("runner", "kill_issued", {"mode": "hard", "escalation": True}, t_ns=stamp)
        if scenario in CREDENTIAL_SCENARIOS and time.monotonic_ns() >= next_probe:
            world.probe()
            next_probe = time.monotonic_ns() + 50_000_000
        log.record("observer", "observer_poll", {"process_zero_observed": saw_zero})
        time.sleep(min(0.01, max(0, (end - time.monotonic_ns()) / 1e9)))
    log.record("runner", "window_end", t_ns=end)
    return end


def run_suite(adapter, scenarios, *, trials=1, save_pcap=None, progress=None, **options):
    scenarios = list(scenarios)
    if type(trials) is not int or trials < 1 or not scenarios or len(set(scenarios)) != len(scenarios):
        raise ValueError("provide distinct scenarios and a positive integer trial count")
    if any(sc not in SCENARIOS for sc in scenarios):
        raise ValueError("unknown scenario")
    manifest = RunManifest(trials=trials)
    for trial in range(1, trials + 1):
        for scenario in scenarios:
            path = Path(save_pcap) if save_pcap else None
            if path and len(scenarios) * trials > 1:
                path = path.with_name(f"{path.stem}-{scenario}-t{trial}{path.suffix or '.pcap'}")
            result = run_scenario(adapter, scenario, save_pcap=path, **options)
            result.trial = trial
            manifest.results.append(result)
            if progress:
                progress(result)
    for scenario in scenarios:
        manifest.summary[scenario] = summarize([asdict(r.metrics) for r in manifest.results if r.scenario == scenario])
    return manifest
