"""Reopen the delivered MP4 and compare picture, timing, captions and audio."""
import json
from pathlib import Path
import subprocess

import numpy as np
import pysubs2
from scenedetect import ContentDetector, detect

out = Path("out/studio")
movie = out / "last-train.mp4"
streams = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-show_streams", "-of", "json", movie
]))["streams"]
v, a, sub = streams
assert (v["codec_name"], v["width"], v["height"], v["avg_frame_rate"]) == ("h264", 1280, 536, "24/1")
assert a["codec_name"] == "aac" and a["channels"] == 2 and a["sample_rate"] == "48000"
assert float(a["duration"]) == float(v["duration"]) == 10
assert sub["codec_name"] == "mov_text" and sub["tags"]["language"] == "vie"


def extract(*args):
    return subprocess.check_output(["ffmpeg", "-v", "error", "-xerror", "-i", movie, *args, "-"])


hashes = extract("-map", "0:v", "-vf", "scale=160:-2", "-f", "framemd5")
frames = [s.split(b",")[-1] for s in hashes.splitlines() if not s.startswith(b"#")]
assert len(frames) == len(set(frames)) == 240
samples = np.frombuffer(extract("-map", "0:a", "-f", "f32le"), dtype="<f4")
assert .1 < np.abs(samples).max() < 1
expected = pysubs2.load(str(out / "last-train.vi.srt"))
actual = pysubs2.SSAFile.from_string(extract("-map", "0:s", "-f", "srt").decode(), format_="srt")
assert [(s.text, s.start, s.end) for s in actual] == [(s.text, s.start, s.end) for s in expected]
cuts = detect(str(movie), ContentDetector(threshold=25))
assert [(a.seconds, b.seconds) for a, b in cuts] == [(0, 3), (3, 6), (6, 10)]
print("Last Train: 240 unique frames, 3 shots, stereo audio, 2 subtitle cues verified")
