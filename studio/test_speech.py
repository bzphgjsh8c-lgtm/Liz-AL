"""Real speech front ends, no transcription or voice generation."""
import numpy as np
import whisper
from piper_tts.phonemize_espeak import EspeakPhonemizer


def test_phonemes():
    sentence = "Chuyến tàu cuối sắp rời ga."
    phones = EspeakPhonemizer().phonemize("vi", sentence)
    assert phones and len(phones[0]) > 10
    assert "".join(phones[0]) != sentence
    print("Piper VI:", "".join(phones[0]))


def test_whisper_features():
    t = np.arange(16000) / 16000
    chime = (.4 * np.exp(-4*t) * np.sin(2*np.pi*660*t)).astype("float32")
    mel = whisper.log_mel_spectrogram(chime)
    assert mel.shape == (80, 100) and mel.isfinite().all()
    assert mel[:, :20].max() > mel[:, -20:].max()
    tok = whisper.tokenizer.get_tokenizer(multilingual=True, language="vi")
    title = "Chuyến tàu cuối · 막차"
    assert tok.decode(tok.encode(title)) == title
