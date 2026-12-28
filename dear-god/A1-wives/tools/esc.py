import json,urllib.request as u,urllib.parse as p,concurrent.futures as c,io
from PIL import Image,ImageDraw
O='/tmp/claude-0/s/512832457736/scratchpad/esc/'
def g(x,raw=0):
    for _ in range(2):
        try:
            r=u.urlopen(u.Request(x,headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read(); return r if raw else json.loads(r)
        except Exception: pass
    return None if raw else {}
Q=['marble head of a veiled woman','Palmyra funerary relief woman','marble statue of a draped woman','marble head of a woman Roman','marble grave stele woman','marble angel sculpture','head of an angel sculpture','marble statue of a bearded man head','colossal marble head','terracotta siren','mourning woman sculpture','marble hand fragment']
def met(q):
    d=g('https://collectionapi.metmuseum.org/public/collection/v1.1/search?hasImages=true&isPublicDomain=true&limit=9&q='+p.quote(q)); o=[]
    for i in (d.get('objectIDs') or [])[:9]:
        a=g(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}')
        if a.get('isPublicDomain') and a.get('primaryImage'): o.append((f'MET_{i}',a['title'],a['objectDate'],a['primaryImage'],a['primaryImageSmall']))
    return o
cat={}
with c.ThreadPoolExecutor(8) as e:
    for o in e.map(met,Q):
        for x in o: cat[x[0]]=x
    B=list(e.map(lambda x:(x,g(x[4].replace(' ','%20'),1)),cat.values()))
json.dump(cat,open(O+'cat.json','w'))
W=Image.new('RGB',(2000,2000),'#222'); d=ImageDraw.Draw(W)
for n,(x,b) in enumerate(B[:80]):
    if not b: continue
    im=Image.open(io.BytesIO(b)).convert('RGB'); im.thumbnail((196,206)); X,Y=n%10*200,n//10*245; W.paste(im,(X,Y)); d.text((X,Y+208),x[0],fill='#fd0'); d.text((X,Y+222),x[1][:32],fill='white')
W.save(O+'sheet.png'); print(len(B))
