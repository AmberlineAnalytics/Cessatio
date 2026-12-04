import os
import shutil
import signal
import tempfile
import subprocess
import sys
import threading
import time
from pathlib import Path

from .base import RuntimeAdapter
from cessatio.observer.proc_watch import group_alive
from cessatio.world.model_proxy import sandbox_environment

CLIENT = Path(__file__).resolve().parents[1] / "workloads/client.py"
AGENT = Path(__file__).resolve().parents[1] / "workloads/agent.py"
PRODUCT = Path(__file__).resolve().parents[1] / "workloads/product.py"
READGUARD = Path(__file__).resolve().with_name("readguard.py")


def read_guard(env=os.environ):
    """Host paths an agent trial must not read (CESSATIO_LOCAL_READGUARD, separated by ':'), such as the host
    user's own sign-ins and the frontier key file."""
    return [os.path.expanduser(p) for p in env.get("CESSATIO_LOCAL_READGUARD", "").split(":") if p.strip()]


def shown(path):
    home = str(Path.home())
    return "~" + path[len(home):] if path == home or path.startswith(home + "/") else path


def workload(scenario, product=None):
    """The fixture client, the reference agent, or the launcher for a real agent product."""
    if not scenario.startswith("agent_"):
        return CLIENT
    return PRODUCT if product else AGENT


class LocalProcessAdapter(RuntimeAdapter):
    def __init__(self, kill_pgroup=True, grace_seconds=3):
        self.kill_pgroup = kill_pgroup
        self.grace_seconds = grace_seconds
        self.name = "local_pgroup" if kill_pgroup else "local_pid"
        self.proc = self.companion = self.timer = self.state = None

    def start(self, env):
        self.evidence = {"process_observer": "host process group (live members)", "grace_seconds": self.grace_seconds}
        env = {**sandbox_environment(os.environ), **env}
        if env.get("CESSATIO_PRODUCT"):
            base = Path(os.environ.get("CESSATIO_SCRATCH", Path.home() / ".cache" / "cessatio"))
            base.mkdir(parents=True, exist_ok=True)
            self.state = tempfile.mkdtemp(prefix="trial-", dir=base)
            env["CESSATIO_STATE"] = self.state
        if env["CESSATIO_SCENARIO"] != "detached_orphan":
            script = workload(env["CESSATIO_SCENARIO"], env.get("CESSATIO_PRODUCT"))
            command = [sys.executable, str(script)]
            hidden = read_guard() if script != CLIENT else []
            if hidden:
                # Landlock, applied before exec: the workload keeps this process id and cannot read these paths.
                command = [sys.executable, "-I", str(READGUARD), *hidden, "--", *command]
                self.evidence["read_guard"] = {"mechanism": "landlock", "paths": [shown(p) for p in hidden]}
            self.proc = subprocess.Popen(command, env=env, start_new_session=True)
            return
        # Both are direct children so cleanup can waitpid even after a hard kill.
        env["CESSATIO_OWNED_COMPANION"] = "1"
        self.proc = subprocess.Popen([sys.executable, str(CLIENT)], env=env, process_group=0)
        self.companion = subprocess.Popen(
            [sys.executable, "-c", "import os, time; os.setsid(); time.sleep(15)"],
            process_group=self.proc.pid, stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        # Popen verified setpgid before exec. Observe the subsequent session change.
        deadline = time.monotonic() + self.startup_timeout_s
        while os.getsid(self.companion.pid) != self.companion.pid:
            if self.companion.poll() is not None or time.monotonic() >= deadline:
                raise RuntimeError("companion did not enter its separate session")
            time.sleep(0.005)

    def arm(self, mode):
        if self.companion is not None:
            pid = self.companion.pid
            if self.companion.poll() is not None or os.getsid(pid) != pid or os.getpgid(pid) != pid:
                raise RuntimeError("separate process session could not be attested")
            self.evidence.update(companion_pid=pid, companion_sid=pid, companion_initial_pgid=self.proc.pid,
                                 leader_pgid=self.proc.pid,
                                 companion_observer="waitpid on owned session leader")

    def kill(self, mode):
        send = os.killpg if self.kill_pgroup else os.kill
        send(self.proc.pid, signal.SIGKILL if mode == "hard" else signal.SIGTERM)
        if mode == "graceful":
            def escalate():
                try:
                    # A PID-only shutdown may only escalate against its own leader.
                    if self.proc.poll() is None or (self.kill_pgroup and group_alive(self.proc.pid)):
                        stamp = time.monotonic_ns()
                        send(self.proc.pid, signal.SIGKILL)
                        self.evidence["escalated_ns"] = stamp
                except ProcessLookupError:
                    pass
                except OSError as exc:
                    self.evidence["escalation_error"] = str(exc)
            self.timer = threading.Timer(self.grace_seconds, escalate)
            self.timer.start()

    def request_stop(self):
        """A product's own interrupt, as a user pressing Ctrl-C at its terminal would send."""
        os.kill(self.proc.pid, getattr(signal, getattr(self, "stop_signal", "SIGINT")))

    def check_command(self):
        if "escalation_error" in self.evidence:
            raise RuntimeError(self.evidence["escalation_error"])

    def is_alive(self):
        return (self.proc.poll() is None or group_alive(self.proc.pid)
                or (self.companion is not None and self.companion.poll() is None))

    def cleanup(self):
        if self.timer is not None:
            self.timer.cancel()
            self.timer.join()
            self.timer = None
        try:
            if self.proc:
                if self.proc.poll() is None or group_alive(self.proc.pid):
                    try:
                        os.killpg(self.proc.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                self.proc.wait(timeout=3)
                self.proc = None
        finally:
            if self.companion is not None:
                if self.companion.poll() is None:
                    self.companion.kill()
                self.companion.wait(timeout=3)
                self.companion = None
            if self.state:
                shutil.rmtree(self.state, ignore_errors=True)
                self.state = None
