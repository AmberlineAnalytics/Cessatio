#!/bin/sh
# Convert an EFI zboot kernel to a direct-boot Linux Image on aarch64.
set -eu
kernel=$1
output=$2
arch=$3
if [ "$arch" = aarch64 ] && [ "$(dd if="$kernel" bs=1 skip=4 count=4 2>/dev/null)" = zimg ]; then
    test "$(dd if="$kernel" bs=1 skip=24 count=4 2>/dev/null)" = gzip
    offset=$(od -An -tu4 -j8 -N4 "$kernel" | tr -d '[:space:]')
    size=$(od -An -tu4 -j12 -N4 "$kernel" | tr -d '[:space:]')
    test "$offset" -ge 28
    test "$size" -gt 0
    test "$((offset + size))" -le "$(wc -c < "$kernel" | tr -d '[:space:]')"
    tail -c "+$((offset + 1))" "$kernel" | head -c "$size" | gzip -dc > "$output"
else
    cp "$kernel" "$output"
fi
if [ "$arch" = aarch64 ]; then
    test "$(od -An -tx1 -j56 -N4 "$output" | tr -d ' ')" = 41524d64
fi
