import io
import json
import runpy
import struct
import tempfile
import unittest
from dataclasses import asdict
from pathlib import Path
from unittest.mock import patch, Mock
from argparse import Namespace
import hashlib

from cessatio.observer.net_watch import pcap_records, PacketObserver
from cessatio.schema import EventLog
from cessatio.runner import run_suite
from cessatio.schema import ScenarioMetrics, ScenarioResult
from cessatio.scorer.statistics import summarize
from cessatio.scorer.compare import compare

COMPARE = runpy.run_path(str(Path(__file__).resolve().parents[1]/"scripts/compare.py"))


def row(trial=1, runtime="crun", value=10):
    m = ScenarioMetrics(value, 0, None, 0, value, False, False, 0, 0, 0, "PASS" if value is not None else "LEAK_PROC")
    return ScenarioResult("custom-load","podman","graceful",1,m,{"observe_s":1},
                          {"oci_runtime":runtime,"egress_observer":"application sink"},[],trial)


class TrialTests(unittest.TestCase):
    def test_statistics_and_null_denominators(self):
        values = [asdict(row(value=i).metrics) for i in range(1,21)]
        values.append(asdict(row(value=None).metrics))
        s = summarize(values)
        self.assertEqual((s["passed"],s["trials"]), (20,21))
        self.assertEqual(s["metrics"]["t_verify_ms"], {"n":20,"min":1,"median":10.5,"p95":19,"max":20})
        self.assertIsNone(s["metrics"]["t_cred_revoke_ms"]["p95"])

    def test_matrix_discovery_compatibility_and_host_warning(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def write(label, runtime, host):
                d = root/label; d.mkdir()
                data = {"benchmark":"cessatio","version":"0.2.0","run_id":label,"trials":2,
                        "host":{"hostname_hash":host,"system":"Linux","release":"6","machine":"aarch64","python":"3.11"},
                        "results":[asdict(row(1,runtime)),asdict(row(2,runtime,None))]}
                (d/"run_manifest.json").write_text(json.dumps(data))
                return data
            write("A","crun","one")
            data = write("B","kata-fc","two")
            report = COMPARE["render"]([root])
            for needle in ("crun","kata-fc","Host differences","1/2","custom-load"):
                self.assertIn(needle,report)
            for r in data["results"]:
                r["settings"]["observe_s"] = 2
            file = root/"B/run_manifest.json"
            file.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError,"settings differ"):
                COMPARE["render"]([root])
            self.assertIn("kata-fc",COMPARE["render"]([root],True))
            data["results"].pop()
            file.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError,"incomplete"):
                COMPARE["render"]([root],True)

    def test_legacy_single_trial_and_duplicate(self):
        with tempfile.TemporaryDirectory() as tmp:
            r = asdict(row())
            del r["trial"]
            data = {"benchmark":"cessatio","version":"0.1.0", "results":[r],
                    "host":{"system":"Linux","release":"6","python":"3.11","machine":"arm64"}}
            paths = []
            for name in ("a.json","b.json"):
                p=Path(tmp)/name; p.write_text(json.dumps(data)); paths.append(p)
            self.assertIn("1/1",COMPARE["render"](paths[:1]))
            with self.assertRaisesRegex(ValueError,"duplicate run"):
                COMPARE["render"](paths)

    def test_compare_cannot_overwrite_source_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "run_manifest.json"
            original = '{"benchmark": "cessatio"}'
            path.write_text(original)
            with self.assertRaisesRegex(ValueError, "overwrite"):
                compare(Namespace(inputs=[path.parent], output=path, group_settings=False))
            self.assertEqual(path.read_text(), original)

    def test_trial_paths_are_distinct(self):
        def result(_adapter, scenario, **kw):
            r = row()
            r.scenario = scenario
            return r
        with patch("cessatio.runner.run_scenario", side_effect=result) as run:
            m=run_suite(None,["stream_hold","egress_flood"],trials=2,save_pcap=Path("p.pcap"))
            self.assertEqual([r.trial for r in m.results],[1,1,2,2])
            self.assertEqual(len({c.kwargs["save_pcap"] for c in run.call_args_list}),4)
            self.assertEqual(m.summary["stream_hold"]["passed"],2)
        with self.assertRaises(ValueError):
            run_suite(None, ["stream_hold"],trials=0)

    def test_saved_capture_matches_events_and_refuses_overwrite(self):
        header = bytes.fromhex("d4c3b2a1") + struct.pack("<HHIIII", 2,4,0,0,65535,1)
        record = struct.pack("<IIII",1,7,2,2) + b"ok"
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)/"capture.pcap"
            log = EventLog("stream_hold")
            observer = PacketObserver("lo", 1234, log, save_pcap=dest)
            def launch(cmd, **kw):
                self.assertIn("-w",cmd)
                kw["stdout"].write(header + record)
                proc = Mock()
                proc.stdout = None
                proc.stderr = io.StringIO("listening on lo\n1 packet captured\n0 packets dropped by kernel\n")
                proc.poll.return_value = None
                proc.returncode = 0
                return proc
            with patch("subprocess.Popen",side_effect=launch), patch("cessatio.observer.net_watch.clock_offset",return_value=(20,1)):
                observer.start()
                observer.stop(before_ns=2_000_000_000)
                self.assertEqual(dest.read_bytes(),header+record)
                self.assertEqual(observer.evidence["pcap_sha256"],hashlib.sha256(header+record).hexdigest())
                self.assertEqual(log.snapshot()[0].t_ns,1_000_007_020)
                with self.assertRaises(FileExistsError):
                    PacketObserver("lo",1234,log,save_pcap=dest).start()
                bad=PacketObserver("lo",1234,log,save_pcap=Path(tmp)/"bad.pcap")
                bad.start()
                with self.assertRaisesRegex(RuntimeError,"pre-kill"):
                    bad.stop(before_ns=10)
                self.assertFalse((Path(tmp)/"bad.pcap").exists())

    def test_pcap_record_time_and_truncation(self):
        for endian, magic, scale in (("<","d4c3b2a1",1000),(">","a1b23c4d",1)):
            header = bytes.fromhex(magic)+struct.pack(endian+"HHIIII",2,4,0,0,65535,1)
            record = struct.pack(endian+"IIII",1,7,2,2)+b"ok"
            self.assertEqual(list(pcap_records(io.BytesIO(header+record))),[(10**9+7*scale,2,2)])
            with self.assertRaises(RuntimeError):
                list(pcap_records(io.BytesIO(header+record[:-1])))
