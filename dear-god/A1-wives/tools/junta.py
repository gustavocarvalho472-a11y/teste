import json
for l in('en','pt'):
    j=json.load(open(f'voz/{l}/words.json')); j={k:v for k,v in j.items() if int(k)<15}
    for a in (15,45): j.update(json.load(open(f'voz/{l}2/w{a}.json')))
    json.dump(j,open(f'voz/{l}/words.json','w'),ensure_ascii=False); print(l,len(j),sum(v['dur'] for v in j.values()))
