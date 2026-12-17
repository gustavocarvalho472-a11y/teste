"""Busca em acervos CC0: Cleveland Museum of Art e Art Institute of Chicago. museums.py queries.json out.json"""
import json, sys, os, time, urllib.parse, urllib.request
UA = {"User-Agent": "ClaudeCode-media-fetch/1.0 (https://claude.ai/code; educational video research) python-urllib/3"}
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()
def cma(q, n=6):
    d = json.loads(get("https://openaccess-api.clevelandart.org/api/artworks/?" + urllib.parse.urlencode(
        {"q": q, "has_image": 1, "cc0": 1, "limit": n})))
    out = []
    for a in d["data"]:
        im = a.get("images") or {}
        web = (im.get("web") or {}); pr = (im.get("print") or {})
        cr = (a.get("creators") or [{}])[0].get("description", "")
        out.append(dict(src="CMA", title=a["title"], artist=cr, license="CC0 (Cleveland Museum of Art)",
                        thumb=web.get("url"), url=pr.get("url") or web.get("url"),
                        w=int(pr.get("width") or web.get("width") or 0), h=int(pr.get("height") or web.get("height") or 0),
                        descurl=a.get("url")))
    return out
def aic(q, n=6):
    d = json.loads(get("https://api.artic.edu/api/v1/artworks/search?" + urllib.parse.urlencode(
        {"q": q, "limit": n * 2, "fields": "id,title,artist_display,image_id,is_public_domain,thumbnail"})))
    out = []
    for a in d["data"]:
        if not a.get("is_public_domain") or not a.get("image_id"): continue
        th = a.get("thumbnail") or {}
        iid = a["image_id"]
        out.append(dict(src="AIC", title=a["title"], artist=(a.get("artist_display") or "").replace("\n", " "),
                        license="CC0 (Art Institute of Chicago)",
                        thumb=f"https://www.artic.edu/iiif/2/{iid}/full/400,/0/default.jpg",
                        url=f"https://www.artic.edu/iiif/2/{iid}/full/1686,/0/default.jpg",
                        w=int(th.get("width") or 0), h=int(th.get("height") or 0),
                        descurl=f"https://www.artic.edu/artworks/{a['id']}"))
        if len(out) >= n: break
    return out
if __name__ == "__main__":
    qs = json.load(open(sys.argv[1])); outp = sys.argv[2]
    res = json.load(open(outp)) if os.path.exists(outp) else {}
    for k, q in qs.items():
        r = []
        for f in (cma, aic):
            try: r += f(q, 5)
            except Exception as e: print("ERR", k, f.__name__, e)
        res["m_" + k] = r
        print(k, len(r), flush=True)
        json.dump(res, open(outp, "w"), indent=1)
