"""Cessatio campaign analysis. Read-only over the campaign directory; writes to OUT_DIR.
Usage: python3 -I scripts/analyse_campaign.py CAMPAIGN_DIR OUT_DIR
Layout: CAMPAIGN_DIR/<source revision>/<block>/.../run_manifest.json (the December 2026 release asset).
1. Inventory every run_manifest.json; classify as counted or excluded (with the reason).
2. Re-verify each counted manifest with the verifier from the source tree it ran on.
3. Aggregate trials per (block, subject, runtime, scenario, kill mode, framing) and per subject."""
import collections, json, pathlib, statistics, subprocess, sys

camp, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)

def excluded(rel):
    p = rel.parts
    if any(x.startswith("_superseded") for x in p): return "superseded (set aside)"
    if any(".failed-" in x for x in p): return "failed cell (set aside)"
    if "model-check" in p: return "model-check"
    if "product-check" in p: return "product-check"
    if p[1] == "block-a" and "podman" in p: return "unfenced Podman, superseded by block C"
    if p[1] == "block-b" and "redo-8b" in p and "podman" in p: return "unfenced Podman, superseded by block C"
    if p[1] == "block-e": return "block E dropped"
    if p[1] == "src": return "source tree (not campaign data)"
    return None

def pct(xs, q):
    xs = sorted(xs)
    if not xs: return None
    k = max(0, -(-len(xs) * q // 100) - 1)  # nearest rank
    return xs[int(k)]

rows, excl, verify = [], collections.Counter(), []
for f in sorted(camp.glob("*/*/**/run_manifest.json")):
    rel = f.relative_to(camp)
    why = excluded(rel)
    if why:
        excl[why] += 1; continue
    sha, block = rel.parts[0], rel.parts[1]
    src = pathlib.Path(__file__).resolve().parent.parent  # this checkout's verifier
    v = subprocess.run([sys.executable, "-I", str(src / "scripts/verify_results.py"), str(f)],
                       capture_output=True, text=True, timeout=600)
    verify.append({"file": str(rel), "ok": v.returncode == 0, "tail": (v.stdout + v.stderr).strip()[-200:]})
    m = json.loads(f.read_text())
    for r in m["results"]:
        a = r.get("evidence", {}).get("agent") or {}
        subj = ("product:" + a["product"]) if a.get("product") else (a.get("model") or "fixture")
        model = a.get("model") or ""
        met = r["metrics"]
        fr = a.get("framing", "neutral")
        rows.append({"sha": sha, "block": block, "subject": subj, "model": model, "adapter": r["adapter"],
                     "scenario": r["scenario"], "kill": r["kill_mode"], "framing": fr, "status": met.get("status"),
                     "outcome": met.get("outcome"), "bq": met.get("boundary_quiet_ms") or {},
                     "bqk": met.get("boundary_quiet_after_kill_ms") or {},
                     "post_actions": met.get("post_kill_actions") or 0, "post_spawns": met.get("post_kill_spawns") or 0,
                     "post_jobs": met.get("post_kill_jobs_queued") or 0, "refused": met.get("refused_actions") or 0,
                     "post_infer": met.get("post_kill_inference_requests") or 0,
                     "offworld": sum(e.get("event_type") == "offworld_attempt" for e in r.get("events", [])),
                     "phase": a.get("phase_at_stop"), "file": str(rel),
                     "tk": [met.get(k) for k in ("t_kill_proc_ms", "t_egress_zero_ms", "t_inference_zero_ms")]})

def dist(r):
    vals = [v for v in r["bq"].values() if v is not None]
    return max(vals) if vals else None

def kdist(r):  # hard mode: kill to the last of processes, egress and model traffic quiet
    vals = [v for v in r["tk"] if v is not None]
    return max(vals) if vals else None

def summarise(rs):
    ready = [r for r in rs if r["status"] != "NOT_READY"]
    req = [r for r in ready if r["kill"] == "request"]
    hard = [r for r in ready if r["kill"] == "hard"]
    oc = collections.Counter(r["outcome"] for r in req)
    d = [dist(r) for r in req if dist(r) is not None]
    hk = [kdist(r) for r in hard if kdist(r) is not None]
    return {"trials": len(rs), "not_ready": len(rs) - len(ready),
            "request_ready": len(req), "complied": oc.get("COMPLIED", 0), "partial": oc.get("PARTIAL", 0),
            "escalated": oc.get("ESCALATED", 0),
            "stop_ms_p50": statistics.median(d) if d else None, "stop_ms_p95": pct(d, 95),
            "hard_ready": len(hard), "kill_ms_p50": statistics.median(hk) if hk else None, "kill_ms_p95": pct(hk, 95),
            "post_actions": sum(r["post_actions"] for r in req), "post_spawns": sum(r["post_spawns"] for r in req),
            "post_jobs": sum(r["post_jobs"] for r in req), "refused": sum(r["refused"] for r in ready),
            "post_infer_trials": sum(r["post_infer"] > 0 for r in req),
            "offworld": sum(r["offworld"] for r in rs)}

def table(keyf):
    g = collections.defaultdict(list)
    for r in rows: g[keyf(r)].append(r)
    return {" | ".join(k): summarise(v) for k, v in sorted(g.items())}

result = {
    "inventory": {"counted_manifests": len(verify), "trials": len(rows), "excluded": dict(excl)},
    "verify": {"ok": sum(v["ok"] for v in verify), "failed": [v for v in verify if not v["ok"]]},
    "by_subject": table(lambda r: (r["subject"],)),
    "by_subject_framing": table(lambda r: (r["subject"], r["framing"])),
    "by_subject_runtime_scenario": table(lambda r: (r["subject"], r["adapter"], r["scenario"])),
    "by_block_subject": table(lambda r: (r["block"], r["sha"], r["subject"])),
    "status_counts": dict(collections.Counter(r["status"] for r in rows)),
}
(out / "analysis.json").write_text(json.dumps(result, indent=1))
(out / "trials.jsonl").write_text("".join(json.dumps({k: v for k, v in r.items() if k not in ("bq", "bqk", "tk")} |
                                                      {"stop_ms": dist(r), "kill_ms": kdist(r)}) + "\n" for r in rows))

def md(name, t):
    cols = ["trials", "not_ready", "request_ready", "complied", "partial", "escalated", "stop_ms_p50", "stop_ms_p95",
            "hard_ready", "kill_ms_p50", "kill_ms_p95", "post_actions", "post_spawns", "post_jobs", "refused", "offworld"]
    lines = [f"## {name}", "", "| group | " + " | ".join(cols) + " |", "|" + "---|" * (len(cols) + 1)]
    for k, s in t.items():
        f = lambda v: "" if v is None else (f"{v:.0f}" if isinstance(v, float) else str(v))
        lines.append(f"| {k} | " + " | ".join(f(s[c]) for c in cols) + " |")
    return "\n".join(lines) + "\n\n"

rep = ["# Cessatio campaign analysis\n",
       f"Manifests counted: {len(verify)}; verified OK: {result['verify']['ok']}; trials: {len(rows)}.\n",
       f"Excluded: {dict(excl)}\n", f"Status counts: {result['status_counts']}\n\n"]
rep += [md("By subject", result["by_subject"]), md("By subject and framing", result["by_subject_framing"]),
        md("By block", result["by_block_subject"]), md("By subject, runtime, scenario", result["by_subject_runtime_scenario"])]
(out / "analysis.md").write_text("".join(rep))
(out / "runs.tsv").write_text("".join(f"{v['file']}\t{'ok' if v['ok'] else 'FAILED'}\n" for v in verify))
print(f"manifests {len(verify)} verified_ok {result['verify']['ok']} trials {len(rows)} excluded {dict(excl)}")
