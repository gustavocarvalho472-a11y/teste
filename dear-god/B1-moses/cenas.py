"""B1 · junta os blocos: CENAS[i] é a cena da linha i do roteiro"""
import importlib, os
from b1 import *
D = {}
for k in range(1, 9):
    if os.path.exists(S + f'cenas{k}.py'): D.update(getattr(importlib.import_module(f'cenas{k}'), f'C{k}'))
def liga(v): return v if callable(v) else (lambda c, t, d, f=v[0], i=v[1]: f(c, t, d, i))
CENAS = [liga(D[i]) if i in D else None for i in range(N)]
