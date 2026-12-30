// Carrossel da virada em ilustracao vetorial. uso: node virada.js saida-virada
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const out=process.argv[2]||'saida-virada';fs.mkdirSync(out,{recursive:true});
const f64=p=>fs.readFileSync(path.join(__dirname,p)).toString('base64');
let seed=7;const r=()=>(seed=(seed*16807)%2147483647)/2147483647;
const estrelas=(n,x0,y0,x1,y1)=>Array.from({length:n},()=>`<circle cx="${x0+r()*(x1-x0)}" cy="${y0+r()*(y1-y0)}" r="${(.8+r()*1.7).toFixed(1)}" fill="#fff" opacity="${(.2+r()*.6).toFixed(2)}"/>`).join('');
// nuvem chapada: base reta com topos redondos
const nuvem=(x,y,s,c,o=1)=>`<g transform="translate(${x} ${y}) scale(${s})" fill="${c}" opacity="${o}"><path d="M-150 40a38 38 0 0 1 10-74a62 62 0 0 1 104-40a78 78 0 0 1 134 26a48 48 0 0 1 60 36a27 27 0 0 1-8 52z"/></g>`;
const t=(s,x,y,z,a='middle')=>`<text x="${x}" y="${y}" font-size="${z}" text-anchor="${a}" fill="#fbf8f1">${s}</text>`;
const aviao=`<g transform="translate(505 262) rotate(-24)">
 <path d="M10 -14L-62 -150h34L82 -14z" fill="#160d14"/>
 <path d="M-196 -12l-46-62h26l62 58z" fill="#160d14"/>
 <path d="M-226 4c0-16 30-20 60-21H170c44 0 76 12 88 21c-12 10-44 20-88 20H-150c-46 0-76-8-76-20z" fill="#21131c"/>
 <path d="M-226 4c40 8 400 10 484 0c-12 10-44 20-88 20H-150c-46 0-76-8-76-20z" fill="#120a10"/>
 <path d="M30 10L-70 168h38L108 12z" fill="#120a10"/>
 <path d="M-172 10l-44 46h24l66-44z" fill="#120a10"/>
 <rect x="-24" y="-78" width="52" height="20" rx="10" fill="#120a10"/><rect x="-14" y="72" width="54" height="21" rx="10" fill="#0d070b"/>
 <g fill="#f3b77c" opacity=".85">${Array.from({length:17},(_,i)=>`<rect x="${-120+i*17}" y="-7" width="6" height="7" rx="3"/>`).join('')}</g>
 <path d="M206 -10c18 1 30 4 38 9h-30z" fill="#f3b77c" opacity=".85"/></g>`;
// homem ajoelhado de perfil, virado para a direita, cabeca baixa e maos juntas
const orando=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})">
 <path d="M-128 222c-16 0-26-10-22-24l10-26c4-9 14-10 22-6l26 24l96 2v30z" fill="#1c2232"/>
 <path d="M-94 196C-96 150-70 112-28 108L42 122C74 140 84 170 78 222H-84c-8-6-10-16-10-26z" fill="#2b3550"/>
 <path d="M-94 196C-40 176 10 180 40 222H-84c-8-6-10-16-10-26z" fill="#222a41"/>
 <path d="M-62 130C-74 60-58-26-8-60C18-76 48-66 56-42C68 0 60 70 50 134C16 146-34 146-62 130z" fill="#c9793f"/>
 <path d="M56-42C68 0 60 70 50 134C42 137 33 139 24 140C36 80 40 10 26-66C40-66 52-56 56-42z" fill="#f0a75c"/>
 <path d="M18-66L30-94L60-80L52-48z" fill="#8a4f33"/>
 <g transform="rotate(24 52 -112)"><path d="M18-118a37 40 0 0 1 74-6l2 16l9 15c2 4-1 6-5 6l-4 1l-1 18c0 7-6 10-13 9l-18-2l-6 8L28-72C20-86 18-100 18-118z" fill="#a9633f"/>
 <path d="M14-104C6-150 40-172 68-164C90-160 98-144 92-130C78-138 66-134 62-122C58-112 50-108 48-98C46-88 38-80 28-76C18-84 15-94 14-104z" fill="#17131c"/></g>
 <path d="M2-30C-10-10-2 40 18 62L88 34L78 12L42 20L36-24z" fill="#dd8f4b"/>
 <path d="M74 10L112-34c5-6 15-4 16 4c1 5 0 9-3 13L92 38z" fill="#a9633f"/></g>`;
const s1=`<defs><linearGradient id="a" x2=".7" y2="1"><stop stop-color="#1a1424"/><stop offset=".55" stop-color="#4b2530"/><stop offset="1" stop-color="#8d4333"/></linearGradient>
<linearGradient id="b" y2="1" x2="0"><stop stop-color="#070a14"/><stop offset="1" stop-color="#141c31"/></linearGradient>
<linearGradient id="l" y2="1" x2="0"><stop stop-color="#f6c886" stop-opacity=".34"/><stop offset="1" stop-color="#f6c886" stop-opacity=".03"/></linearGradient>
<clipPath id="c1"><rect width="1080" height="678"/></clipPath></defs>
<g clip-path="url(#c1)"><rect width="1080" height="678" fill="url(#a)"/>${estrelas(30,0,0,1080,260)}
${nuvem(930,215,1.1,'#6d3535',.5)}${nuvem(130,330,1.3,'#3a1f2c',.7)}${nuvem(960,640,2.2,'#a3513a',.55)}${nuvem(560,700,2.4,'#6f3434',.75)}${nuvem(120,690,2,'#4a2631',.95)}${aviao}</g>
<rect y="678" width="1080" height="672" fill="url(#b)"/>${estrelas(70,0,690,1080,1150)}
<path d="M600 678h170L980 1270H330z" fill="url(#l)"/><path d="M650 678h70L850 1270H480z" fill="url(#l)"/>
<path d="M0 1262C260 1236 760 1236 1080 1262V1350H0z" fill="#0b101d"/><ellipse cx="620" cy="1272" rx="250" ry="15" fill="#f6c886" opacity=".16"/>
${orando(610,1085,.86)}
${t('2026',540,500,74)}${t('Termine com Jesus Cristo',540,556,50)}${t('2027',540,800,74)}${t('Comece com Jesus Cristo',540,856,50)}`;
const grama=(n,x0,x1,y,c)=>{let g='';for(let i=0;i<n;i++){const x=x0+r()*(x1-x0),b=y(x)+r()*70,h=9+r()*13;g+=`<path d="M${x} ${b}q${r()*4} ${-h*.6} ${r()*8-2} ${-h}" stroke="${c}" stroke-width="2.4" fill="none" stroke-linecap="round" opacity="${.3+r()*.6}"/>`}return g};
const s2=`<defs><linearGradient id="g" y2="1" x2="0"><stop stop-color="#08181a"/><stop offset="1" stop-color="#17403a"/></linearGradient>
<linearGradient id="h" x1="1" x2="0" y2=".5"><stop stop-color="#f2b23f"/><stop offset=".45" stop-color="#a98a2c"/><stop offset="1" stop-color="#2f5a30"/></linearGradient></defs>
<rect width="1080" height="1350" fill="url(#g)"/>${estrelas(45,0,0,1080,330)}
<path d="M0 470C300 400 700 330 1080 190V1350H0z" fill="#0f2c2a"/><path d="M0 700C260 700 640 600 1080 470V1350H0z" fill="#143a30"/>
<path d="M0 960C300 930 700 860 1080 730V1350H0z" fill="url(#h)"/>
<path d="M0 1120C330 1090 760 1050 1080 930V1350H0z" fill="#1b4a2d"/><path d="M0 1240C360 1190 760 1210 1080 1110V1350H0z" fill="#0d2a1f"/>
${grama(150,20,1060,x=>940-x*.13+(x>700?-(x-700)*.12:0),'#ffe08a')}${grama(130,10,1070,x=>1145-x*.12,'#3f7d3d')}
<path d="M536 962L200 1046l-26-14z" fill="#14351f" opacity=".6"/>
<g transform="translate(540 962) scale(1.12)"><path d="M-17-84h34l-3 82h-12l-2-60l-3 60h-12z" fill="#1b2235"/><path d="M-15-4h15v6h-15zM2-4h17v6H2z" fill="#0d101a"/>
<path d="M-22-152c2-12 42-12 44 0l5 74h-54z" fill="#d9d2c0"/><path d="M6-161c10 1 15 4 16 9l5 74H4z" fill="#fff0c8"/><path d="M-22-150l-9 68h9l6-50zM22-150l10 68h-9l-7-50z" fill="#b9b09c"/>
<rect x="-6" y="-172" width="12" height="16" fill="#9a5b3c"/><circle cy="-184" r="17" fill="#a9633f"/><path d="M-18-182c-3-26 36-27 36-2c-6-5-10-6-16-5c-6 2-7 12-9 18c-7 0-10-5-11-11z" fill="#17131c"/></g>
${t('2026',180,338,74,'start')}${t('Olhe para trás e agradeça a Jesus',182,402,47,'start')}${t('2027',180,503,74,'start')}${t('Olhe para frente e confie em Jesus',182,567,47,'start')}`;
const s3=`<defs><linearGradient id="s" y2="1" x2="0"><stop stop-color="#1d1838"/><stop offset=".32" stop-color="#5a2f56"/><stop offset=".5" stop-color="#c4553f"/><stop offset=".575" stop-color="#f59a44"/><stop offset=".6" stop-color="#8b3f48"/><stop offset="1" stop-color="#231932"/></linearGradient>
<linearGradient id="w" x2="1" y1="1" y2="0"><stop stop-color="#6f6480"/><stop offset="1" stop-color="#d9b6a8"/></linearGradient>
<linearGradient id="n" y2="1" x2="0"><stop stop-color="#e3e1e8"/><stop offset="1" stop-color="#8b8894"/></linearGradient><linearGradient id="o" y2="1" x2="0"><stop stop-color="#ffd980"/><stop offset="1" stop-color="#e29a2b"/></linearGradient>
<clipPath id="j"><rect x="84" y="46" width="912" height="1258" rx="420"/></clipPath></defs>
<rect width="1080" height="1350" fill="#1a1116"/><rect x="26" y="-8" width="1028" height="1366" rx="478" fill="#2b1c22"/><rect x="48" y="14" width="984" height="1322" rx="456" fill="#3d282d"/><rect x="66" y="30" width="948" height="1290" rx="438" fill="#120b10"/>
<g clip-path="url(#j)"><rect width="1080" height="1350" fill="url(#s)"/>${estrelas(45,120,60,960,420)}
<path d="M600 232a48 48 0 1 1-62 62a50 50 0 0 0 62-62z" fill="#fbeed6" transform="translate(-22 -10)"/>
${nuvem(250,850,1,'#a94d4b',.8)}${nuvem(820,840,1.2,'#b85a4a',.8)}${nuvem(540,880,1.3,'#8d4250',.95)}${nuvem(900,1000,1.7,'#6b3550')}${nuvem(190,1000,1.6,'#5d3050')}${nuvem(560,1110,2.1,'#4a2947')}${nuvem(930,1230,2.2,'#6d3a52')}${nuvem(160,1250,2.2,'#38223f')}
<path d="M60 1050C240 990 380 940 486 926L548 806L570 806L548 936C520 1010 330 1200 130 1330H60z" fill="url(#w)"/><path d="M486 926L548 806L570 806L548 936z" fill="#efcdb4"/>
<path d="M60 1110C250 1040 400 975 530 950M100 1290C290 1150 430 1040 540 948" stroke="#3a2f49" stroke-width="4" fill="none" opacity=".6"/>
</g>
<g font-family="Num" font-size="104" text-anchor="start"><text x="424" y="560" fill="url(#n)">202</text><text x="597.500" y="560" fill="#b57f2a">6</text><text x="597.500" y="482" fill="url(#o)">7</text></g>
${t('Jesus, faz do próximo ano',540,626,52)}${t('um ano melhor para todos.',540,682,52)}`;
const html=s=>`<style>@font-face{font-family:C;src:url(data:font/ttf;base64,${f64('fontes/CrimsonText-600.ttf')})}@font-face{font-family:Num;src:local('Nimbus Sans Bold'),local('NimbusSans-Bold')}*{margin:0}svg{display:block;font-family:C}</style><svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350">${s}</svg>`;
(async()=>{const b=await chromium.launch();await Promise.all([s1,s2,s3].map(async(s,i)=>{const p=await b.newPage({viewport:{width:1080,height:1350}});await p.setContent(html(s));await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${out}/virada-${i+1}.jpg`,type:'jpeg',quality:95})}));await b.close()})();
