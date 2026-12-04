#!/bin/sh
# Map project and developer-specific paths out of the distributed native binary.
set -eu
root=$(CDPATH='' cd "$(dirname "$0")/.." && pwd -P)
cd "$root"
cargo_store=${CARGO_HOME:-"$HOME/.cargo"}
toolchains=${RUSTUP_HOME:-"$HOME/.rustup"}
# Cargo accepts unit-separator-delimited flags, including paths with spaces.
separator=$(printf '\037')
flags=${CARGO_ENCODED_RUSTFLAGS-}
for mapping in "$HOME=/build/user" "$toolchains=/build/rustup" "$cargo_store=/build/cargo" "$root=/build/cessatio-rust"; do
    flags="${flags:+$flags$separator}--remap-path-prefix=$mapping"
done
export CARGO_ENCODED_RUSTFLAGS="$flags"
cargo build --release --locked --bin cessatio-rust
