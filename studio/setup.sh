#!/usr/bin/env bash
# Keep heavyweight packages opt-in. Reuse the CPU wheel from Vision via uv.
set -euo pipefail
cd "$(dirname "$0")/.."
export UV_SYSTEM_CERTS=true NEXT_TELEMETRY_DISABLED=1
extras=(--extra media --extra geometry)
case "${1:-film}" in
    film) ;;
    full) extras=(--all-extras) ;;
    *) echo 'Use film or full.' >&2; exit 2 ;;
esac
if [[ "$(uname -s)-$(uname -m)" != Linux-x86_64 ]]; then
    echo 'Studio is locked for Linux x86_64.' >&2
    exit 1
fi
for tool in ffmpeg ffprobe blender pandoc xelatex pdftotext inkscape fc-match uv; do
    command -v "$tool" >/dev/null || { echo "Missing $tool. See studio/README.md." >&2; exit 1; }
done
# A smaller install must not uninstall extras the user already enabled.
uv sync --project studio --locked --inexact "${extras[@]}"
uv pip check --python studio/.venv/bin/python
if [[ ${1:-film} == full ]]; then
    bash studio/krita/setup.sh
    npm --prefix studio/web ci --no-audit --no-fund
fi
