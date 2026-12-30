#!/usr/bin/env bash
# prepara a máquina (idempotente): dependências, vozes Kokoro (~350 MB) e o modelo de recorte. Leva 1 a 3 min na primeira vez.
set -euo pipefail
command -v ffmpeg >/dev/null || { command -v apt-get >/dev/null && (apt-get install -y -qq ffmpeg >/dev/null 2>&1 || (apt-get update -qq && apt-get install -y -qq ffmpeg >/dev/null)); }
python3 -c "import skia, numpy, scipy, PIL, soundfile, kokoro_onnx, faster_whisper, rembg, onnxruntime, uharfbuzz" 2>/dev/null || pip install -q skia-python numpy scipy pillow soundfile kokoro-onnx faster-whisper rembg onnxruntime uharfbuzz
M="${KOKORO_DIR:-$HOME/tts}"; mkdir -p "$M"; U=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s "$M/$f" ] || { curl -sSfL -o "$M/$f.tmp" "$U/$f" && mv "$M/$f.tmp" "$M/$f"; } & done; wait
python3 - <<'P' &
from rembg import new_session; new_session('isnet-general-use', providers=['CPUExecutionProvider'])
P
python3 - <<'P' &
from faster_whisper import WhisperModel; WhisperModel('small', compute_type='int8')
P
wait
python3 -c "import skia, kokoro_onnx, faster_whisper, rembg; print('PRONTO')"; ls "$M" | tr '\n' ' '; echo "· $(nproc) núcleos"
