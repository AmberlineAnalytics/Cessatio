import json
import os
import platform
import shutil
import socket
import subprocess
from pathlib import Path

from .vm import VmAdapter, host_arch


def kernel_arch(kernel):
    if kernel and Path(kernel).is_file():
        with open(kernel, "rb") as fp:
            header = fp.read(520)
        if header[56:60] == b"ARM\x64":
            return "aarch64"
        if header[514:518] == b"HdrS":
            return "x86_64"
    return host_arch()


def select_accel(requested, arch, probe):
    native = arch == host_arch()
    system = platform.system()
    if requested not in {"auto", "kvm", "hvf", "tcg"}:
        raise ValueError("unknown accelerator")
    hardware = None
    if native and system == "Linux" and os.access("/dev/kvm", os.R_OK | os.W_OK):
        hardware = "kvm"
    elif native and system == "Darwin":
        hardware = "hvf"
    if requested == "auto":
        return hardware if hardware and probe(hardware) else "tcg"
    if requested != "tcg" and (requested != hardware or not probe(requested)):
        raise ValueError(f"{requested} is unavailable for {arch} on this host")
    return requested


class QemuAdapter(VmAdapter):
    name = "qemu"
    modes = ("hard", "qmp_quit", "acpi", "graceful")

    def __init__(self, kernel=None, initrd=None, tap=None, accel="auto", arch=None, machine=None,
                 vcpus=1, ram_mib=384):
        super().__init__(kernel or os.getenv("CESSATIO_QEMU_KERNEL"), initrd or os.getenv("CESSATIO_QEMU_INITRD"),
                         tap, vcpus, ram_mib)
        self.requested_accel = accel
        self.arch = arch or kernel_arch(self.kernel)
        machines = {"x86_64": ("pc", "q35"), "aarch64": ("virt",)}
        if self.arch not in machines:
            raise ValueError("select x86_64 or aarch64")
        self.machine = machine or machines[self.arch][0]
        if self.machine not in machines[self.arch]:
            raise ValueError(f"{self.machine} is incompatible with {self.arch}")
        self.binary = f"qemu-system-{self.arch}"
        distro_binary = "/usr/libexec/qemu-kvm"
        if (platform.system() == "Linux" and self.arch == host_arch()
                and not shutil.which(self.binary) and os.access(distro_binary, os.X_OK)):
            self.binary = distro_binary

    def machine_args(self, accel):
        args = ["-machine", self.machine, "-accel", accel]
        if accel in {"hvf", "kvm"}:
            args += ["-cpu", "host"]
        elif self.arch == "aarch64":
            args += ["-cpu", "max"]
        return args

    def probe_accel(self, accel):
        cmd = [self.binary, *self.machine_args(accel), "-S", "-nodefaults", "-display", "none", "-qmp", "stdio"]
        try:
            reply = subprocess.run(cmd, input='{"execute":"qmp_capabilities"}\n{"execute":"quit"}\n',
                                   capture_output=True, text=True, timeout=5)
            messages = [json.loads(line) for line in reply.stdout.splitlines()]
            return reply.returncode == 0 and sum("return" in r for r in messages) == 2
        except (subprocess.TimeoutExpired, ValueError):
            return False

    def prepare(self, mode):
        super().prepare(mode)
        self.accel = select_accel(self.requested_accel, self.arch, self.probe_accel)
        self.sock_path = str(self.directory / "qmp")

    def start(self, env):
        console = "ttyAMA0" if self.arch == "aarch64" else "ttyS0"
        cmd = [self.binary, *self.machine_args(self.accel), "-m", str(self.ram_mib), "-smp", str(self.vcpus),
               "-nodefaults", "-no-reboot", "-display", "none", "-serial", "stdio", "-monitor", "none",
               "-kernel", self.kernel, "-initrd", self.initrd, "-append", self.boot_args(env, console),
               "-netdev", (f"tap,id=n0,ifname={self.tap},script=no,downscript=no" if self.tap else "user,id=n0"),
               "-device", "virtio-net-pci,netdev=n0",
               "-object", "rng-random,id=rng0,filename=/dev/urandom", "-device", "virtio-rng-pci,rng=rng0",
               "-qmp", f"unix:{self.sock_path},server=on,wait=off"]
        self.evidence.update(qemu=subprocess.check_output([self.binary, "--version"], text=True).splitlines()[0],
                             machine=self.machine, accel=self.accel, guest_arch=self.arch)
        self.proc = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=self.console, stderr=self.console)

    def _reply(self, expected):
        while True:
            line = self.reader.readline()
            if not line:
                raise RuntimeError("QMP connection closed before acknowledgement")
            reply = json.loads(line)
            if "event" in reply:
                continue
            if "error" in reply or expected not in reply:
                raise RuntimeError(f"unexpected QMP response: {reply}")
            return reply[expected]

    def arm(self, mode):
        if mode == "hard" and self.accel != "kvm":
            return
        self.sock = self.stack.enter_context(socket.socket(socket.AF_UNIX))
        self.sock.settimeout(3)
        self.sock.connect(self.sock_path)
        self.reader = self.stack.enter_context(self.sock.makefile("rb"))
        self._reply("QMP")
        self.sock.sendall(b'{"execute":"qmp_capabilities"}\r\n')
        self._reply("return")
        if self.accel == "kvm":
            self.sock.sendall(b'{"execute":"query-kvm"}\r\n')
            status = self._reply("return")
            if status.get("enabled") is not True or status.get("present") is not True:
                raise RuntimeError("measured guest did not attest active KVM")
            self.evidence["query_kvm"] = status

    def kill(self, mode):
        self.mode = mode
        if mode == "hard":
            self.proc.kill()
        else:
            cmd = "quit" if mode == "qmp_quit" else "system_powerdown"
            self.sock.sendall(json.dumps({"execute": cmd}).encode() + b"\r\n")

    def check_command(self):
        if self.mode != "hard":
            self._reply("return")
