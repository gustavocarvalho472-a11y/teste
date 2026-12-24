#!/usr/bin/env bash
# Montagem final: áudio normalizado, versão HQ em AV1 (repo, <100 MB), prévia em duas partes (<30 MB cada) e Short.
# uso: bash finalize.sh [etapa...]   etapas: audio hq preview short   (padrão: audio hq preview)
set -euo pipefail
cd "$(dirname "$0")"
G=/root/xm
OUT=postar
RAW=$G/out/christmas_raw.mp4
STEPS="${*:-audio hq preview}"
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
  # 1080p AV1 10 bits, abaixo de 100 MB (limite do GitHub sem LFS): um arquivo por bloco de 30 s, dois por vez, depois junta.
  # hierarchical-levels=3 evita o quadriculado quando os cartões de versículo aparecem. CRF maior = arquivo menor. Só refaz os blocos que mudaram (apague $G/av1 para refazer todos).
  CRF=${CRF:-55}; mkdir -p $G/av1
  export G CRF
  ls $RAW.part*.mp4 | sed 's/.*part\([0-9]*\).mp4/\1/' | xargs -P 2 -I{} bash -c '
    o=$G/av1/{}.$CRF.mp4; i=$G/out/christmas_raw.mp4.part{}.mp4
    [ $o -nt $i ] && exit 0
    ffmpeg -v error -y -i $i -pix_fmt yuv420p10le -c:v libsvtav1 -preset ${AVP:-7} -crf $CRF -g 300 -svtav1-params tune=0:lp=2:hierarchical-levels=3 -an $o.tmp.mp4 2>/dev/null && mv $o.tmp.mp4 $o'
  ls $G/av1/*.$CRF.mp4 | sed "s/.*/file '&'/" > $G/av1/lista.txt
  ffmpeg -v error -y -f concat -safe 0 -i $G/av1/lista.txt -i $G/mix_norm.wav -map 0:v -map 1:a -c:v copy \
    -c:a aac -b:a 96k -ar 48000 -movflags +faststart $OUT/christmas_en_1080p.mp4
  ls -la $OUT/christmas_en_1080p.mp4
fi

if has preview; then
  # 540p H.264 para assistir no app, em duas partes (<30 MB cada), divididas no começo do capítulo da ceia
  CUT=${CUT:-955}
  part() {   # nome início duração
    local vb; vb=$(python3 -c "print(int(27*8*1024*1024/$3/1000 - 50))")
    local a="-ss $2 -t $3 -i $RAW" v="-vf scale=960:540 -c:v libx264 -preset medium -b:v ${vb}k -threads 2 -passlogfile $G/out/p$1"
    ffmpeg -v error -y $a $v -pass 1 -an -f mp4 /dev/null
    ffmpeg -v error -y $a -ss $2 -t $3 -i $G/mix_norm.wav -map 0:v -map 1:a $v -pass 2 -c:a aac -b:a 48k -ac 1 \
      -movflags +faststart $G/out/christmas_en_preview_$1.mp4
  }
  DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $RAW)
  part 1 0 $CUT & part 2 $CUT $(python3 -c "print($DUR-$CUT)") & wait
  ls -la $G/out/christmas_en_preview_*.mp4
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
