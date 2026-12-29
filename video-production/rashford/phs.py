"""phs.py out.jpg prefix… : labelled sheet of photos"""
import sys,glob,os
from PIL import Image,ImageDraw
fs=sorted(sum([glob.glob(f'assets/pin/{p}*.jpg') for p in sys.argv[2:]],[])); c=12; im=Image.new('RGB',(c*200,((len(fs)-1)//c+1)*175)); d=ImageDraw.Draw(im)
for i,f in enumerate(fs):
    p=Image.open(f).convert('RGB'); s=p.size; p.thumbnail((198,160)); im.paste(p,((i%c)*200,(i//c)*175+13)); d.text(((i%c)*200+2,(i//c)*175),os.path.basename(f)[:-4]+' %dx%d'%s,fill='yellow')
im.save(sys.argv[1],quality=86); print(len(fs),im.size)
