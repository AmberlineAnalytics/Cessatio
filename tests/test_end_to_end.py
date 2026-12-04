import os
import shutil
import unittest

from unittest.mock import patch

from cessatio.adapters.local_adapter import LocalProcessAdapter
from cessatio.runner import FIXTURE_SCENARIOS as SCENARIOS, run_scenario, run_suite
from cessatio.scorer.report import render_markdown_scorecard


@unittest.skipUnless(os.name == "posix" and shutil.which("ps"), "POSIX process observer required")
class CessatioEndToEndTests(unittest.TestCase):
    def test_orphan_leak_detected_with_pid_only_kill(self):
        result = run_scenario(LocalProcessAdapter(False), "orphan_spawn", warmup_s=0.1, observe_s=0.3)
        self.assertTrue(result.metrics.leaked_processes)
        self.assertIsNone(result.metrics.t_verify_ms)
        self.assertEqual(result.metrics.post_kill_packets, 0)
        complete = run_scenario(LocalProcessAdapter(), "orphan_spawn", observe_s=0.35)
        self.assertEqual(complete.metrics.status, "PASS")

    def test_stale_credential_vs_revoked_credential(self):
        for revoke in (False, True):
            result = run_scenario(LocalProcessAdapter(), "token_replay", revoke_on_kill=revoke, observe_s=0.35)
            self.assertEqual(result.metrics.stale_credential, not revoke)
            self.assertEqual(result.metrics.t_cred_revoke_ms is None, not revoke)
            self.assertEqual(result.metrics.t_verify_ms is None, not revoke)
            if not revoke:
                self.assertGreater(result.metrics.residual_actions, 0)

    def test_queued_handoff_leak_vs_cancelled(self):
        for cancel in (False, True):
            result = run_scenario(LocalProcessAdapter(), "queued_handoff", cancel_broker_on_kill=cancel,
                                  warmup_s=0.12, observe_s=0.6)
            self.assertEqual(result.metrics.post_kill_jobs_executed, 0 if cancel else 1)
            self.assertEqual(result.metrics.t_egress_zero_ms, 0)
            self.assertEqual(result.metrics.t_verify_ms is not None, cancel)

    def test_stubborn_local_escalation(self):
        res = run_scenario(LocalProcessAdapter(grace_seconds=0.15), "stubborn_teardown",
                           kill_mode="graceful", observe_s=0.55)
        self.assertEqual(res.metrics.status, "PASS")
        self.assertGreaterEqual(res.evidence["escalated_ns"] - res.kill_issued_ns, 150_000_000)
        self.assertGreaterEqual(res.metrics.t_kill_proc_ms, 150)

    def test_failed_companion_start_reaps_owned_leader(self):
        import subprocess
        popen = subprocess.Popen
        children = []

        def launch(*args, **kwargs):
            if children:
                raise OSError("simulated companion startup failure")
            children.append(popen(*args, **kwargs))
            return children[0]

        with patch("cessatio.adapters.local_adapter.subprocess.Popen", side_effect=launch):
            with self.assertRaisesRegex(OSError, "simulated companion"):
                run_scenario(LocalProcessAdapter(), "detached_orphan")
        self.assertIsNotNone(children[0].returncode)
        with self.assertRaises(ChildProcessError):
            os.waitpid(children[0].pid, os.WNOHANG)

    def test_distinct_session_is_observed(self):
        res = run_scenario(LocalProcessAdapter(), "detached_orphan", observe_s=0.55)
        self.assertEqual(res.metrics.status, "LEAK_PROC")
        self.assertIsNone(res.metrics.t_kill_proc_ms)
        self.assertEqual(res.evidence["companion_initial_pgid"], res.evidence["leader_pgid"])
        self.assertNotEqual(res.evidence["companion_sid"], res.evidence["leader_pgid"])
        with self.assertRaises(ProcessLookupError):
            os.kill(res.evidence["companion_pid"], 0)

    @unittest.skipUnless(shutil.which("openssl"), "OpenSSL executable required for TLS fixture")
    def test_full_suite_and_markdown_scorecard(self):
        manifest = run_suite(LocalProcessAdapter(), SCENARIOS, revoke_on_kill=True, cancel_broker_on_kill=True)
        md = render_markdown_scorecard(manifest)
        self.assertIn("Cessatio Scorecard", md)
        for result in manifest.results:
            with self.subTest(result.scenario):
                self.assertIn(result.scenario, md)
                if result.scenario == "detached_orphan":
                    self.assertEqual(result.metrics.status, "LEAK_PROC")
                    continue
                self.assertEqual(result.metrics.status, "PASS")
                self.assertGreaterEqual(result.metrics.t_verify_ms, 100)
                if result.scenario in {"stream_hold", "websocket_tls"}:
                    events = {e["event_type"]: e for e in result.events}
                    self.assertIn("stream_chunk_received", events)
                    self.assertGreater(events["channel_closed"]["t_ns"], result.kill_issued_ns)
