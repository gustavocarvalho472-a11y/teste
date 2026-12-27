#!/bin/bash
# opencheck.sh A B STEP OUT : frames of the stage every STEP seconds between A and B
rm -rf build/stills; python3 -c "
import sys; a,b,s=map(float,sys.argv[1:4]); t=a
while t<b: print(round(t,2)); t+=s" $1 $2 $3 > build/st_t.txt; split -n r/4 build/st_t.txt build/st_part_
for f in build/st_part_a?; do STAGE=stage_full.html node render_stage.js stills $(cat $f) > /dev/null & done; wait; rm build/st_part_*
python3 - $4 <<'P'
import glob,sys
from PIL import Image,ImageDraw
fs=sorted(glob.glob('build/stills/*.png'),key=lambda f:float(f.split('/t')[-1][:-4])); c=8; I=Image.new('RGB',(c*320,(len(fs)+c-1)//c*194)); d=ImageDraw.Draw(I)
for i,f in enumerate(fs): I.paste(Image.open(f).convert('RGB').resize((318,179)),(i%c*320,i//c*194+14)); d.text((i%c*320+3,i//c*194+1),f.split('/t')[-1][:-4],fill='yellow')
I.save(sys.argv[1],quality=86); print(len(fs))
P
