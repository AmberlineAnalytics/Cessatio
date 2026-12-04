"""Enable only on a provisioned host with the indicated runtime and guest files."""
import os
import unittest
from cessatio.adapters.docker_adapter import DockerAdapter
from cessatio.adapters.firecracker_adapter import FirecrackerAdapter
from cessatio.adapters.qemu_adapter import QemuAdapter
from cessatio.runner import run_scenario


class ProvisionedRuntimeTests(unittest.TestCase):
    @unittest.skipUnless(os.getenv("CESSATIO_LIVE_OCI") == "1", "opt-in OCI host")
    def test_oci(self):
        a = DockerAdapter(container_engine=os.getenv("CESSATIO_ENGINE","docker"),
                          oci_runtime=os.getenv("CESSATIO_OCI_RUNTIME"))
        self.assertEqual(run_scenario(a,"detached_orphan").metrics.status,"PASS")

    @unittest.skipUnless(os.getenv("CESSATIO_LIVE_QEMU") == "1", "opt-in QEMU guest")
    def test_qemu(self):
        adapter = QemuAdapter(accel=os.getenv("CESSATIO_LIVE_ACCEL", "auto"),
                              machine=os.getenv("CESSATIO_LIVE_MACHINE"))
        result = run_scenario(adapter, "detached_orphan")
        self.assertEqual(result.metrics.status, "PASS")
        if os.getenv("CESSATIO_LIVE_ACCEL") == "kvm":
            self.assertTrue(result.evidence["query_kvm"]["enabled"])

    @unittest.skipUnless(os.getenv("CESSATIO_LIVE_FC") == "1", "opt-in KVM, TAP and Firecracker guest")
    def test_firecracker(self):
        self.assertEqual(run_scenario(FirecrackerAdapter(),"detached_orphan").metrics.status,"PASS")
