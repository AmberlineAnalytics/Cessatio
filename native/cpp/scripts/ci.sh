#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
make -j2 all example
make test
sh scripts/test-evidence.sh "$PWD/build/cessatio-cpp"
if command -v python3 > /dev/null && [ -f ../../scripts/scripted_model.py ]; then
    make test-agents
fi
if [ -d ../../results/matrix ]; then
    build/cessatio-cpp verify ../../results
fi
