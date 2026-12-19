#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
py() { bash studio/python.sh "$@"; }
case "${1:-film}" in
    film|full) ;;
    *) echo 'Use film or full.' >&2; exit 2 ;;
esac

py -m pytest -q -s studio/test_geometry.py studio/test_print.py
py studio/ticket.py
XDG_CONFIG_HOME="$PWD/.cache" blender -b -t 2 --factory-startup --python-exit-code 1 --python studio/prop.py
py -m pytest -q -s studio/test_media.py
bash studio/render.sh
py studio/verify_film.py
if [[ ${1:-film} == full ]]; then
    py -m pytest -q -s studio/test_ai.py studio/test_speech.py
    bash studio/krita/test.sh
    npm --prefix studio/web test
fi
