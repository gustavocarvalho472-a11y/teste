import json,urllib.request as u,urllib.parse as p,concurrent.futures as c,os,re
O='/tmp/claude-0/s/512832457736/scratchpad/img/'
def g(x,raw=False):
    try:
        r=u.urlopen(u.Request(x,headers={'User-Agent':'Mozilla/5.0 (compatible; art-research/1.0)'}),timeout=30).read()
        return r if raw else json.loads(r)
    except Exception as e: return None if raw else {'err':str(e)[:80]}
Q=['fall rebel angels','fallen angels','deluge','siren','odysseus sirens','hagar','angel','john martin','ethiopian gospel','lamentation','weeping woman','noah ark','ruins landscape','giant','blake','gustave dore','volcano eruption','storm sea','forge blacksmith','jewelry bracelet ancient','satan','babylon']
def cl(q):
    d=g('https://openaccess-api.clevelandart.org/api/artworks/?cc0&has_image=1&limit=9&fields=id,title,creators,creation_date,images,type&q='+p.quote(q)); o=[]
    for a in d.get('data',[]):
        im=a.get('images') or {}; k=im.get('print') or im.get('web')
        if k: o.append(('CMA',a['id'],a['title'],(a.get('creators') or [{}])[0].get('description','') if a.get('creators') else '',a.get('creation_date'),k['url'],im['web']['url']))
    return q,o
def met(q):
    d=g('https://collectionapi.metmuseum.org/public/collection/v1.1/search?hasImages=true&isPublicDomain=true&limit=10&q='+p.quote(q)); o=[]
    for i in (d.get('objectIDs') or [])[:10]:
        a=g(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}')
        if a.get('isPublicDomain') and a.get('primaryImage'): o.append(('MET',i,a['title'],a['artistDisplayName'],a['objectDate'],a['primaryImage'],a['primaryImageSmall']))
    return q,o or [('METERR',str(d)[:150])]
def dl(x):
    n=f'{x[0]}_{x[1]}.jpg'; b=g(x[6].replace(' ','%20'),True)
    if b: open(O+n,'wb').write(b)
allr={}
with c.ThreadPoolExecutor(8) as e:
    for f in(cl,met):
        for q,o in e.map(f,Q):
            for x in o:
                if len(x)>3: allr[f'{x[0]}_{x[1]}']=x
                else: print(q,x)
    list(e.map(dl,allr.values()))
json.dump(allr,open(O+'cat.json','w'),ensure_ascii=False,indent=0)
print(len(allr),len(os.listdir(O)))
