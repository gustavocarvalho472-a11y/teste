import re, sys, os, subprocess
from concurrent.futures import ThreadPoolExecutor
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36"
url, key = sys.argv[1], sys.argv[2]
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"assets/lfc")
h=subprocess.run(["curl","-s","-A",UA,url],capture_output=True,text=True).stdout
seen=[]
for m in re.finditer(r'https://contentfulproxy\.stadion\.io/[^"\s?&]+\.(?:jpg|jpeg|png)',h):
    u=m.group(0)
    if any(k in u.lower() for k in ("byline","programme","logo","icon","badge","stats","graphic","kit")): continue
    if u not in seen: seen.append(u)
def dl(iu):
    i,u=iu; f=f"{OUT}/{key}_{i:02d}.jpg"
    if os.path.exists(f) and os.path.getsize(f)>5000: return f
    subprocess.run(["curl","-s","-f","-o",f,u+"?fm=jpg&w=2400&q=90"])
    return f if os.path.exists(f) and os.path.getsize(f)>5000 else None
with ThreadPoolExecutor(6) as ex: got=[x for x in ex.map(dl,enumerate(seen)) if x]
open(f"{OUT}/{key}_urls.txt","w").write("\n".join(seen))
print(key,len(seen),"found",len(got),"ok")
