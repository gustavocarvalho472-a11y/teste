// Carrossel em colagem grafica. uso: node colagem.js saida-colagem
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const out=process.argv[2]||'saida-colagem';fs.mkdirSync(out,{recursive:true});
const u=(p,m)=>`data:${m};base64,${fs.readFileSync(path.join(__dirname,p)).toString('base64')}`,png=n=>u(`colagem/${n}.webp`,'image/webp');
const PAPEL='#ecdac5',TINTA='#2d2c2f';
const rabisco=(x,y,s,c,r=0)=>`<path transform="translate(${x} ${y}) rotate(${r}) scale(${s})" d="M0 8C70-4 190-6 262 3C190 6 90 12 34 21C110 14 200 14 246 19C190 22 130 27 96 34" fill="none" stroke="${c}" stroke-width="3.4" stroke-linecap="round"/>`;
const selo=(id,x,y,t,c)=>`<g transform="translate(${x} ${y})"><path id="${id}" d="M0-46a46 46 0 1 1-.1 0" fill="none"/><text font-family="G6" font-size="19.500" letter-spacing=".4" fill="${c}"><textPath href="#${id}" textLength="284">${t}</textPath></text></g>`;
const coroa=(x,y,s,c)=>`<g transform="translate(${x} ${y}) scale(${s})" fill="none" stroke="${c}" stroke-width="2.600" stroke-linecap="round"><path d="M0-34C24-36 38-14 33 6C28 30-2 40-22 26C-42 10-36-26-6-33"/><path d="M4-28C26-24 34 4 18 20C0 36-30 24-31-2C-32-20-14-34 4-28"/><path d="M-2-38C30-34 42 2 24 24C8 40-26 34-34 10"/>${[0,40,85,130,170,215,260,310].map(a=>`<path transform="rotate(${a})" d="M0-34l7-12"/>`).join('')}</g>`;
const cruz=(x,y,s,c)=>`<g transform="translate(${x} ${y}) scale(${s})" fill="none" stroke="${c}" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"><path d="M-5-30h10v18h17v10H5v34h-10V-2h-17v-10h17z"/>${[-60,-30,0,30,60].map(a=>`<path transform="translate(0 -7) rotate(${a})" d="M0-32v-11"/>`).join('')}</g>`;
const S=[
 {bl:'#4b9f86',sp:'#ee6552',img:'maos',w:860,x:170,y:446,rect:[318,120,444,1230],sprays:[[1,560,170,520],[2,80,760,560]],
  cap:'R',capF:'Pinyon',capS:470,capX:14,capY:640,resto:'ecomeço',tx:296,ty:640,ts:178,q:[[700,150,44],[330,1040,64]],
  esq:['Termine 2026 com Jesus.','Comece 2027 com Jesus.'],ex:70,ey:718,dir:'',seloCor:TINTA,selo:'Recomeço - Recomeço - ',sel:[[965,330],[125,900]],ic:[[coroa,960,150,1.1],[cruz,120,190,1.1]]},
 {bl:'#ee6552',sp:'#4b9f86',img:'margaridas',w:820,x:150,y:120,rect:[318,0,444,1210],sprays:[[2,610,760,540],[1,30,130,430]],
  cap:'G',capF:'Pinyon',capS:470,capX:30,capY:1105,resto:'ratidão',tx:312,ty:1105,ts:215,q:[[336,60,60],[740,1188,44]],
  esq:['2026: olhe para trás','e agradeça a Jesus.'],ex:70,ey:1200,dir:'em tudo',capEscura:1,selo:'Obrigado - Obrigado - ',sel:[[960,690],[125,690]],ic:[[cruz,960,130,1.1],[coroa,120,110,1.1]]},
 {bl:'#e9a93c',sp:'#ee6552',img:'garca',w:1010,x:35,y:105,rect:[318,120,444,1110],sprays:[[1,30,90,520],[2,590,800,500]],
  cap:'C',capF:'Pinyon',capS:470,capX:14,capY:985,resto:'onfiança',tx:268,ty:985,ts:195,q:[[330,1140,64],[740,900,0]],
  esq:['2027: olhe para frente','e confie em Jesus.'],ex:70,ey:1096,dir:'sem medo',selo:'Confia - Confia - Confia - ',sel:[[960,330],[125,1245]],ic:[[coroa,130,170,1.1],[cruz,950,1240,1.1]]}];
const titulo=(s,c)=>`<text opacity="${c==PAPEL&&s.capEscura?0:1}" x="${s.capX}" y="${s.capY+12}" font-family="${s.capF}" font-size="${s.capS}" fill="${c}">${s.cap}</text><text x="${s.tx}" y="${s.ty}" font-family="G8" font-size="${s.ts}" letter-spacing="${-s.ts*.055}" fill="${c}">${s.resto}</text>`;
const html=s=>`<style>@font-face{font-family:G8;src:url(${u('fontes/inter-tight-800.ttf','font/ttf')})}@font-face{font-family:G6;src:url(${u('fontes/inter-tight-600.ttf','font/ttf')})}@font-face{font-family:Pinyon;src:url(${u('fontes/pinyon-script-400.ttf','font/ttf')})}
*{margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:${PAPEL}}body>*{position:absolute;left:0;top:0}
.sp{-webkit-mask-size:100% 100%}.m{width:1080px;height:1350px;-webkit-mask:url(${png(s.img)}) no-repeat ${s.x}px ${s.y}px/${s.w}px auto}</style>
<div style="left:${s.rect[0]}px;top:${s.rect[1]}px;width:${s.rect[2]}px;height:${s.rect[3]}px;background:${s.bl}"></div>
${s.sprays.map(([n,x,y,w])=>`<div class="sp" style="left:${x}px;top:${y}px;width:${w}px;height:${w}px;background:${s.sp};-webkit-mask-image:url(${png('spray'+n)})"></div>`).join('')}
<svg width="1080" height="1350">${titulo(s,TINTA)}</svg>
<img src="${png(s.img)}" style="left:${s.x}px;top:${s.y}px;width:${s.w}px">
<div class="m"><svg width="1080" height="1350">${titulo(s,PAPEL)}</svg></div>
<svg width="1080" height="1350">${s.q.map(([x,y,w])=>`<rect x="${x}" y="${y}" width="${w}" height="${w}" fill="${s.sp}"/>`).join('')}
<g class="inf"></g>${rabisco(s.ex-14,s.ey+42,1,s.sp)}${s.dir?rabisco(790,s.ey+24,.9,s.sp,-2):''}
${s.sel.map(([x,y],i)=>selo('c'+i,x,y,s.selo,s.seloCor||s.sp)).join('')}${s.ic.map(([f,...a])=>f(...a,TINTA)).join('')}</svg>
<svg width="1080" height="1350" font-family="G8" fill="${TINTA}" letter-spacing="-.6">${s.esq.map((l,i)=>`<text x="${s.ex}" y="${s.ey+i*32}" font-size="29">${l}</text>`).join('')}<text x="1000" y="${s.ey+10}" font-size="40" text-anchor="end" letter-spacing="-1.500">${s.dir}</text></svg>
<img src="${u('colagem/papel.jpg','image/jpeg')}" style="width:1080px;height:1350px;mix-blend-mode:multiply">`;
(async()=>{const b=await chromium.launch();await Promise.all(S.map(async(s,i)=>{const p=await b.newPage({viewport:{width:1080,height:1350}});await p.setContent(html(s));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:`${out}/colagem-${i+1}.jpg`,type:'jpeg',quality:95})}));await b.close()})();
