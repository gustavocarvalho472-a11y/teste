"""Procura cada deixa kw(cena, 'en', 'pt') das cenas na narração, em segundos. Uma deixa que não existe derruba o render no meio
(no B1, 'baixo' contra 'embaixo' parou o português depois de 12 pedaços). Se a linha só roda na outra língua, o aviso pode ser ignorado."""
import ast, glob, os
import tempo
from tempo import S, LANG
n = v = 0; ruim = []
for f in sorted(glob.glob(S + '*.py')):
    if os.path.basename(f) in ('som.py', 'roteiro.py', 'obras.py', 'capa.py'): continue   # o som tem a checagem dele
    for x in ast.walk(ast.parse(open(f).read())):
        if not (isinstance(x, ast.Call) and getattr(x.func, 'id', '') in ('kw', 'cue')): continue
        try: a = [ast.literal_eval(y) for y in x.args]
        except ValueError: v += 1; continue
        n += 1
        try: getattr(tempo, x.func.id)(*a)
        except (AssertionError, KeyError, IndexError): ruim.append(f'{os.path.basename(f)}:{x.lineno}  {ast.unparse(x)}')
print(f'deixas das cenas ({LANG}): {n} conferidas, {len(ruim)} fora da narração, {v} montadas em tempo de execução (não conferidas)'); print(*('   ' + r for r in ruim), sep='\n')
