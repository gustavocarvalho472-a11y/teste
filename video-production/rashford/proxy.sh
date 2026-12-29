#!/bin/bash
# proxy.sh NAME [a b] : 432x244 25 fps proxy (same timestamps) + hard cuts -> build/px/NAME.mp4, build/sc_NAME.json
n=$1; f=assets/real/$n.mp4; o=build/px/$n.mp4
[ -f $o ] || { ffmpeg -v error -y -threads 2 -i $f -an -vf fps=25,scale=432:-2:flags=fast_bilinear -c:v libx264 -preset ultrafast -crf 26 -g 25 build/px/$n.tmp.mp4 && mv build/px/$n.tmp.mp4 $o; }
python3 - $n <<'P'
import subprocess,sys,re,json
n=sys.argv[1]; r=subprocess.run(['ffmpeg','-i',f'build/px/{n}.mp4','-vf','scale=160:-2,scdet=threshold=9,metadata=print:file=-','-an','-f','null','-'],capture_output=True,text=True).stdout
sc=[round(float(t),2) for t,m in re.findall(r'pts_time:([\d.]+)\n(?:lavfi\.scd\.mafd=.*\n)lavfi\.scd\.score=([\d.]+)',r) if float(m)>9]
d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/real/{n}.mp4']))
json.dump(dict(cuts=sc,dur=d),open(f'build/sc_{n}.json','w')); print(n,len(sc),'cuts',flush=True)
P
