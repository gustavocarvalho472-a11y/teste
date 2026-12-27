#!/bin/bash
# stills.sh [i0 i1] -> one still per shot (75% in) + contact sheets build/st_N.jpg
rm -rf build/stills; python3 - "$@" > build/st_t.txt <<'P'
import json,sys
S=json.load(open('build/timeline.json'))['shots'];a=int(sys.argv[1]) if len(sys.argv)>1 else 0;b=int(sys.argv[2]) if len(sys.argv)>2 else len(S)
print('\n'.join(str(round(s['a']+(s['b']-s['a'])*.78,2)) for s in S[a:b]))
P
split -n r/4 build/st_t.txt build/st_part_
for f in build/st_part_a?; do STAGE=stage_full.html node render_stage.js stills $(cat $f) > /dev/null & done; wait; rm build/st_part_*
python3 - <<'P'
import glob
from PIL import Image,ImageDraw
fs=sorted(glob.glob('build/stills/*.png'),key=lambda f:float(f.split('/t')[-1][:-4]))
import os
for o in glob.glob('build/st_*.jpg'): os.remove(o)
for k in range(0,len(fs),20):
    im=Image.new('RGB',(4*560,5*335));d=ImageDraw.Draw(im)
    for i,f in enumerate(fs[k:k+20]):
        p=Image.open(f).convert('RGB').resize((556,313));im.paste(p,((i%4)*560,(i//4)*335+18));d.text(((i%4)*560+4,(i//4)*335+3),f"#{k+i}  {f.split('/t')[-1][:-4]}s",fill='yellow')
    im.save(f'build/st_{k//20}.jpg',quality=80)
print(len(fs))
P
