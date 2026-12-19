#!/usr/bin/env bash
# Round-trip the sample Blender render through Krita's native archive format.
set -euo pipefail
cd "$(dirname "$0")/../.."
mkdir -p out/studio
source_png=$PWD/out/blender.png
if [[ ! -s $source_png ]]; then
    echo 'Run npm run blender first.' >&2
    exit 1
fi
work=$(mktemp -d "$PWD/out/studio/krita.XXXXXXXX")
run() {
    timeout --kill-after=5s 60s bash studio/krita/cli.sh "$@"
}
run --version
run "$source_png" --export --export-filename "$work/layers.kra"
run "$work/layers.kra" --export --export-filename "$work/preview.png"
python3 - "$source_png" "$work" <<'PY'
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree

source, work = map(Path, sys.argv[1:])
with ZipFile(work / 'layers.kra') as z:
    assert z.testzip() is None
    assert z.read('mimetype') == b'application/x-krita'
    xml = ElementTree.fromstring(z.read('maindoc.xml'))
    assert xml.find('.//{*}layer') is not None

def rgb(path):
    data = subprocess.check_output([
        'ffmpeg', '-v', 'error', '-i', path, '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'])
    assert data
    return data

assert rgb(source) == rgb(work / 'preview.png'), 'Unexpected RGB change'
print('Krita OK: Blender PNG → KRA → PNG, RGB identical')
PY
mv "$work/layers.kra" out/studio/krita.kra
mv "$work/preview.png" out/studio/krita.png
rmdir "$work"
