"""MADRID 5/10 thumb: the mark Haaland's father gave Real Madrid (Viaplay, 2022: "a five or a six"), same torn photo with the sides swapped"""
import random, sys
random.seed(5); pts = []; y = -20; w = 0
while y < 760:   # torn edge: slow drift + fine teeth
    w = w * .8 + random.uniform(-13, 13); pts.append((690 - .17 * y + w + random.uniform(-4, 4), y)); y += random.uniform(5, 13)
L = ' '.join(f'{a:.0f},{b:.0f}' for a, b in pts); G = 26   # gap opened between the halves
left = f'-10,-20 {L} -10,760'; lp = f'-10,-20 ' + ' '.join(f'{a + random.uniform(5, 15):.0f},{b:.0f}' for a, b in pts) + ' -10,760'
right = '1300,-20 ' + ' '.join(f'{a + G + 22:.0f},{b:.0f}' for a, b in pts) + ' 1300,760'; rp = '1300,-20 ' + ' '.join(f'{a + G + 22 - random.uniform(5, 15):.0f},{b:.0f}' for a, b in pts) + ' 1300,760'
open('thumb/score.html', 'w').write(f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:Barlow;font-weight:900;src:url(../node_modules/@fontsource/barlow-condensed/files/barlow-condensed-latin-900-normal.woff2)}}
*{{margin:0}}body{{width:1280px;height:720px;overflow:hidden;background:#050506;position:relative;font-family:Barlow}}.a{{position:absolute}}</style>
<svg class="a" width="1280" height="720" style="left:0;top:0"><defs>
<clipPath id="l"><polygon points="{left}"/></clipPath><clipPath id="r"><polygon points="{right}"/></clipPath>
<radialGradient id="gl" cx="38%" cy="40%" r="70%"><stop offset="0" stop-color="#3a3d42"/><stop offset="1" stop-color="#0a0b0d"/></radialGradient>
<radialGradient id="gr" cx="70%" cy="38%" r="60%"><stop offset="0" stop-color="#a8d900"/><stop offset=".55" stop-color="#4a6200"/><stop offset="1" stop-color="#0a0c06"/></radialGradient>
<radialGradient id="gr2" cx="25%" cy="38%" r="60%"><stop offset="0" stop-color="#a8d900"/><stop offset=".55" stop-color="#4a6200"/><stop offset="1" stop-color="#0a0c06"/></radialGradient><radialGradient id="gl2" cx="72%" cy="40%" r="60%"><stop offset="0" stop-color="#3a3d42"/><stop offset="1" stop-color="#0a0b0d"/></radialGradient><linearGradient id="d" x1="0" y1="0" x2="0" y2="1"><stop offset=".5" stop-color="#050506" stop-opacity="0"/><stop offset="1" stop-color="#050506" stop-opacity=".92"/></linearGradient>
<filter id="bw"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="linear" slope="1.12" intercept="-.02"/><feFuncG type="linear" slope="1.12" intercept="-.02"/><feFuncB type="linear" slope="1.12" intercept="-.02"/></feComponentTransfer></filter>
<filter id="ct"><feComponentTransfer><feFuncR type="linear" slope="1.12"/><feFuncG type="linear" slope="1.1"/><feFuncB type="linear" slope="1.08"/></feComponentTransfer></filter>
<filter id="sh"><feDropShadow dx="0" dy="0" stdDeviation="16" flood-color="#000" flood-opacity=".9"/></filter></defs>
<g transform="rotate(-1.4 300 360)"><polygon points="{lp}" fill="#f3efe6" filter="url(#sh)"/><g clip-path="url(#l)"><rect x="-20" y="-20" width="1340" height="780" fill="url(#gr2)"/><image href="../assets/photos/cut/haa_face.png" x="-2" y="0" height="790" filter="url(#ct)"/></g></g>
<g transform="rotate(1.6 1000 360)"><polygon points="{rp}" fill="#f3efe6" filter="url(#sh)"/><g clip-path="url(#r)"><rect x="-20" y="-40" width="1360" height="820" fill="url(#gl2)"/><image href="../assets/photos/cut/flo.png" x="614" y="22" height="1000" filter="url(#bw)"/></g></g>
<rect width="1280" height="720" fill="url(#d)"/></svg>
<div class="a" style="left:0;right:0;top:470px;text-align:center;font:900 258px/1 Barlow;white-space:nowrap;word-spacing:-.04em;letter-spacing:-.005em;color:#fff;text-shadow:0 8px 34px rgba(0,0,0,.95),0 0 4px rgba(0,0,0,.6)">MADRID <span style="color:#C6FF00">5/10</span></div>''')
