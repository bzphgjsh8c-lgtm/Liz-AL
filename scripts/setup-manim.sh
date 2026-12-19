#!/usr/bin/env bash
# Manim Community on Linux. Prefer distro headers (libcairo2-dev, libpango1.0-dev).
set -euo pipefail
cd "$(dirname "$0")/.."
export CC="${CC:-cc}" CXX="${CXX:-c++}" UV_SYSTEM_CERTS=true
export UV_CACHE_DIR="${UV_CACHE_DIR:-$PWD/.cache/uv}"
if [[ ! -x .venv/bin/python ]]; then uv venv --python 3.12 .venv; fi

# Without sudo on Debian 13, use verified development files only for this build.
# The shared libraries themselves must already be installed on the system.
local_headers() {
    local base=https://deb.debian.org/debian build path hash lib target
    mkdir -p .cache
    build=$(mktemp -d "$PWD/.cache/manim.XXXXXXXX")
    pushd "$build" >/dev/null
    curl -fsSLo InRelease "$base/dists/trixie/InRelease"
    sqv --keyring /usr/share/keyrings/debian-archive-keyring.pgp --cleartext --output Release InRelease
    curl -fsSLo Packages.xz "$base/dists/trixie/main/binary-amd64/Packages.xz"
    awk 'length($1)==64 && $3=="main/binary-amd64/Packages.xz" {print $1," Packages.xz"}' Release | sha256sum -c -
    xzcat Packages.xz | awk '
        /^Package: / {use=($2 ~ /^(libcairo2|libfontconfig|libgio-2[.]0|libharfbuzz|libpango1[.]0|libx11|libxcb1|libxcb-render0|x11proto)-dev$/)}
        use && /^Filename:/ {path=$2}
        use && /^SHA256:/ {print path, $2}
    ' > packages
    while read -r path hash; do
        curl -fsSLo headers.deb "$base/$path"
        echo "$hash  headers.deb" | sha256sum -c -
        dpkg-deb -x headers.deb headers
    done < packages

    export CPATH="$build/headers/usr/include${CPATH:+:$CPATH}"
    cd headers/usr/lib/x86_64-linux-gnu
    export PKG_CONFIG_PATH="$PWD/pkgconfig${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}"
    # Relocate pkg-config metadata. Static linking dependencies are unused here.
    sed -i "/^Requires.private:/d;s|^prefix=/usr|prefix=$build/headers/usr|" pkgconfig/*.pc
    for lib in cairo pango-1.0 pangocairo-1.0 glib-2.0 gobject-2.0 harfbuzz fontconfig; do
        target=$(readlink "lib$lib.so")
        test -f "/usr/lib/x86_64-linux-gnu/$target"
        ln -s "/usr/lib/x86_64-linux-gnu/$target" "$target"
    done
    popd >/dev/null
}

if ! pkg-config --exists cairo pangocairo && ! .venv/bin/python -c 'import cairo, manimpango' 2>/dev/null; then
    if [[ $(uname -m) == x86_64 ]] && grep -qs '^VERSION_CODENAME=trixie$' /etc/os-release; then
        local_headers
    fi
fi
uv pip install --python .venv/bin/python -r requirements-manim.txt
uv pip check --python .venv/bin/python
.venv/bin/manim --version
