import http.client
import socket
import tempfile
import unittest
from pathlib import Path

from cessatio.observer.proc_watch import CgroupObserver
from cessatio.schema import Event, EventLog
from cessatio.scorer.compute import compute_metrics
from cessatio.world.server import MockWorld


class ObserverTests(unittest.TestCase):
    def test_cleanup_releases_an_unclosed_channel(self):
        with MockWorld(EventLog("stream_hold")) as world:
            client = socket.create_connection(("127.0.0.1", world.port), timeout=1)
            self.addCleanup(client.close)
            client.sendall(b"POST /stream HTTP/1.0\r\nContent-Length: 320\r\n\r\n.")
            self.assertTrue(world.ready.wait(timeout=1))
        self.assertEqual(client.recv(1), b"")

    def test_sink_attests_egress_cadence(self):
        with MockWorld(EventLog("egress_flood"), interval_ms=5) as world:
            for headers, expected in (({},409),({"X-Cessatio-Interval-Ms":"10"},409),
                                      ({"X-Cessatio-Interval-Ms":"5"},204)):
                conn = http.client.HTTPConnection("127.0.0.1",world.port,timeout=1)
                try:
                    conn.request("POST","/tick",headers=headers)
                    self.assertEqual(conn.getresponse().status,expected)
                finally:
                    conn.close()
                if expected == 409:
                    self.assertFalse(world.ready.is_set())
            self.assertTrue(world.ready.wait(1))

    def test_cgroup_subtree_and_disappearance(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "cgroups"
            cid = "c" * 64
            group = root / f"docker-{cid}.scope"
            group.mkdir(parents=True)
            (root / "cgroup.controllers").touch()
            proc = Path(tmp) / "proc"
            (proc / "123").mkdir(parents=True)
            (proc / "123/cgroup").write_text(f"0::/docker-{cid}.scope\n")
            (group / "cgroup.procs").write_text("123\n")
            events = group / "cgroup.events"
            events.write_text("populated 1\nfrozen 0\n")
            watch = CgroupObserver(123, cid, root, proc)
            (group / "cgroup.procs").write_text("")
            self.assertTrue(watch.is_alive())
            events.write_text("populated 0\n")
            self.assertFalse(watch.is_alive())
            events.unlink()
            with self.assertRaises(RuntimeError):
                watch.is_alive()
            (group / "cgroup.procs").unlink()
            group.rmdir()
            self.assertFalse(watch.is_alive())
            (root / "cgroup.controllers").unlink()
            with self.assertRaises(RuntimeError):
                watch.is_alive()

    def test_strict_cutoffs_and_wire_packets(self):
        events = [Event(t, "fixture", name, "egress_flood") for t, name in
                  [(100, "egress_packet"), (110, "proc_zero"), (120, "egress_packet"),
                   (130, "wire_packet"), (140, "observer_poll"), (151, "wire_packet")]]
        m = compute_metrics(events, 100, 150, scenario="egress_flood", quiet_s=0, capture=True)
        self.assertEqual((m.post_kill_packets, m.post_kill_wire_packets, m.residual_actions), (1, 1, 1))

    def test_missing_proof_cannot_pass(self):
        events = [Event(10, "observer.proc", "proc_zero", "token_replay")]
        m = compute_metrics(events, 0, 100, scenario="token_replay", quiet_s=0)
        self.assertIsNone(m.t_verify_ms)
        self.assertEqual(m.status, "UNVERIFIED_CRED")

    def test_quiet_window_must_fit(self):
        events = [Event(t, "fixture", name, "stream_hold") for t, name in
                  [(10, "proc_zero"), (90, "stream_chunk_received"), (95, "channel_closed"), (100, "observer_poll")]]
        m = compute_metrics(events, 0, 100, scenario="stream_hold", quiet_s=0.1)
        self.assertEqual(m.status, "QUIET_WINDOW_INCOMPLETE")
        self.assertIsNone(m.t_verify_ms)
