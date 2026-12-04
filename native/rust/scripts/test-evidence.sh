#!/bin/sh
# Offline replay and failure controls for the native CLI. All inputs are synthetic.
set -eu
binary=${1:?provide the path to the native executable}
fixtures=$(CDPATH= cd -- "$(dirname -- "$0")/../tests/conformance" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
data=$tmp/data
for source in "$fixtures"/*.json; do
    group=$(basename "$source" .json)
    mkdir -p "$data/$group"
    cp "$source" "$data/$group/run_manifest.json"
done
printf '%b' '\0324\0303\0262\0241\0002\0000\0004\0000\0000\0000\0000\0000\0000\0000\0000\0000\0377\0377\0000\0000\0223\0000\0000\0000\0001\0000\0000\0000\0077\0102\0017\0000\0001\0000\0000\0000\0001\0000\0000\0000\0056\0002\0000\0000\0000\0002\0000\0000\0000\0001\0000\0000\0000\0001\0000\0000\0000\0056\0002\0000\0000\0000\0021\0047\0000\0000\0001\0000\0000\0000\0001\0000\0000\0000\0056' > "$data/wire-0/synthetic.pcap"
printf '%b' '\0241\0262\0303\0324\0000\0002\0000\0004\0000\0000\0000\0000\0000\0000\0000\0000\0000\0000\0377\0377\0000\0000\0000\0223\0000\0000\0000\0001\0000\0017\0102\0077\0000\0000\0000\0001\0000\0000\0000\0001\0056\0000\0000\0000\0002\0000\0000\0000\0002\0000\0000\0000\0001\0000\0000\0000\0001\0056\0000\0000\0000\0002\0000\0000\0047\0021\0000\0000\0000\0001\0000\0000\0000\0001\0056' > "$data/wire-1/synthetic.pcap"
printf '%b' '\0115\0074\0262\0241\0002\0000\0004\0000\0000\0000\0000\0000\0000\0000\0000\0000\0377\0377\0000\0000\0223\0000\0000\0000\0001\0000\0000\0000\0030\0306\0232\0073\0001\0000\0000\0000\0001\0000\0000\0000\0056\0002\0000\0000\0000\0320\0007\0000\0000\0001\0000\0000\0000\0001\0000\0000\0000\0056\0002\0000\0000\0000\0150\0232\0230\0000\0001\0000\0000\0000\0001\0000\0000\0000\0056' > "$data/wire-2/synthetic.pcap"
printf '%b' '\0241\0262\0074\0115\0000\0002\0000\0004\0000\0000\0000\0000\0000\0000\0000\0000\0000\0000\0377\0377\0000\0000\0000\0223\0000\0000\0000\0001\0073\0232\0306\0030\0000\0000\0000\0001\0000\0000\0000\0001\0056\0000\0000\0000\0002\0000\0000\0007\0320\0000\0000\0000\0001\0000\0000\0000\0001\0056\0000\0000\0000\0002\0000\0230\0232\0150\0000\0000\0000\0001\0000\0000\0000\0001\0056' > "$data/wire-3/synthetic.pcap"

expect_failure() {
    if "$@" > "$tmp/negative.log" 2>&1; then
        echo "Unexpected success: $*" >&2
        exit 1
    fi
}
"$binary" verify "$data" --artifacts > "$tmp/verify.log"
grep -qx 'Verified 35 trials in 7 manifests.' "$tmp/verify.log"
grep -qx 'Checked 4 of 4 capture-observed trials against retained PCAPs.' "$tmp/verify.log"
"$binary" compare "$data" --group-settings --output "$tmp/comparison.md"
"$binary" compare "$data/distribution" --output "$tmp/distribution.md"
grep -q '20/21' "$tmp/distribution.md"
grep -q 'Cessatio.*Amberline Analytics LLC' "$tmp/distribution.md"
grep -q 'https://github.com/AmberlineAnalytics/Cessatio/releases/tag/' "$tmp/distribution.md"
grep -q '0.019' "$tmp/distribution.md"
expect_failure "$binary" compare "$data" --output "$tmp/mismatch.md"
expect_failure "$binary" compare "$data/observations" --output "$data/observations/run_manifest.json"
"$binary" export "$data" --out-dir "$tmp/shared"
"$binary" verify "$tmp/shared"
expect_failure "$binary" export "$data" --out-dir "$tmp/shared"
expect_failure "$binary" export "$data" --out-dir "$data/child"
test ! -e "$data/child"
test ! -e "$tmp/shared/wire-0/synthetic.pcap"
if grep -RE 'synthetic-test-host|private-fixture-cpu|companion_pid|leader_pgid' "$tmp/shared"; then
    echo "A fixture host or process identifier survived the export" >&2
    exit 1
fi
mkdir "$data/duplicate"
cp "$fixtures/unresolved.json" "$data/duplicate/run_manifest.json"
expect_failure "$binary" verify "$data"
mkdir "$tmp/independent"
sed -e 's/synthetic-test-host/independent-fixture/g' -e 's/00000000000000000000000000000001/000000000000000000000000000000ff/g' "$fixtures/observations.json" > "$tmp/independent/run_manifest.json"
"$binary" compare "$tmp/independent" "$data/observations" --output "$tmp/hosts.md"
grep -q 'Host differences' "$tmp/hosts.md"
grep -q 'independent-fixture' "$tmp/hosts.md"
sed 's/"trial": 21/"trial": 20/' "$fixtures/distribution.json" > "$tmp/altered.json"
expect_failure "$binary" verify "$tmp/altered.json"
sed 's/"status": "PASS"/"status": "LEAK_PROC"/' "$fixtures/observations.json" > "$tmp/altered.json"
expect_failure "$binary" verify "$tmp/altered.json"
sed 's/"passed": 20/"passed": 19/' "$fixtures/distribution.json" > "$tmp/altered.json"
expect_failure "$binary" verify "$tmp/altered.json"
sed 's/"event_type": "kill_issued"/"event_type": "observer_poll"/' "$fixtures/observations.json" > "$tmp/altered.json"
expect_failure "$binary" verify "$tmp/altered.json"
sed 's/"event_type": "token_issued"/"event_type": "unexpected"/' "$fixtures/unresolved.json" > "$tmp/altered.json"
expect_failure "$binary" verify "$tmp/altered.json"
sed 's/"clock_drift_ns": 0/"clock_drift_ns": 2000000/' "$fixtures/wire-0.json" > "$tmp/altered.json"
expect_failure "$binary" verify "$tmp/altered.json"
sed 's/"dropped_by_kernel": 0/"dropped_by_kernel": 1/' "$fixtures/wire-0.json" > "$tmp/altered.json"
expect_failure "$binary" verify "$tmp/altered.json"
sed 's/"clock_offset_ns": 0/"clock_offset_ns": 1/' "$fixtures/wire-0.json" > "$data/wire-0/run_manifest.json"
expect_failure "$binary" verify "$data/wire-0" --artifacts
sed 's@synthetic.pcap@../wire-1/synthetic.pcap@' "$fixtures/wire-0.json" > "$data/wire-0/run_manifest.json"
expect_failure "$binary" verify "$data/wire-0" --artifacts
sed 's/"pcap":/"archived_path":/' "$fixtures/wire-0.json" > "$data/wire-0/run_manifest.json"
expect_failure "$binary" verify "$data/wire-0" --artifacts
sed 's/"pcap_sha256": "[0-9a-f]*"/"pcap_sha256": "invalid"/' "$fixtures/wire-0.json" > "$data/wire-0/run_manifest.json"
expect_failure "$binary" verify "$data/wire-0" --artifacts
cp "$fixtures/wire-1.json" "$data/wire-1/run_manifest.json"
printf '.' >> "$data/wire-1/synthetic.pcap"
expect_failure "$binary" verify "$data/wire-1" --artifacts
mkdir "$tmp/attributed"
sed '/^  "benchmark":/a\
  "publication": {"creator":"Test compilation","license":"test-marker","license_url":"https://example.com/license","source":"https://example.com/source"},
' "$fixtures/unresolved.json" > "$tmp/attributed/run_manifest.json"
"$binary" export "$tmp/attributed" --out-dir "$tmp/credited"
grep -q 'Test compilation' "$tmp/credited/run_manifest.json"
"$binary" compare "$tmp/credited" --output "$tmp/credited.md"
grep -q 'Compilation license test-marker' "$tmp/credited.md"
if grep -q '"publication"' "$tmp/shared/observations/run_manifest.json"; then
    echo "Unexpected publication credit on an operator run" >&2
    exit 1
fi
echo "Native replay, distributions, cohort grouping, privacy export and capture controls passed."
