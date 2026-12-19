#!/usr/bin/env bash
# Use a separate profile, project-specific plugins and the Xvfb virtual display.
set -euo pipefail
root=$(cd "$(dirname "$0")/../.." && pwd)/.cache/krita
mkdir -p "$root"
export PATH="$root/usr/bin:$PATH"
export XDG_CONFIG_HOME="$root/profile/config"
export XDG_DATA_HOME="$root/profile/data"
export XDG_CACHE_HOME="$root/profile/cache"
export XDG_RUNTIME_DIR="$root/profile/runtime"
mkdir -p "$XDG_CONFIG_HOME" "$XDG_DATA_HOME" "$XDG_CACHE_HOME" "$XDG_RUNTIME_DIR"
chmod 700 "$XDG_RUNTIME_DIR"
if [[ ! -x "$root/usr/bin/krita" ]]; then
    exec xvfb-run -a krita "$@"
fi
lib="$root/usr/lib/x86_64-linux-gnu"
export LD_LIBRARY_PATH="$lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export XDG_DATA_DIRS="$root/usr/share:${XDG_DATA_DIRS:-/usr/local/share:/usr/share}"
export QT_PLUGIN_PATH="$lib/qt5/plugins"
exec xvfb-run -a "$root/usr/bin/krita" "$@"
