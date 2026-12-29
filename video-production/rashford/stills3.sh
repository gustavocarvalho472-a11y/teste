#!/bin/bash
# stills3.sh FRAC NAME [t0 t1] : one still per shot at FRAC of its length -> build/NAME_N.jpg (30 per sheet)
rm -rf build/st_$2; mkdir -p build/st_$2; python3 - "$@" > build/st_t.txt <<'P'
import json,sys
S=json.load(open('build/timeline.json'))['shots'];f=float(sys.argv[1]); a=float(sys.argv[3]) if len(sys.argv)>3 else 0; b=float(sys.argv[4]) if len(sys.argv)>4 else 1e9
print('\n'.join(str(round(s['a']+max(.05,(s['b']-s['a'])*f),2)) for s in S if s['type']!='raw' and a<=s['a']<b))
P
split -n r/4 build/st_t.txt build/st_part_
for f in build/st_part_a?; do STAGE=film.html node render_stage.js st_$2 $(cat $f) > /dev/null & done; wait; rm build/st_part_*
python3 - $2 <<'P'
import glob,sys
from PIL import Image,ImageDraw
n=sys.argv[1]; fs=sorted(glob.glob(f'build/st_{n}/*.png'),key=lambda f:float(f.split('/t')[-1][:-4]))
for k in range(0,len(fs),30):
    im=Image.new('RGB',(6*400,5*243));d=ImageDraw.Draw(im)
    for i,f in enumerate(fs[k:k+30]):
        p=Image.open(f).convert('RGB').resize((398,224));im.paste(p,((i%6)*400,(i//6)*243+16));d.text(((i%6)*400+4,(i//6)*243+2),f.split('/t')[-1][:-4]+'s',fill='yellow')
    im.save(f'build/{n}_{k//30}.jpg',quality=84)
print(len(fs))
P
