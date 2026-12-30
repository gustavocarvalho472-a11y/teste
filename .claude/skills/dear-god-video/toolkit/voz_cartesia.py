"""voz_cartesia.py en [a b]   narração pela Cartesia (sonic-3.6): 1 crédito por caractere. Retoma de onde parou; para com aviso se o crédito acabar.
   voz_cartesia.py ritmo      refaz a voz do vídeo a partir da gravação crua, depois de mudar RITMO (grátis)
   voz_cartesia.py refaz 13 14   regrava só essas cenas (gasta); depois alinhe de novo
   voz_cartesia.py custo      mostra os blocos e o preço, sem gastar

Grava em blocos de fala contínua (até o respiro '||'), porque cena por cena a entonação recomeça a cada corte; depois corta o bloco nas cenas.
No roteiro.py:  CARTESIA = ('id do narrador', 'id da voz das citações')   RITMO = .93 (estica sem mudar o timbre)
                SOM_EN = {'palavra': 'v|ɑ|ˈ|j|ɑ|k'} nomes escritos por som   DIZ_EN = {'shew': 'show'} trocas simples   EMO = {cena: 'sad'}
A chave fica no ambiente e entra sozinha no pedido. O plano grátis não permite uso comercial e aceita 2 pedidos por vez."""
import sys, os, re, json, base64, subprocess, difflib, time, concurrent.futures as cf, numpy as np, soundfile as sf
S = os.path.join(os.environ['DGV'], ''); sys.path.insert(0, S); from roteiro import R; import roteiro as RT
OUTRA = set(getattr(RT, 'OUTRA_VOZ', ())); SR = 44100; RITMO = getattr(RT, 'RITMO', .93); EMO = getattr(RT, 'EMO', {})
SOM = {'Beth-peor': 'ˌ|b|ɛ|θ|ˈ|p|i|ˌ|oʊ|ɹ', 'Peor': 'ˈ|p|i|ˌ|oʊ|ɹ', 'Josephus': 'dʒ|oʊ|ˈ|s|i|f|ə|s', 'Zechariah': 'ˌ|z|ɛ|k|ə|ˈ|ɹ|aɪ|ə', 'Nehushtan': 'n|ə|ˈ|h|ʊ|ʃ|t|ə|n', 'Origen': 'ˈ|ɔ|ɹ|ɪ|dʒ|ə|n', 'Caleb': 'ˈ|k|eɪ|l|ə|b', 'Canaan': 'ˈ|k|eɪ|n|ə|n', 'Anak': 'ˈ|eɪ|n|æ|k', 'Rahab': 'ˈ|ɹ|eɪ|h|æ|b', 'Bashan': 'ˈ|b|eɪ|ʃ|ə|n', **getattr(RT, 'SOM_EN', {})}
limpa = lambda t: re.sub(r'\s+', ' ', t.replace('*', '').replace('|', ' ')).strip(); nz = lambda w: re.sub(r'[^\w]', '', w.lower())
def blocos(mx=900):
    B, b = [], []
    for i, r in enumerate(R):
        if b and (i in OUTRA or b[-1] in OUTRA or r[0] != R[b[-1]][0] or EMO.get(i) != EMO.get(b[-1])): B.append(b); b = []
        b.append(i)   # Short vai inteiro num pedido só: frase curta gravada sozinha sai sem ligação com a anterior
        if r[1].rstrip().endswith('||') and not getattr(RT, 'LACO', False) or sum(len(R[k][1]) for k in b) > mx: B.append(b); b = []
    return B + ([b] if b else [])
def fala(i):
    t = limpa(R[i][1])
    for a, b in getattr(RT, 'DIZ_EN', {}).items(): t = re.sub(rf'\b{re.escape(a)}\b', b, t)
    for a, b in {**SOM, **getattr(RT, 'SOM_CENA', {}).get(i, {})}.items(): t = re.sub(rf"(?<![\w'-])[{re.escape(a[0] + a[0].upper())}]{re.escape(a[1:])}(?![\w'-])", f'<<{b}>>', t)
    return t
class Acabou(Exception): pass
def pede(txt, voz, emo=None):
    d = {'model_id': 'sonic-3.6', 'transcript': txt, 'voice': {'mode': 'id', 'id': voz}, 'language': 'en', 'add_timestamps': True, 'output_format': {'container': 'raw', 'encoding': 'pcm_f32le', 'sample_rate': SR}}
    if emo: d['generation_config'] = {'emotion': emo}
    for n in range(6):
        r = subprocess.run(['curl', '-sS', '-N', '-m', '170', 'https://api.cartesia.ai/tts/sse', '-H', 'Cartesia-Version: 2026-03-01', '-H', 'Content-Type: application/json', '-d', json.dumps(d)], capture_output=True, text=True).stdout
        if 'quota_exceeded' in r: raise Acabou
        x, W = [], []
        for l in r.splitlines():
            if not l.startswith('data:'): continue
            j = json.loads(l[5:]); 
            if j.get('data'): x.append(np.frombuffer(base64.b64decode(j['data']), np.float32))
            if j.get('word_timestamps'): w = j['word_timestamps']; W += list(zip(w['words'], w['start'], w['end']))
        if x and '"done"' in r: return np.concatenate(x), W
        if 'concurrency' not in r and n > 1: print('  aviso:', r[:200])
        time.sleep(2 + 2 * n)
    raise RuntimeError(r[:300])
def cortes(x, W, falas):
    """instante em que cada cena do bloco começa: a k-ésima palavra marca o ponto, e o corte cai no silêncio logo antes dela"""
    e = np.sqrt(np.convolve(x ** 2, np.ones(882) / 882, 'same')); T = [t for f in falas for t in f.split()]; m = difflib.SequenceMatcher(None, [nz(t) for t in T], [nz(w[0]) for w in W], False); pos = {}
    for a, b, n in m.get_matching_blocks():
        for k in range(n): pos[a + k] = b + k
    c, k = [0], 0
    for f in falas[:-1]:
        k += len(f.split()); j = next((pos[k + q] - q for q in range(4) if k + q in pos), None); assert j is not None, ('não achei o começo da cena', f[-40:])
        p, q = int((W[j - 1][2] - .10) * SR), int((W[j][1] + .10) * SR); q = max(q, p + 4000); s = e[p:q] < max(.006, e[p:q].min() * 1.3); z = np.where(s)[0]; c.append(p + int(z.mean()))
    return c + [len(x)]
def nivela(p, alvo=-26.3):
    """a Cartesia grava baixo e cada voz num volume; aqui todas ficam no nível do Kokoro, que é o que o alinhamento e a mixagem esperam"""
    x, sr = sf.read(p); f = sr // 20; r = (x[:len(x) // f * f].reshape(-1, f) ** 2).mean(1); g = 10 ** (alvo / 20) / np.sqrt(r[r > 1e-4].mean()); x = x * min(g, .95 / abs(x).max()); n = int(.012 * sr); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); sf.write(p, x, sr)   # borda suave: o corte pode cair numa emenda sem silêncio
def ritmo(i):
    """da gravação crua para a voz do vídeo; mudar RITMO e chamar de novo não gasta crédito"""
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', S + f'voz/en_cru/{i:03d}.flac', '-af', f'highpass=f=55,rubberband=tempo={RITMO}:formant=preserved', '-ar', str(SR), S + f'voz/en/{i:03d}.wav'], check=True); nivela(S + f'voz/en/{i:03d}.wav')
def grava(b, voz=None):
    f = [fala(i) for i in b]; x, W = pede(' '.join(f), voz or RT.CARTESIA[b[0] in OUTRA], EMO.get(b[0]))
    x.tofile(S + f'voz/en_cru/bloco{b[0]:03d}.f32'); c = cortes(x, W, f)
    for i, p, q in zip(b, c, c[1:]): sf.write(S + f'voz/en_cru/{i:03d}.flac', x[p:q], SR); ritmo(i)
    os.remove(S + f'voz/en_cru/bloco{b[0]:03d}.f32'); return b, len(' '.join(f)), len(x) / SR
if __name__ == '__main__':
    B = blocos(); a = sys.argv[1:]
    if a[:1] == ['custo']: print(len(B), 'blocos ·', sum(len(fala(i)) for i in range(len(R))), 'caracteres ≈ créditos'); sys.exit()
    i0, i1 = (int(a[1]), int(a[2])) if len(a) > 2 else (0, len(R)); os.makedirs(S + 'voz/en', exist_ok=True); os.makedirs(S + 'voz/en_cru', exist_ok=True)
    if a[:1] == ['refaz']: [print('ok', *grava(b)) for b in blocos() for b in [[i for i in b if str(i) in a[1:]]] if b]; sys.exit()
    if a[:1] == ['ritmo']: [ritmo(i) for i in range(len(R)) if os.path.exists(S + f'voz/en_cru/{i:03d}.flac')]; sys.exit()
    falta = [b for b in B if b[0] >= i0 and b[0] < i1 and not all(os.path.exists(S + f'voz/en/{i:03d}.wav') for i in b)]; gasto = 0; fim = False
    def um(b):
        global gasto, fim
        if fim: return
        try: r = grava(b); gasto += r[1]; print('ok', b, r[1], 'car.', round(r[2], 1), 's', flush=True)
        except Acabou: fim = True
    with cf.ThreadPoolExecutor(int(os.environ.get('CARTESIA_PEDIDOS', 2))) as ex: list(ex.map(um, falta))
    n = sum(os.path.exists(S + f'voz/en/{i:03d}.wav') for i in range(len(R))); print(f'{n} de {len(R)} cenas gravadas · ~{gasto} créditos agora', '· CRÉDITO ACABOU: rode de novo quando houver saldo, ele continua daqui' if fim else '')
