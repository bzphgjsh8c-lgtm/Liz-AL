"""Check the completed sweep against both source images, excluding labels."""
import json
from pathlib import Path
import subprocess

import cv2
import numpy as np

root = Path(__file__).resolve().parents[1] / "out" / "vision"
video = root / "vision.mp4"
info = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_streams",
    "-of", "json", video]))["streams"][0]
assert (info["width"], info["height"], info["avg_frame_rate"], info["codec_name"]) == (
    960, 540, "30/1", "h264")
assert float(info["duration"]) == 4
subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-y", "-i", video,
                "-vf", "select=eq(n\\,30)", "-frames:v", "1", root / "preview.png"], check=True)
cap = cv2.VideoCapture(str(video))
count = 0
while True:
    ok, frame = cap.read()
    if not ok:
        break
    if count in (0, 60, 119):
        name = "scan.png" if count == 60 else "base.png"
        expected = cv2.imread(str(root / "assets" / name))
        error = np.mean(cv2.absdiff(expected, frame)[60:-60, 30:-30])
        assert error < 10, (name, count, error)
        print(name, count, "mean absolute pixel error", round(error, 3))
    count += 1
cap.release()
assert count == 120
print("Vision OK: 960x540, 30 fps, 120 frames")
