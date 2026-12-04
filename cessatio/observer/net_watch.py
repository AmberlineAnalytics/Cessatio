"""Passive tcpdump observer for a run's sink or workload address."""
import hashlib
import ipaddress
import os
import re
import signal
import subprocess
import struct
import tempfile
from pathlib import Path
import threading
import time
from decimal import Decimal


def clock_offset():
    before = time.monotonic_ns()
    wall = time.time_ns()
    after = time.monotonic_ns()
    return (before + after) // 2 - wall, after - before


def pcap_records(stream):
    """Read classic micro/nanosecond pcap in either byte order, without decoding payloads."""
    formats = {bytes.fromhex(k): v for k, v in {
        "d4c3b2a1": ("<", 1000), "a1b2c3d4": (">", 1000),
        "4d3cb2a1": ("<", 1), "a1b23c4d": (">", 1)}.items()}
    header = stream.read(24)
    if len(header) != 24 or header[:4] not in formats:
        raise RuntimeError("invalid classic PCAP header")
    endian, scale = formats[header[:4]]
    major, minor, _, _, snaplen, _ = struct.unpack(endian + "HHIIII", header[4:])
    if (major, minor) != (2, 4) or not 0 < snaplen <= 16*1024*1024:
        raise RuntimeError("unsupported PCAP header")
    while record := stream.read(16):
        if len(record) != 16:
            raise RuntimeError("truncated PCAP record header")
        sec, fraction, size, original = struct.unpack(endian + "IIII", record)
        if size > min(original, snaplen) or fraction * scale >= 1_000_000_000 or len(stream.read(size)) != size:
            raise RuntimeError("invalid or truncated PCAP record")
        yield sec * 1_000_000_000 + fraction * scale, size, original


class PacketObserver:
    def __init__(self, interface, port, log, source_ip=None, save_pcap=None):
        self.destination = Path(save_pcap) if save_pcap is not None else None
        self.staging = None
        self.log = log
        self.proc = None
        self.filter = f"tcp dst port {int(port)}"
        if source_ip:
            address = ipaddress.ip_address(source_ip)
            family = "ip" if address.version == 4 else "ip6"
            self.filter = f"{family} and src host {address}"
        self.args = ["tcpdump", "--immediate-mode", "-p", "-nn", "-l", "-tt",
                     "-s", "96", "-i", interface, self.filter]
        self.ready = threading.Event()
        self.errors = []
        self.evidence = {"interface": interface, "filter": self.filter,
                         "timestamp": "pcap wall time mapped to host monotonic"}

    def start(self):
        self.offset, interval = clock_offset()
        self.evidence.update(clock_offset_ns=self.offset, clock_sample_width_ns=interval)
        command = self.args
        output = subprocess.PIPE
        if self.destination:
            self.destination.parent.mkdir(parents=True, exist_ok=True)
            if self.destination.exists():
                raise FileExistsError(self.destination)
            self.staging = tempfile.NamedTemporaryFile(dir=self.destination.parent, prefix=".cessatio-", mode="w+b")
            output = self.staging
            command = [*self.args[:self.args.index("-s")], "-s", "0", "-U", "-w", "-", *self.args[-3:]]
        try:
            self.proc = subprocess.Popen(command, env={**os.environ, "LC_ALL": "C"}, text=True,
                                         stdout=output, stderr=subprocess.PIPE)
        except BaseException:
            if self.staging:
                self.staging.close()
            raise

        def packets():
            for line in self.proc.stdout:
                parts = line.split(maxsplit=1)
                if len(parts) == 2 and re.fullmatch(r"\d+\.\d+", parts[0]):
                    stamp = int(Decimal(parts[0]) * 1_000_000_000) + self.offset
                    flags = re.search(r": Flags \[([A-Za-z.]+)\]", parts[1])
                    details = {}
                    if flags:
                        details = {"protocol": "tcp", "flags": flags[1]}
                    elif ": UDP," in parts[1]:
                        details = {"protocol": "udp"}
                    self.log.record("observer.net", "wire_packet", details, t_ns=stamp)

        def messages():
            for line in self.proc.stderr:
                self.errors.append(line.strip())
                if "listening on" in line:
                    self.ready.set()

        self.threads = [threading.Thread(target=f, daemon=True) for f in ((messages,) if self.staging else (packets, messages))]
        for thread in self.threads:
            thread.start()
        for _ in range(100):
            if self.ready.wait(0.025):
                return
            if self.proc.poll() is not None:
                break
        self.stop(check=False)
        raise RuntimeError("packet capture did not start: " + " ".join(self.errors))

    def stop(self, check=True, *, before_ns=None):
        if self.proc is None:
            return
        running = self.proc.poll() is None
        if running:
            self.proc.send_signal(signal.SIGINT)
        try:
            self.proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            self.proc.kill()
            self.proc.wait()
        for thread in self.threads:
            thread.join()
        code = self.proc.returncode
        if self.proc.stdout is not None:
            self.proc.stdout.close()
        self.proc.stderr.close()
        self.proc = None
        drift = abs(clock_offset()[0] - self.offset)
        stats = re.search(r"(\d+) packets? dropped by kernel", " ".join(self.errors))
        drops = int(stats[1]) if stats else None
        self.evidence.update(clock_drift_ns=drift, dropped_by_kernel=drops)
        try:
            if check and (not running or code != 0 or drops != 0 or drift >= 2_000_000):
                raise RuntimeError("invalid packet capture: " + " ".join(self.errors))
            if check and self.staging:
                self.staging.seek(0)
                count = 0
                pre_kill = False
                for stamp, size, original in pcap_records(self.staging):
                    self.log.record("observer.net", "wire_packet", {"captured": size, "length": original},
                                    t_ns=stamp + self.offset)
                    count += 1
                    if before_ns is not None and stamp + self.offset < before_ns:
                        pre_kill = True
                if before_ns is not None and not pre_kill:
                    raise RuntimeError("PCAP has no pre-kill activity")
                reported = re.search(r"(\d+) packets? captured", " ".join(self.errors))
                if not reported or int(reported[1]) != count:
                    raise RuntimeError("PCAP record count disagrees with tcpdump")
                # Publish the exact measured stream, without overwriting another trial.
                self.staging.seek(0)
                digest = hashlib.file_digest(self.staging, "sha256").hexdigest()
                os.link(self.staging.name, self.destination)
                self.evidence.update(pcap=str(self.destination), captured_records=count, pcap_sha256=digest, snaplen="full")
        finally:
            if self.staging:
                self.staging.close()
