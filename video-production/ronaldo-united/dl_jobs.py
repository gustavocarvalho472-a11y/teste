"""Download finished vidIQ imports of this session: maps title -> job -> signed URL from the session log."""
import json,glob,os,re,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
OUT=sys.argv[1]; f=max(glob.glob('/root/.claude/projects/-home-user-teste/*.jsonl'),key=os.path.getmtime)
use={}; job={}; url={}
for l in open(f):
    if 'mcpJobId' not in l and 'vidiq_video_upload' not in l: continue
    try: d=json.loads(l)
    except: continue
    c=(d.get('message') or {}).get('content')
    if not isinstance(c,list): continue
    for b in c:
        if b.get('type')=='tool_use' and b['name'].endswith('vidiq_video_upload') and b['input'].get('title'): use[b['id']]=b['input']['title']
        if b.get('type')=='tool_result':
            s=json.dumps(b.get('content')).replace('\\"','"').replace('\\\\"','"')
            m=re.search(r'"mcpJobId":"(job_[\w-]+)"',s)
            if not m: continue
            if b['tool_use_id'] in use: job[m.group(1)]=use[b['tool_use_id']]
            u=re.search(r'"videoUrl":"(https://[^"]+)"',s)
            if u: url[m.group(1)]=u.group(1)
def get(j):
    n=job.get(j); p=f'{OUT}/{n}.mp4'
    if not n or n not in sys.argv[2:] or os.path.exists(p): return
    r=subprocess.run(['curl','-sSf','-m','100','-o',p+'.part',url[j]],capture_output=True,text=True)
    if r.returncode==0: os.rename(p+'.part',p); return n+' ok'
    return n+' '+r.stderr[:120]
with ThreadPoolExecutor(5) as ex: print([x for x in ex.map(get,url) if x])
print('pending:',[job[j] for j in job if j not in url and job[j] in sys.argv[2:]])
