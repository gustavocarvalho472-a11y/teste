"""TEMPO: lê o roteiro e a voz alinhada e diz quando cada cena, frase e palavra-chave acontece.
As marcas do roteiro (| pausa, || pausa longa, *palavra-chave*) valem nas duas línguas, então as cenas não têm segundo escrito à mão."""
import re
import motor
from motor import *
import roteiro as RT
LACO = motor.LACO = bool(getattr(RT, 'LACO', False))   # Short em laço: sem respiro no começo, sem escurecer no fim, o som dá a volta
R = RT.R; N = len(R); SEG, KEY = {}, {}
for i in range(N):
    raw = R[i][1 if LANG == 'en' else 2].replace('||', '|').strip(' |').split(); T, cut, ks, on = [], [], [], None
    for x in raw:
        if x == '|': cut.append(len(T)); continue
        v = x.replace('*', ''); st = x.count('*')
        if T and not re.sub(r'[^\w]', '', v): T[-1] += ' ' + v; continue
        if st and on is None: on = len(T)
        T.append(v)
        if (st == 2) or (st == 1 and on != len(T) - 1): ks.append((on, len(T))); on = None
        if re.search(r'[.?!:]"?$', v): cut.append(len(T))
    fora = set(getattr(RT, 'JUNTA', {}).get((LANG, i), ())); cut += list(getattr(RT, 'CORTA', {}).get((LANG, i), ()))   # ajustes finos: índice da palavra
    cut = sorted(set([0] + [k for k in cut if 0 < k < len(T) and k not in fora] + [len(T)])); SEG[i] = list(zip(cut, cut[1:])); KEY[i] = ks
    if VOZ: assert len(T) == len(VOZ[i]['words']), (LANG, i, 'roteiro mudou depois da voz? rode alinhar de novo')
PAUSA = {i: ((.45, .16) if LACO else (.85, .42) if getattr(RT, 'FLUI', 0) else (1.05, .55))[not R[i][1].rstrip().endswith('||')] for i in range(N)}; PAUSA.update(getattr(RT, 'PAUSA', {}))   # respiro depois de cada cena (s)
TI, INI, OFF, a_ = {}, {}, {}, getattr(RT, 'INICIO', .03 if LACO else .45)
for i in range(N if VOZ else 0): TI[i] = a_; INI[i] = 0. if i == 0 else a_ - .12; OFF[i] = TI[i] - INI[i]; a_ += VOZ[i]['dur'] + PAUSA[i]
FIM = math.ceil(a_ * FPS - 1e-6) / FPS   # múltiplo exato de quadro
# n = número da frase dentro da cena; k = número da palavra-chave. Tudo em segundos desde o início da CENA
def ts(i, n): return VOZ[i]['words'][SEG[i][n][0]][0] + OFF[i]
def te(i, n): return VOZ[i]['words'][SEG[i][n][1] - 1][1] + OFF[i]
def tk(i, k=0): return VOZ[i]['words'][KEY[i][k][0]][0] + OFF[i]
def kw(i, en, pt, n=0): return cue(i, en, pt, n) + OFF[i]
