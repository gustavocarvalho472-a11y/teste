#!/usr/bin/env python3
"""w.py lang file:a:b ... : one Whisper-small window per item, to check the exact words of a clip"""
import sys
from concurrent.futures import ProcessPoolExecutor
import asr_p
if __name__ == "__main__":
    L = sys.argv[1]; J = [(f"assets/real/{f}.mp4", float(a), float(b) - float(a), L) for f, a, b in (z.split(":") for z in sys.argv[2:])]
    with ProcessPoolExecutor(4) as ex:
        for (f, a, d, _), r in zip(J, ex.map(asr_p.one, J)): print(f"{f[12:-4]} {a:.1f}-{a + d:.1f}: {r[2]}", flush=True)
