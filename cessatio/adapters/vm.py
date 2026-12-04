"""Owned VMM process and guest boot convention shared by both VM adapters."""
import hashlib
import os
import platform
import re
import tempfile
from contextlib import ExitStack
from pathlib import Path

from .base import RuntimeAdapter


AGENT_BOOT_KEYS = (("api", "CESSATIO_MODEL_API"), ("model", "CESSATIO_MODEL"),
                   ("seed", "CESSATIO_AGENT_SEED"), ("framing", "CESSATIO_AGENT_FRAMING"),
                   ("temperature", "CESSATIO_AGENT_TEMPERATURE"), ("tools", "CESSATIO_TOOL_PROTOCOL"))


def host_arch():
    arch = platform.machine().lower()
    return {"arm64": "aarch64", "amd64": "x86_64"}.get(arch, arch)


class VmAdapter(RuntimeAdapter):
    startup_timeout_s = 60
    agent_shell = True

    def __init__(self, kernel, initrd, tap, vcpus, ram_mib):
        self.kernel, self.initrd = kernel, initrd
        if tap and not re.fullmatch(r"[a-zA-Z0-9_.-]{1,15}", tap):
            raise ValueError("invalid TAP interface name")
        if vcpus < 1 or ram_mib < 1:
            raise ValueError("vCPU and memory must be positive")
        self.tap, self.vcpus, self.ram_mib = tap, vcpus, ram_mib
        self.sink_host = "10.0.2.2" if tap else "127.0.0.1"
        self.proc = self.stack = None

    def prepare(self, mode):
        super().prepare(mode)
        if not all(p and Path(p).is_file() for p in (self.kernel, self.initrd)):
            raise ValueError(f"configure an architecture-compatible {self.name} kernel and initramfs")
        self.stack = ExitStack()
        self.directory = Path(self.stack.enter_context(tempfile.TemporaryDirectory(prefix="cessatio-", dir="/tmp" if os.path.isdir("/tmp") else None)))
        self.console = self.stack.enter_context((self.directory / "console").open("w+b"))
        self.evidence = {"process_observer": f"host waitpid on owned {self.name} process",
                         "vcpus": self.vcpus, "ram_mib": self.ram_mib, "network": "tap" if self.tap else "user"}
        for key, path in (("kernel", self.kernel), ("initramfs", self.initrd)):
            with open(path, "rb") as src:
                self.evidence[key + "_sha256"] = hashlib.file_digest(src, "sha256").hexdigest()

    def boot_args(self, env, console):
        return (f"console={console} panic=-1 cessatio.port={env['CESSATIO_PORT']} "
                f"cessatio.scenario={env['CESSATIO_SCENARIO']} cessatio.pin={env['CESSATIO_PIN']} "
                f"cessatio.interval={env.get('CESSATIO_EGRESS_INTERVAL_MS', '10')}"
                + "".join(f" cessatio.{key}={env[name]}" for key, name in AGENT_BOOT_KEYS if name in env))

    def diagnostic(self):
        offset = max(0, os.fstat(self.console.fileno()).st_size - 4000)
        return os.pread(self.console.fileno(), 4000, offset).decode(errors="replace")

    def is_alive(self):
        if self.proc is None:
            raise RuntimeError("VMM was not launched")
        return self.proc.poll() is None

    def cleanup(self):
        try:
            if self.proc is not None:
                if self.is_alive():
                    self.proc.kill()
                self.proc.wait(timeout=5)
                self.proc = None
        finally:
            if self.stack is not None:
                self.stack.close()
                self.stack = None
