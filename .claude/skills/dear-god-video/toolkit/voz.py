"""voz.py falas            → mostra o JSON do diálogo para a vidIQ (1 crédito/100 caracteres) e o tamanho do roteiro
   voz.py cortar resultado.json [n]   → transforma o resultado da vidIQ em voz/en/NNN, um áudio por cena (n = primeira cena do lote)
   voz.py kokoro pt|en [a b]  → voz grátis (pt: conferência; en: só rascunho)
   voz.py alinhar en|pt   → voz/{l}2/NNN.flac com as pausas do roteiro + voz/{l}/words.json"""
import sys, os, re, json, glob, subprocess, difflib, concurrent.futures as cf, numpy as np, soundfile as sf
S = os.path.join(os.environ['DGV'], ''); sys.path.insert(0, S); from roteiro import R; import roteiro as RT
TTS = os.environ.get('KOKORO_DIR', os.path.expanduser('~/tts')); OUTRA = set(getattr(RT, 'OUTRA_VOZ', ()))   # cenas faladas pela segunda voz
CALOR = 'highpass=f=60,bass=g=3:f=120,treble=g=-1.5:f=7500,equalizer=f=3000:t=q:w=1.2:g=1.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=140:makeup=2,aecho=0.9:0.5:23|41:0.05|0.03'   # corpo e presença para a voz grátis
corrida = lambda t: t.replace('||', '\0').replace('|', ' ').replace('\0', '|') if getattr(RT, 'FLUI', 0) else t.replace('||', '|')   # FLUI = True no roteiro: '|' só troca a frase na tela e a voz segue; '||' continua sendo pausa
limpa = lambda t: re.sub(r'\s+', ' ', t.replace('*', '').replace('|', ' ')).strip()
def falas():
    t = [{'speakerName': 'Quote' if i in OUTRA else 'Narrator', 'text': limpa(r[1])} for i, r in enumerate(R)]; n = sum(len(x['text']) for x in t)
    json.dump({'speakers': [{'name': 'Narrator', 'voiceId': 'nPczCjzI2devNBz1zQrb'}, {'name': 'Quote', 'voiceId': 'pFZP5JQG7iQjIQuC4Bku'}], 'turns': t}, open(S + 'voz/dialogo.json', 'w'), indent=1); pal_ = sum(len(x['text'].split()) for x in t)
    print(f"{len(t)} cenas · {pal_} palavras · {n} caracteres · ~{pal_ / 152:.1f} min\ndiálogo: ~{-(-n // 100)} créditos (1 por 100 caracteres) · narração comum: ~{-(-n // 1000) * 14} créditos\nJSON em voz/dialogo.json (máx. 100 falas por áudio; precisa de pelo menos uma fala de cada voz)")
    for l, k in (('EN', 1), ('PT', 2)):   # ritmo: a régua está em references/roteiro.md
        L = [len(re.findall(r"[\w'’-]+", f)) for f in re.split(r'(?<=[.?!])["”]?\s+', ' '.join(limpa(r[k]) for r in R)) if re.search(r'\w', f)]; c = sum(x <= 4 for x in L) / len(L)
        print(f"ritmo {l}: {sum(L) / len(L):.1f} palavras por frase · {c:.0%} com até 4 · {sum(x >= 15 for x in L) / len(L):.0%} com 15 ou mais" + ('  ← TRAVADO: junte as frases curtas' if c > .16 or sum(L) / len(L) < 9.5 else ''))
def cortar(res, a0=0):
    """res = arquivo com o JSON que a vidIQ devolveu (vidiq_job_poll). Entende diálogo (turns: um áudio só, que é cortado aqui) e scriptLines (lines: um áudio por fala). a0 = número da primeira cena desse lote."""
    os.makedirs(S + 'voz/en', exist_ok=True); d = json.load(open(res)); d = d.get('result') or d; a0 = int(a0); pega = lambda u, f: subprocess.run(['curl', '-sSfL', '--retry', '3', '-o', f, u], check=True)
    if d.get('lines'):
        with cf.ThreadPoolExecutor(8) as e: list(e.map(lambda z: pega(z['audioUrl'], S + f"voz/en/{a0 + z['index']:03d}.mp3"), d['lines']))
        n = len(d['lines'])
    else:
        f = S + f'voz/en_inteiro_{a0}.mp3'; pega(d['audioUrl'], f); t = d['turns']; x = np.frombuffer(subprocess.check_output(['ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-ac', '1', '-ar', '44100', '-f', 'f32le', '-']), np.float32); n = len(t); D = [z['startSeconds'] for z in t] + [len(x) / 44100]
        for z, p, q in zip(t, D, D[1:]): sf.write(S + f"voz/en/{a0 + z['index']:03d}.wav", x[int(p * 44100):int(q * 44100)], 44100)
    print(f'cenas {a0} a {a0 + n - 1} prontas em voz/en · o roteiro tem {len(R)} cenas')
def _fix(ph): ph = ph.replace('ə', '').replace('æ', 'ɐ').replace('y', 'i'); return ph.replace('aɪ', 'aj').replace('eɪ', 'ej').replace('oɪ', 'oj')   # vogais brasileiras
FALA_PT = {'Enoque': 'Enóqui', **getattr(RT, 'FALA_PT', {})}   # como escrever para a voz pronunciar certo
# nomes bíblicos que o Kokoro lê errado em inglês: som que ele daria → som certo. Um vídeo pode somar os seus com FALA_EN = {'som errado': 'som certo'} no roteiro.py
NOMES_EN = {'bˈɛθpɪˈɔː': 'bˌɛθpˈiːɔː', 'dʒˈoʊsfəs': 'dʒoʊsˈiːfəs', 'bˈɛθpɪˈɔːɹ': 'bˌɛθpˈiːɔːɹ', 'zˌɛtʃɑːɹɹˈaɪə': 'zˌɛkəɹˈaɪə', 'nˈɛhʌʃtən': 'nəhˈʊʃtən', 'ˈɔːɹaɪdʒən': 'ˈɔːɹᵻdʒən', 'kˈælɛb': 'kˈeɪləb', 'kˈænɑːn': 'kˈeɪnən', 'ˈænækɪmz': 'ˈænəkˌɪmz', 'ˈænækɪm': 'ˈænəkˌɪm', 'ˈænæk': 'ˈeɪnæk', 'ˈæhɪmən': 'əhˈaɪmən', 'ʃˈɛʃaɪ': 'ʃˈiːʃaɪ', 'bˈæʃən': 'bˈeɪʃən', 'ɹˈæhæb': 'ɹˈeɪhæb', 'ɹˈeɪmɛsᵻz': 'ɹˈæmᵻsˌiːz', 'dʒˈɑːʃjuːə': 'dʒˈɑːʃuːə', 'dʒˈɑːʃjuːɚ': 'dʒˈɑːʃuːə'}
def som_en(k, s, lang):
    ph = k.tokenizer.phonemize(s, lang)
    for a, b in {**NOMES_EN, **getattr(RT, 'FALA_EN', {})}.items(): ph = ph.replace(a, b)
    return ph
def kokoro(l, a=0, b=None):
    from kokoro_onnx import Kokoro
    k = Kokoro(TTS + '/kokoro-v1.0.onnx', TTS + '/voices-v1.0.bin'); os.makedirs(S + f'voz/{l}', exist_ok=True); b = len(R) if b is None else int(b)
    for i in range(int(a), b):
        out = []; v = {'pt': ('pm_alex', 'pf_dora'), 'en': getattr(RT, 'VOZ_EN', ('am_michael', 'bf_emma'))}[l][i in OUTRA]
        for s in [x.strip() for x in corrida(R[i][1 if l == 'en' else 2].replace('*', '').rstrip('| ')).split('|') if x.strip()]:
            if l == 'pt':
                for p, q in FALA_PT.items(): s = s.replace(p, q)
                w, sr = k.create(_fix(k.tokenizer.phonemize(s, 'pt-br')), voice=v, speed=getattr(RT, 'VEL_PT', .94), is_phonemes=True)
            else: w, sr = k.create(som_en(k, s, 'en-gb' if v[0] == 'b' else 'en-us'), voice=v, speed=getattr(RT, 'VEL_EN', .9), is_phonemes=True)
            z = np.where(abs(w) > .01)[0]; out += [w[max(0, z[0] - 1200):z[-1] + 2400], np.zeros(int(.42 * sr))]
        sf.write(S + f'voz/{l}/{i:03d}.wav', np.concatenate(out[:-1]), sr)
        if l == 'en': g = S + f'voz/en/{i:03d}'; subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', g + '.wav', '-af', CALOR, '-ar', '44100', g + '_.wav'], check=True); os.replace(g + '_.wav', g + '.wav')
    print('voz', l, a, b)
def alinhar(l):
    n = len(R); q = -(-n // min(3, n)); os.makedirs(S + f'voz/{l}2', exist_ok=True)
    def um(a):
        r = subprocess.run([sys.executable, __file__, '_al', l, str(a), str(min(a + q, n))], capture_output=True, text=True)
        if r.returncode: raise RuntimeError(r.stderr[-1500:])
        return r.stdout
    with cf.ThreadPoolExecutor(3) as e: print(''.join(e.map(um, range(0, n, q))), end='')
    o = {}; [o.update(json.load(open(S + f'voz/{l}2/w{a}.json'))) for a in range(0, n, q)]; json.dump(o, open(S + f'voz/{l}/words.json', 'w'), ensure_ascii=False); print('alinhado', l, len(o), 'cenas ·', round(sum(v['dur'] for v in o.values()), 1), 's de fala. Linhas acima = cenas em que o áudio ouvido difere do roteiro: confira pronúncia ou erro')
def _al(l, a, b):
    from faster_whisper import WhisperModel
    m = WhisperModel('small', compute_type='int8', cpu_threads=1); SR = 44100; o = {}; nz = lambda w: re.sub(r'[^\w]', '', w.lower())
    for i in range(int(a), int(b)):
        f = sorted(glob.glob(S + f'voz/{l}/{i:03d}.*'))[0]; g = lambda sr: np.frombuffer(subprocess.check_output(['ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-']), np.float32); x, y = g(SR), g(16000)
        T, P = [], set()
        for w in corrida(R[i][1 if l == 'en' else 2].replace('*', '')).strip(' |').split():
            if w == '|': P.add(len(T))
            elif T and not nz(w): T[-1] += ' ' + w
            else: T.append(w)
        best = None
        for pr_ in (' '.join(T), None, '. '.join(T[:3])):
            Q = [[z.start, z.end, z.word.strip()] for s in m.transcribe(y, language=l, word_timestamps=True, initial_prompt=pr_)[0] for z in s.words]; V = []
            for w in Q:
                if V and w[2][:1] in "-'’": V[-1][1] = w[1]; V[-1][2] += w[2]
                elif nz(w[2]): V.append(w)
            r = difflib.SequenceMatcher(None, [nz(w) for w in T], [nz(w[2]) for w in V], False).ratio()
            if best is None or r > best[0]: best = (r, V)
            if r > .93: break
        Q = best[1] or [(0, len(y) / 16000, '?')]; A, B = [nz(w) for w in T], [nz(w[2]) for w in Q]; tm = [None] * len(T)
        for tag, i0, i1, j0, j1 in difflib.SequenceMatcher(None, A, B, False).get_opcodes():
            if i1 == i0: continue
            if tag == 'equal':
                for k in range(i1 - i0): tm[i0 + k] = [Q[j0 + k][0], Q[j0 + k][1]]
            else:
                t0 = Q[j0][0] if j1 > j0 else (Q[j0 - 1][1] if j0 else 0); t1 = Q[j1 - 1][1] if j1 > j0 else (Q[j0][0] if j0 < len(Q) else len(y) / 16000); n = [len(w) + 1 for w in A[i0:i1]]; s = 0
                for k in range(i1 - i0): tm[i0 + k] = [t0 + (t1 - t0) * s / sum(n), t0 + (t1 - t0) * (s + n[k]) / sum(n)]; s += n[k]
        e = np.sqrt(np.convolve(x ** 2, np.ones(882) / 882, 'same')); parts = []; last = 0; des = 0.; alvo = .30 if getattr(RT, 'LACO', 0) else .80 if l == 'en' else .55; out = []
        for k, w in enumerate(T):
            if k in P and k:   # estica o silêncio até a pausa pedida pelo '|'
                p0, p1 = int((tm[k - 1][1] - .12) * SR), int((tm[k][0] + .14) * SR); p1 = max(p1, p0 + 2000); c = p0 + int(np.argmin(e[p0:p1])) if e[p0:p1].size else p0; q0 = q1 = c
                while q0 > 0 and e[q0] < .012: q0 -= 100
                while q1 < len(e) - 1 and e[q1] < .012: q1 += 100
                g_ = (q1 - q0) / SR; ad = 0 if e[min(c, len(e) - 1)] > .03 else max(0, alvo - g_); n = int(ad * SR); parts += [x[last:c], np.zeros(n, np.float32)]; last = c; des += n / SR
                if g_ > .1: tm[k][0] = max(tm[k][0], q1 / SR - .02)
            out.append([round(tm[k][0] + des, 2), round(max(tm[k][1], tm[k][0] + .05) + des, 2), w])
        parts.append(x[last:]); z = np.concatenate(parts); v = np.where(np.abs(z) > .01)[0]; ini = max(0, v[0] - int(.04 * SR)); z = z[ini:min(len(z), v[-1] + int(.12 * SR))]; out = [[round(max(0, p - ini / SR), 2), round(max(.05, q - ini / SR), 2), w] for p, q, w in out]; sf.write(S + f'voz/{l}2/{i:03d}.flac', z, SR); o[i] = {'dur': round(len(z) / SR, 3), 'words': out}
        best[0] < .97 and print(' ', l, i, round(best[0], 2), '| ouvido:', ' '.join(w[2] for w in Q), flush=True)
    json.dump(o, open(S + f'voz/{l}2/w{a}.json', 'w'), ensure_ascii=False)
if __name__ == '__main__':
    os.makedirs(S + 'voz', exist_ok=True); f = {'falas': falas, 'cortar': cortar, 'kokoro': kokoro, 'alinhar': alinhar, '_al': _al}.get((sys.argv + [''])[1]); f(*sys.argv[2:]) if f else print(__doc__)
