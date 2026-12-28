S=/tmp/claude-0/s/512832457736/scratchpad; cd $S/motion; L=$1; export VIDEO_LANG=$L
N=$(python3 -c "from cenas import *;print(int(FIM*24))" 2>/dev/null); q=$((N/4+1)); rm -f $S/seg/$L.txt
for i in 0 1 2 3; do b=$(((i+1)*q)); [ $b -gt $N ] && b=$N; python3 render.py $((i*q)) $b $S/seg/$L$i.mp4 2>$S/seg/$L$i.log & echo "file '$S/seg/$L$i.mp4'" >> $S/seg/$L.txt; done; wait
ffmpeg -y -v error -f concat -safe 0 -i $S/seg/$L.txt -i $S/cache/mix_$L.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart $S/out/A1_$L.mp4
echo FIM $L $(ls -la $S/out/A1_$L.mp4)
