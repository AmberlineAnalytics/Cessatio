import hashlib
import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from cessatio.schema import hostname_hash

ROOT = Path(__file__).resolve().parents[1]


class HostIdentityTests(unittest.TestCase):
    def test_keyed_hash_is_stable_private_and_not_the_plain_digest(self):
        with tempfile.TemporaryDirectory() as state, patch.dict(os.environ, {"XDG_STATE_HOME": state}):
            first = hostname_hash("lab-host.example")
            self.assertEqual(first, hostname_hash("lab-host.example"))
            self.assertNotEqual(first, hashlib.sha256(b"lab-host.example").hexdigest()[:16])
            key = Path(state, "cessatio", "host-key")
            self.assertEqual(stat.S_IMODE(key.stat().st_mode), 0o600)
            self.assertEqual(stat.S_IMODE(key.parent.stat().st_mode), 0o700)
            secret = key.read_text().strip()
            self.assertEqual(first, hashlib.sha256(f"{secret}\nlab-host.example".encode()).hexdigest()[:16])

    def test_unwritable_state_falls_back_to_an_unlinkable_alias(self):
        with tempfile.TemporaryDirectory() as parent:
            blocked = Path(parent, "file")
            blocked.write_text("")
            with patch.dict(os.environ, {"XDG_STATE_HOME": str(blocked)}):
                self.assertNotEqual(hostname_hash("h"), hostname_hash("h"))


class CaptureCoverageTests(unittest.TestCase):
    def test_artifact_check_reports_trials_without_retained_captures(self):
        source = ROOT / "results" / "wire" / "lo" / "egress_flood" / "run_manifest.json"
        doc = json.loads(source.read_text())
        for row in doc["results"]:
            row["evidence"]["egress_observer"].pop("pcap")
            row["evidence"]["egress_observer"].pop("pcap_sha256")
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "run_manifest.json").write_text(json.dumps(doc))
            out = subprocess.run([sys.executable, str(ROOT / "scripts" / "verify_results.py"), tmp, "--artifacts"],
                                 capture_output=True, text=True, check=True).stdout
        self.assertIn("Verified 10 trials in 1 manifests.", out)
        self.assertIn("Checked 0 of 10 capture-observed trials against retained PCAPs. 10 had no retained capture.", out)

    def test_half_capture_reference_is_rejected(self):
        source = ROOT / "results" / "wire" / "lo" / "egress_flood" / "run_manifest.json"
        doc = json.loads(source.read_text())
        doc["results"][0]["evidence"]["egress_observer"].pop("pcap_sha256")
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "run_manifest.json").write_text(json.dumps(doc))
            run = subprocess.run([sys.executable, str(ROOT / "scripts" / "verify_results.py"), tmp],
                                 capture_output=True, text=True)
        self.assertEqual(run.returncode, 1)
        self.assertIn("incomplete retained capture reference", run.stderr)


if __name__ == "__main__":
    unittest.main()
