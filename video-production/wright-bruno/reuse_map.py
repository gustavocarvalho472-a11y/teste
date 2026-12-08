#!/usr/bin/env python3
"""Reuse rendered segments after a timeline edit, even when scene ids shift.

`assemble3.py --reuse` only checks whether build/v3/seg/<id>.mp4 exists. Adding or removing a part renumbers every
later scene (n05 -> n07...) and every graphic (p006 -> p008...), so a blind --reuse would splice the wrong picture.
This tool keys each scene by its full JSON with graphic paths replaced by the md5 of the rendered file, and copies an
old segment only when the content is identical.

  python3 reuse_map.py snapshot   # BEFORE editing build.py: saves the current timeline + md5 of the rendered graphics
  python3 build.py && node gfx2.js build/v3
  python3 reuse_map.py apply      # moves old segments aside, copies the identical ones under their new ids
  BUILD=build/v3alt python3 reuse_map.py apply build/v3   # or: take them from another build (alternate ending)
  BUILD=build/v3 JOBS=4 python3 assemble3.py --reuse                  # renders only the scenes that changed
"""
import copy, glob, hashlib, json, os, shutil, sys

B = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get("BUILD", "build/v3")); G = f"{B}/gfx/"
SNAP_TL, SNAP_MD5 = f"{B}/snap_timeline.json", f"{B}/snap_gfx_md5.json"

def md5s():
    return {os.path.basename(f): hashlib.md5(open(f, "rb").read()).hexdigest() for f in glob.glob(G + "*") if f.endswith((".jpg", ".png"))}

def key(scene, md5):
    s = copy.deepcopy(scene)
    for k in ("id", "start", "f0", "vo0", "text", "vod"): s.pop(k, None)
    def walk(x):
        if isinstance(x, dict): return {k: walk(v) for k, v in x.items()}
        if isinstance(x, list): return [walk(v) for v in x]
        if isinstance(x, str) and "/gfx/" in x and x.endswith((".jpg", ".png")): return "md5:" + md5.get(os.path.basename(x), "MISSING:" + x)
        return x
    return json.dumps(walk(s), sort_keys=True)

if __name__ == "__main__":
    if sys.argv[1:] == ["snapshot"]:
        shutil.copy(f"{B}/timeline.json", SNAP_TL); json.dump(md5s(), open(SNAP_MD5, "w")); print("snapshot saved")
    elif sys.argv[1:2] == ["apply"]:
        # apply            -> old segments come from this build's own snapshot (moved aside first)
        # apply build/v3   -> another build dir (its snapshot + segments are copied, never moved): e.g. an alternate ending
        src = os.path.join(os.path.dirname(os.path.abspath(__file__)), sys.argv[2]) if len(sys.argv) > 2 else B
        old, new = json.load(open(f"{src}/snap_timeline.json")), json.load(open(f"{B}/timeline.json"))
        mo, mn = json.load(open(f"{src}/snap_gfx_md5.json")), md5s()
        by_key = {key(s, mo): s["id"] for s in old["scenes"]}
        if src == B:
            aside = f"{B}/seg_old"; shutil.rmtree(aside, ignore_errors=True); shutil.move(f"{B}/seg", aside); os.makedirs(f"{B}/seg")
        else:
            aside = f"{src}/seg"; os.makedirs(f"{B}/seg", exist_ok=True)
        render = []
        for s in new["scenes"]:
            k = key(s, mn); o = by_key.get(k)
            if o and "MISSING" not in k and os.path.exists(f"{aside}/{o}.mp4"): shutil.copy(f"{aside}/{o}.mp4", f"{B}/seg/{s['id']}.mp4")
            else: render.append(s["id"])
        print(f"reused {len(new['scenes']) - len(render)} · to render {len(render)}: {' '.join(render)}")
        if src == B:   # one snapshot = one apply: a second apply would map old ids onto the copies just made
            for f in (f"{B}/snap_timeline.json", f"{B}/snap_gfx_md5.json"): os.replace(f, f + ".used")
    else:
        print(__doc__)
