#!/bin/bash
# stills2.sh FRAC [types] [first last] : one still per shot at FRAC of its length -> build/sx_N.jpg (24 per sheet)
rm -rf build/stills build/sx_*.jpg; python3 - "$@" > build/st_t.txt <<'P'
import json,sys
S=json.load(open('build/timeline.json'))['shots'];f=float(sys.argv[1]);ty=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='all' else None
print('\n'.join(str(round(s['a']+max(.05,(s['b']-s['a'])*f),2)) for s in S if not ty or s['type'] in ty))
P
split -n r/4 build/st_t.txt build/st_part_
for f in build/st_part_a?; do STAGE=stage_full.html node render_stage.js stills $(cat $f) > /dev/null & done; wait; rm build/st_part_*
python3 - <<'P'
import glob
from PIL import Image,ImageDraw
fs=sorted(glob.glob('build/stills/*.png'),key=lambda f:float(f.split('/t')[-1][:-4]))
for k in range(0,len(fs),36):
    im=Image.new('RGB',(6*400,6*243));d=ImageDraw.Draw(im)
    for i,f in enumerate(fs[k:k+36]):
        p=Image.open(f).convert('RGB').resize((398,224));im.paste(p,((i%6)*400,(i//6)*243+16));d.text(((i%6)*400+4,(i//6)*243+2),f.split('/t')[-1][:-4]+'s',fill='yellow')
    im.save(f'build/sx_{k//36}.jpg',quality=82)
print(len(fs))
P
