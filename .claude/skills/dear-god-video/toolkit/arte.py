"""arte.py busca saida.png "veiled woman marble" "angel" ...   procura em domínio público (Met + Cleveland) e monta uma folha numerada
arte.py prepara [nome ...]    lê obras.py do projeto e deixa pronto em cache/: texturas, estátuas recortadas, gravuras coloridas e vídeos
arte.py folha saida.png       mostra tudo que está em cache/ com o nome de usar nas cenas
Tudo que já existe em cache/ é pulado; apague o arquivo para refazer."""
import sys, os, io, json, subprocess, urllib.request as u, urllib.parse as p, concurrent.futures as cf, numpy as np
from PIL import Image, ImageDraw, ImageFilter
Image.MAX_IMAGE_PIXELS = None
S = os.path.join(os.environ['DGV'], ''); C = S + 'cache/'; AQUI = os.path.dirname(os.path.abspath(__file__)); BUSCA = S + 'arte/busca.json'
os.makedirs(C, exist_ok=True); os.makedirs(S + 'arte', exist_ok=True); ACERVO = json.load(open(AQUI + '/acervo.json')); H = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
RAMP = {   # sombras → luzes: dá a mesma família de cor a obras de épocas diferentes
    'noite': ['#070819', '#1B2A8C', '#FF7A3C', '#FFE3B0'], 'sangue': ['#14040A', '#7A1420', '#F0471F', '#FFD9A0'], 'lapis': ['#060818', '#17257F', '#4F74E8', '#F3EBDA'],
    'ouro': ['#120A08', '#6B2A12', '#E79A2B', '#FFF0C8'], 'velino': ['#2A130C', '#A8481F', '#EBC98F', '#FBF1DC']}
def web(url, js=False, t=60):
    for k in range(3):
        try: b = u.urlopen(u.Request(url.replace(' ', '%20'), headers={'User-Agent': 'Mozilla/5.0 (compatible; art-research/1.0)'}), timeout=t).read(); return json.loads(b) if js else b
        except Exception as e: er = e
    if js: return {}
    raise RuntimeError(f'não baixou {url}: {er}')
MET = 'https://collectionapi.metmuseum.org/public/collection/v1/objects/'; CMA = 'https://openaccess-api.clevelandart.org/api/artworks/'
def met(i): a = web(MET + str(i), True, 25); return a.get('isPublicDomain') and a.get('primaryImage') and dict(id=f'MET_{i}', titulo=a['title'], autor=a.get('artistDisplayName', ''), data=a['objectDate'], url=a['primaryImage'], mini=a['primaryImageSmall'])
def cma(a):
    im = a.get('images') or {}; k = im.get('print') or im.get('web')
    if a.get('share_license_status', 'CC0') == 'CC0' and k: return dict(id=f"CMA_{a['id']}", titulo=a['title'], autor=((a.get('creators') or [{}])[0] or {}).get('description', ''), data=a.get('creation_date'), url=k['url'], mini=im['web']['url'])
def busca(saida, *Q):
    d = json.load(open(BUSCA)) if os.path.exists(BUSCA) else {}; R = []
    with cf.ThreadPoolExecutor(8) as e:
        for q, z in zip(Q, e.map(lambda q: web('https://collectionapi.metmuseum.org/public/collection/v1.1/search?hasImages=true&isPublicDomain=true&limit=10&q=' + p.quote(q), True), Q)): R += [i for i in (z.get('objectIDs') or [])[:10]]
        O = [x for x in e.map(met, dict.fromkeys(R)) if x]
        for z in e.map(lambda q: web(CMA + '?cc0&has_image=1&limit=10&q=' + p.quote(q), True), Q): O += [x for x in map(cma, z.get('data', [])) if x]
        O = list({x['id']: x for x in O}.values())
        def mini(x):
            try: return Image.open(io.BytesIO(web(x['mini']))).convert('RGB')
            except Exception: return None
        B = list(e.map(mini, O))
    n = 10; W = Image.new('RGB', (n * 200, max(1, -(-len(O) // n)) * 250), '#222'); g = ImageDraw.Draw(W)
    for k, (x, b) in enumerate(zip(O, B)):
        X, Y = k % n * 200, k // n * 250; b and (b.thumbnail((196, 206)), W.paste(b, (X, Y))); g.text((X, Y + 208), x['id'], fill='#fd0'); g.text((X, Y + 222), x['titulo'][:32].encode('latin-1', 'replace').decode('latin-1'), fill='white'); d[x['id']] = x
    W.save(saida); json.dump(d, open(BUSCA, 'w'), ensure_ascii=False, indent=0); print(len(O), 'obras em', saida, '· use o id (MET_… / CMA_…) em obras.py')
def acha(i):
    if i in ACERVO: return ACERVO[i]
    d = json.load(open(BUSCA)) if os.path.exists(BUSCA) else {}
    x = d.get(i) or next((v for v in ACERVO.values() if v['id'] == i), None) or (met(i[4:]) if i.startswith('MET_') else cma(web(CMA + i[4:], True).get('data', {})) if i.startswith('CMA_') else None)
    assert x, f'{i}: não achei ou não é domínio público'; return x
def baixa(i, lado):
    f = S + f'arte/{acha(i)["id"]}.jpg'
    if not os.path.exists(f): im = Image.open(io.BytesIO(web(acha(i)['url'], t=120))).convert('RGB'); im.thumbnail((3000, 3000)); im.save(f, quality=94)
    im = Image.open(f); im.thumbnail((lado, lado)); return im
def gmap(a, r, g=1.):
    y = (a @ [.299, .587, .114]) / 255; lo, hi = np.percentile(y, [1, 99]); y = np.clip((y - lo) / (hi - lo + 1e-6), 0, 1) ** g; s = np.linspace(0, 1, 4); c = np.stack([H(x) for x in RAMP[r]]); return np.stack([np.interp(y, s, c[:, k]) for k in range(3)], -1).astype(np.uint8)
def gravura(n, v):
    if v is None or isinstance(v, str): a = acha(v or n); v = (v or n, a.get('corte', (0, 0, 1, 1)), a.get('rampa'), a.get('gama', 1))
    i, b, r, g = v; im = baixa(i, 2900); w, h = im.size; im = im.crop((int(b[0] * w), int(b[1] * h), int(b[2] * w), int(b[3] * h))); im.thumbnail((2500, 2500)); im = Image.fromarray(gmap(np.asarray(im, float), r, g)) if r else im; im.save(C + n + '.png', compress_level=1)
_s = None
def estatua(n, i):
    """recorta e reacende: sombra quase preta, meio-tom de cobre, luz creme vinda da esquerda"""
    global _s
    from rembg import new_session, remove
    _s = _s or new_session('isnet-general-use', providers=['CPUExecutionProvider']); im = baixa(i or n, 1900); st = np.array([[10, 5, 6], [74, 28, 16], [196, 120, 62], [246, 214, 164], [255, 247, 230]], float)
    m = remove(im, session=_s, only_mask=True).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1)); a = np.asarray(im.filter(ImageFilter.UnsharpMask(3, 70, 2)), float); M = np.asarray(m, float) / 255
    y = (a @ [.299, .587, .114]) / 255; v = y[M > .8]; lo, hi = np.percentile(v, [1.5, 99.2]); y = np.clip((y - lo) / (hi - lo), 0, 1); h, w = y.shape; xx = np.linspace(0, 1, w)[None]; yy = np.linspace(0, 1, h)[:, None]
    y = np.clip(y ** 1.35 * (.52 + .68 * np.clip(1.15 * (1 - xx) + .25 * (1 - yy), 0, 1)), 0, 1); g = np.stack([np.interp(y, [0, .25, .58, .85, 1], st[:, q]) for q in range(3)], -1)
    o = Image.fromarray(np.dstack([g, M * 255]).astype(np.uint8)); o.crop(m.point(lambda v: 255 * (v > 40)).getbbox()).save(C + n + '.png', compress_level=1)
def video(n, v):
    url, ss, d, r, g = v; f = S + f'arte/{n}.mp4'; D = C + n + '/'; os.makedirs(D, exist_ok=True)
    if not os.path.exists(f): open(f, 'wb').write(web(url, t=180))
    q = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(ss), '-t', str(d), '-i', f, '-vf', 'fps=24,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE); k = 0; L = None
    while len(b := q.stdout.read(1920 * 1080 * 3)) == 1920 * 1080 * 3:
        A = np.frombuffer(b, np.uint8).reshape(1080, 1920, 3)
        if r:
            y = (A @ np.array([.299, .587, .114], np.float32)) / 255; L = np.percentile(y, [1, 99.5]) if L is None else L; y = np.clip((y - L[0]) / (L[1] - L[0]), 0, 1) ** g; c = np.stack([H(x) for x in RAMP[r]])
            A = np.stack([np.interp(np.linspace(0, 1, 256), np.linspace(0, 1, 4), c[:, z]) for z in range(3)], -1).astype(np.uint8)[(y * 255).astype(np.uint8)]
        Image.fromarray(A).save(D + f'{k:04d}.jpg', quality=92); k += 1
    assert k > 24, f'{n}: vídeo com {k} quadros'
def prepara(*so):
    sys.path.insert(0, S); import obras as O
    if not os.path.exists(C + 'grao5.png') or not os.path.exists(C + 'f_vermelho.png'): import fundos; fundos.tudo(C)
    q = lambda d: [(n, v) for n, v in d.items() if (not so or n in so) and not (os.path.exists(C + n + '.png') or os.path.exists(C + n + '/0030.jpg'))]; E, G, V = q(getattr(O, 'ESTATUAS', {})), q(getattr(O, 'GRAVURAS', {})), q(getattr(O, 'VIDEOS', {})); er = []
    def t(f, n, v):
        try: f(n, v)
        except Exception as e: er.append(f'{n}: {e}')
    with cf.ThreadPoolExecutor(4) as e: list(e.map(lambda z: t(*z), [(gravura, *x) for x in G] + [(video, *x) for x in V] + [(lambda n, v: baixa(v or n, 1900), *x) for x in E]))
    for n, v in E: t(estatua, n, v)
    print('pronto:', len(E), 'estátuas ·', len(G), 'gravuras ·', len(V), 'vídeos'); er and sys.exit('FALHOU\n' + '\n'.join(er))
def folha(saida):
    N = sorted(f[:-4] for f in os.listdir(C) if f.endswith('.png') and not f.startswith(('grao', 'fibra'))) + sorted(d for d in os.listdir(C) if os.path.exists(C + d + '/0010.jpg')); n = 10; W = Image.new('RGB', (n * 200, -(-len(N) // n) * 240), '#7A1420'); g = ImageDraw.Draw(W)
    for k, x in enumerate(N): im = Image.open(C + (x + '.png' if os.path.exists(C + x + '.png') else x + '/0010.jpg')).convert('RGBA'); im.thumbnail((194, 216)); X, Y = k % n * 200, k // n * 240; W.paste(im, (X, Y + 14), im); g.text((X + 2, Y), x, fill='white')
    W.save(saida); print(len(N), 'imagens em', saida)
if __name__ == '__main__': f = {'busca': busca, 'prepara': prepara, 'folha': folha}.get((sys.argv + [''])[1]); f(*sys.argv[2:]) if f else print(__doc__)
