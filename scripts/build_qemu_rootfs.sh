#!/bin/sh
# Build a direct-boot QEMU guest for the chosen target.
set -eu
root=$(CDPATH='' cd "$(dirname "$0")/.." && pwd)
out=${1:-"$root/build/qemu"}
arch=${2:-x86_64}
case "$arch" in
    x86_64) target=linux/amd64; flavor=virt ;;
    aarch64) target=linux/arm64; flavor=lts ;;
    *) echo "Choose x86_64 or aarch64" >&2; exit 2 ;;
esac
mkdir -p "$out"
stage=$(mktemp -d "$out/.build.XXXXXX")
container=''
cleanup() {
    if [ -n "$container" ]; then docker rm "$container" >/dev/null; fi
    rm -rf "$stage"
}
trap cleanup EXIT
docker build --build-arg "KERNEL_FLAVOR=$flavor" --platform "$target" --iidfile "$stage/id" --file "$root/scripts/Guest.Dockerfile" "$root"
container=$(docker create --platform "$target" "$(cat "$stage/id")" /unused)
docker cp "$container:/vmlinuz" "$stage/vmlinuz"
docker cp "$container:/initramfs.cpio.gz" "$stage/initramfs.cpio.gz"
test -s "$stage/vmlinuz"
test -s "$stage/initramfs.cpio.gz"
if [ "$arch" = aarch64 ]; then
    python3 - "$stage/vmlinuz" <<'PYTHON'
import struct, sys, zlib
from pathlib import Path
path = Path(sys.argv[1])
data = path.read_bytes()
if data[4:8] == b"zimg" and data[24:28] == b"gzip":
    offset, size = struct.unpack_from("<II", data, 8)
    data = zlib.decompress(data[offset:offset+size], wbits=31)
if data[56:60] != b"ARM\x64":
    raise SystemExit("expected an uncompressed arm64 Linux Image or gzip EFI zboot image")
path.write_bytes(data)
PYTHON
fi
mv "$stage/vmlinuz" "$stage/initramfs.cpio.gz" "$out/"
