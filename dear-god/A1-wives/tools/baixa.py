import json,re,urllib.request as u,concurrent.futures as c
t={}
for l in open('/root/.claude/projects/-home-user-teste/c3663de3-82f3-5b33-bfe3-20ee83ead25e.jsonl'):
    if 'startSeconds' not in l: continue
    d=json.loads(l)
    for b in (d.get('message') or {}).get('content') or []:
        if not(isinstance(b,dict) and b.get('type')=='tool_result'): continue
        s=b['content'] if isinstance(b['content'],str) else b['content'][0]['text']
        for k,ids in (('job_2719a411',[i for i in range(15,57) if i!=29]),('job_066f6fa4',[29]+list(range(57,75)))):
            if k in s[:60] and '"completed"' in s:
                L=json.loads(s)['result']['lines']; assert len(L)==len(ids); t.update({i:x['audioUrl'] for i,x in zip(ids,L)})
print(len(t))
def f(i): open(f'voz/en/{i:03d}.mp3','wb').write(u.urlopen(u.Request(t[i],headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read())
with c.ThreadPoolExecutor(8) as e: list(e.map(f,t))
