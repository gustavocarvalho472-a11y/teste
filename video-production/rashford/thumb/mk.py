"""mk.py : the three provocative versions of the split thumbnail (Rashford left, Amorim right, shouting across the line)"""
H='''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>.b{position:absolute;white-space:nowrap;line-height:1;padding:4px 22px 12px;transform:rotate(-2.6deg);box-shadow:0 12px 38px rgba(0,0,0,.8)}</style>
<div class="a" style="left:0;top:0;width:720px;height:720px;background:radial-gradient(ellipse 620px 640px at 46% 40%,#d3141f,#4a0408 62%,#140103)"></div>
<div class="a" style="right:0;top:0;width:700px;height:720px;background:radial-gradient(ellipse 560px 620px at 56% 40%,#3b4c66,#10161f 62%,#04060a);clip-path:polygon(13.8% 0,100% 0,100% 100%,0 100%)"></div>
<div class="a" style="left:0;top:0;width:676px;height:720px;overflow:hidden;clip-path:polygon(0 0,100% 0,85.7% 100%,0 100%)"><img class="a" src="cut/%(r)s.png" style="%(rs)s;filter:contrast(1.02) saturate(.74) brightness(1.1) drop-shadow(0 0 30px rgba(0,0,0,.8))"></div>
<div class="a" style="right:0;top:0;width:700px;height:720px;overflow:hidden;clip-path:polygon(13.8% 0,100% 0,100% 100%,0 100%)"><img class="a" src="cut/%(a)s.png" style="%(as)s;filter:contrast(1.16) saturate(1.1) brightness(1.2) drop-shadow(0 0 30px rgba(0,0,0,.8))"></div>
<div class="a" style="left:623px;top:-40px;width:11px;height:820px;background:#fff;transform:rotate(7.65deg);box-shadow:0 0 34px 10px #ff2430"></div>
<div class="a" style="inset:0;background:linear-gradient(transparent 60%%,rgba(4,1,3,.8) 100%%)"></div>%(t)s'''.replace('0 100%)','0 100%%)').replace('100% ','100%% ').replace('100%,','100%%,').replace('.8% ','.8%% ').replace('.7% ','.7%% ').replace('46% 40%','46%% 40%%').replace('56% 40%','56%% 40%%').replace(' 62%',' 62%%')
R=dict(r='ryell',rs='left:-104px;top:4px;width:800px'); A={'a':'ayell','as':'left:-150px;top:6px;width:1010px'}
red='color:#fff;background:#e3101c'; wh='color:#0a0a0a;background:#fff'
V=dict(d=dict(R,**A,t=f'<div class="b" style="left:26px;bottom:50px;font-size:158px;{red}">DROPPED</div><div class="b" style="right:24px;bottom:50px;font-size:158px;{wh}">SACKED</div>'),
 e=dict(R,**A,t=f'<div class="b" style="left:50%;bottom:50px;font-size:150px;transform:translateX(-50%) rotate(-1.8deg);{red}">WHO RUINED UNITED?</div>'))
for k,v in V.items(): open(f'thumb_{k}.html','w').write(H%v)
