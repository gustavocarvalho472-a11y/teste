import sys, subprocess, numpy as np, sherpa_onnx
M = "/opt/asr/sherpa-onnx-whisper-small"
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f"{M}/small-encoder.int8.onnx", decoder=f"{M}/small-decoder.int8.onnx", tokens=f"{M}/small-tokens.txt", language="en", task="transcribe", num_threads=4)
src = sys.argv[1]; a, b, step, w = map(float, sys.argv[2:6])
t = a
while t < b:
    x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-t", str(w), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"]), dtype=np.float32)
    s = rec.create_stream(); s.accept_waveform(16000, x); rec.decode_stream(s); print(f"[{t:7.1f}] {s.result.text.strip()[:220]}", flush=True); t += step
