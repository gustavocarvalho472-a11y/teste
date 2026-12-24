#!/bin/bash
# st_some.sh i... : stills (15 % and 92 % of the shot) of a few shots -> build/some.jpg
rm -rf build/some; python3 - "$@" > build/some_t.txt <<'P'
import json,sys
S=json.load(open('build/timeline.json'))['shots']
for i in map(int,sys.argv[1:]):
    s=S[i]; print(round(s['a']+(s['b']-s['a'])*.2,2)); print(round(s['a']+(s['b']-s['a'])*.93,2))
P
split -n r/4 build/some_t.txt build/some_p_
for f in build/some_p_a?; do STAGE=stage_full.html node render_stage.js some $(cat $f) > /dev/null & done; wait; rm build/some_p_*
python3 - "$@" <<'P'
import glob,sys
from PIL import Image,ImageDraw
fs=sorted(glob.glob('build/some/*.png'),key=lambda f:float(f.split('/t')[-1][:-4])); I=[i for i in sorted(map(int,sys.argv[1:])) for _ in '12']
c=6; im=Image.new('RGB',(c*400,-(-len(fs)//c)*242));d=ImageDraw.Draw(im)
for i,f in enumerate(fs):
    p=Image.open(f).convert('RGB').resize((396,223));im.paste(p,((i%c)*400,(i//c)*242+16));d.text(((i%c)*400+4,(i//c)*242+2),f"#{I[i]} {f.split('/t')[-1][:-4]}",fill='yellow')
im.save('build/some.jpg',quality=84);print(len(fs),im.size)
P
