S=/tmp/claude-0/s/512832457736/scratchpad; cd $S/motion; mkdir -p $S/seg2
for L in en pt; do export VIDEO_LANG=$L
read N0 N <<< $(python3 -c "from base2 import *;print(int(INI[14]*24)-2,int(FIM*24))" 2>/dev/null)
ffmpeg -nostdin -y -v error -i $S/out/A1_$L.mp4 -an -frames:v $N0 -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p $S/seg2/$L-00.mp4
K=16; q=$(((N-N0)/K+1)); echo "file '$S/seg2/$L-00.mp4'" > $S/seg2/$L.txt
for i in $(seq 1 $K); do a=$((N0+(i-1)*q)); b=$((a+q)); [ $b -gt $N ] && b=$N; n=$(printf %02d $i); echo "file '$S/seg2/$L-$n.mp4'" >> $S/seg2/$L.txt; echo "$a $b $S/seg2/$L-$n.mp4"; done | xargs -P4 -L1 sh -c 'python3 render2.py $0 $1 $2 2>$2.log && echo ok $2'
ffmpeg -nostdin -y -v error -f concat -safe 0 -i $S/seg2/$L.txt -c copy $S/seg2/mudo_$L.mp4; echo FIM $L $N; done
