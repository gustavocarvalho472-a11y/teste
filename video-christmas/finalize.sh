#!/usr/bin/env bash
# Montagem final: áudio normalizado, versão HQ (repo, <100 MB), preview (<30 MB) e Short.
# uso: bash finalize.sh [etapa...]   etapas: audio hq preview short   (padrão: todas)
set -euo pipefail
cd "$(dirname "$0")"
G=/root/xm
OUT=postar
RAW=$G/out/christmas_raw.mp4
STEPS="${*:-audio hq preview short}"
T0=${T0:-0}; T1=${T1:-56}
has() { [[ " $STEPS " == *" $1 "* ]]; }

if has audio; then
  # loudness alvo -15 LUFS (duas passadas)
  J=$(ffmpeg -hide_banner -nostats -i $G/mix.wav -af loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
  mi=$(echo "$J" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['input_i'],d['input_tp'],d['input_lra'],d['input_thresh'],d['target_offset'])")
  read -r ii itp ilra ith off <<<"$mi"
  ffmpeg -v error -y -i $G/mix.wav -af "loudnorm=I=-15:TP=-1.5:LRA=11:measured_I=$ii:measured_TP=$itp:measured_LRA=$ilra:measured_thresh=$ith:offset=$off:linear=true" \
    -ar 48000 $G/mix_norm.wav
  # pico real abaixo de -1,5 dB (o AAC sobe um pouco): limita em 192 kHz
  ffmpeg -v error -y -i $G/mix_norm.wav -af "aresample=192000,alimiter=limit=0.80:attack=3:release=60:level=disabled,aresample=48000" -c:a pcm_s16le $G/mix_lim.wav && mv $G/mix_lim.wav $G/mix_norm.wav
  echo "audio OK ($ii LUFS -> -15)"
fi

if has hq; then
  # 1080p HEVC 2 passadas, ~99 MB (abaixo do limite de 100 MB do GitHub, sem LFS)
  DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $RAW)
  VB=$(python3 -c "print(int(93*8*1024*1024/$DUR/1000 - 112))")
  P="-c:v libx265 -preset fast -b:v ${VB}k -pix_fmt yuv420p -tag:v hvc1"
  (cd $G/out && ffmpeg -v error -y -i christmas_raw.mp4 $P -x265-params pass=1:log-level=error -an -f mp4 /dev/null)
  (cd $G/out && ffmpeg -v error -y -i christmas_raw.mp4 -i $G/mix_norm.wav $P -x265-params pass=2:log-level=error \
     -c:a aac -b:a 112k -ar 48000 -shortest -movflags +faststart $OLDPWD/$OUT/christmas_en_1080p.mp4)
  ls -la $OUT/christmas_en_1080p.mp4
fi

if has preview; then
  # 540p H.264 para assistir no app (<30 MB)
  DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $RAW)
  VB=$(python3 -c "print(int(26.5*8*1024*1024/$DUR/1000 - 48))")
  (cd $G/out && ffmpeg -v error -y -i christmas_raw.mp4 -vf scale=960:540 -c:v libx264 -preset slow -b:v ${VB}k -pass 1 -an -f mp4 /dev/null)
  (cd $G/out && ffmpeg -v error -y -i christmas_raw.mp4 -i $G/mix_norm.wav -vf scale=960:540 -c:v libx264 -preset slow -b:v ${VB}k -pass 2 \
     -c:a aac -b:a 48k -ac 1 -shortest -movflags +faststart $G/out/christmas_en_preview.mp4)
  ls -la $G/out/christmas_en_preview.mp4
fi

if has short; then
  # Short 9:16 = trecho T0:T1 do vídeo (padrão 0:56), refeito em vertical
  D=$(python3 -c "print(round($T1-$T0,3))")
  python3 render.py video $G/out/short_raw.mp4 --short $T0:$T1 --workers 4 2>&1 | grep -v -E "Broken pipe|Error muxing" | tail -1
  ffmpeg -v error -y -i $G/out/short_raw.mp4 -ss $T0 -t $D -i $G/mix_norm.wav \
    -vf "fade=t=out:st=$(python3 -c "print($D-0.6)"):d=0.6" -af "afade=t=out:st=$(python3 -c "print($D-1.0)"):d=1.0" \
    -c:v libx264 -preset slow -crf 22 -maxrate 4000k -bufsize 8000k -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart $OUT/christmas_en_short.mp4
  ls -la $OUT/christmas_en_short.mp4
fi
echo FIM
