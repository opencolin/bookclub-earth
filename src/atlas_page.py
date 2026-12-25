import json
m=json.load(open('cache/map.json'))
T='''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Golden trade roads map</title>
<meta name="claude:search" content="Zoomable historical atlas of the trans-Saharan gold and salt trade that works like an online street map. Browse cities, peoples, kingdoms, caravan roads and conflicts from 146 BC to 1861, ask for caravan directions between towns, and jump from any place to the related pages of Bovill's The Golden Trade of the Moors. Drawn in ultramarine, saffron and crimson like an old sea chart.">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya+Sans:ital,wght@0,400;0,500;0,700;1,500&family=Almendra:ital,wght@0,400;0,700;1,400&display=swap">
<style>
:root{color-scheme:dark;--sea:#16357a;--deep:#102a63;--red:#8f1734;--gold:#ffd34d;--pale:#fff3cf;--st:env(safe-area-inset-top,0px);--sb:env(safe-area-inset-bottom,0px)}
*{box-sizing:border-box;min-width:0}
html,body{height:100%}body{margin:0;background:var(--sea);color:var(--pale);font:17px/1.4 'Alegreya Sans',system-ui,sans-serif;overflow:hidden}
button,input{font:inherit;color:inherit}button{cursor:pointer}h1{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
:focus-visible{outline:3px solid var(--gold);outline-offset:2px}[hidden]{display:none!important}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
#st{position:fixed;inset:0;overflow:hidden}
#map{display:block;width:100%;height:100%;touch-action:none;cursor:grab;user-select:none;-webkit-user-select:none}
#labs .p,#roads g{cursor:pointer}.off{display:none}
.sel text{stroke:#fff!important;stroke-width:7px!important;fill:#a3122f!important}
.rb{stroke:#f6dc97;opacity:.8}.rl{stroke:#d2301c}.rh{stroke:transparent;pointer-events:stroke}
.dim #roads g:not(.on) .rl,.dim #roads g:not(.on) .rb{opacity:.18}.m-c #roads .rl{opacity:.35}
#rnames{display:none}.m-r #rnames{display:inline}.rn{font-family:'Alegreya Sans',sans-serif;font-weight:700;fill:#a3122f;stroke:#fff3cf;pointer-events:none}
#camp{display:none}.m-c #camp,.camp #camp{display:inline}.cb{stroke:#fff3cf;opacity:.8}.cl{stroke:#2a1740}#camp{pointer-events:none}.camp #camp g:not(.on){opacity:.12}
.later{opacity:.28}
#wz ellipse{fill:#ffd34d55;stroke:#a3122f;stroke-width:3;stroke-dasharray:9 6}#wz{pointer-events:none}#wz text{font:700 18px 'Alegreya Sans',sans-serif;fill:#a3122f;stroke:#fff;stroke-width:5}
#dir{fill:none;stroke:#1250d8;stroke-linecap:round;stroke-linejoin:round;pointer-events:none}#dib{fill:none;stroke:#fff;stroke-linecap:round;stroke-linejoin:round;pointer-events:none}
</style><style id="dyn"></style></head><body>
<h1>The Golden Trade Roads</h1>
<div id="st"><svg id="map" role="img" aria-label="Map of North and West Africa with caravan roads, peoples and conflicts">@@BODY@@</svg></div>
<style>
#top{position:fixed;left:12px;right:12px;top:calc(12px + var(--st));max-width:420px;z-index:3}
#bar{display:flex;background:var(--red);border:2px solid var(--gold);border-radius:26px;overflow:hidden;box-shadow:0 3px 0 #0a1c45}
#q{flex:1;height:48px;border:0;background:none;padding:0 4px 0 18px;font-size:17px}#q::placeholder{color:#ffd9c0;opacity:1}#q:focus{outline:0}#bar:focus-within{outline:3px solid #fff}
#bar button{height:48px;padding:0 16px;border:0;border-left:1px solid #c0566c;background:none}
#modes{position:fixed;z-index:2;top:calc(74px + var(--st));left:0;right:0;display:flex;gap:8px;overflow-x:auto;padding:4px 12px 6px;scrollbar-width:none;pointer-events:none}
#modes button{pointer-events:auto;flex:none;height:44px;padding:0 14px;border-radius:22px;border:1px solid var(--gold);background:var(--deep)}
#modes button[aria-pressed=true],#ly button[aria-pressed=true]{background:var(--gold);color:#1b1430;font-weight:700}
#ly{position:fixed;z-index:4;top:calc(130px + var(--st));left:12px;background:var(--deep);border:2px solid var(--gold);padding:12px;display:grid;gap:8px;width:250px}
#ly button{height:44px;border:1px solid #6f8fd0;background:none;border-radius:3px;text-align:left;padding:0 12px}
#zm{position:fixed;right:12px;z-index:2;top:calc(136px + var(--st));display:grid;gap:8px}#zm button{width:44px;height:44px;border:1px solid var(--gold);background:var(--deep);border-radius:3px;font-size:23px;padding:0}#zm #all{font-size:15px}
#sc{position:fixed;right:12px;bottom:calc(8px + var(--sb));z-index:1;font-size:14px;text-align:center;border:2px solid #fff3cf;border-top:0;height:20px;line-height:15px;text-shadow:0 0 4px #102a63,0 0 4px #102a63,0 0 4px #102a63;pointer-events:none}
#card{position:fixed;z-index:3;left:12px;bottom:calc(12px + var(--sb));width:min(420px,calc(100% - 24px));max-height:min(46%,430px);overflow-y:auto;overscroll-behavior:contain;background:var(--red);border:2px solid var(--gold);padding:12px 16px 14px;box-shadow:0 5px 0 #0a1c45}
#card h2{font:700 25px/1.1 Almendra,serif;color:var(--gold);margin:0;padding-right:44px}#card p{margin:5px 0 0}#card .k{font-size:15px;color:#ffd9c0;margin-top:2px}
.x{position:absolute;right:2px;top:2px;width:44px;height:44px;border:0;background:none;font-size:26px}
.row{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}.row button,.row a{display:inline-flex;align-items:center;min-height:44px;padding:6px 14px;border-radius:3px;border:1px solid var(--gold);background:none;color:var(--pale);text-decoration:none;text-align:left;line-height:1.2}
.row a.m{background:var(--gold);color:#1b1430;font-weight:700}
#card h3{font-size:16px;margin:12px 0 0;color:#ffd9c0;font-weight:500}#card input[type=range]{width:100%;height:44px;accent-color:var(--gold);margin:2px 0 0}
#list{position:fixed;z-index:5;inset:0 auto 0 0;width:min(440px,100%);background:var(--deep);border-right:2px solid var(--gold);overflow-y:auto;padding:calc(76px + var(--st)) 16px 40px;overscroll-behavior:contain}
.ls #top{z-index:6}#list h3{font:700 23px/1.1 Almendra,serif;color:var(--gold);margin:20px 0 4px}#list ul{margin:0;padding:0}#list li{list-style:none;border-top:1px solid #2f4f96}
#list li button{width:100%;min-height:44px;text-align:left;background:none;border:0;padding:8px 0}#list b{display:block;font-size:18px}#list span{color:#c8d7f7;font-size:16px}#list p{color:#c8d7f7;font-size:15px}
@media(min-width:900px){#modes{left:440px;top:calc(12px + var(--st))}#zm{top:calc(12px + var(--st))}#ly{left:452px;top:70px}#card{max-height:calc(100% - 110px)}}
</style>
<div id="top"><div id="bar"><input id="q" type="search" placeholder="Search the trade roads" aria-label="Search places, peoples, roads and conflicts" autocomplete="off"><button id="ix" aria-expanded="false">Index</button></div></div>
<nav id="modes" aria-label="Map view"><button id="mx" aria-pressed="true">Explore</button><button id="mr" aria-pressed="false">Trade routes</button><button id="mc" aria-pressed="false">Conflicts</button><button id="lb" aria-expanded="false">Layers</button></nav>
<div id="ly" hidden></div>
<div id="zm"><button id="in" aria-label="Zoom in">+</button><button id="out" aria-label="Zoom out">−</button><button id="all" aria-label="Show the whole map">All</button></div>
<div id="sc" aria-hidden="true"></div>
<section id="card" aria-live="polite"></section>
<aside id="list" hidden aria-label="Index"><div id="ls"></div><p>Names and notes come from general historical knowledge, not the book's index. Chapter pages follow the 1995 Markus Wiener edition and mark the most relevant section, not every mention. Roads, campaigns and several sites are approximate. Coastlines and rivers: Natural Earth.</p></aside>
<script>{
const P=@@PTS@@,R=@@RT@@,C=@@CF@@,G=@@G@@,CH=@@CH@@,$=i=>document.getElementById(i),W=2400,H=1767,s=$('map'),st=$('st'),MAX=9;
const KN={C:'Great city or market',T:'Town, oasis or port',S:'Salt source',G:'Gold country',P:'People or tribe',K:'Kingdom or realm',L:'Region or desert',M:'Mountains',W:'River, lake or sea',I:'Island or cape'};
const GR=[['T','Cities and towns','CT'],['G','Salt and gold','SG'],['P','Peoples','P'],['K','Kingdoms','K'],['L','Lands and waters','LMWI'],['R','Trade routes',''],['X','Conflicts','X']];
const on={T:1,G:1,P:1,K:1,L:1,R:1,X:1};let mode='x',sel=null,yr=C.length-1,from=null;
const labs=[...$('labs').children],np=P.length;C.forEach((c,i)=>{c.k='X';c.i=np+i;c.p=/Tondibi|Kirina|Ghana and/.test(c.n)?-23.9:-23-(i%3)/10;c.lx=c.x;c.ly=c.y});
const A=[...P,...C];A.forEach(a=>{a.el=labs[a.i];a.g=GR.find(g=>g[2].includes(a.k))[0]});
const mk=(t,x,c)=>{const e=document.createElement(t);if(x!=null)e.textContent=x;if(c)e.className=c;return e};
const NS='http://www.w3.org/2000/svg',dib=document.createElementNS(NS,'path'),dir=document.createElementNS(NS,'path');dib.id='dib';dir.id='dir';$('labs').before(dib,dir);
/* view */
let v={x:0,y:0,k:1},raf=0,an=0,lev=null;const bx=()=>({width:st.clientWidth,height:st.clientHeight});
const fit=()=>{const b=bx();return Math.min(b.width/W,b.height/H)};
function level(force){const q=Math.round(Math.log2(v.k)*5);if(q===lev&&!force)return;lev=q;const k=2**(q/5),z=k**-.8;
 const pr=a=>a===sel?-1e6:mode==='c'&&a.k==='X'?-1e3+(a.i-np>yr?500:0):mode==='r'&&'CS'.includes(a.k)?a.p-60:a.p;
 const hid=a=>a!==sel&&(!on[a.g]||sel?.n==='Wangara'&&(a.k==='X'||/^(Soninke|Faleme|Futa Jallon|Mandingo|Fulani|Lake Debo|Bandiagara)$/.test(a.n))||mode==='r'&&'PKLX'.includes(a.k)||mode==='c'&&'PLMSG'.includes(a.k)),placed=[];
 for(const a of [...A].sort((x,y)=>pr(x)-pr(y))){let show=!hid(a);
  if(show){const cx=a.x+(a.lx-a.x)*z,cy=a.y+(a.ly-a.y)*z,bs=a.k==='X'?[[a.x,a.y-11*z,Math.max(30,a.w)*z/2,31*z]]:[[cx,cy,a.w*z*.47,a.h*z*.42]];if(a.r)bs.push([a.x,a.y,a.r*z*.8,a.r*z*.8]);
   show=a===sel||!bs.some(b=>placed.some(o=>Math.abs(o[0]-b[0])<o[2]+b[2]&&Math.abs(o[1]-b[1])<o[3]+b[3]));if(show)placed.push(...bs)}
  a.el.classList.toggle('off',!show);if(show)a.el.setAttribute('transform',`translate(${a.x*(1-z)} ${a.y*(1-z)}) scale(${z})`)}
 $('dyn').textContent=`.rb{stroke-width:${5*z}px}.rl{stroke-width:${2.8*z}px;stroke-dasharray:${11*z} ${6*z}}.rh{stroke-width:${24*z}px}.on .rl{stroke-width:${5*z}px;animation:f 1.1s linear infinite}@keyframes f{to{stroke-dashoffset:${-17*z}px}}.cb{stroke-width:${7*z}px}.cl{stroke-width:${3.6*z}px;stroke-dasharray:${2*z} ${7*z}}.rn{font-size:${17*z}px;stroke-width:${4*z}px}#dib{stroke-width:${11*z}px}#dir{stroke-width:${6.5*z}px}`;
 $('roads').style.display=on.R?'':'none';$('rnames').style.display=mode==='r'&&on.R&&k>.42?'inline':'none'}
function scale(){let t=[2000,1000,500,250,100,50,25,10].find(d=>d*.3696*v.k<110)||10;$('sc').textContent=t+' km';$('sc').style.width=t*.3696*v.k+'px'}
function draw(){raf=0;const b=bx(),mn=fit();v.k=Math.min(MAX,Math.max(mn,v.k));const w=b.width/v.k,h=b.height/v.k;
 v.x=w>=W?(W-w)/2:Math.min(W-w*.7,Math.max(-w*.3,v.x));v.y=h>=H?(H-h)/2:Math.min(H-h*.6,Math.max(-h*.3,v.y));s.setAttribute('viewBox',`${v.x} ${v.y} ${w} ${h}`);level();scale()}
const req=()=>{raf||(raf=requestAnimationFrame(draw))},stop=()=>cancelAnimationFrame(an),calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
function zoom(f,cx,cy){const b=bx();cx??=b.width/2;cy??=b.height/2;const k=Math.min(MAX,Math.max(fit(),v.k*f));v.x+=cx/v.k-cx/k;v.y+=cy/v.k-cy/k;v.k=k;req()}
function glide(f,cx,cy){stop();let t0=performance.now(),d=1;const g=t=>{const u=Math.min(1,Math.max(0,(t-t0)/(calm?1:260))),w=f**u;zoom(w/d,cx,cy);d=w;if(u<1)an=requestAnimationFrame(g)};an=requestAnimationFrame(g)}
/* centre of the part of the map the panels leave free */
function free(){const b=bx(),c=$('card').hidden?null:$('card').getBoundingClientRect();return b.width>=900?{x:(c?450+b.width-60:b.width)/2,y:b.height/2,w:b.width-(c?520:120),h:b.height-120}:{x:b.width/2,y:(136+(c?c.top:b.height))/2,w:b.width-70,h:(c?c.top:b.height)-170}}
function fly(x,y,k){stop();k=Math.min(MAX,Math.max(fit(),k));const o=free(),a={...v},cx=a.x+o.x/a.k,cy=a.y+o.y/a.k,t0=performance.now(),d=calm?1:600;
 const f=t=>{let u=Math.min(1,Math.max(0,(t-t0)/d));u=u*u*(3-2*u);v.k=a.k*(k/a.k)**u;v.x=cx+(x-cx)*u-o.x/v.k;v.y=cy+(y-cy)*u-o.y/v.k;draw();if(u<1)an=requestAnimationFrame(f)};an=requestAnimationFrame(f)}
function flyBox(b,mx=2.5){const o=free();fly(b.x+b.width/2,b.y+b.height/2,Math.min(mx,.88*Math.min(o.w/Math.max(40,b.width),o.h/Math.max(40,b.height))))}
/* state */
function clear(){sel?.el?.classList.remove('sel');sel=null;s.classList.remove('dim','camp');s.querySelectorAll('.on').forEach(e=>e.classList.remove('on'));dir.removeAttribute('d');dib.removeAttribute('d');$('wz').classList.add('off')}
function fade(){C.forEach((c,i)=>c.el.classList.toggle('later',mode==='c'&&i>yr))}
function setMode(m){mode=m;s.setAttribute('class',m==='x'?'':'m-'+m);for(const i of'xrc')$('m'+i).setAttribute('aria-pressed',i===m);if(m==='r')layer('R',1);if(m==='c')layer('X',1);fade();level(true)}
function layer(g,o){on[g]=o?1:0;$('l-'+g).setAttribute('aria-pressed',!!o);level(true)}
/* cards */
const IA='https://archive.org/details/goldentradeofmoo0000bovi_o2g0';
function card(t,k,...p){const c=$('card');c.textContent='';c.hidden=false;c.scrollTop=0;const x=mk('button','×','x');x.setAttribute('aria-label','Close');x.onclick=()=>{c.hidden=true;from=null;clear();if(mode!=='x')setMode('x');else level(true)};c.append(x,mk('h2',t));if(k)c.append(mk('p',k,'k'));p.forEach(q=>q&&c.append(typeof q==='string'?mk('p',q):q))}
function row(items){const d=mk('div',null,'row');d.append(...items.filter(Boolean));return d}
const btn=(t,f)=>{const b=mk('button',t);b.onclick=f;return b},lnk=(t,h,c)=>{const a=mk('a',t,c);a.href=h;a.target='_blank';a.rel='noopener';return a};
function book(o){const f=document.createDocumentFragment(),q=o.q[0];f.append(mk('h3','In the book'));
 f.append(row([...o.b.map(([c,p],i)=>lnk(`Open p. ${p}: ${CH[c-1][1]}`,`${IA}/page/${p}/mode/1up?view=theater&q=${encodeURIComponent(q)}`,i?'':'m')),...o.q.map(t=>lnk(`Find “${t}”`,`${IA}/mode/1up?view=theater&q=${encodeURIComponent(t)}`)),lnk('Google Books',`https://books.google.com/books?vid=ISBN1558760911&q=${encodeURIComponent(q)}`)]));
 f.append(mk('p','Log in to the Internet Archive and borrow the book first (free). Until then it opens at the cover.','k'));return f}
const roadsAt=n=>[...new Set(G.e.filter(e=>e[0]===n||e[1]===n).map(e=>e[3]))].map(n=>R.find(r=>r.n===n)).filter(Boolean);
function pick(a,go){if(a.k==='X')return fight(C.indexOf(a),go);if(from){const f=from;from=null;return travel(f,a)}
 clear();sel=a;a.el.classList.add('sel');if(!on[a.g])layer(a.g,1);const rs=roadsAt(a.n),cs=C.filter(c=>Math.hypot(c.x-a.x,c.y-a.y)<14&&'CTSGI'.includes(a.k));
 card(a.n,a.n==='Wangara'?'Gold traders and a lost gold country':KN[a.k],a.t,book(a),mk('h3','On the map'),row([btn('Directions',()=>{from=a;card('From '+a.n,'Caravan directions','Tap a destination on the map, or search for one.')}),...rs.map(r=>btn(r.n,()=>road(r))),...cs.map(c=>btn(`${c.yr}: ${c.n}`,()=>fight(C.indexOf(c),true)))]));
 if(a.n==='Wangara'){$('wz').classList.remove('off');level(true);flyBox({x:535,y:1215,width:430,height:255},2);return}
 level(true);if(go)fly(a.x,a.y,Math.max(1.5,v.k))}
function road(r){from=null;clear();if(!on.R)layer('R',1);s.classList.add('dim');s.querySelectorAll('#roads [data-r]').forEach(e=>e.dataset.r===r.n&&e.classList.add('on'));
 card(r.n,'Trade route',r.t,r.u+'.',`Carried south: ${r.s.toLowerCase()}.`,`Carried north: ${r.o.toLowerCase()}.`,book(r),mk('h3','Other routes'),row(R.filter(o=>o!==r).map(o=>btn(o.n,()=>road(o)))));
 if(/Kola|Maghreb|Hausa/.test(r.n)){const p=$('card').querySelectorAll('p');p[3].textContent=r.n.startsWith('Kola')?'Carried to the forest: '+r.s.toLowerCase()+'.':r.n.startsWith('Hausa')?r.s+'.':r.s+'.';p[4].textContent=r.n.startsWith('Kola')?'Carried to the desert edge: '+r.o.toLowerCase()+'.':r.n.startsWith('Hausa')?r.o+'.':''}
 let x0=1e9,y0=1e9,x1=0,y1=0;s.querySelectorAll('#roads .on').forEach(e=>{const b=e.getBBox();x0=Math.min(x0,b.x);y0=Math.min(y0,b.y);x1=Math.max(x1,b.x+b.width);y1=Math.max(y1,b.y+b.height)});level(true);flyBox({x:x0,y:y0,width:x1-x0,height:y1-y0})}
function fight(i,go){from=null;clear();yr=i;if(mode!=='c')setMode('c');const c=sel=C[i];c.el.classList.add('sel');fade();
 const r=mk('input');r.type='range';r.id='yr';r.min=0;r.max=C.length-1;r.value=i;r.setAttribute('aria-label','Move through the conflicts in date order');r.oninput=()=>{fight(+r.value,true);$('yr').focus()};
 card(c.n,c.yr,c.t,c.c?`Arrows: ${c.c}.`:null,r,row([i>0&&btn('Earlier',()=>fight(i-1,true)),i<C.length-1&&btn('Later',()=>fight(i+1,true))]),book(c));
 let g=null;if(c.c){s.classList.add('camp');g=[...s.querySelectorAll('#camp g')].find(e=>e.dataset.c===c.c);g.classList.add('on')}
 level(true);if(go)fly(c.x,c.y,Math.min(1.6,Math.max(.75,v.k)))}
/* directions: shortest way through the road network */
function near(a){let b=null,d=1e9;if(G.n[a.n]&&'CTSGI'.includes(a.k))return[a.n,0];for(const n in G.n){if(!P.some(p=>p.n===n))continue;const[x,y]=G.n[n],e=Math.hypot(x-a.x,y-a.y);if(e<d){d=e;b=n}}return[b,Math.round(d/.3696)]}
function travel(a,b){clear();const[s0,d0]=near(a),[t0,d1]=near(b),D={[s0]:0},pv={},Q=new Set(Object.keys(G.n));
 while(Q.size){let u=null;for(const n of Q)if(n in D&&(u===null||D[n]<D[u]))u=n;if(u===null||u===t0)break;Q.delete(u);for(const[x,y,k,r]of G.e){const w=x===u?y:y===u?x:null;if(w&&Q.has(w)&&!(D[w]<=D[u]+k)){D[w]=D[u]+k;pv[w]=[u,r]}}}
 const again=row([btn('New destination',()=>{from=a;card('From '+a.n,'Caravan directions','Tap a destination on the map, or search for one.')})]);
 if(s0===t0){card(`${a.n} to ${b.n}`,'Caravan directions','Both are nearest to the same stop, '+s0+'. Pick places farther apart.',again);return}
 if(!(t0 in D)){card(`${a.n} to ${b.n}`,'Caravan directions','No land road on this map joins them.',again);return}
 const w=[t0],rd=[];for(let n=t0;pv[n];n=pv[n][0]){w.unshift(pv[n][0]);if(rd[0]!==pv[n][1])rd.unshift(pv[n][1])}
 const d='M'+w.map(n=>G.n[n].join(' ')).join('L');dir.setAttribute('d',d);dib.setAttribute('d',d);
 const km=D[t0],stops=w.filter(n=>P.some(p=>p.n===n));
 card(`${a.n} to ${b.n}`,'Caravan directions',`About ${(Math.round(km/10)*10).toLocaleString('en-US')} km, or ${Math.max(1,Math.round(km/35))} days on the move at 35 km a day. Real roads wind more, and rests add weeks.`,`By way of: ${stops.join(', ')}.`,`Using: ${[...new Set(rd)].join(', ')}.`,d0>25?`${a.n} joins the network at ${s0}, about ${d0} km away.`:null,d1>25?`${b.n} joins the network at ${t0}, about ${d1} km away.`:null,again);
 level(true);flyBox(dir.getBBox())}
/* index and search */
const norm=t=>t.toLowerCase().normalize('NFD').replace(/[^a-z0-9 ]/g,'');
function list(){const q=norm($('q').value.trim()),box=$('ls'),all=[...P,...R,...C],key=a=>norm(a.n+' '+a.q.join(' ')+' '+(a.yr||'')),nm=all.some(a=>key(a).includes(q));box.textContent='';let c=0;
 for(const g of GR){let it=(g[0]==='R'?R:g[0]==='X'?C:P.filter(p=>g[2].includes(p.k))).filter(a=>!q||(nm?key(a):norm(a.t)).includes(q));if(!it.length)continue;
  if(g[0]!=='X')it=it.sort((a,b)=>(norm(b.n).startsWith(q)-norm(a.n).startsWith(q))||a.n.localeCompare(b.n));const u=mk('ul');
  for(const a of it){c++;const l=mk('li'),b=btn(null,()=>{open(false);$('q').value='';a.k?pick(a,true):road(a)});b.append(mk('b',a.yr?`${a.yr}: ${a.n}`:a.n),mk('span',a.t));l.append(b);u.append(l)}box.append(mk('h3',g[1]),u)}
 if(!c)box.append(mk('p','Nothing matches. Try another spelling, such as Walata for Oualata.'))}
function open(o){$('list').hidden=!o;document.body.classList.toggle('ls',o);$('ix').textContent=o?'Close':'Index';$('ix').setAttribute('aria-expanded',o);if(o)list();else $('q').blur()}
$('ix').onclick=()=>{const o=$('list').hidden;if(!o)$('q').value='';open(o)};$('q').oninput=()=>open(true);
$('q').onkeydown=e=>{if(e.key==='Enter')$('ls').querySelector('button')?.click()};
$('mx').onclick=()=>{clear();setMode('x');$('card').hidden=true};
$('mr').onclick=()=>{clear();setMode('r');card('Trade routes','13 roads of salt, gold and cloth','Tap a road on the map or choose one here to see what it carried.',row(R.map(r=>btn(r.n,()=>road(r)))));flyBox({x:560,y:480,width:1650,height:1090})};
$('mc').onclick=()=>{clear();yr=C.length-1;setMode('c');card('Conflicts','146 BC to 1861','Tap a pin, or go through them in date order. Arrows show the main campaigns.',row([btn('Start at 146 BC',()=>fight(0,true)),btn('Battle of Tondibi, 1591',()=>fight(C.findIndex(c=>/Tondibi/.test(c.n)),true))]));flyBox({x:520,y:260,width:1300,height:1200})};
$('ly').innerHTML=GR.map(g=>`<button id="l-${g[0]}" aria-pressed="true">${g[1]}</button>`).join('');GR.forEach(g=>$('l-'+g[0]).onclick=()=>layer(g[0],!on[g[0]]));
const lyr=o=>{$('ly').hidden=!o;$('lb').setAttribute('aria-expanded',o)};$('lb').onclick=()=>lyr($('ly').hidden);
$('in').onclick=()=>glide(1.7);$('out').onclick=()=>glide(1/1.7);$('all').onclick=()=>flyBox({x:0,y:0,width:W,height:H},.1+fit());
addEventListener('keydown',e=>{if(e.key==='Escape'){open(false);lyr(false)}if(/INPUT/.test(e.target.tagName))return;const d={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.key];if(d){v.x+=d[0]*90/v.k;v.y+=d[1]*90/v.k;req()}if(e.key==='+'||e.key==='=')glide(1.7);if(e.key==='-')glide(1/1.7)});
/* touch, mouse, wheel */
const pt=new Map;let mv=0,down=null,vel=[0,0],tl=0,lt=[0,0,0],tm=0;
s.addEventListener('pointerdown',e=>{stop();lyr(false);if(!pt.size){mv=0;down=e.target}else mv=99;vel=[0,0];tl=e.timeStamp;pt.set(e.pointerId,[e.clientX,e.clientY]);s.setPointerCapture(e.pointerId)});
s.addEventListener('pointermove',e=>{const o=pt.get(e.pointerId);if(!o)return;const n=[e.clientX,e.clientY],dx=n[0]-o[0],dy=n[1]-o[1];
 if(pt.size===1){mv+=Math.abs(dx)+Math.abs(dy);const dt=Math.max(1,e.timeStamp-tl);tl=e.timeStamp;vel=[.6*vel[0]+.4*dx/dt,.6*vel[1]+.4*dy/dt];v.x-=dx/v.k;v.y-=dy/v.k;req()}
 else{const q=[...pt].find(a=>a[0]!==e.pointerId)[1],d=(a,c)=>Math.hypot(a[0]-c[0],a[1]-c[1])||1;v.x-=dx/2/v.k;v.y-=dy/2/v.k;zoom(d(n,q)/d(o,q),(n[0]+q[0])/2,(n[1]+q[1])/2)}
 pt.set(e.pointerId,n)});
function tap(e){const g=down?.closest?.('.p'),r=down?.closest?.('[data-r]');let a=g&&A.find(a=>a.el===g);
 if(!a){const x=v.x+e.clientX/v.k,y=v.y+e.clientY/v.k;let m=20/v.k;for(const c of A){const d=Math.hypot(c.x-x,c.y-y);if(d<m&&!c.el.classList.contains('off')){m=d;a=c}}}
 if(a)pick(a);else if(r&&!from)road(R.find(q=>q.n===r.dataset.r))}
const up=e=>{if(!pt.delete(e.pointerId)||pt.size)return;if(e.type==='pointercancel')return;
 if(mv<9){const t=e.timeStamp;if(t-lt[0]<320&&Math.hypot(e.clientX-lt[1],e.clientY-lt[2])<30){clearTimeout(tm);lt=[0,0,0];glide(2,e.clientX,e.clientY);return}lt=[t,e.clientX,e.clientY];const c={clientX:e.clientX,clientY:e.clientY};clearTimeout(tm);tm=setTimeout(()=>tap(c),230);return}
 if(!calm&&mv<1e5&&e.timeStamp-tl<60&&Math.hypot(...vel)>.15){let l=performance.now();const f=t=>{const d=Math.min(40,Math.max(0,t-l));l=t;v.x-=vel[0]*d/v.k;v.y-=vel[1]*d/v.k;const q=Math.exp(-d/220);vel=[vel[0]*q,vel[1]*q];draw();if(Math.hypot(...vel)>.02)an=requestAnimationFrame(f)};an=requestAnimationFrame(f)}};
s.addEventListener('pointerup',up);s.addEventListener('pointercancel',up);
s.addEventListener('wheel',e=>{e.preventDefault();stop();zoom(Math.exp(-e.deltaY*(e.ctrlKey?.01:.0016)),e.clientX,e.clientY)},{passive:false});
const ro=new ResizeObserver(req);ro.observe(st);
{const b=bx();v.k=Math.max(fit(),b.width>=900?b.width/W:.62);$('card').hidden=true;v.x=(b.width>=900?W/2:860)-b.width/2/v.k;v.y=(b.width>=900?H/2:1010)-b.height/2/v.k;draw()}
}</script></body></html>'''
r=T.replace('@@BODY@@',m['body'])
for k,x in(('PTS','pts'),('RT','rt'),('CF','cf'),('G','g'),('CH','ch')): r=r.replace(f'@@{k}@@',json.dumps(m[x],ensure_ascii=False).replace('</','<\\/'))
open('cache/atlas.html','w').write(r)
