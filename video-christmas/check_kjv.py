"""Confere cada card de versículo do script.py com o texto da KJV (Project Gutenberg, pg10.txt)."""
import re, sys
import script
K = sys.argv[1] if len(sys.argv) > 1 else "/root/kjv/pg10.txt"
norm = lambda x: re.sub(r"\s+", " ", re.sub(r"[^a-z' ]+", " ", re.sub(r"\d+:\d+", " ", x.lower().replace("’", "'")))).strip()
kjv = norm(open(K, encoding="utf-8").read())
OUT = ()
bad = 0
for i, bt in enumerate(script.B):
    c = bt["card"]
    if c and c[0] == "pair":                         # nos pares, só o que está entre aspas é citação
        for txt in (c[2], c[4]):
            for q in re.findall(r"“([^”]+)”", txt):
                for part in [norm(x) for x in q.split("…")]:
                    if part and part not in kjv and "PRIENE" not in c[1]:
                        bad += 1; print("PAR DIFERE", i, c[1], c[3], "|", part)
    if not c or c[0] != "verse" or any(o in c[2] for o in OUT):
        continue
    for part in [norm(x) for x in c[1].split("…")]:
        if part and part not in kjv:
            bad += 1; print("DIFERE", i, c[2], "|", part)
    # o que é falado entre aspas também precisa bater
    for q in re.findall(r"“([^”]+)”", bt["t"].replace("*", "")):
        for part in [norm(x) for x in q.split("…")]:
            if part and part not in kjv:
                bad += 1; print("FALA DIFERE", i, c[2], "|", part)
words = sum(len(re.findall(r"[\w']+", bt["t"])) for bt in script.B)
print("versículos com diferença:", bad, "| falas:", len(script.B), "| palavras:", words)
