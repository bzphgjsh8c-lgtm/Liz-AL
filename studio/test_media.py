import subprocess

import librosa
import numpy as np
import PyOpenColorIO as ocio
import pysubs2
import soundfile as sf
from fastapi import FastAPI, Query
from fastapi.testclient import TestClient
from moviepy import VideoFileClip
from PIL import Image
from scenedetect import ContentDetector, detect

from score import score, OUT, RATE


def test_audio():
    score()
    samples, rate = sf.read(OUT / "score.wav")
    assert samples.shape == (10*RATE, 2) and rate == RATE
    assert .73 < np.abs(samples).max() < .75
    rms = librosa.feature.rms(y=samples.mean(axis=1))[0]
    assert rms[0] < rms.max()/2 and rms[-1] < rms.max()/2
    print("Stereo score", rate, "Hz, peak RMS", rms.max())


def test_caption_export():
    lines = [(350, 2600, "Mình vẫn giữ chiếc vé ấy."),
             (3480, 5660, "Cậu còn nhớ chuyến tàu cuối không?")]
    subs = pysubs2.SSAFile()
    for start, end, text in lines:
        subs.append(pysubs2.SSAEvent(start=start, end=end, text=text))
    srt = OUT / "last-train.vi.srt"
    subs.save(str(srt), encoding="utf-8")
    srt.write_text(srt.read_text(encoding="utf-8").rstrip() + "\n", encoding="utf-8")
    loaded = pysubs2.load(str(srt), encoding="utf-8")
    assert [(s.start, s.end, s.text) for s in loaded] == lines


def test_grade():
    # Small display-referred creative trim, not an HDR conversion.
    source = OUT / "film/ticket.png"
    pixels = np.asarray(Image.open(source).convert("RGB"), dtype=np.float32) / 255
    transform = ocio.CDLTransform(slope=[1.015, .974, .98], offset=[0, .005, .014],
                                  power=[1.09, 1.06, 1.03], sat=.89)
    cpu = ocio.Config.CreateRaw().getProcessor(transform).getDefaultCPUProcessor()
    result = pixels.copy()
    cpu.applyRGB(result)
    assert np.isfinite(result).all() and np.mean(np.abs(result-pixels)) > .005
    Image.fromarray(np.clip(result*255, 0, 255).astype("uint8")).save(source.with_name("grade.png"))


def test_cuts(tmp_path):
    # Known hard cut for a reproducible detector test independent of the film.
    target = tmp_path / "cut.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i",
                    "color=navy:s=320x180:r=24:d=1", "-f", "lavfi", "-i",
                    "color=orange:s=320x180:r=24:d=1", "-filter_complex",
                    "concat=n=2:v=1:a=0", "-threads", "1", str(target)], check=True)
    scenes = detect(str(target), ContentDetector(threshold=22))
    assert [round(s[0].seconds*24) for s in scenes] == [0, 24]
    with VideoFileClip(str(target), audio=False) as clip:
        excerpt = clip.subclipped(.5, 1.5).resized(width=160)
        assert excerpt.duration == 1 and excerpt.get_frame(.25).shape == (90, 160, 3)
        assert excerpt.get_frame(.75)[0, 0, 0] > 200 > excerpt.get_frame(.25)[0, 0, 0]


app = FastAPI()


@app.get("/timing")
def timing(seconds: int = Query(gt=0, le=3600), fps: int = Query(gt=0, le=120)):
    return {"frames": seconds * fps}


def test_timing_api():
    with TestClient(app) as client:
        assert client.get("/timing?seconds=10&fps=24").json() == {"frames": 240}
        assert client.get("/timing?seconds=10&fps=0").status_code == 422
