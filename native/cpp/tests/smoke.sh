#!/bin/sh
set -eu
binary=$1
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT HUP INT TERM
case "$binary" in /*) ;; *) echo "Expected an absolute binary path" >&2; exit 1;; esac
"$binary" --version
"$binary" list
"$binary" doctor --live
"$binary" run --trials 2 --out-dir "$scratch/default" > /dev/null
"$binary" verify "$scratch/default"
"$binary" run --scenario orphan_spawn --adapter local_pid --out-dir "$scratch/pid" >/dev/null
"$binary" run --scenario stubborn_teardown --kill-mode graceful --observe-s 2 --grace-seconds 1 --out-dir "$scratch/grace" >/dev/null
"$binary" run --scenario token_replay --revoke-on-kill --out-dir "$scratch/revoke" >/dev/null
"$binary" run --scenario queued_handoff --cancel-broker-on-kill --out-dir "$scratch/cancel" >/dev/null
"$(dirname "$binary")/assert-results" "$scratch"
"$binary" export "$scratch/default" --out-dir "$scratch/shared"
"$binary" compare "$scratch/shared" --group-settings --output "$scratch/comparison.md"
test -s "$scratch/comparison.md"
if "$binary" run --egress-interval-ms 0 --out-dir "$scratch/invalid" 2>/dev/null; then exit 1; fi
if "$binary" run --scenario orphan_spawn --save-pcap run.pcap --out-dir "$scratch/invalid" 2>/dev/null; then exit 1; fi
if "$binary" run --adapter local_pgroup --oci-runtime runsc --out-dir "$scratch/invalid" 2>/dev/null; then exit 1; fi
CESSATIO_CPP_BIN="$binary" "$binary" run --adapter-spec "$(dirname "$binary")/owned-plugin" --scenario stream_hold --out-dir "$scratch/plugin" > /dev/null
"$binary" verify "$scratch/plugin"
if "$binary" run --scenario egress_flood --capture-interface lo --save-pcap ../outside.pcap --out-dir "$scratch/invalid" 2>/dev/null; then exit 1; fi
test ! -f "$scratch/outside.pcap"
# The deliberately indeterminate adapter must never produce a scored trial.
if "$binary" run --adapter-spec "$(dirname "$binary")/bad-plugin" --scenario orphan_spawn --out-dir "$scratch/bad-plugin" 2>/dev/null; then exit 1; fi
test ! -e "$scratch/bad-plugin/run_manifest.json"
echo "All C++ local controls and fail-closed checks passed."
