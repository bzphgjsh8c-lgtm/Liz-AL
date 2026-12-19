#!/usr/bin/env bash
# Portable CLI on the Debian 13 x86_64 Cloud image. No dpkg installation or sudo.
set -euo pipefail
cd "$(dirname "$0")/../.."
for tool in xauth ffmpeg python3; do
    command -v "$tool" >/dev/null || { echo "Missing $tool" >&2; exit 1; }
done
if command -v krita >/dev/null; then
    command -v xvfb-run >/dev/null || { echo 'Install xvfb first.' >&2; exit 1; }
    echo "Using system Krita"
    exit 0
fi
if ! grep -qs '^VERSION_CODENAME=trixie$' /etc/os-release || [[ $(uname -m) != x86_64 ]]; then
    echo 'Install Krita from your distribution or https://krita.org/.' >&2
    exit 1
fi

# Files pinned against the SHA256 section of Debian's signed main/amd64 index.
# Extract only in this project's cache, leaving the system package database alone.
root=$PWD/.cache/krita
mkdir -p "$root"
work=$(mktemp -d "$root/download.XXXXXXXX")
cleanup() {
    if [[ -f "$work/file.deb" ]]; then unlink "$work/file.deb"; fi
    rmdir "$work"
}
trap cleanup EXIT
while read -r hash path; do
    [[ $path == pool/main/* ]] || exit 1
    [[ -f "$root/$hash.done" ]] && continue
    echo "Fetching ${path##*/}"
    curl -fsSL --retry 2 --max-time 120 "https://deb.debian.org/debian/$path" -o "$work/file.deb"
    echo "$hash  $work/file.deb" | sha256sum --check -
    dpkg-deb --extract "$work/file.deb" "$root"
    touch "$root/$hash.done"
done < studio/krita/debian.sha256
