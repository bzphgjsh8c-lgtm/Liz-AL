#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
out=out/studio
./node_modules/.bin/remotion render studio/LastTrain.jsx LastTrain "$out/picture.mp4" \
    --public-dir="$out/film" --concurrency=1
ffmpeg -loglevel error -y -i "$out/picture.mp4" -i "$out/score.wav" -i "$out/last-train.vi.srt" \
    -map 0:v -map 1:a -map 2:s -c:v copy -c:a aac -b:a 192k -c:s mov_text \
    -metadata:s:s:0 language=vie -disposition:s:0 default -movflags +faststart "$out/last-train.mp4"
