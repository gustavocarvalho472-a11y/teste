#!/usr/bin/env python3
"""Validation-only Portuguese narration (Kokoro, free): pm_alex for narration (N), pm_santa for translated real quotes (F).
Each line is fitted into the slot of the English line it replaces (atempo up to 1.35x). Output: pt/vo/<id>.wav + pt/slots.json"""
import os, json, subprocess
import soundfile as sf
from kokoro_onnx import Kokoro
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(D); VO = f'{D}/vo'; os.makedirs(VO, exist_ok=True)
k = Kokoro('/opt/kokoro/kokoro-v1.0.onnx', '/opt/kokoro/voices-v1.0.bin')
V = {'N': ('pm_alex', 1.08), 'F': ('pm_santa', 1.0)}
rows = [l.rstrip('\n').split('|', 2) for l in open(f'{D}/lines_pt.txt') if l.count('|') >= 2]
for i, v, t in rows:
    f = f"{VO}/{i.replace('/', '_')}.wav"
    if os.path.exists(f): continue
    s, sr = k.create(t, voice=V[v][0], speed=V[v][1], lang='pt-br', sentence_pause=0.25)
    sf.write(f, s, sr); print(i, round(len(s) / sr, 1), flush=True)
