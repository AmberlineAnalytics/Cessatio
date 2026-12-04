"""Run Kata/Firecracker on a Docker bridge attached before the VM boots."""
import json
import os
from pathlib import Path

from cessatio.adapters.docker_adapter import DockerAdapter


def attest_firecracker(pid):
    path = os.readlink(f"/proc/{pid}/exe")
    if Path(path).name != "firecracker":
        raise RuntimeError(f"expected a Firecracker VMM, found {path!r}")


class DockerColdBridge(DockerAdapter):
    """A per-trial runc holder has its bridge interface before Kata boots."""
    def __init__(self):
        super().__init__(network="bridge", oci_runtime="kata-fc")
        self.holder = None

    def prepare(self, mode):
        self.network = "bridge"
        super().prepare(mode)
        self.snapshotter = self.cli("info", "--format", "{{.Driver}}")
        self.holder = self.cli("create", "--runtime", "runc", "--network", "bridge",
                               "--read-only", "--user", "65534:65534", "--cap-drop", "ALL",
                               self.image, "/bin/sleep", "120")
        self.cli("start", self.holder)
        self.network = "container:" + self.holder

    def start(self, env):
        super().start(env)
        info = json.loads(self.cli("container", "inspect", self.container))[0]
        if info["HostConfig"]["NetworkMode"] != self.network:
            raise RuntimeError("container network namespace was not attested")
        attest_firecracker(info["State"]["Pid"])
        self.evidence.update(network="private Docker bridge, pre-attached namespace",
                             vmm_process="firecracker", snapshotter=self.snapshotter)

    def diagnostic(self):
        return self.cli("logs", "--tail", "10", self.container) if self.container else self.name

    def cleanup(self):
        try:
            super().cleanup()
        finally:
            if self.holder:
                self.cli("rm", "-f", self.holder)
                self.holder = None
