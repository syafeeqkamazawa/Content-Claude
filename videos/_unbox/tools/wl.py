"""Word list for a clip: python3 wl.py clip.wav "initial prompt" [model] > wl.txt
One line per whisper segment: word[start-end] ... (seconds). faster-whisper, Malay, int8 on CPU."""
import sys, wave
import numpy as np
from faster_whisper import WhisperModel
wav, prompt = sys.argv[1], sys.argv[2]
model = WhisperModel(sys.argv[3] if len(sys.argv) > 3 else "large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
w = wave.open(wav); audio = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768   # 16 kHz mono
segs, _ = model.transcribe(audio, language="ms", initial_prompt=prompt, word_timestamps=True, vad_filter=True,
                           vad_parameters={"min_silence_duration_ms": 400}, beam_size=5, condition_on_previous_text=False)
for s in segs:
    ws = [f"{w.word.strip()}[{w.start:.2f}-{w.end:.2f}]" for w in (s.words or []) if w.word.strip()]
    if ws:
        print(" ".join(ws), flush=True)
