#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
export MPLCONFIGDIR="$PWD/.cache/mpl"
export LD_LIBRARY_PATH="$PWD/.cache/vision/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
exec vision/.venv/bin/python "$@"
