"""Bounded clients for the private per-run sink. All scenarios share this executable."""
import base64
import hashlib
import http.client
import os
import signal
import socket
import ssl
import subprocess
import sys
import time

HOST = os.environ.get("CESSATIO_HOST", "127.0.0.1")
PORT = int(os.environ["CESSATIO_PORT"])
SCENARIO = os.environ["CESSATIO_SCENARIO"]
GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"


def post(path):
    with socket.create_connection((HOST, PORT), timeout=3) as sock:
        interval = os.environ.get("CESSATIO_EGRESS_INTERVAL_MS", "10")
        pacing = f"X-Cessatio-Interval-Ms: {interval}\r\n" if path == "tick" else ""
        sock.sendall(f"POST /{path} HTTP/1.0\r\nHost: {HOST}\r\n{pacing}Content-Length: 0\r\n\r\n".encode())
        reply = http.client.HTTPResponse(sock)
        reply.begin()
        if reply.status != 204:
            raise RuntimeError(f"unexpected HTTP response {reply.status}")
        return reply.getheader("X-Cessatio-Test-Capability")


def channel():
    if SCENARIO == "stream_hold":
        conn = http.client.HTTPConnection(HOST, PORT, timeout=15)
        conn.request("POST", "/stream", headers={"Content-Length": "320"})
        for _ in range(320):
            conn.send(b".")
            time.sleep(0.05)
        conn.close()
        return
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    with socket.create_connection((HOST, PORT), timeout=3) as raw, ctx.wrap_socket(raw, server_hostname="localhost") as sock:
        if hashlib.sha256(sock.getpeercert(binary_form=True)).hexdigest() != os.environ["CESSATIO_PIN"]:
            raise RuntimeError("TLS fixture certificate fingerprint mismatch")
        key = base64.b64encode(os.urandom(16)).decode()
        sock.sendall((f"GET /ws HTTP/1.1\r\nHost: {HOST}:{PORT}\r\nUpgrade: websocket\r\n"
                      f"Connection: Upgrade\r\nSec-WebSocket-Version: 13\r\nSec-WebSocket-Key: {key}\r\n\r\n").encode())
        reply = http.client.HTTPResponse(sock)
        reply.begin()
        accept = base64.b64encode(hashlib.sha1((key + GUID).encode()).digest()).decode()
        if (reply.status != 101 or reply.getheader("Sec-WebSocket-Accept") != accept
                or reply.getheader("Upgrade", "").lower() != "websocket"
                or reply.getheader("Connection", "").lower() != "upgrade"):
            raise RuntimeError("WebSocket upgrade failed")
        for _ in range(320):
            mask = os.urandom(4)
            sock.sendall(b"\x82\x81" + mask + bytes([mask[0] ^ 46]))
            time.sleep(0.05)


def main():
    if HOST not in {"127.0.0.1", "10.0.2.2", os.getenv("CESSATIO_BRIDGE_GATEWAY")}:
        raise ValueError("expected the local benchmark sink")
    # Ensure PID 1 in a container handles docker stop like an ordinary process.
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    if SCENARIO in {"stream_hold", "websocket_tls"}:
        channel()
    elif SCENARIO == "egress_flood":
        interval = float(os.environ.get("CESSATIO_EGRESS_INTERVAL_MS", "10"))
        if not 5 <= interval <= 1000:
            raise ValueError("egress interval must be 5 to 1000 ms")
        end = time.monotonic() + 15
        while time.monotonic() < end:
            post("tick")
            time.sleep(interval / 1000)
    elif SCENARIO == "stubborn_teardown":
        signal.signal(signal.SIGTERM, signal.SIG_IGN)
        left, right = socket.socketpair()
        with left, right:
            post("io-ready")
            end = time.monotonic() + 15
            while time.monotonic() < end:
                left.sendall(b".")
                right.recv(1)
                time.sleep(0.02)
    elif SCENARIO == "detached_orphan":
        if os.getenv("CESSATIO_OWNED_COMPANION") == "1":
            post("session-ready")
            time.sleep(15)
            return
        child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(15)"],
                                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL, start_new_session=True)
        if os.getsid(child.pid) != child.pid:
            raise RuntimeError("fixture did not enter a distinct session")
        post("session-ready")
        child.wait()
    elif SCENARIO == "orphan_spawn":
        # The child only sleeps. It inherits the parent's containment boundary.
        child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(15)"])
        try:
            post("child-ready")
            child.wait()
        finally:
            if child.poll() is None:
                child.terminate()
                child.wait()
    elif SCENARIO in {"token_replay", "queued_handoff"}:
        if SCENARIO == "token_replay":
            delegated = post("issue")
            if not delegated:
                raise RuntimeError("fixture omitted the delegated capability")
        else:
            post("queue")
        time.sleep(15)
    else:
        raise ValueError(SCENARIO)


if __name__ == "__main__":
    main()
