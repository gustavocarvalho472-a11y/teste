import json,io,urllib.request as u,concurrent.futures as c
from PIL import Image,ImageDraw; Image.MAX_IMAGE_PIXELS=None
cm=json.load(open('img/cat.json'))
I='CMA_150353 CMA_156773 MET_435962 MET_12569 MET_374016 CMA_131789 CMA_130334 CMA_136514 MET_753552 MET_195369 CMA_157088 MET_336284 MET_334006 CMA_109558 CMA_143266 MET_256250 CMA_104620 MET_441229 MET_13199 CMA_142294 CMA_124871 CMA_108404 MET_340194 CMA_128160 CMA_94673 CMA_135483 MET_355651 CMA_162557'.split()
print(cm['CMA_150353'])
def f(k):
    try:
        b=u.urlopen(u.Request(cm[k][5].replace(' ','%20'),headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read(); i=Image.open(io.BytesIO(b)).convert('RGB'); i.thumbnail((2800,2800)); i.save(f'hi/{k}.jpg',quality=93); return k,i
    except Exception as e: print(k,e); return k,None
with c.ThreadPoolExecutor(8) as e: O=list(e.map(f,I))
S=Image.new('RGB',(7*280,4*260)); d=ImageDraw.Draw(S)
for n,(k,i) in enumerate(O):
    if i: t=i.copy(); t.thumbnail((276,236)); S.paste(t,(n%7*280,n//7*260+14)); d.text((n%7*280,n//7*260),f'{k} {i.size}')
S.save('sheet4.png')
