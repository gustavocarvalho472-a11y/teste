import json,re,collections,sys,os
B=os.environ.get("BUILD","build/v3")
T=json.load(open(f'{B}/timeline.json')); G={g['id']:g for g in json.load(open(f'{B}/gfx.json'))}
use=collections.defaultdict(list)
for s in T['scenes']:
    for x in s['shots']:
        if x['kind']=='photo': use[x['src'].split('/')[-1][:-4]].append(s['id'])
        elif x['kind']=='video': use[f"{x['src'].split('/')[-1]}@{x['ss']}"].append(s['id']+f"({x['frames']/25:.1f}s)")
        else:
            for f in [st[1] for st in x.get('states',[])] or [x['src']]:
                g=G.get(f.split('/')[-1].rsplit('.',1)[0])
                if g:
                    for m in set(re.findall(r'p/([a-z0-9_]+)',json.dumps(g['p']))): use[m].append(s['id']+':'+g['comp'])
vid=collections.defaultdict(list)
for k,v in use.items():
    if '@' in k: vid[k.split('@')[0]].append((float(k.split('@')[1]),v))
bad=0
for k,v in sorted(use.items()):
    if len([x for x in v if not x.startswith("c")])>1: print("REPEAT x%d"%len(v),k,v); bad+=1
for src,l in vid.items():
    l.sort()
    for (a,va),(b,vb) in zip(l,l[1:]):
        if b-a<2.4 and not any(x.startswith('c') for x in va+vb): print("VIDEO overlap",src,a,va,b,vb); bad+=1
print("repeats:",bad)
