#!/usr/bin/env bash
# Montagem final: emenda do trecho refeito, áudio normalizado, versões HQ (repo), preview (<30 MB) e Short.
# uso: bash finalize.sh [etapa...]   etapas: concat seg audio hq preview short   (padrão: todas)
set -euo pipefail
cd "$(dirname "$0")"
G=/root/g6
OUT=postar
RAW=$G/out/genesis6_raw.mp4
STEPS="${*:-concat seg seg2 audio hq preview short}"
has() { [[ " $STEPS " == *" $1 "* ]]; }

if has concat; then
  # a parte 0 foi refeita à parte (um processo morreu por falta de memória no primeiro render)
  printf "file '%s'\n" $G/out/p0.mp4 $G/out/keep/genesis6_raw.mp4.part1.mp4 $G/out/keep/genesis6_raw.mp4.part2.mp4 \
    $G/out/keep/genesis6_raw.mp4.part3.mp4 > $G/out/concat.txt
  ffmpeg -v error -y -f concat -safe 0 -i $G/out/concat.txt -c copy $RAW
  echo "concat OK"
fi

if has seg; then
  # quadro 99 ("FAKE") trocou de imagem depois do render: refaz 589–601 s e emenda por número de quadro
  python3 render.py video $G/out/seg.mp4 --range 589:601 --workers 2 2>&1 | grep -v -E "Broken pipe|Error muxing" | tail -1
  ffmpeg -v error -y -i $RAW -i $G/out/seg.mp4 -filter_complex \
    "[0:v]split=2[x][y];[x]trim=end_frame=17670,setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];\
[y]trim=start_frame=18030,setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3:v=1:a=0[v]" \
    -map "[v]" -c:v libx264 -preset fast -crf 16 -pix_fmt yuv420p $G/out/genesis6_master.mp4
  echo "seg OK"
fi

if has seg2; then
  # títulos dos capítulos II e VI não se sobrepõem mais ao versículo seguinte: refaz 144–151 s e 645–652 s
  python3 render.py video $G/out/segA.mp4 --range 144:151 --workers 2 2>&1 | grep -v -E "Broken pipe|Error muxing" | tail -1
  python3 render.py video $G/out/segB.mp4 --range 645:652 --workers 2 2>&1 | grep -v -E "Broken pipe|Error muxing" | tail -1
  ffmpeg -v error -y -i $G/out/genesis6_master.mp4 -i $G/out/segA.mp4 -i $G/out/segB.mp4 -filter_complex \
    "[0:v]split=3[x][y][z];[x]trim=end_frame=4320,setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];\
[y]trim=start_frame=4530:end_frame=19350,setpts=PTS-STARTPTS[c];[2:v]setpts=PTS-STARTPTS[d];\
[z]trim=start_frame=19560,setpts=PTS-STARTPTS[e];[a][b][c][d][e]concat=n=5:v=1:a=0[v]" \
    -map "[v]" -c:v libx264 -preset ultrafast -crf 13 -pix_fmt yuv420p $G/out/genesis6_master2.mp4
  echo "seg2 OK"
fi

if has audio; then
  # loudness alvo -15 LUFS (duas passadas)
  J=$(ffmpeg -hide_banner -nostats -i $G/mix.wav -af loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
  mi=$(echo "$J" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['input_i'],d['input_tp'],d['input_lra'],d['input_thresh'],d['target_offset'])")
  read -r ii itp ilra ith off <<<"$mi"
  ffmpeg -v error -y -i $G/mix.wav -af "loudnorm=I=-15:TP=-1.5:LRA=11:measured_I=$ii:measured_TP=$itp:measured_LRA=$ilra:measured_thresh=$ith:offset=$off:linear=true" \
    -ar 48000 $G/mix_norm.wav
  echo "audio OK ($ii LUFS -> -15)"
fi

if has hq; then
  # 1080p HEVC 2 passadas, ~99 MB (abaixo do limite de 100 MB do GitHub, sem LFS)
  DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $G/out/genesis6_master2.mp4)
  VB=$(python3 -c "print(int(93*8*1024*1024/$DUR/1000 - 112))")
  P="-c:v libx265 -preset fast -b:v ${VB}k -pix_fmt yuv420p -tag:v hvc1"
  (cd $G/out && ffmpeg -v error -y -i genesis6_master2.mp4 $P -x265-params pass=1:log-level=error -an -f mp4 /dev/null)
  (cd $G/out && ffmpeg -v error -y -i genesis6_master2.mp4 -i $G/mix_norm.wav $P -x265-params pass=2:log-level=error \
     -c:a aac -b:a 112k -ar 48000 -shortest -movflags +faststart $OLDPWD/$OUT/genesis6_en_1080p.mp4)
  ls -la $OUT/genesis6_en_1080p.mp4
fi

if has preview; then
  # 540p H.264 para assistir no app (<30 MB)
  DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $G/out/genesis6_master2.mp4)
  VB=$(python3 -c "print(int(26.5*8*1024*1024/$DUR/1000 - 48))")
  (cd $G/out && ffmpeg -v error -y -i genesis6_master2.mp4 -vf scale=960:540 -c:v libx264 -preset slow -b:v ${VB}k -pass 1 -an -f mp4 /dev/null)
  (cd $G/out && ffmpeg -v error -y -i genesis6_master2.mp4 -i $G/mix_norm.wav -vf scale=960:540 -c:v libx264 -preset slow -b:v ${VB}k -pass 2 \
     -c:a aac -b:a 48k -ac 1 -shortest -movflags +faststart $G/out/genesis6_en_preview.mp4)
  ls -la $G/out/genesis6_en_preview.mp4
fi

if has short; then
  T1=56.3
  python3 render.py video $G/out/short_raw.mp4 --short 0:$T1 --workers 4 2>&1 | grep -v -E "Broken pipe|Error muxing" | tail -1
  ffmpeg -v error -y -i $G/out/short_raw.mp4 -ss 0 -t $T1 -i $G/mix_norm.wav \
    -vf "fade=t=out:st=$(python3 -c "print($T1-0.6)"):d=0.6" -af "afade=t=out:st=$(python3 -c "print($T1-1.0)"):d=1.0" \
    -c:v libx264 -preset slow -crf 22 -maxrate 4000k -bufsize 8000k -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart $OUT/genesis6_en_short.mp4
  ls -la $OUT/genesis6_en_short.mp4
fi
echo FIM
