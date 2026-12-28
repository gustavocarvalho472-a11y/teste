S=/tmp/claude-0/s/512832457736/scratchpad; L=$1; cd $S/motion; export VIDEO_LANG=$L; N=$(python3 -c "import json;print(round(json.load(open('$S/voz/curto/${L}_ok.json'))['T']*30))"); q=$((N/2+1)); rm -f $S/seg2/c$L.txt
for i in 0 1; do python3 curto.py $((i*q)) $(((i+1)*q)) $S/seg2/c$L$i.mp4 2>$S/seg2/c$L$i.log & echo "file '$S/seg2/c$L$i.mp4'" >> $S/seg2/c$L.txt; done; wait
G=$(ffmpeg -nostdin -hide_banner -stream_loop 2 -i $S/cache/curto_$L.wav -af ebur128 -f null - 2>&1 | grep -E "^ +I:" | tail -1 | awk '{print -14-$2}')
ffmpeg -nostdin -y -v error -f concat -safe 0 -i $S/seg2/c$L.txt -i $S/cache/curto_$L.wav -map 0:v -map 1:a -vf hqdn3d=1:1:4:4 -c:v libx264 -preset medium -b:v 5600k -maxrate 11M -bufsize 14M -pix_fmt yuv420p -af "volume=${G}dB,alimiter=limit=0.84:level=false" -ar 48000 -c:a aac -b:a 192k -movflags +faststart $S/out/short_$L.mp4
echo PRONTO $L ganho $G $(ls -la $S/out/short_$L.mp4)
