"""Speech stretches of a 16 kHz mono wav: python3 vad.py clip.wav [min_silence_ms] -> lines 'a-b' (seconds).
Silero VAD as shipped inside faster-whisper (ONNX, no torch)."""
import sys, wave
import numpy as np
from faster_whisper.vad import get_speech_timestamps, VadOptions
w = wave.open(sys.argv[1]); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
ms = int(sys.argv[2]) if len(sys.argv) > 2 else 350
for t in get_speech_timestamps(a, VadOptions(min_silence_duration_ms=ms, speech_pad_ms=0, threshold=0.5)):
    print(f"{t['start'] / 16000:.2f}-{t['end'] / 16000:.2f}")
