"""A ten-second stereo piano sketch above filtered rain and train wheels."""
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

RATE = 48000
OUT = Path("out/studio")


def score():
    t = np.arange(10 * RATE) / RATE
    noise = np.random.default_rng(1988).standard_normal((len(t), 2))
    rain = sosfilt(butter(2, [1800, 9200], fs=RATE, btype="bandpass", output="sos"), noise, axis=0)
    rail = sosfilt(butter(3, 170, fs=RATE, output="sos"), noise, axis=0)
    rhythm = .3 + .7 * np.exp(-22 * (t % .42))
    sound = .026 * rain + rail * (rhythm * np.exp(-.12*(t-1)**2))[:, None]

    def key(start, midi, level, pan, decay=1.3):
        at = round(start*RATE)
        u = t[:len(t)-at]
        x = u * 2*np.pi * 440 * 2 ** ((midi - 69)/12)
        envelope = (1-np.exp(-u*155))*np.exp(-u/decay)
        note = (np.sin(x)+.28*np.sin(2.003*x)+.09*np.sin(3.007*x))*envelope
        sound[at:] += level*note[:, None]*np.array([1-pan, 1+pan])

    for i, chord in enumerate([[38,57,61,66], [35,54,57,62], [31,54,59,62], [33,52,59,61]]):
        for j, pitch in enumerate(chord):
            key(.12 + i*2.4 + .085*j, pitch, .08, (j-1.5)*.15)
    for when, pitch in [(1.2,74),(2.45,73),(3.1,69),(4.15,66),(5.8,81),(6.06,85),(7.5,76),(8.4,74)]:
        key(when, pitch, .095, .12, .82)
    sound *= np.clip(np.minimum(t/.22, (10-t)/1.35), 0, 1)[:, None]
    sf.write(OUT/"score.wav", sound * (.74/np.abs(sound).max()), RATE, subtype="PCM_24")


if __name__ == "__main__":
    score()
