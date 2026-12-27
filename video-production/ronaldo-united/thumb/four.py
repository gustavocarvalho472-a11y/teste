"""thumb/four.py : the four replacements composed as one transparent picture (1920x1080 canvas) -> assets/cut/four.png ; Ronaldo -> assets/cut/ron_l.png"""
from PIL import Image, ImageFilter
S = 1.5; C = Image.new('RGBA', (1920, 1080))
# file, head box measured on a 226x326 fit (x0, x1, y0, y1), target head height, head centre x, head top (in 1280x720 units)
J = [('w05', 60, 108, 2, 55, 215, 735, 34), ('z13', 48, 115, 0, 62, 238, 1010, 22), ('h19', 8, 98, 2, 118, 236, 868, 160), ('s16', 78, 152, 2, 100, 222, 1172, 128)]
for f, x0, x1, y0, y1, hh, cx, top in J:
    i = Image.open(f'assets/cut/{f}.png').convert('RGBA'); k = min(226 / i.width, 326 / i.height); s = hh * S / ((y1 - y0) / k)
    i = i.resize((int(i.width * s), int(i.height * s)), Image.LANCZOS); X = int(cx * S - (x0 + x1) / 2 / k * s); Y = int(top * S - y0 / k * s)
    sh = Image.new('RGBA', C.size); a = Image.new('L', C.size); a.paste(i.getchannel('A'), (X, Y)); sh.putalpha(a.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * .85))); C = Image.alpha_composite(C, sh)
    L = Image.new('RGBA', C.size); L.paste(i, (X, Y)); C = Image.alpha_composite(C, L)
C.save('assets/cut/four.png')
