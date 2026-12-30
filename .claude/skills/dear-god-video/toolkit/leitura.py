"""leitura.py → ROTEIRO.html: o roteiro em texto corrido, para o usuário ler no celular e aprovar (português aberto, inglês recolhido por capítulo).
Se o roteiro tiver HEB = {cena: [(palavra, como se lê, en, pt)]}, o cartão com a palavra aparece no ponto em que ela entra na tela."""
import base64, os, re, sys
S = os.path.join(os.environ['DGV'], ''); sys.path.insert(0, S); import roteiro as RT
F = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'font', 'HE.ttf'); HEB = getattr(RT, 'HEB', {})
def limpa(t): return re.sub(r'\s+', ' ', re.sub(r'\|+', ' ', t.replace('*', ''))).strip().replace('&', '&amp;').replace('<', '&lt;')
def cartao(i, l):
    if i not in HEB: return ''
    o = ''
    for h, le, en, pt in HEB[i]:
        sub = en if l == 'en' else pt; grego = not re.search('[\u05d0-\u05ea]', h)
        o += f'<span class="w"><span class="{"g" if grego else "h"}"' + ('' if grego else ' lang="he" dir="rtl"') + f'>{h}</span>' + (f'<em>{le}</em>' if le else '') + (f'<b>{sub}</b>' if sub else '') + '</span>'
    return f'<div class="tela{" v" if len(HEB[i][0][0]) > 60 else ""}">{o}</div>'
corpo = lambda c, l: ''.join(f'<p>{limpa(r[1 if l == "en" else 2])}</p>' + cartao(i, l) for i, r in enumerate(RT.R) if r[0] == c)
h = ''.join(f'<h2>{pt}</h2>{corpo(c, "pt")}<details><summary>Ver este trecho em inglês</summary><div lang="en"><h3>{en}</h3>{corpo(c, "en")}</div></details>' for c, (en, pt) in RT.CAPITULOS.items())
T = getattr(RT, 'TITULO', RT.NOME); ff = f"@font-face{{font-family:HE;src:url(data:font/ttf;base64,{base64.b64encode(open(F, 'rb').read()).decode()});font-weight:300 900}}" if HEB else ''
nota = '<span class="k"></span>As faixas escuras são o hebraico que se monta na tela naquele momento. ' if HEB else ''
open(S + 'ROTEIRO.html', 'w').write(f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Roteiro: {T}</title><style>{ff}
body{{margin:0;background:#f6eedd;color:#241510;font:19px/1.6 Georgia,serif}}main{{max-width:660px;margin:auto;padding:28px 20px 70px}}h1{{font:800 29px/1.15 Montserrat,Arial,sans-serif;margin:0 0 10px;text-wrap:balance}}h2{{font:800 21px/1.2 Montserrat,Arial,sans-serif;color:#a82a17;margin:44px 0 14px;padding-top:16px;border-top:2px solid #d9c7a4}}h3{{font:700 16px/1.3 Montserrat,Arial,sans-serif;margin:14px 0 8px}}
p{{margin:0 0 15px}}.i{{color:#6b5747;font-size:16px}}details{{margin:18px 0 0;border-left:3px solid #d9c7a4;padding-left:14px;color:#5b4838;font-size:16.5px;line-height:1.55}}summary{{cursor:pointer;font:600 15px/2.6 Montserrat,Arial,sans-serif;color:#a82a17}}
.tela{{display:flex;flex-wrap:wrap;justify-content:center;gap:12px 34px;background:#2c0d0a;color:#fbf1dc;border-radius:8px;padding:12px 16px 14px;margin:2px 0 20px}}.w{{display:flex;flex-direction:column;align-items:center;text-align:center;line-height:1.35}}.h,.g{{font:600 38px/1.45 HE,serif;color:#f7c04b}}.g{{font-family:Georgia,serif}}.v .h{{font-size:27px;line-height:1.7}}.w em{{font-size:17px}}.w b{{font:600 14px/1.5 Montserrat,Arial,sans-serif;color:#e9cfae}}.k{{display:inline-block;width:22px;height:12px;border-radius:3px;background:#2c0d0a;margin-right:7px}}</style></head><body><main><h1>{T}</h1><p class="i">Leia em voz alta, como na narração. {nota}O inglês de cada parte está no fim dela.</p>{h}</main></body></html>'''); print('ROTEIRO.html', len(RT.R), 'cenas,', len(HEB), 'com hebraico')
