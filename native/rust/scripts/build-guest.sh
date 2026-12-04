#!/bin/sh
# Build a native fixture image or a bootable guest for one target architecture.
set -eu
root=$(CDPATH='' cd "$(dirname "$0")/.." && pwd)
engine=${CONTAINER_ENGINE:-docker}
case "$engine" in docker|podman) ;; *) echo 'CONTAINER_ENGINE must be docker or podman' >&2; exit 2;; esac
case "${2:-$(uname -m)}" in
    x86_64|amd64) platform=linux/amd64; flavor=virt ;;
    aarch64|arm64) platform=linux/arm64; flavor=lts ;;
    *) echo 'expected x86_64 or aarch64' >&2; exit 2 ;;
esac
case "${1:-guest}" in
    image)
        exec "$engine" build --platform "$platform" --target fixture -f "$root/guest/Containerfile"             -t "${CESSATIO_DOCKER_IMAGE:-localhost/cessatio-rust:0.1.0}" "$root"
        ;;
    guest) ;;
    *) echo 'usage: build-guest.sh image|guest [x86_64|aarch64] [new-output-directory]' >&2; exit 2 ;;
esac
dest=${3:-"$root/build/guest-${platform#linux/}"}
mkdir -p "$(dirname "$dest")"
if [ -e "$dest" ]; then echo "guest destination already exists: $dest" >&2; exit 1; fi
stage=$(mktemp -d "$(dirname "$dest")/.cessatio-build.XXXXXX")
container=''
cleanup() {
    if [ -n "$container" ]; then "$engine" rm "$container" >/dev/null; fi
    rm -rf "$stage"
}
trap cleanup EXIT
"$engine" build --platform "$platform" --build-arg "KERNEL_FLAVOR=$flavor" --target artifacts     --iidfile "$stage/image-id" -f "$root/guest/Containerfile" "$root"
container=$("$engine" create --platform "$platform" "$(cat "$stage/image-id")" /unused)
mkdir "$stage/guest"
for file in vmlinuz initramfs.cpio.gz SHA256SUMS; do
    "$engine" cp "$container:/$file" "$stage/guest/$file"
done
(cd "$stage/guest" && if command -v sha256sum >/dev/null; then sha256sum -c SHA256SUMS; else shasum -a 256 -c SHA256SUMS; fi)
mv "$stage/guest" "$dest"
