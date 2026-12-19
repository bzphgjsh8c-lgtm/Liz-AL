#!/usr/bin/env bash
# Launch Studio in isolation from the Manim and Vision environments.
set -eu
cd "$(dirname "$0")/.."
export HF_HUB_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 HF_HOME="$PWD/.cache/studio/hf"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export NUMBA_CACHE_DIR="$PWD/.cache/studio/numba"
export XDG_CACHE_HOME="$PWD/.cache/studio" XDG_CONFIG_HOME="$PWD/.cache/studio"
export MPLCONFIGDIR="$XDG_CACHE_HOME/mpl" IMAGEIO_FFMPEG_EXE="$(command -v ffmpeg)"
export PYTHONDONTWRITEBYTECODE=1
mkdir -p out/studio "$MPLCONFIGDIR"
exec studio/.venv/bin/python "$@"
