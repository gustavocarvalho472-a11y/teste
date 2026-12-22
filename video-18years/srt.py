"""Legendas .srt a partir da timeline (mesmos blocos das legendas na tela).
  python3 srt.py saida.srt [t0:t1]
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from render import caption_chunks  # noqa: E402

tl = json.load(open("/root/y18/timeline.json"))


def ts(t):
    t = max(0.0, t)
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"


def main():
    out = sys.argv[1]
    t0, t1 = 0.0, tl["total"]
    if len(sys.argv) > 2:
        a, b = sys.argv[2].split(":")
        t0, t1 = float(a), float(b)
    items = []
    for bt in tl["beats"]:
        chunks = caption_chunks(bt["text"])
        total = sum(sum(len(w) + 1 for w, _ in c) for c in chunks)
        t = bt["start"]
        for c in chunks:
            dt = bt["adur"] * sum(len(w) + 1 for w, _ in c) / max(1, total)
            if t + dt > t0 and t < t1:
                items.append((max(t, t0) - t0, min(t + dt, t1) - t0, " ".join(w for w, _ in c)))
            t += dt
    with open(out, "w") as f:
        for k, (a, b, txt) in enumerate(items, 1):
            f.write(f"{k}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")
    print("OK", out, len(items))


if __name__ == "__main__":
    main()
