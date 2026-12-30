"""entrega.py junta        → out/{nome}_{lang}.mp4 a partir de seg/ (−14 LUFS, pronto para o YouTube)
entrega.py legenda      → out/{nome}_{lang}.srt
entrega.py capitulos    → lista de capítulos com os tempos desta língua
entrega.py confere      → formato, volume, silêncios, quadros pretos, folha de quadros, transcrição x roteiro e emenda do laço"""
import sys, re, subprocess, difflib
from tempo import *
NOME = getattr(RT, 'NOME', 'video') + ('_short' if LACO else ''); F = S + f'out/{NOME}_{LANG}.mp4'; os.makedirs(S + 'out', exist_ok=True); os.makedirs(S + 'conferir', exist_ok=True)
FF = ['ffmpeg', '-nostdin', '-y', '-v', 'error']
def log(*a): return subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', *a, '-f', 'null', '-'], capture_output=True, text=True).stderr
def junta():
    v, a = S + f'seg/mudo_{LANG}.mp4', S + f'seg/mix_{LANG}.wav'; kb = int(min(max(2300 if LANG == 'en' else 1300, min(5600 if LACO else 5000, 150e6 * 8 / FIM / 1000 - 260)), 388e6 * 8 / FIM / 1000 - 200))   # até ~150 MB nos vídeos de até 8 min; nos longos vale o piso, senão o grão vira borrão; e nunca acima de 370 MiB: o chat recusou 480 dizendo que o limite era 400
    if LACO:   # ganho fixo: normalização dinâmica deixaria o volume diferente nas duas pontas do laço
        g = -14 - float(re.findall(r'I:\s+(-?[\d.]+) LUFS', log('-stream_loop', '2', '-i', a, '-af', 'ebur128'))[-1]); af = f'volume={g:.2f}dB,alimiter=limit=0.84:level=false'
    else: af = 'loudnorm=I=-14:TP=-1.5:LRA=11'
    subprocess.run(FF + ['-i', v, '-i', a, '-map', '0:v', '-map', '1:a', '-vf', 'hqdn3d=1:1:4:4', '-c:v', 'libx264', '-preset', ('slow' if FIM > 900 else 'medium') if LANG == 'en' else 'veryfast', '-b:v', f'{kb}k', '-maxrate', f'{kb * 2}k', '-bufsize', f'{kb * 3}k', '-pix_fmt', 'yuv420p', '-af', af, '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', F], check=True); print('VÍDEO PRONTO', F, os.path.getsize(F) // 10 ** 6, 'MB')
def legenda():
    f = lambda t: f'{int(t // 3600):02d}:{int(t // 60 % 60):02d}:{int(t % 60):02d},{int(t * 1000 % 1000):03d}'; o = []; nao = 'the a an of and in to or that who what at by from o os as de da do das dos e em um uma que com no na por para se'.split()
    for i in range(N):
        g = []
        for w in ((TI[i] + a, TI[i] + b, s) for a, b, s in VOZ[i]['words']):
            g.append(w); s = ' '.join(x[2] for x in g)
            if (len(s) >= 48 and w[2].lower().strip(',') not in nao) or w[2].rstrip('"”')[-1:] in '.?!' or (len(s) > 34 and w[2][-1:] in ',:;'): o.append(g); g = []
        if g: o.append(g)
    with open(S + f'out/{NOME}_{LANG}.srt', 'w') as h:
        for n, g in enumerate(o):
            s = ' '.join(x[2] for x in g); e = min(g[-1][1] + .35, o[n + 1][0][0] - .04 if n + 1 < len(o) else 1e9)
            if len(s) > 40: m = min((k for k, c in enumerate(s) if c == ' '), key=lambda k: abs(k - len(s) / 2)); s = s[:m] + '\n' + s[m + 1:]
            h.write(f'{n + 1}\n{f(g[0][0])} --> {f(e)}\n{s}\n\n')
    print(len(o), 'legendas em', h.name)
def capitulos():
    nomes = getattr(RT, 'CAPITULOS', {})
    for i in range(N):
        if i == 0 or R[i][0] != R[i - 1][0]: n = nomes.get(R[i][0], (str(R[i][0]),) * 2); t = int(INI[i]); print(f'{t // 60}:{t % 60:02d} {L(*n)}')
def confere():
    p = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size:stream=codec_name,width,height,nb_frames,r_frame_rate', '-of', 'compact', F], text=True); print(p.strip()); d = float(re.search(r'duration=([\d.]+)', p)[1]); print('duração', 'OK' if abs(d - FIM) < .15 else f'DIFERENTE do esperado ({FIM:.2f})')
    e = log('-i', F, '-vf', 'blackdetect=d=0.6:pix_th=0.06', '-af', 'ebur128=peak=true,silencedetect=n=-45dB:d=2.5'); print('volume', re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1], 'LUFS · pico', re.findall(r'Peak:\s+(-?[\d.]+)', e)[-1], 'dBFS · silêncios > 2,5 s:', re.findall(r'silence_start: ([\d.]+)', e), '· telas pretas:', re.findall(r'black_start:([\d.]+)', e))
    g = S + f'conferir/folha_{LANG}.png'; q = 40 if W > H else 24; subprocess.run(FF + ['-i', F, '-vf', f"fps={q / d:.6f},scale={'384:216,tile=8x5' if W > H else '216:384,tile=12x2'}", '-frames:v', '1', '-update', '1', g], check=True); print('folha', g)
    from faster_whisper import WhisperModel
    x = np.frombuffer(subprocess.check_output(['ffmpeg', '-nostdin', '-v', 'error', '-i', F, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-']), np.float32); nz = lambda s: re.findall(r"[\w']+", s.lower().replace('*', '').replace('|', ' ')); a = nz(' '.join(r[1 if LANG == 'en' else 2] for r in R)); wm = WhisperModel('small', compute_type='int8', cpu_threads=os.cpu_count())
    b = nz(' '.join(s.text for s in wm.transcribe(x, language=LANG, vad_filter=not LACO, condition_on_previous_text=False)[0])); m = difflib.SequenceMatcher(None, a, b, False); print(f'transcrição igual ao roteiro: {m.ratio():.1%}. Diferenças (números e nomes próprios são normais):')
    for t, i, j, k, l in m.get_opcodes(): t != 'equal' and print('  ', ' '.join(a[i:j]) or '∅', '→', ' '.join(b[k:l]) or '∅')
    if LACO:
        n = int(4 * 16000); print('na volta do laço se ouve:', ' '.join(s.text.strip() for s in wm.transcribe(np.concatenate([x[-n:], x[:n + 16000]]), language=LANG)[0]))
        z = lambda *o: np.frombuffer(subprocess.check_output(['ffmpeg', '-nostdin', '-v', 'error', *o, '-vf', 'scale=270:480', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']), np.uint8).reshape(-1, 480, 270, 3).astype(float); i, f = z('-i', F, '-frames:v', '8'), z('-sseof', '-0.4', '-i', F); df = lambda u, v: np.abs(u - v)[190:].mean(); viz = max(df(i[k], i[k + 1]) for k in range(5)); em = df(f[-1], i[0]); print(f'imagem na emenda {em:.1f} (vizinhos até {viz:.1f})', 'OK' if em < 2.2 * viz + 1 else 'SALTO VISÍVEL: a última cena não está usando o mesmo fundo da primeira')
if __name__ == '__main__': f = {'junta': junta, 'legenda': legenda, 'capitulos': capitulos, 'confere': confere}.get((sys.argv + [''])[1]); f() if f else print(__doc__)
