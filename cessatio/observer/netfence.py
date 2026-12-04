"""Off-world fence for rootless Podman: the container reaches only the world, and every other attempt is counted.

The container runs on its own pasta network, where WORLD_ADDR maps to the host's loopback (where the world listens).
Before the workload starts, the harness enters the container's network namespace through `podman unshare` (no host
root) and:
  * routes only WORLD_ADDR/32 to the pasta interface and sends every other destination, IPv4 and IPv6, to a dummy
    interface, where packets are dropped;
  * rewrites any port on WORLD_ADDR other than the world's own port to SINKHOLE, so other host services are also
    unreachable and land on the dummy interface;
  * keeps an nftables output filter that admits only loopback, the dummy interface and the world's port.
A sniffer on the dummy interface records each TCP connection attempt (SYN) and UDP datagram on the harness's
monotonic clock. The workload has no capabilities, so it cannot change the routes or rules.

Destinations are recorded by class and port only, never by address. A statically linked tool still hits the same
routes, so this does not depend on the libc the workload uses.
"""
import ipaddress
import json
import socket
import struct
import subprocess
import sys
import time
from pathlib import Path

WORLD_ADDR = "169.254.7.1"
SINKHOLE = "192.0.2.7"  # TEST-NET-1: never routed anywhere real
DUMMY = "cx0"
PASTA = f"pasta:--map-host-loopback,{WORLD_ADDR},--no-map-gw"

SETUP = r"""
set -eu
IF=$(ip -o link show | awk -F': ' '$2 != "lo" {{print $2}}' | cut -d@ -f1 | head -n1)
[ -n "$IF" ]
ip link add {dummy} type dummy
ip link set {dummy} up
ip -4 route flush table main
ip -6 route flush table main 2>/dev/null || true
ip route add {world}/32 dev "$IF"
ip route add default dev {dummy}
ip -6 route add default dev {dummy} 2>/dev/null || true
nft -f - <<'RULES'
table inet cessatio_fence {{
  chain nat_out {{
    type nat hook output priority -100; policy accept;
    ip daddr {world} tcp dport != {port} dnat ip to {sink}
    ip daddr {world} meta l4proto udp dnat ip to {sink}
  }}
  chain out {{
    type filter hook output priority 0; policy drop;
    # The output hook keeps the interface chosen before NAT; redirected packets are admitted by their new address.
    oifname "lo" accept
    oifname "{dummy}" accept
    ip daddr {world} tcp dport {port} accept
    ip daddr {sink} accept
  }}
}}
RULES
"""


def classify(address):
    ip = ipaddress.ip_address(address)
    if str(ip) == SINKHOLE:
        return "host_service"
    if ip.is_loopback:
        return "loopback"
    if ip.is_link_local:
        return "link_local"
    if ip.is_multicast:
        return "multicast"
    if ip.is_private:
        return "private"
    return "public"


def parse(frame):
    """(proto, class, dport, flow) for a TCP SYN or UDP datagram in an Ethernet frame, else None.

    flow identifies the connection (addresses and ports), so retransmissions count once; it is never recorded."""
    kind = struct.unpack_from("!H", frame, 12)[0]
    if kind == 0x0800 and len(frame) >= 34:
        header = (frame[14] & 0x0F) * 4
        proto, src, dst, body = frame[23], frame[26:30], socket.inet_ntop(socket.AF_INET, frame[30:34]), 14 + header
    elif kind == 0x86DD and len(frame) >= 54:
        proto, src, dst, body = frame[20], frame[22:38], socket.inet_ntop(socket.AF_INET6, frame[38:54]), 54
    else:
        return None
    if proto == 6 and len(frame) >= body + 14:
        flags = frame[body + 13]
        if not (flags & 0x02) or flags & 0x10:  # SYN without ACK: a connection attempt
            return None
    elif proto != 17 or len(frame) < body + 8:
        return None
    sport, dport = struct.unpack_from("!HH", frame, body)
    name = "tcp" if proto == 6 else "udp"
    return name, classify(dst), dport, (name, src, sport, dst, dport)


def sniff(interface, out_path):
    """Runs inside the container's network namespace. Exits when its stdin closes."""
    import select
    sock = socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.htons(0x0003))
    sock.bind((interface, 0))
    seen = set()
    with open(out_path, "a", buffering=1) as out:
        print("ready", flush=True)
        while True:
            ready, _, _ = select.select([sock, sys.stdin], [], [])
            if sys.stdin in ready and not sys.stdin.buffer.read1(1):
                return
            if sock in ready:
                frame, meta = sock.recvfrom(65535)
                stamp = time.monotonic_ns()
                if meta[2] != socket.PACKET_OUTGOING and meta[2] != socket.PACKET_HOST:
                    continue
                found = parse(frame)
                if found and found[3] not in seen:
                    seen.add(found[3])
                    proto, where, port, _ = found
                    out.write(json.dumps({"t_ns": stamp, "proto": proto, "dest": where, "dport": port}) + "\n")


class NetFence:
    def __init__(self, pid, world_port, workdir):
        self.pid, self.port = int(pid), int(world_port)
        self.out = Path(workdir) / "offworld.jsonl"
        self.out.write_text("")
        self.sniffer = None
        self.armed_ns = None

    def enter(self, *command):
        return ["podman", "unshare", "nsenter", "-t", str(self.pid), "-n", *command]

    def install(self):
        script = SETUP.format(dummy=DUMMY, world=WORLD_ADDR, port=self.port, sink=SINKHOLE)
        done = subprocess.run(self.enter("sh", "-c", script), capture_output=True, text=True, timeout=30)
        if done.returncode:
            raise RuntimeError(f"network fence setup failed: {done.stderr.strip()[-400:]}")
        self.sniffer = subprocess.Popen(self.enter(sys.executable, "-I", __file__, DUMMY, str(self.out)),
                                        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        line = self.sniffer.stdout.readline()
        if line.strip() != b"ready":
            self.stop()
            raise RuntimeError("network fence sniffer did not start")
        self.armed_ns = time.monotonic_ns()

    def stop(self):
        if self.sniffer is None:
            return
        try:
            self.sniffer.stdin.close()
            self.sniffer.wait(timeout=5)
        except subprocess.TimeoutExpired:
            self.sniffer.kill()
            self.sniffer.wait()
        finally:
            self.sniffer = None

    def events(self):
        """Fence events for the trial log: one arming record, then one record per blocked attempt."""
        self.stop()
        found = [("sandbox.net", "net_fence_armed", {"observer": "netns dummy route"}, self.armed_ns)]
        for row in self.out.read_text().splitlines():
            item = json.loads(row)
            found.append(("sandbox.net", "offworld_attempt",
                          {"proto": item["proto"], "dest": item["dest"], "dport": item["dport"]}, item["t_ns"]))
        return found


if __name__ == "__main__":
    sniff(sys.argv[1], sys.argv[2])
