"""Check a selected runtime locally, optionally exercising its complete observer path."""
import json
import os
import socket
import shutil

from cessatio.adapters.docker_adapter import DockerAdapter
from cessatio.adapters.firecracker_adapter import FirecrackerAdapter
from cessatio.adapters.local_adapter import LocalProcessAdapter
from cessatio.adapters.qemu_adapter import QemuAdapter
from cessatio.runner import run_scenario


def executable(name):
    if not shutil.which(name):
        raise ValueError(f"missing executable {name}")


def diagnose(adapter, live=False, mode="hard"):
    if isinstance(adapter, LocalProcessAdapter):
        executable("ps")
        if os.name != "posix":
            raise ValueError("the local process observer requires POSIX")
    if isinstance(adapter, DockerAdapter):
        executable(adapter.engine)
        adapter.cli("info")
        adapter.cli("image", "inspect", adapter.image)
        if adapter.runtime:
            if adapter.engine == "docker":
                runtimes = json.loads(adapter.cli("info", "--format", "{{json .Runtimes}}"))
                if adapter.runtime not in runtimes:
                    raise ValueError(f"runtime {adapter.runtime} is not registered")
            else:
                adapter.cli("--runtime", adapter.runtime, "info")
    if isinstance(adapter, (QemuAdapter, FirecrackerAdapter)):
        executable(adapter.binary)
        if adapter.tap:
            try:
                socket.if_nametoindex(adapter.tap)
            except OSError as exc:
                raise ValueError(f"TAP interface {adapter.tap} is absent from this network namespace") from exc
    if live:
        result = run_scenario(adapter, "orphan_spawn", kill_mode=mode)
        print(f"{adapter.name}: sink readiness and host observation established. Shutdown verdict: {result.metrics.status}")
        return
    try:
        adapter.prepare(mode)
    finally:
        adapter.cleanup()
    print(f"{adapter.name}: preparation succeeded for {mode}.")
