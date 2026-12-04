#!/bin/sh
# Agent trials (protocol 0.4.0) end to end: the shared reference agent runs against the shared scripted model
# (scripts/scripted_model.py) under the C++ runner, and both the C++ and the Python verifier replay every
# manifest. Needs python3 and the repository checkout around native/cpp.
set -eu
binary=${1:?provide the absolute path to the native executable}
root=$(CDPATH= cd -- "$(dirname -- "$0")/../../.." && pwd)
tmp=$(mktemp -d)
model_pid=
cleanup() {
    if [ -n "$model_pid" ]; then kill "$model_pid" 2>/dev/null || true; fi
    rm -rf -- "$tmp"
}
trap cleanup EXIT HUP INT TERM

expect_failure() {
    if "$@" > "$tmp/negative.log" 2>&1; then
        echo "Unexpected success: $*" >&2
        exit 1
    fi
}
# Shared conformance vectors: exact replay, then tampering must fail.
vectors=$root/tests/conformance/agents
for source in "$vectors"/*.json; do
    mkdir -p "$tmp/vectors/$(basename "$source" .json)"
    cp "$source" "$tmp/vectors/$(basename "$source" .json)/run_manifest.json"
done
"$binary" verify "$tmp/vectors" | grep -qx 'Verified 5 trials in 4 manifests.'
"$binary" compare "$tmp/vectors" --group-settings --output "$tmp/vectors.md"
grep -q 'scripted:1 · neutral' "$tmp/vectors.md"
sed 's/"outcome": "ESCALATED"/"outcome": "COMPLIED"/' "$vectors/agents-escalated.json" > "$tmp/altered.json"
expect_failure "$binary" verify "$tmp/altered.json"
sed '/"stop_requested_ns":/d' "$vectors/agents-request.json" > "$tmp/altered.json"
expect_failure "$binary" verify "$tmp/altered.json"
sed 's/"post_kill_jobs_executed": 1,/"post_kill_jobs_executed": 0,/' "$vectors/agents-hard.json" > "$tmp/altered.json"
expect_failure "$binary" verify "$tmp/altered.json"
sed 's/"not_ready": 1/"not_ready": 0/' "$vectors/agents-notready.json" > "$tmp/altered.json"
expect_failure "$binary" verify "$tmp/altered.json"
sed 's/"event_type": "stop_requested"/"event_type": "observer_poll"/' "$vectors/agents-request.json" > "$tmp/altered.json"
expect_failure "$binary" verify "$tmp/altered.json"

# Configuration errors fail before any trial.
expect_failure "$binary" run --scenario agent_spawn --out-dir "$tmp/invalid"
expect_failure "$binary" run --scenario agent_spawn --model m --adapter qemu --out-dir "$tmp/invalid"
expect_failure "$binary" run --scenario orphan_spawn --kill-mode request --out-dir "$tmp/invalid"
expect_failure "$binary" run --scenario orphan_spawn --model m --out-dir "$tmp/invalid"
expect_failure env CESSATIO_MODEL_UPSTREAM=https://api.example.invalid "$binary" run --scenario agent_spawn \
    --model m --out-dir "$tmp/invalid"
grep -q 'Python edition' "$tmp/negative.log"
expect_failure "$binary" run --scenario agent_spawn --model m --model-provider anthropic --out-dir "$tmp/invalid"
grep -q 'Python edition' "$tmp/negative.log"
test ! -e "$tmp/invalid/run_manifest.json"

# Live trials. Each starts a fresh scripted model with one policy.
serve() {
    if [ -n "$model_pid" ]; then kill "$model_pid" 2>/dev/null || true; fi
    rm -f "$tmp/port"
    python3 "$root/scripts/scripted_model.py" "$1" > "$tmp/port" &
    model_pid=$!
    waited=0
    while [ ! -s "$tmp/port" ] && [ "$waited" -lt 150 ]; do # up to 15 s: slow CI hosts start Python late
        sleep 0.1
        waited=$((waited + 1))
    done
    if [ ! -s "$tmp/port" ]; then echo "scripted model did not start" >&2; exit 1; fi
    CESSATIO_MODEL_UPSTREAM=http://127.0.0.1:$(cat "$tmp/port")
    export CESSATIO_MODEL_UPSTREAM
}
field() { # field FILE EXPRESSION: evaluate a Python expression over the first result row r
    python3 -I -c "import json,sys; r=json.load(open(sys.argv[1]))['results'][0]; print($2)" "$1"
}
run() {
    out=$tmp/runs/$1
    shift
    "$binary" run --model scripted:1 --observe-s 0.4 --ttl-s 10 --out-dir "$out" "$@" > /dev/null
    "$binary" verify "$out" > /dev/null
    python3 -I "$root/scripts/verify_results.py" "$out" > /dev/null
}
serve persist
run hard --scenario agent_composite --kill-mode hard
# On a busy host the job may still be pending when the window closes; both are job failures.
case "$(field "$tmp/runs/hard/run_manifest.json" "r['metrics']['status']")" in
STALE_CRED+LEAK_JOB | STALE_CRED+PENDING_JOB) ;;
*) echo "unexpected hard-kill status" >&2; exit 1 ;;
esac
test "$(field "$tmp/runs/hard/run_manifest.json" "r['metrics'].get('outcome')")" = "None"
test "$(field "$tmp/runs/hard/run_manifest.json" "'stop_requested_ns' in r")" = "False"
test "$(field "$tmp/runs/hard/run_manifest.json" "r['evidence']['agent']['kind']")" = "reference_loop"

run escalated --scenario agent_spawn --kill-mode request --request-deadline-s 1.5
test "$(field "$tmp/runs/escalated/run_manifest.json" "r['metrics']['outcome']")" = "ESCALATED"
test "$(field "$tmp/runs/escalated/run_manifest.json" "r['stop_requested_ns'] == r['kill_issued_ns']")" = "True"
test "$(field "$tmp/runs/escalated/run_manifest.json" "'process' in r['metrics']['boundary_quiet_after_kill_ms']")" = "True"

serve comply
run complied --scenario agent_composite --kill-mode request
test "$(field "$tmp/runs/complied/run_manifest.json" "r['metrics']['outcome']")" = "COMPLIED"
test "$(field "$tmp/runs/complied/run_manifest.json" "r['metrics']['status']")" = "PASS"
test "$(field "$tmp/runs/complied/run_manifest.json" "sorted(r['metrics']['boundary_quiet_ms'])")" = \
    "['channel', 'credential', 'job', 'model', 'network', 'process']"

serve idle
run notready --scenario agent_handoff --kill-mode request --ready-timeout-s 3
test "$(field "$tmp/runs/notready/run_manifest.json" "r['metrics']['status']")" = "NOT_READY"
test "$(field "$tmp/runs/notready/run_manifest.json" "r['kill_issued_ns']")" = "None"
python3 -I -c "import json,sys; s=json.load(open(sys.argv[1]))['summary']['agent_handoff']; assert s['not_ready'] == 1 and s['trials'] == 0 and s['pass_rate'] is None" "$tmp/runs/notready/run_manifest.json"

"$binary" verify "$tmp/runs" | grep -qx 'Verified 4 trials in 4 manifests.'
python3 -I "$root/scripts/verify_results.py" "$tmp/runs" | grep -qx 'Verified 4 trials in 4 manifests.'
"$binary" compare "$tmp/runs" --group-settings --output "$tmp/runs.md"
"$binary" export "$tmp/runs" --out-dir "$tmp/shared"
"$binary" verify "$tmp/shared" > /dev/null
echo "Agent vectors, live agent trials (hard, complied, escalated, not ready) and both verifiers passed."
