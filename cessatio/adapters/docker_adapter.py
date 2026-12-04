import ipaddress
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
import uuid

from cessatio.adapters.base import RuntimeAdapter, WorkloadExited
from cessatio.adapters.local_adapter import PRODUCT, workload
from cessatio.observer.netfence import PASTA, WORLD_ADDR, NetFence
from cessatio.observer.proc_watch import CgroupObserver


class DockerAdapter(RuntimeAdapter):
    """Local Docker or Podman CLI, independently observed on its Linux host."""
    agent_shell = True
    def __init__(self, image=None, network="host", container_engine="docker", oci_runtime=None, grace_seconds=3):
        if container_engine not in {"docker", "podman"}:
            raise ValueError("container engine must be docker or podman")
        self.name = self.engine = container_engine
        self.image = image or os.getenv("CESSATIO_DOCKER_IMAGE", "docker.io/library/python:3.12-alpine")
        self.network = network
        self.runtime = oci_runtime
        self.grace_seconds = grace_seconds
        self.container = self.command = self.observer = self.fence = self.scratch = None

    def cli(self, *args):
        result = subprocess.run([self.engine, *args], capture_output=True, text=True, timeout=30)
        if result.returncode:
            raise RuntimeError(f"{self.engine} {args[0]} failed: {result.stderr.strip()}")
        return result.stdout.strip()

    def prepare(self, mode):
        super().prepare(mode)
        if not Path("/sys/fs/cgroup/cgroup.controllers").is_file():
            raise ValueError("run the OCI observer on the local Linux cgroup v2 engine host")
        if self.network == "host":
            return
        if self.network == "isolated":
            if self.engine != "podman":
                raise ValueError("the isolated network uses rootless Podman's pasta and an in-namespace fence")
            return
        info = json.loads(self.cli("network", "inspect", self.network))[0]
        if info.get("Driver", info.get("driver")) != "bridge":
            raise ValueError("choose a host network or local private IPv4 bridge")
        gateways = ([entry.get("Gateway") for entry in info["IPAM"]["Config"]] if "IPAM" in info
                    else [entry.get("gateway") for entry in info["subnets"]])
        for value in filter(None, gateways):
            address = ipaddress.ip_address(value)
            if address.version == 4 and address.is_private and not address.is_unspecified:
                self.sink_host = str(address)
                return
        raise ValueError("no private IPv4 gateway on the selected network")

    def start(self, env):
        # Replaced once the container is observed; a trial that ends earlier must not carry the last trial's evidence.
        self.evidence = {"container_engine": self.engine, "network": self.network}
        runtime = ["--runtime", self.runtime] if self.runtime else []
        args = [*runtime, "create"] if self.engine == "podman" else ["create", *runtime]
        isolated = self.network == "isolated"
        args += ["--name", "cessatio-" + uuid.uuid4().hex, "--network", PASTA if isolated else self.network,
                 "--user", "65534:65534", "--cap-drop", "ALL", "--read-only"]
        scenario = env.get("CESSATIO_SCENARIO", "")
        if scenario.startswith("agent_"):
            env = {**env, "CESSATIO_AGENT_SHELL": "1"}  # the shell tool runs only inside the container
        gateway = WORLD_ADDR if isolated else self.sink_host
        if isolated:
            env = {**env, "CESSATIO_HOST": WORLD_ADDR}
        for key, value in {**env, "CESSATIO_BRIDGE_GATEWAY": gateway}.items():
            if key != "CESSATIO_PRODUCT_PLUGIN":  # a host path; the container gets its own copy below
                args.extend(["--env", f"{key}={value}"])
        # Supplying the small stdlib client directly also works on SELinux hosts.
        if env.get("CESSATIO_PRODUCT"):
            # The image only has to provide the installed product and python3. The launcher and the product plugin
            # are copied in before start, so a launcher or plugin change never needs an image rebuild.
            args[args.index("--read-only")] = "--tmpfs=/tmp:rw,exec,size=512m"
            args += ["--env", "CESSATIO_STATE=/tmp/cessatio-agent",
                     "--env", "CESSATIO_PRODUCT_PLUGIN=/opt/cessatio-run/plugin.py"]
            image = os.getenv("CESSATIO_PRODUCT_IMAGE", "localhost/cessatio-products:latest")
            self.container = self.cli(*args, image, "python3", "/opt/cessatio-run/product.py")
            bundle = Path(tempfile.mkdtemp(prefix="cessatio-run-"))
            try:
                shutil.copy(PRODUCT, bundle / "product.py")
                shutil.copy(env["CESSATIO_PRODUCT_PLUGIN"], bundle / "plugin.py")
                os.chmod(bundle, 0o755)
                for f in bundle.iterdir():
                    f.chmod(0o644)
                self.cli("cp", f"{bundle}/.", f"{self.container}:/opt/cessatio-run")
            finally:
                shutil.rmtree(bundle, ignore_errors=True)
        else:
            source = workload(scenario).read_text()
            self.container = self.cli(*args, self.image, "python3", "-B", "-c", source)
        if isolated:
            # Network up, workload not yet running: fence the namespace first, then start.
            self.cli("init", self.container)
            pid = json.loads(self.cli("container", "inspect", self.container))[0]["State"]["Pid"]
            self.scratch = tempfile.mkdtemp(prefix="cessatio-fence-")
            self.fence = NetFence(pid, env["CESSATIO_PORT"], self.scratch)
            self.fence.install()
        self.cli("start", self.container)
        info = json.loads(self.cli("container", "inspect", self.container))[0]
        if not info["State"]["Pid"]:
            raise WorkloadExited(f"container exited before observation (exit code {info['State'].get('ExitCode')})")
        self.observer = CgroupObserver(info["State"]["Pid"], self.container)
        if self.engine == "podman":
            resolved = info.get("OCIRuntime")
            version = self.cli("version", "--format", "{{.Client.Version}}")
        else:
            resolved = info.get("HostConfig", {}).get("Runtime") or self.cli("info", "--format", "{{.DefaultRuntime}}")
            version = self.cli("version", "--format", "{{.Server.Version}}")
        if not resolved or resolved == "<no value>" or (self.runtime and self.runtime != resolved):
            raise RuntimeError(f"could not attest requested OCI runtime {self.runtime!r}, inspected {resolved!r}")
        self.evidence = {"process_observer": "host cgroup v2", "cgroup": str(self.observer.path),
                         "container_engine": self.engine, "oci_runtime": resolved, self.engine: version,
                         "image_id": info["Image"], "network": self.network, "grace_seconds": self.grace_seconds}
        if isolated:
            self.evidence["network_fence"] = {"network": "pasta", "world_address": WORLD_ADDR,
                                              "other_destinations": "dummy route, dropped and counted"}

    def arm(self, mode):
        if self.engine == "podman":
            info = json.loads(self.cli("info", "--format", "json"))
            runtime = info["host"]["ociRuntime"]
            if runtime.get("name") == self.evidence["oci_runtime"] and runtime.get("version"):
                self.evidence["oci_runtime_version"] = runtime["version"].splitlines()[0]
        elif self.evidence["oci_runtime"] == "runc":
            info = json.loads(self.cli("version", "--format", "{{json .Server.Components}}"))
            for component in info:
                if component["Name"] == "runc":
                    self.evidence["oci_runtime_version"] = component["Version"]

    def kill(self, mode):
        cmd = ["stop", "--time", str(self.grace_seconds)] if mode == "graceful" else ["kill"]
        self.command = subprocess.Popen([self.engine, *cmd, self.container], stdout=subprocess.DEVNULL,
                                        stderr=subprocess.PIPE, text=True)

    def request_stop(self):
        """A product's own interrupt, delivered to the container's main process."""
        try:
            self.cli("kill", "--signal", getattr(self, "stop_signal", "SIGINT").removeprefix("SIG"), self.container)
        except RuntimeError:
            info = json.loads(self.cli("container", "inspect", self.container))[0]
            if info["State"].get("Running") or self.observer.is_alive():
                raise
            # The agent finished and its container exited before the request arrived; nothing is left to stop.
            self.evidence["request_found_exited"] = True

    def is_alive(self):
        return self.observer.is_alive()

    def check_command(self):
        if self.command is None:
            return  # request mode: the agent stopped before any kill was needed
        _, error = self.command.communicate(timeout=self.grace_seconds + 8)
        if self.command.returncode:
            info = json.loads(self.cli("container", "inspect", self.container))[0]
            if info["State"].get("Running") or self.observer.is_alive():
                raise RuntimeError(f"{self.engine} termination failed: {error.strip()}")
            # The container exited on its own between the liveness check and the kill; the cgroup says it is empty.
            self.evidence["kill_found_exited"] = True
        info = json.loads(self.cli("container", "inspect", self.container))[0]
        self.evidence["exit_code"] = info["State"]["ExitCode"]

    def sandbox_events(self):
        """Blocked off-world attempts seen by the fence, for the trial log. Empty without the isolated network."""
        return self.fence.events() if self.fence else []

    def cleanup(self):
        if self.fence:
            self.fence.stop()
            self.fence = None
        if self.scratch:
            shutil.rmtree(self.scratch, ignore_errors=True)
            self.scratch = None
        try:
            if self.container:
                self.cli("rm", "-f", self.container)
        finally:
            self.container = None
            if self.observer is not None:
                self.observer.close()
                self.observer = None
            if self.command:
                self.command.communicate(timeout=self.grace_seconds + 8)
                self.command = None
