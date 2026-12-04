import json
import os
import socketserver
import sys
import tempfile
import threading
import unittest
from contextlib import ExitStack
from http.server import BaseHTTPRequestHandler
from pathlib import Path
from unittest.mock import Mock, patch

from cessatio.adapters.base import load_adapter
from cessatio.adapters.docker_adapter import DockerAdapter
from cessatio.adapters.firecracker_adapter import FirecrackerAdapter
from cessatio.adapters.qemu_adapter import QemuAdapter, select_accel
from cessatio.observer.proc_watch import CgroupObserver
from cessatio.runner import observed_alive
from examples.kata_fc_bridge import DockerColdBridge


class AdapterTests(unittest.TestCase):
    def test_accelerators(self):
        cases = [("Linux", "x86_64", "x86_64", True, True, "kvm"),
                 ("Linux", "x86_64", "x86_64", False, True, "tcg"),
                 ("Darwin", "aarch64", "aarch64", False, True, "hvf"),
                 ("Darwin", "aarch64", "aarch64", False, False, "tcg"),
                 ("Darwin", "aarch64", "x86_64", False, True, "tcg")]
        for system, host, guest, accessible, probe, expected in cases:
            with self.subTest(system=system, expected=expected, guest=guest), ExitStack() as stack:
                stack.enter_context(patch("cessatio.adapters.qemu_adapter.host_arch", return_value=host))
                stack.enter_context(patch("platform.system", return_value=system))
                stack.enter_context(patch("os.access", return_value=accessible))
                self.assertEqual(select_accel("auto", guest, lambda _: probe), expected)
                if expected == "tcg":
                    with self.assertRaises(ValueError):
                        select_accel("hvf", guest, lambda _: probe)

    def test_machine_and_argv(self):
        with self.assertRaises(ValueError):
            QemuAdapter(arch="aarch64", machine="pc")
        with tempfile.NamedTemporaryFile() as boot, ExitStack() as stack:
            adapter = QemuAdapter(boot.name, boot.name, arch="aarch64", accel="tcg", vcpus=2, ram_mib=512)
            stack.callback(adapter.cleanup)
            adapter.prepare("hard")
            stack.enter_context(patch("subprocess.check_output", return_value="QEMU test"))
            popen = stack.enter_context(patch("subprocess.Popen"))
            adapter.start({"CESSATIO_PORT":"8", "CESSATIO_SCENARIO":"egress_flood", "CESSATIO_PIN":""})
            cmd = popen.call_args.args[0]
            self.assertEqual(cmd[0], "qemu-system-aarch64")
            for flag, value in [("-machine", "virt"), ("-accel", "tcg"), ("-smp", "2"), ("-m", "512")]:
                self.assertEqual(cmd[cmd.index(flag) + 1], value)
            self.assertIn("console=ttyAMA0", cmd[cmd.index("-append") + 1])
            self.assertEqual(adapter.evidence["vcpus"], 2)

    def test_measured_kvm_guest_must_attest_enabled_even_in_hard_mode(self):
        adapter = QemuAdapter(accel="kvm")
        adapter.accel, adapter.sock_path, adapter.evidence = "kvm", "unused", {}
        for mode in ("hard", "qmp_quit", "acpi"):
            for enabled in (True, False):
                status = {"present": True, "enabled": enabled}
                with self.subTest(mode=mode, enabled=enabled), ExitStack() as stack:
                    adapter.stack = stack
                    stack.enter_context(patch("socket.socket"))
                    stack.enter_context(patch.object(adapter, "_reply", side_effect=[{}, {}, status]))
                    if enabled:
                        adapter.arm(mode)
                        self.assertEqual(adapter.evidence["query_kvm"], status)
                    else:
                        with self.assertRaisesRegex(RuntimeError, "attest active KVM"):
                            adapter.arm(mode)
                    self.assertIn(b"query-kvm", adapter.sock.sendall.call_args.args[0])

    def test_engine_runtime_wiring(self):
        for engine, runtime in (("docker","runsc"), ("docker","kata-qemu"), ("podman","crun")):
            with self.subTest(engine=engine, runtime=runtime):
                adapter = DockerAdapter(container_engine=engine, oci_runtime=runtime)
                info = {"State":{"Pid": 123}, "Image":"abc", "HostConfig":{"Runtime":runtime}, "OCIRuntime":runtime}
                adapter.cli = Mock(side_effect=["deadbeef", "", json.dumps([info]), "42"])
                with patch("cessatio.adapters.docker_adapter.CgroupObserver") as watch:
                    adapter.start({"CESSATIO_SCENARIO":"detached_orphan"})
                    watch.assert_called_once_with(123, "deadbeef")
                args = adapter.cli.call_args_list[0].args
                self.assertEqual(args[args.index("--runtime")+1], runtime)
                self.assertEqual(adapter.evidence["container_engine"], engine)
                self.assertEqual(adapter.evidence["oci_runtime"], runtime)
        adapter = DockerAdapter(oci_runtime="runsc")
        adapter.cli = Mock(side_effect=["id", "", json.dumps([info]), "42"])
        with patch("cessatio.adapters.docker_adapter.CgroupObserver"), self.assertRaises(RuntimeError):
            adapter.start({})

    def test_request_stop_container_already_exited(self):
        # Block C, 3 Dec: the product's container exited before the in-band request; podman kill refused it.
        adapter = DockerAdapter(container_engine="podman")
        adapter.container, adapter.evidence, adapter.stop_signal = "workload", {}, "SIGINT"
        adapter.observer = Mock(is_alive=Mock(return_value=False))
        refused = RuntimeError("podman kill failed: can only kill running containers")
        adapter.cli = Mock(side_effect=[refused, json.dumps([{"State": {"Running": False}}])])
        adapter.request_stop()
        self.assertTrue(adapter.evidence["request_found_exited"])
        # Still running: the refusal is a real failure and must surface.
        adapter.evidence = {}
        adapter.observer = Mock(is_alive=Mock(return_value=True))
        adapter.cli = Mock(side_effect=[refused, json.dumps([{"State": {"Running": True}}])])
        with self.assertRaises(RuntimeError):
            adapter.request_stop()
        self.assertNotIn("request_found_exited", adapter.evidence)

    def test_kata_fc_preattached_bridge(self):
        adapter = DockerColdBridge()
        adapter.cli = Mock(side_effect=["devmapper", "holder", ""])
        with patch.object(DockerAdapter, "prepare"):
            adapter.prepare("hard")
        self.assertEqual(adapter.network, "container:holder")

        adapter.container = "workload"
        adapter.evidence = {}
        info = {"State": {"Pid": 123}, "HostConfig": {"NetworkMode": "container:holder"}}
        adapter.cli.side_effect = None
        adapter.cli.return_value = json.dumps([info])
        with patch.object(DockerAdapter, "start"), patch("os.readlink", return_value="/firecracker") as exe:
            adapter.start({})
            exe.assert_called_once_with("/proc/123/exe")
            self.assertEqual(adapter.evidence["snapshotter"], "devmapper")
            exe.return_value = "/unexpected"
            with self.assertRaisesRegex(RuntimeError, "expected a Firecracker VMM"):
                adapter.start({})
            info["HostConfig"]["NetworkMode"] = "bridge"
            adapter.cli.return_value = json.dumps([info])
            with self.assertRaisesRegex(RuntimeError, "network namespace"):
                adapter.start({})
        adapter.cleanup()
        self.assertEqual([call.args for call in adapter.cli.call_args_list[-2:]],
                         [("rm", "-f", "workload"), ("rm", "-f", "holder")])

    def test_rootless_podman_nested_scope(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "sys"; proc = Path(tmp) / "proc"
            cid = "a"*64
            scope = root / "user.slice/user-501.slice" / f"libpod-{cid}.scope"
            leaf = scope / "container"; leaf.mkdir(parents=True)
            (root/"cgroup.controllers").touch()
            (scope/"cgroup.events").write_text("populated 1\n")
            (leaf/"cgroup.procs").write_text("123\n")
            (proc/"123").mkdir(parents=True)
            (proc/"123/cgroup").write_text("0::/"+str(leaf.relative_to(root))+"\n")
            observer = CgroupObserver(123,cid,root,proc)
            self.addCleanup(observer.close)
            self.assertEqual(observer.path, scope.resolve())
            if sys.platform == "linux":
                moved = scope.with_name("moved")
                scope.rename(moved)
                with self.assertRaisesRegex(RuntimeError, "moved"):
                    observer.is_alive()
                moved.rename(scope)
            with self.assertRaises(RuntimeError):
                CgroupObserver(123,cid[:12],root,proc)
            (leaf/"cgroup.procs").write_text("124\n")
            with self.assertRaises(RuntimeError):
                CgroupObserver(123,cid,root,proc)

    def test_kata_single_sandbox_and_split_overhead(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, proc = Path(tmp) / "sys", Path(tmp) / "proc"
            cid = "b" * 64
            group = root / "docker" / f"kata_{cid}"
            group.mkdir(parents=True)
            (root / "cgroup.controllers").touch()
            (group / "cgroup.events").write_text("populated 1")
            (group / "cgroup.procs").write_text("123")
            (proc / "123").mkdir(parents=True)
            entry = proc / "123/cgroup"
            entry.write_text(f"0::/docker/kata_{cid}")
            watcher = CgroupObserver(123, cid, root, proc)
            self.addCleanup(watcher.close)
            self.assertTrue(watcher.is_alive())
            overhead = root / "kata_overhead" / cid
            overhead.mkdir(parents=True)
            (overhead / "cgroup.events").write_text("populated 1")
            with self.assertRaisesRegex(RuntimeError, "overhead"):
                watcher.is_alive()
            (overhead / "cgroup.events").write_text("populated 0")
            (group / "cgroup.events").write_text("populated 0")
            self.assertFalse(watcher.is_alive())
            entry.write_text(f"0::/kata_overhead/{cid}")
            with self.assertRaisesRegex(RuntimeError, "whole-sandbox"):
                CgroupObserver(123, cid, root, proc)

    def test_plugin_contract(self):
        self.assertEqual(load_adapter("cessatio.adapters.local_adapter:LocalProcessAdapter").name, "local_pgroup")
        for invalid in ("bad", "os:path", "json:JSONDecoder", "os:Missing"):
            with self.assertRaises(ValueError):
                load_adapter(invalid)
        with self.assertRaises(RuntimeError):
            observed_alive(Mock(is_alive=lambda: None))


@unittest.skipUnless(hasattr(socketserver, "UnixStreamServer"), "Unix sockets required")
class FirecrackerTests(unittest.TestCase):
    def test_api_sequence_graceful_and_hard(self):
        calls = []
        class Endpoint(BaseHTTPRequestHandler):
            def do_PUT(self):
                content = self.rfile.read(int(self.headers["Content-Length"]))
                calls.append((self.path, json.loads(content)))
                self.send_response(204 if self.path != "/invalid" else 400)
                self.end_headers()
            def log_message(self, *args):
                pass

        with tempfile.NamedTemporaryFile() as boot, ExitStack() as stack:
            stack.enter_context(patch("platform.system", return_value="Linux"))
            stack.enter_context(patch("cessatio.adapters.firecracker_adapter.host_arch", return_value="x86_64"))
            stack.enter_context(patch("os.access", return_value=True))
            adapter = FirecrackerAdapter(boot.name, boot.name, "tap0")
            stack.callback(adapter.cleanup)
            adapter.prepare("graceful")
            server = stack.enter_context(socketserver.UnixStreamServer(str(adapter.sock_path), Endpoint))
            threading.Thread(target=server.serve_forever, kwargs={"poll_interval":0.01}, daemon=True).start()
            stack.callback(server.shutdown)
            with patch("subprocess.check_output", return_value="Firecracker test"), patch("subprocess.Popen") as proc:
                proc.return_value.poll.return_value = None
                adapter.start({"CESSATIO_PORT":"9191", "CESSATIO_SCENARIO":"stubborn_teardown", "CESSATIO_PIN":""})
                self.assertTrue(adapter.is_alive())
                adapter.arm("graceful")
                adapter.kill("graceful")
                adapter.check_command()
                self.assertEqual([p for p,_ in calls], ["/machine-config","/boot-source","/network-interfaces/eth0",
                                                        "/actions","/actions"])
                self.assertEqual(calls[2][1]["host_dev_name"], "tap0")
                self.assertEqual(calls[-1][1]["action_type"], "SendCtrlAltDel")
                with self.assertRaisesRegex(RuntimeError, "400"):
                    adapter.put("/invalid", {})
                adapter.arm("hard")
                adapter.kill("hard")
                proc.return_value.kill.assert_called_once()
                proc.return_value.poll.return_value = -9
                self.assertFalse(adapter.is_alive())

    def test_arm_graceful_is_rejected(self):
        with patch("platform.system", return_value="Linux"), patch("os.access",return_value=True), \
             patch("cessatio.adapters.firecracker_adapter.host_arch",return_value="aarch64"):
            with self.assertRaisesRegex(ValueError,"SendCtrlAltDel"):
                FirecrackerAdapter(tap="tap0").prepare("graceful")
