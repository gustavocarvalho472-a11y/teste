// Slide de virada em pintura digital. uso: node pintura.js saida-pintura
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const out=process.argv[2]||'saida-pintura',F='protest-revolution';fs.mkdirSync(out,{recursive:true});
const u=(p,m)=>`data:${m};base64,${fs.readFileSync(path.join(__dirname,p)).toString('base64')}`;
const L='#d3fb4f',num=(t,x,y,s)=>`<text x="${x}" y="${y}" transform="rotate(-5 ${x} ${y})" font-family="B" font-size="${s}" letter-spacing="3" fill="#fff" stroke="#fff" stroke-width="9" stroke-linejoin="round" filter="url(#p)">${t}</text>`;
const fr=(a,x,y,c=L)=>a.map((t,i)=>`<text x="${x}" y="${y+i*38}" font-family="A" font-size="31" letter-spacing="5" fill="${c}">${t}</text>`).join('');
const html=`<style>@font-face{font-family:B;src:url(${u(`fontes/${F}.ttf`,'font/ttf')})}@font-face{font-family:A;src:url(${u('fontes/anton.ttf','font/ttf')})}*{margin:0}body>*{position:absolute;left:0;top:0;width:1080px;height:1350px}</style>
<img src="${u('pintura/virada-1.jpg','image/jpeg')}">
<svg viewBox="0 0 1080 1350"><defs><filter id="p" x="-10%" y="-20%" width="120%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".012 .22" numOctaves="3" seed="4" result="n"/><feColorMatrix in="n" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -8 6.100" result="r"/><feDisplacementMap in="SourceGraphic" in2="n" scale="9" result="d"/><feComposite in="d" in2="r" operator="in" result="t"/><feDropShadow in="t" dx="0" dy="4" stdDeviation="9" flood-color="#1b1147" flood-opacity=".55"/></filter>
<linearGradient id="g" x2="0" y2="1"><stop stop-color="#1a1250" stop-opacity="0"/><stop offset="1" stop-color="#1a1250" stop-opacity=".78"/></linearGradient></defs>
<rect y="300" width="1080" height="244" fill="url(#g)"/>
${num('2026',64,520,142)}${fr(['TERMINE COM','JESUS CRISTO'],440,466)}
${num('2027',64,768,160)}${fr(['COMECE COM','JESUS CRISTO'],72,832)}</svg>
<div style="background:${L};-webkit-mask:url(${u('pintura/spray.webp','image/webp')}) 0 0/1080px 1350px"></div>`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:`${out}/pintura-1.jpg`,type:'jpeg',quality:95});await b.close()})();
