"""render.py quadros saida.png 3 4:.5 5:1.2s | folha saida.png 0 1 2 | trecho a b saida.mp4 | tudo [cenas alteradas]
quadros: 3 = três instantes da cena 3; 4:.5 = metade da cena 4; 5:1.2s = 1,2 s depois do início da cena 5
folha:   um quadro no fim de cada frase (é onde os textos se acumulam e as sobreposições aparecem)"""
import sys, subprocess, concurrent.futures as cf
from tempo import *

def cenas():
    import cenas as Z
    return Z.CENAS
def frame(k, sf=None):
    global _C
    try: _C
    except NameError: _C = cenas()
    t = k / FPS; i = max(j for j in INI if INI[j] <= t + 1e-6); fim = INI.get(i + 1, FIM); sf = sf or skia.Surface(W, H); c = sf.getCanvas(); c.clear(col(INK)); _C[i](c, t - INI[i], fim - INI[i])
    acabamento(c, 2 * math.pi * t / FIM if LACO else t, k); u = t - INI[i]
    if i and u < .09: fill(c, '#FFD9A0', .22 * (1 - u / .09))   # clarão de 2 quadros no corte
    f = 1 if LACO else cl((FIM - t) / .7); f < 1 and fill(c, INK, 1 - f); return sf
def rgb(sf): return sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
def grade_png(tempos, saida, n=5):
    from PIL import Image
    w, h = (512, 288) if W > H else (270, 480); n = n if W > H else 8; G = Image.new('RGB', (n * w, -(-len(tempos) // n) * h))
    for m, x in enumerate(tempos): G.paste(Image.fromarray(rgb(frame(int(x * FPS)))).resize((w, h), Image.LANCZOS), (m % n * w, m // n * h))
    G.save(saida); print(len(tempos), 'quadros em', saida)
def grava(a, b, saida, q=None):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p', '-threads', '2', saida], stdin=subprocess.PIPE); sf = skia.Surface(W, H)
    for k in range(a, b): p.stdin.write((q or frame)(k, sf).makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
    p.stdin.close(); assert p.wait() == 0
def marca():
    import glob, hashlib
    h = hashlib.md5()
    for f in sorted(glob.glob(S + '*.py')) + [S + f'voz/{LANG}/words.json'] + [os.path.join(os.path.dirname(os.path.abspath(__file__)), x) for x in ('motor.py', 'pecas.py', 'tempo.py')]:
        if os.path.basename(f) not in ('som.py', 'capa.py', 'obras.py'): h.update(open(f, 'rb').read())
    return h.hexdigest()
def tudo(modulo, total, nome, so=(), partes=16):
    """renderiza em pedaços paralelos (um processo por núcleo) e cola sem recomprimir. Pedaço pronto só é reaproveitado se nada mudou;
    so = cenas alteradas: refaz apenas os pedaços delas e confia no resto (as durações não podem ter mudado)."""
    M = marca(); T_ = [(int(INI[i] * FPS), int(INI.get(i + 1, FIM) * FPS) + 1) for i in so]
    os.makedirs(S + 'seg', exist_ok=True); partes = max(1, min(partes, total // 48)); q = -(-total // partes); J = [(k, min(k + q, total), S + f'seg/{nome}-{m:02d}.mp4') for m, k in enumerate(range(0, total, q))]
    def um(j):
        ok = j[2] + '.ok'
        if os.path.exists(ok) and (open(ok).read() == M if not so else not any(a < j[1] and b > j[0] for a, b in T_)): return
        if os.path.exists(ok): os.remove(ok)
        r = subprocess.run([sys.executable, modulo, 'trecho', str(j[0]), str(j[1]), j[2]], capture_output=True, text=True)
        if r.returncode: raise RuntimeError(r.stderr[-1500:])
        open(ok, 'w').write(M); print('pronto', os.path.basename(j[2]), flush=True)
    with cf.ThreadPoolExecutor(os.cpu_count()) as e: list(e.map(um, J))
    open(S + f'seg/{nome}.txt', 'w').write(''.join(f"file '{j[2]}'\n" for j in J)); subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', S + f'seg/{nome}.txt', '-c', 'copy', S + f'seg/mudo_{nome}.mp4'], check=True); print('IMAGEM PRONTA', nome, total, 'quadros')

if __name__ == '__main__':
    m, *a = sys.argv[1:] or ['']
    if m == 'quadros':
        o = []
        for x in a[1:]:
            i, _, fr = x.partition(':'); i = int(i); d = INI.get(i + 1, FIM) - INI[i]
            o += [INI[i] + (float(z[:-1]) if z.endswith('s') else float(z) * d) for z in (fr.split(',') if fr else ('.12', '.5', '.93'))]
        grade_png(o, a[0])
    elif m == 'folha': grade_png([INI[i] + min(te(i, n) + .02, INI.get(i + 1, FIM) - INI[i] - .05) for i in (map(int, a[1:]) if a[1:] else range(N)) for n in range(len(SEG[i]))], a[0])
    elif m == 'trecho': grava(int(a[0]), int(a[1]), a[2])
    elif m == 'tudo': tudo(__file__, round(FIM * FPS), LANG, [int(x) for x in a])
    else: print(__doc__)
