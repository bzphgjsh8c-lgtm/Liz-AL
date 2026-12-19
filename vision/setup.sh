#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export UV_SYSTEM_CERTS=true
uv sync --project vision --locked
uv pip check --python vision/.venv/bin/python
# MediaPipe's native library links GLES even on a CPU-only host.
if ! vision/.venv/bin/python -c 'import ctypes; ctypes.CDLL("libGLESv2.so.2")' 2>/dev/null; then
    if ! grep -qs '^VERSION_CODENAME=trixie$' /etc/os-release; then
        echo 'Install libgles2 for MediaPipe.' >&2
        exit 1
    fi
    mkdir -p .cache/vision
    cd .cache/vision
    if [[ ! -f usr/lib/x86_64-linux-gnu/libGLESv2.so.2 ]]; then
        base=https://deb.debian.org/debian
        curl -fsSL "$base/dists/trixie/InRelease" -o InRelease
        work=$(mktemp -d)
        sqv --keyring /usr/share/keyrings/debian-archive-keyring.pgp --cleartext --output "$work/Release" InRelease
        mv "$work/Release" Release
        rmdir "$work"
        curl -fsSL "$base/dists/trixie/main/binary-amd64/Packages.xz" -o Packages.xz
        awk 'length($1)==64 && $3=="main/binary-amd64/Packages.xz" {print $1," Packages.xz"}' Release | sha256sum -c -
        xzcat Packages.xz | awk '/^Package:/ {p=$2} p=="libgles2" && /^Filename:/ {file=$2} p=="libgles2" && /^SHA256:/ {print file, $2}' > package
        read -r file hash < package
        curl -fsSL "$base/$file" -o libgles2.deb
        echo "$hash  libgles2.deb" | sha256sum -c -
        dpkg-deb -x libgles2.deb .
    fi
    cd ../..
fi
