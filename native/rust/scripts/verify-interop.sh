#!/bin/sh
# Cross-check a measured campaign with the independent protocol 0.3.0 implementations.
set -eu
if [ "$#" -lt 4 ] || [ "$#" -gt 5 ]; then
    echo "Usage: $0 REFERENCE_CHECKOUT RUST_BINARY CPP_BINARY RESULTS [--artifacts]" >&2
    exit 2
fi
reference=$1
rust=$2
cpp=$3
results=$4
shift 4
if [ "$#" -gt 0 ] && [ "$1" != "--artifacts" ]; then echo "Expected --artifacts" >&2; exit 2; fi
python3 "$reference/scripts/verify_results.py" "$results" "$@"
"$rust" verify "$results" "$@"
"$cpp" verify "$results" "$@"
