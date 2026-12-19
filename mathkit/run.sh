#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export MPLBACKEND=Agg MPLCONFIGDIR="$PWD/../.cache/math-mpl"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
unset PYTHONPATH PYTHONHOME UV_PROJECT_ENVIRONMENT VIRTUAL_ENV
case "${1:-}" in
  setup)
    export UV_SYSTEM_CERTS=true
    uv sync --locked --no-build
    uv pip check --python .venv/bin/python
    exit ;;
esac
if [[ ! -x .venv/bin/python ]]; then
    echo 'Chạy npm run math:setup trước.' >&2; exit 1
fi
mkdir -p "$MPLCONFIGDIR"
exec .venv/bin/python "$@"
