"""Busca no Wikimedia Commons (arquivos bitmap) com licença; gera folhas de contato para escolher."""
import json, sys, time, urllib.parse, urllib.request, os, io, re
UA = {"User-Agent": "ClaudeCode-media-fetch/1.0 (https://claude.ai/code; educational video research) python-urllib/3"}
API = "https://commons.wikimedia.org/w/api.php"

def get(url, tries=int(os.environ.get("TRIES", 6))):
    for i in range(tries):
        if i: print("  ...retry", i, url[:80], flush=True)
        try:
            req = urllib.request.Request(url, headers=UA)
            return urllib.request.urlopen(req, timeout=40).read()
        except Exception as e:
            if "429" in str(e) or "503" in str(e) or "timed out" in str(e):
                time.sleep(3 + 4 * i); continue
            raise
    raise RuntimeError("falhou: " + url)

def search(q, n=8, width=360):
    p = {"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
         "gsrsearch": q + " filetype:bitmap", "gsrlimit": n, "prop": "imageinfo",
         "iiprop": "url|size|extmetadata|mime", "iiurlwidth": width}
    d = json.loads(get(API + "?" + urllib.parse.urlencode(p)))
    out = []
    for pg in sorted(d.get("query", {}).get("pages", {}).values(), key=lambda x: x.get("index", 0)):
        ii = pg["imageinfo"][0]; md = ii.get("extmetadata", {})
        lic = md.get("LicenseShortName", {}).get("value", "?")
        art = re.sub("<[^>]+>", "", md.get("Artist", {}).get("value", "?")).strip()
        out.append(dict(title=pg["title"], thumb=ii.get("thumburl"), url=ii["url"], w=ii["width"], h=ii["height"],
                        license=lic, artist=art[:80], descurl=ii.get("descriptionurl")))
    return out

if __name__ == "__main__":
    queries = json.load(open(sys.argv[1]))
    outp = sys.argv[2]
    res = json.load(open(outp)) if os.path.exists(outp) else {}
    for k, q in queries.items():
        if k in res: continue
        try:
            res[k] = search(q)
            if not res[k]:
                time.sleep(1); res[k] = search(q.replace(" filetype:bitmap", ""))
        except Exception as e:
            print("ERR", k, e); continue
        print(k, len(res[k]), flush=True)
        json.dump(res, open(outp, "w"), indent=1)
        time.sleep(12)
