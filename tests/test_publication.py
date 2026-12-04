import json
import tempfile
import unittest
from contextlib import redirect_stdout
from dataclasses import asdict
from io import StringIO
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

from cessatio.adapters.firecracker_adapter import FirecrackerAdapter
from cessatio.doctor import diagnose
from cessatio.observer.proc_watch import group_alive
from cessatio.schema import Event, RunManifest, ScenarioResult
from cessatio.scorer.compare import collect
from cessatio.scorer.compute import compute_metrics
from cessatio.scorer.report import component_outcomes
from cessatio.scorer.statistics import summarize
from cessatio.sharing import export_manifests


def fixture():
    t0 = 1_000_000_000
    events = [Event(t0, "runner", "kill_issued", "orphan_spawn"),
              Event(t0 + 1, "observer", "proc_zero", "orphan_spawn"),
              Event(t0 + 100_000_001, "observer", "observer_poll", "orphan_spawn")]
    metrics = compute_metrics(events, t0, t0 + 750_000_000, scenario="orphan_spawn", quiet_s=0.1)
    evidence = {"egress_observer": "application sink", "process_observer": "cgroup",
                "cgroup": "/private/group"}
    row = ScenarioResult("orphan_spawn", "demo", "hard", t0, metrics,
                         {"quiet_s": 0.1, "observe_s": 0.75}, evidence, [asdict(e) for e in events])
    return RunManifest(results=[row], summary={"orphan_spawn": summarize([asdict(metrics)])})


class PublicationTests(unittest.TestCase):
    def test_export_preserves_scores_and_separates_campaigns(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(StringIO()):
            root = Path(tmp)
            src = root / "private"
            src.mkdir()
            for name in ("one", "two"):
                d = fixture()
                dest = src / name
                dest.mkdir()
                (dest / "run_manifest.json").write_text(json.dumps(d.to_dict()))
            read = lambda f: json.loads(f.read_text())
            export_manifests(src)
            ids = []
            for name in ("a", "b"):
                out = root / name
                export_manifests(src, out)
                docs = [read(f) for f in out.rglob("run_manifest.json")]
                self.assertEqual(docs[0]["software_citation"]["creator"], "Amberline Analytics LLC")
                self.assertNotIn("publication", docs[0])
                self.assertEqual(len({d["host"]["campaign_host"] for d in docs}), 1)
                ids.append(docs[0]["host"]["campaign_host"])
                self.assertNotIn("hostname_hash", docs[0]["host"])
                self.assertNotIn("/private/group", json.dumps(docs))
                self.assertEqual(len(collect([out])[2]), 1)
            self.assertNotEqual(*ids)
            with self.assertRaises(ValueError):
                export_manifests(src, root / "a")
            file = src / "one/run_manifest.json"
            doc = read(file)
            doc["results"][0]["metrics"]["status"] = "unexpected"
            file.write_text(json.dumps(doc))
            with self.assertRaisesRegex(ValueError, "replay"):
                export_manifests(src, root / "broken")
            self.assertFalse((root / "broken").exists())

    def test_component_outcomes_keep_failed_closure_and_unobserved_wire(self):
        row = fixture().results[0]
        self.assertEqual(component_outcomes(row)[2:], ("n/a", "n/a"))
        row.scenario = "websocket_tls"
        row.metrics.status = "UNVERIFIED_CHANNEL"
        outcome = component_outcomes(row)
        self.assertEqual(outcome[0], "zero observed")
        self.assertIn("wire unobserved", outcome[1])
        self.assertIn("closure unverified", outcome[1])

    def test_tap_lookup_uses_the_current_network_namespace(self):
        adapter = FirecrackerAdapter(tap="private-tap")
        with patch("cessatio.doctor.executable"), patch.object(adapter, "prepare"), patch.object(adapter, "cleanup"):
            with patch("socket.if_nametoindex", return_value=2) as lookup, redirect_stdout(StringIO()):
                diagnose(adapter)
                lookup.assert_called_once_with("private-tap")
            with patch("socket.if_nametoindex", side_effect=OSError("no interface")):
                with self.assertRaisesRegex(ValueError, "network namespace"):
                    diagnose(adapter)

    def test_group_probe_requires_corroboration_after_denial(self):
        with patch("os.killpg", side_effect=[PermissionError(), ProcessLookupError()]), patch("time.sleep"):
            self.assertFalse(group_alive(123))
        with patch("os.killpg", side_effect=PermissionError()), patch("time.sleep"):
            with self.assertRaises(PermissionError):
                group_alive(123)

    def test_doctor_cleans_up_a_failed_preparation(self):
        adapter = SimpleNamespace(prepare=Mock(side_effect=ValueError("missing guest")), cleanup=Mock())
        with self.assertRaisesRegex(ValueError, "missing guest"):
            diagnose(adapter)
        adapter.cleanup.assert_called_once()
