S=/tmp/claude-0/s/512832457736/scratchpad; l=$1; cd $S/out
ffmpeg -nostdin -v error -y -i A1_$l.mp4 -vf "hqdn3d=2:2:5:5" -c:v libx264 -preset fast -b:v 2000k -maxrate 4500k -bufsize 7000k -pass 1 -passlogfile $S/seg/p$l -an -f null - && ffmpeg -nostdin -v error -y -i A1_$l.mp4 -vf "hqdn3d=2:2:5:5" -c:v libx264 -preset fast -b:v 2000k -maxrate 4500k -bufsize 7000k -pass 2 -passlogfile $S/seg/p$l -c:a aac -b:a 128k -movflags +faststart A1_${l}_leve.mp4
ls -la A1_${l}_leve.mp4
