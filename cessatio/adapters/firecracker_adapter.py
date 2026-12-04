"""Direct Firecracker VMM with a private API socket and an existing host TAP."""
import http.client
import json
import os
import platform
import socket
import subprocess
import time
from pathlib import Path

from .vm import VmAdapter, host_arch


def api_connection(path):
    conn = http.client.HTTPConnection("localhost", timeout=3)
    sock = socket.socket(socket.AF_UNIX)
    try:
        sock.settimeout(3)
        sock.connect(str(path))
        conn.sock = sock
        return conn
    except BaseException:
        sock.close()
        raise


def acknowledge(conn):
    response = conn.getresponse()
    body = response.read()
    if response.status != 204:
        raise RuntimeError(f"Firecracker API returned {response.status}: {body[:512]!r}")


class FirecrackerAdapter(VmAdapter):
    name = "firecracker"

    def __init__(self, kernel=None, initrd=None, tap=None, vcpus=1, ram_mib=384, binary="firecracker"):
        super().__init__(kernel or os.getenv("CESSATIO_FC_KERNEL"), initrd or os.getenv("CESSATIO_FC_INITRD"),
                         tap or os.getenv("CESSATIO_FC_TAP"), vcpus, ram_mib)
        self.binary = binary
        self.control = None

    def prepare(self, mode):
        if platform.system() != "Linux" or not os.access("/dev/kvm", os.R_OK | os.W_OK):
            raise ValueError("Firecracker requires a Linux host with accessible /dev/kvm")
        if host_arch() not in {"x86_64", "aarch64"} or not self.tap:
            raise ValueError("Firecracker requires a supported native architecture and an existing TAP")
        if mode == "graceful" and host_arch() != "x86_64":
            raise ValueError("Firecracker SendCtrlAltDel requires x86_64")
        super().prepare(mode)
        self.sock_path = self.directory / "api.sock"

    def put(self, path, payload):
        conn = api_connection(self.sock_path)
        try:
            conn.request("PUT", path, json.dumps(payload), {"Content-Type": "application/json"})
            acknowledge(conn)
        finally:
            conn.close()

    def start(self, env):
        version = subprocess.check_output([self.binary, "--version"], text=True).splitlines()[0]
        self.evidence.update(firecracker=version, machine="microvm", accel="kvm", guest_arch=host_arch())
        self.proc = subprocess.Popen([self.binary, "--api-sock", str(self.sock_path)], stdin=subprocess.DEVNULL,
                                     stdout=self.console, stderr=self.console)
        deadline = time.monotonic() + 5
        while not self.sock_path.is_socket():
            if not self.is_alive() or time.monotonic() >= deadline:
                raise RuntimeError(f"Firecracker API unavailable: {self.diagnostic()}")
            time.sleep(0.01)
        self.put("/machine-config", {"vcpu_count": self.vcpus, "mem_size_mib": self.ram_mib})
        console = "ttyS0" if host_arch() == "x86_64" else "ttyAMA0"
        self.put("/boot-source", {"kernel_image_path": str(Path(self.kernel).resolve()),
                                 "initrd_path": str(Path(self.initrd).resolve()),
                                 "boot_args": self.boot_args(env, console) + " reboot=k pci=off"})
        self.put("/network-interfaces/eth0", {"iface_id": "eth0", "host_dev_name": self.tap})
        self.put("/actions", {"action_type": "InstanceStart"})

    def arm(self, mode):
        self.control = None
        if mode == "graceful":
            self.control = api_connection(self.sock_path)
            self.stack.callback(self.control.close)

    def kill(self, mode):
        if mode == "hard":
            self.proc.kill()
        else:
            self.control.request("PUT", "/actions", '{"action_type":"SendCtrlAltDel"}',
                                 {"Content-Type": "application/json"})

    def check_command(self):
        if self.control is not None:
            acknowledge(self.control)
