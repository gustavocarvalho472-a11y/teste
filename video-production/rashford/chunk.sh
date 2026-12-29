#!/bin/bash
# chunk.sh K : renders 400 frames (K*400…) of film.html, encodes them to build/seg/K.mp4 and removes the loose frames (little disk space)
k=$1; n=$(python3 -c "import json;print(round(json.load(open('build/timeline.json'))['END']*25))"); a=$((k*400)); b=$((a+400)); [ $b -gt $n ] && b=$n; [ $a -ge $n ] && exit 0
d=build/fk_$k; rm -rf $d; mkdir -p build/seg
STAGE=film.html node render_stage.js frames $d 25 $a $b > /dev/null && [ $(ls $d | wc -l) -eq $((b-a)) ] && \
ffmpeg -v error -y -framerate 25 -start_number $a -i $d/%05d.jpg -c:v libx264 -preset medium -crf 20 -threads 2 -pix_fmt yuv420p build/seg/tmp_$k.mp4 && mv build/seg/tmp_$k.mp4 build/seg/$(printf %02d $k).mp4 && echo "ok $k" || echo "FAIL $k"
rm -rf $d
