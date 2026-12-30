"""leitura.py → ROTEIRO.html: o roteiro em texto corrido, para o usuário ler no celular e aprovar (português aberto, inglês recolhido por capítulo)"""
import os, re, sys
S = os.path.join(os.environ['DGV'], ''); sys.path.insert(0, S); import roteiro as RT
def limpa(t): return re.sub(r'\s+', ' ', re.sub(r'\|+', ' ', t.replace('*', ''))).strip().replace('&', '&amp;').replace('<', '&lt;')
h = ''
for c, (en, pt) in RT.CAPITULOS.items():
    L = [r for r in RT.R if r[0] == c]; h += f'<h2>{pt}</h2>' + ''.join(f'<p>{limpa(r[2])}</p>' for r in L) + f'<details><summary>Ver este trecho em inglês</summary><div lang="en"><h3>{en}</h3>' + ''.join(f'<p>{limpa(r[1])}</p>' for r in L) + '</div></details>'
T = getattr(RT, 'TITULO', RT.NOME)
open(S + 'ROTEIRO.html', 'w').write(f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Roteiro: {T}</title><style>
body{{margin:0;background:#f6eedd;color:#241510;font:19px/1.6 Georgia,serif}}main{{max-width:660px;margin:auto;padding:28px 20px 70px}}h1{{font:800 29px/1.15 Montserrat,Arial,sans-serif;margin:0 0 10px;text-wrap:balance}}h2{{font:800 21px/1.2 Montserrat,Arial,sans-serif;color:#a82a17;margin:44px 0 14px;padding-top:16px;border-top:2px solid #d9c7a4}}h3{{font:700 16px/1.3 Montserrat,Arial,sans-serif;margin:14px 0 8px}}
p{{margin:0 0 15px}}.i{{color:#6b5747;font-size:16px}}details{{margin:18px 0 0;border-left:3px solid #d9c7a4;padding-left:14px;color:#5b4838;font-size:16.5px;line-height:1.55}}summary{{cursor:pointer;font:600 15px/2.6 Montserrat,Arial,sans-serif;color:#a82a17}}</style></head><body><main><h1>{T}</h1><p class="i">Leia em voz alta, como na narração. O inglês de cada parte está no fim dela.</p>{h}</main></body></html>'''); print('ROTEIRO.html', len(RT.R), 'cenas')
