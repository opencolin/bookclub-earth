import json,math
from books import B
X=lambda lo:(lo+180)*10
Y=lambda la:(84-la)*411/38.1   # same projection as the atlas, which sits on this map at a scale of 3.81
import os
for b in B:
    f=f"../public/atlas/{b['id']}.json"
    if os.path.exists(f):
        d=json.load(open(f)); b['ax']=1; b['s']=[dict(n='',x=e[0],y=e[1]) if isinstance(e,list) else dict(n=d['p'][e]['n'],x=d['p'][e]['x'],y=d['p'][e]['y'],t=d['p'][e].get('t') or d['p'][e]['g']+'.',i=e) for e in d['r']]
for b in B:
    b['yr']=b['y']
    for s in b['s'] if 'ax' not in b else []: s['x'],s['y']=round(X(s.pop('lo')),1),round(Y(s.pop('la')),1)
    b['x'],b['y']=round(X(b['at'][1]),1),round(Y(b['at'][0]),1); del b['at']
T=r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Book Club Earth</title>
<meta name="claude:search" content="A library of travel and history books shown on a world map. Covers are pinned where each story takes place, with a shelf to browse below. Tap a book to open its map, follow the route stop by stop and find the full text. Includes a full atlas for The Golden Trade of the Moors. Ultramarine seas and saffron land, like an old sea chart.">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya+Sans:ital,wght@0,400;0,500;0,700;1,500&family=Almendra:ital,wght@0,400;0,700;1,400&display=swap">
<style>
:root{color-scheme:dark;--sea:#16357a;--deep:#102a63;--red:#8f1734;--gold:#ffd34d;--pale:#fff3cf;--st:env(safe-area-inset-top,0px);--sb:env(safe-area-inset-bottom,0px)}
*{box-sizing:border-box;min-width:0}html,body{height:100%}
body{margin:0;background:var(--sea);color:var(--pale);font:17px/1.4 'Alegreya Sans',system-ui,sans-serif;overflow:hidden}
button,input{font:inherit;color:inherit}button{cursor:pointer}[hidden]{display:none!important}:focus-visible{outline:3px solid #fff;outline-offset:2px}
h1,h2{font-family:Almendra,serif;color:var(--gold);line-height:1.08;margin:0}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
#st{position:fixed;inset:0;overflow:hidden;touch-action:none;cursor:grab;user-select:none;-webkit-user-select:none}
#map,#ld{position:absolute;inset:0;width:100%;height:100%}#ld{pointer-events:none}
#wld path,#rts path{vector-effect:non-scaling-stroke}body:not(.at) :is(#labs,#rnames,#camp,#wz){display:none}#map.bk1 #amap{display:none}
@@ACSS@@
.rt{fill:none;stroke-width:2.2;opacity:.85;stroke-linecap:round;stroke-linejoin:round}.rc{fill:none;stroke:#1b1430;stroke-width:4.6;opacity:.45;stroke-linecap:round}
.hot .rt:not(.on),.hot .rc:not(.on){opacity:.1}.hot.bk1 .rt:not(.on),.hot.bk1 .rc:not(.on){opacity:0}.rt.on{stroke-width:4.4;opacity:1}.rc.on{stroke-width:7.5;opacity:.6}
.cv{position:absolute;left:0;top:0;padding:0;border:0;background:none;width:46px;height:68px;margin:-34px 0 0 -23px;border-radius:2px;will-change:transform}
.cv svg,.bk svg{display:block;width:100%;height:100%;border-radius:2px;filter:drop-shadow(0 3px 2px #0a1c4599)}.cv.on{z-index:3}
.cv::after{content:'';position:absolute;inset:-3px}
.sp{position:absolute;left:0;top:0;width:44px;height:44px;margin:-22px 0 0 -22px;border:0;background:none;padding:0}
.sp i{position:absolute;inset:11px;border-radius:50%;background:var(--pale);border:2px solid #1b1430;color:#1b1430;font:700 13px/18px 'Alegreya Sans',sans-serif;text-align:center}
.sp b{position:absolute;left:36px;top:10px;white-space:nowrap;font-weight:700;font-size:16px;color:#1b1430;text-shadow:0 0 2px #fff3cf,0 0 3px #fff3cf,0 0 4px #fff3cf,0 0 5px #fff3cf,0 0 6px #fff3cf}.sp.l b{left:auto;right:36px}.sp.q b{display:none}
.sp.s i{inset:17px;color:transparent;border-width:1.5px;font-size:0}.sp.off{display:none}
.pl i{inset:16px;border:2px solid #1b1430;background:#fff3cf}.pl.kM i{background:#a86a2c;border-radius:0;transform:rotate(45deg) scale(.85)}.pl.kW i{background:#4d9be0}.pl.kE i{background:#d2301c}.pl b{left:31px;font-weight:500}
.pl.kP i{display:none}.pl.kP b{left:50%;transform:translateX(-50%);color:#8f1734;font-style:italic;font-weight:700}.pl.kW b{color:#123a8c}.pl.kP.on b{background:#8f1734;color:#fff;text-shadow:none;padding:0 8px;border-radius:3px}
.sp.on{z-index:2}.sp.on i{background:var(--red);color:#fff;border-color:#fff;inset:8px;line-height:24px}
</style></head><body>
<div id="st"><svg id="map" aria-label="World map of books"><defs><linearGradient id="wg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="1812">@@STOPS@@</linearGradient></defs><g id="wld"><path d="@@LAND@@" fill="#ecc56c" stroke="#8cc3ea" stroke-width="5" stroke-opacity=".45" fill-rule="evenodd"/><path d="@@LAND2@@" fill="none" stroke="#1b1430" stroke-width="1"/><path d="@@RIV@@" fill="none" stroke="#2f66bd" stroke-width="1" opacity=".6"/></g><g transform="matrix(.2624672 0 0 .2624672 1530 409.92)"><g id="amap">@@ABODY@@</g></g><g id="rts"></g></svg><svg id="ld" aria-hidden="true"></svg><div id="pins"></div></div>
<style>
#hd{position:fixed;left:0;right:0;top:0;padding:calc(12px + var(--st)) 16px 12px;background:var(--red);border-bottom:2px solid var(--gold);z-index:4}#hd{display:flex;align-items:center;justify-content:space-between;gap:16px}#hd h1{font-size:32px}#hd p{margin:2px 0 0;color:#ffe3cd}
#sh{position:fixed;left:0;right:0;bottom:0;z-index:4;background:var(--deep);border-top:2px solid var(--gold);padding:12px 0 calc(12px + var(--sb))}
#rw{display:flex;gap:14px;overflow-x:auto;padding:4px 16px 8px;scroll-snap-type:x proximity;scroll-padding:16px;scrollbar-width:none}
.bk{flex:none;width:104px;padding:0;border:0;background:none;scroll-snap-align:start;text-align:left}.bk span{display:block;height:154px;transition:transform .2s}.bk:hover span,.bk:focus-visible span{transform:translateY(-5px)}
</style>
<header id="hd"><div><h1>Book Club Earth</h1><p>Every book is a journey.</p></div><button id="ab">Add your book</button></header>
<dialog id="dg" aria-labelledby="dt"><form id="fm"><h2 id="dt">Add your book</h2><p id="dm">Photograph the front cover. We work out which book it is, research where it goes, and draw its map.</p><label id="pl" for="ph"><img id="pv" alt="" hidden><span id="pt">Take or choose a photo</span></label><input id="ph" type="file" accept="image/*"><p class="k" id="dk">Your photo is only used to identify the book. We delete it afterwards and draw a new cover.</p><div class="go"><button id="sb" class="m" disabled>Make the map</button><a id="gh" class="m" target="_blank" rel="noopener" href="https://github.com/opencolin/bookclub-earth/issues/new?title=Add%20a%20book%3A%20&amp;body=Title%3A%20%0AAuthor%3A%20%0AWhere%20it%20goes%3A%20">Suggest a book</a><button id="cl" type="button">Close</button></div></form></dialog>
<button id="pg" hidden aria-live="polite"></button>
<nav id="sh" aria-label="Bookshelf"><div id="rw"></div></nav>
<style>
#ab{flex:none;min-height:44px;padding:0 16px;border:0;border-radius:3px;background:var(--gold);color:#1b1430;font-weight:700}
#dg{width:min(440px,calc(100% - 24px));max-height:calc(100% - 24px);border:2px solid var(--gold);background:var(--red);color:var(--pale);padding:18px}#dg::backdrop{background:#0a1c45cc}#dg h2{font-size:28px}#dg p{margin:8px 0 0}#dg .k{font-size:15px;color:#ffd9c0}
#pl{display:grid;place-items:center;min-height:180px;margin-top:14px;border:2px dashed var(--gold);border-radius:3px;cursor:pointer;padding:10px;text-align:center}#pl:focus-within{outline:3px solid #fff}#pv{max-height:220px;max-width:100%;border-radius:2px}#ph{position:absolute;opacity:0;width:1px;height:1px}#sb:disabled{opacity:.5;cursor:default}
#pg{position:fixed;z-index:5;left:50%;transform:translateX(-50%);bottom:calc(218px + var(--sb));width:max-content;max-width:calc(100% - 24px);min-height:44px;padding:8px 18px;border:2px solid var(--gold);border-radius:24px;background:var(--deep);color:var(--pale)}
#bb{position:fixed;z-index:4;left:12px;top:calc(12px + var(--st));height:48px;padding:0 20px 0 14px;border-radius:24px;border:2px solid var(--gold);background:var(--red);box-shadow:0 3px 0 #0a1c45}
#card{position:fixed;z-index:4;left:12px;bottom:calc(12px + var(--sb));width:min(430px,calc(100% - 24px));max-height:52%;overflow-y:auto;overscroll-behavior:contain;background:var(--red);border:2px solid var(--gold);box-shadow:0 5px 0 #0a1c45;padding:14px 16px}
#card .h{display:grid;grid-template-columns:62px minmax(0,1fr);gap:14px;align-items:start}#card h2{font-size:25px}#card p{margin:6px 0 0}#card .k{font-size:15px;color:#ffd9c0;margin:3px 0 0}
.go{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}.go button,.go a{display:inline-flex;align-items:center;min-height:44px;padding:6px 16px;border:1px solid var(--gold);border-radius:3px;background:none;color:var(--pale);text-decoration:none;line-height:1.2}.go .m{background:var(--gold);color:#1b1430;font-weight:700}
#ch{position:fixed;z-index:4;left:122px;right:0;top:calc(12px + var(--st));display:flex;gap:8px;overflow-x:auto;padding:2px 12px 6px 4px;scrollbar-width:none;pointer-events:none}#ch button{pointer-events:auto;flex:none;height:44px;padding:0 15px;border-radius:22px;border:1px solid var(--gold);background:var(--deep)}#ch [aria-pressed=true]{background:var(--gold);color:#1b1430;font-weight:700}
#bi{position:fixed;z-index:7;inset:0 auto 0 0;width:min(440px,100%);background:var(--deep);border-right:2px solid var(--gold);overflow-y:auto;overscroll-behavior:contain;padding:0 16px 40px}#bh{position:sticky;top:0;display:flex;gap:8px;background:var(--deep);padding:calc(12px + var(--st)) 0 10px}#bq{flex:1;height:46px;border:1px solid var(--gold);border-radius:3px;background:var(--red);color:var(--pale);font:inherit;padding:0 14px}#bq::placeholder{color:#ffd9c0;opacity:1}#bc{border:1px solid var(--gold);border-radius:3px;background:none;padding:0 16px}
#bl h3{font:700 23px/1.1 Almendra,serif;color:var(--gold);margin:18px 0 4px}#bl button{display:block;width:100%;min-height:44px;text-align:left;background:none;border:0;border-top:1px solid #2f4f96;padding:8px 0}#bl b{font-size:18px}#bl span{display:block;color:#c8d7f7;font-size:16px}#bl em{font-style:normal;color:#c8d7f7;font-size:15px;float:right}
#card blockquote{margin:12px 0 0;padding:0 0 0 14px;border-left:1px solid var(--gold);font-style:italic;white-space:pre-line}#card a{color:var(--pale)}#card h3{font-size:16px;font-weight:500;color:#ffd9c0;margin:14px 0 0}.cs{display:flex;flex-wrap:wrap;gap:2px 16px}.cs a{display:inline-flex;align-items:center;min-height:36px;font-size:16px}
#card h4{font:700 20px/1.1 Almendra,serif;color:var(--gold);margin:16px 0 6px}.cp{display:flex;flex-wrap:wrap;gap:8px}.cp button{min-height:44px;padding:0 14px;border:1px solid var(--gold);border-radius:22px;background:none}.ps{display:block;width:100%;min-height:44px;text-align:left;background:none;border:0;border-top:1px solid #c2566f;padding:9px 0}.ps b{display:block;color:var(--gold)}.ps span{display:block;font-size:16px;line-height:1.35}mark{background:none;color:var(--gold);font-weight:700}.lk{min-height:44px;background:none;border:0;padding:0;color:var(--pale);text-decoration:underline;text-underline-offset:3px}
#rd{position:fixed;z-index:8;inset:0 0 0 auto;width:min(680px,100%);display:flex;flex-direction:column;background:#fff3cf;color:#1b1430;border-left:2px solid var(--gold)}#rd[hidden]{display:none}#rh{display:flex;gap:8px;background:var(--deep);padding:calc(10px + var(--st)) 12px 10px}#rh button{height:46px;min-width:46px;border:1px solid var(--gold);border-radius:3px;background:none}#rh button:disabled{opacity:.4}#rc{padding:0 14px}#rs{flex:1;min-width:0;height:46px;border:1px solid var(--gold);border-radius:3px;background:var(--red);color:var(--pale);font:inherit;padding:0 8px}
#rx{flex:1;overflow-y:auto;overscroll-behavior:contain;padding:22px max(20px,calc(50% - 300px)) calc(40px + var(--sb));font-size:19px;line-height:1.55;outline:0}#rx h2{font:700 28px/1.15 Almendra,serif;color:#8f1734;margin:0 0 14px}#rx p{margin:0 0 1em;white-space:pre-line;scroll-margin-top:14px}#rx .k{font-size:16px;color:#5a4a55}#rx .pn{display:inline;background:none;border:0;padding:0;font:inherit;color:#123a8c;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px;cursor:pointer}#rx .me{background:#ffd24d;color:#1b1430;font-weight:700}#rx .lk{color:#8f1734}
@media(min-width:900px){#bi{width:440px}}
#fr{position:fixed;inset:0;width:100%;height:100%;border:0;z-index:9;background:var(--sea)}
@media(min-width:900px){.cv{width:62px;height:92px;margin:-46px 0 0 -31px}#hd{right:auto;top:auto;bottom:calc(214px + var(--sb));left:16px;border:2px solid var(--gold);padding:12px 24px 12px 16px}#rw{justify-content:safe center}#card{max-height:calc(100% - 100px)}}
@media(max-width:480px){#hd h1{font-size:27px;white-space:nowrap}}#rh button{color:var(--pale)}
#nb span{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;border:2px dashed var(--gold);border-radius:3px;text-align:center;font-weight:700;line-height:1.15;padding:6px;color:var(--gold)}#nb b{font:700 44px/1 Almendra,serif}#pl[hidden],#gh[hidden]{display:none}
.wip span{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;border:2px solid var(--gold);border-radius:3px;background:var(--red);color:var(--pale);text-align:center;line-height:1.15;padding:6px;overflow:hidden}
.wip span::after{content:'';position:absolute;inset:0;background:linear-gradient(100deg,transparent 35%,#fff3 50%,transparent 65%);animation:wip 2.4s linear infinite}@keyframes wip{from{transform:translateX(-100%)}to{transform:translateX(100%)}}
.wip small{font-size:12.5px;color:#ffd9c0;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden}.wip b{font:700 32px/1 Almendra,serif;color:var(--gold)}.wip i{width:78%;height:6px;border-radius:3px;background:#5d0f22;overflow:hidden}.wip u{display:block;height:100%;width:2%;background:var(--gold);transition:width .7s linear}.wip em{font-style:normal;font-size:13px}
#pg.up{bottom:auto;top:calc(72px + var(--st))}
@media(max-height:620px){.bk{width:72px}.bk span{height:107px}.wip b{font-size:22px}.wip small{display:none}.wip em{font-size:11.5px}}
</style>
<button id="bb" hidden>‹ Library</button><nav id="ch" aria-label="Map layers" hidden><button id="ib">Index</button><button data-k="T" aria-pressed="true">Places</button><button data-k="P" aria-pressed="true">Peoples</button><button data-k="M" aria-pressed="true">Land and water</button></nav>
<aside id="bi" aria-label="Index" hidden><div id="bh"><input id="bq" type="search" placeholder="Search this book" aria-label="Search this book" autocomplete="off"><button id="bc">Close</button></div><div id="bl"></div></aside><section id="card" aria-live="polite" hidden></section><section id="rd" aria-label="The book" hidden><div id="rh"><button id="rp" aria-label="Previous chapter">‹</button><select id="rs" aria-label="Chapter"></select><button id="rn" aria-label="Next chapter">›</button><button id="rc">Close</button></div><div id="rx" tabindex="0"></div></section>
@@AHTML@@<style id="dyn"></style>
<script>{
const B=@@BOOKS@@,W=3600,H=1812,$=i=>document.getElementById(i),st=$('st'),map=$('map'),calm=matchMedia('(prefers-reduced-motion:reduce)').matches,NS='http://www.w3.org/2000/svg';
/* original jackets, drawn for this library */
const M={
coin:'<path d="M0 104Q26 84 52 100T100 92V148H0Z" fill="#c9752a"/><path d="M0 116Q30 100 60 114T100 108V148H0Z" fill="#6d0f26"/><circle cx="66" cy="76" r="19" fill="#ffd34d"/><circle cx="66" cy="76" r="13.5" fill="none" stroke="#a8621a" stroke-width="1.6" stroke-dasharray="2.4 2.4"/>',
river:'<path d="M0 62H100V130H0Z" fill="#2f8a5f"/><path d="M106 66Q60 66 62 84T34 100T-6 124" fill="none" stroke="#8fd0ea" stroke-width="11"/><path d="M106 66Q60 66 62 84T34 100T-6 124" fill="none" stroke="#fff" stroke-width="1.2" stroke-dasharray="5 6"/><path d="M20 78v-9M14 70q6-8 12 0M80 112V101M73 102q7-9 14 0" stroke="#f6e6b0" stroke-width="2.6" fill="none"/>',
star:'<g transform="translate(50 92)" fill="none" stroke="#ffe9b8" stroke-width="2"><path d="M-25-25H25V25H-25Z" fill="#0a5462"/><path d="M-25-25H25V25H-25Z" transform="rotate(45)" fill="#d9a63a" fill-opacity=".85"/><circle r="15" fill="#0a5462"/></g><path d="M56 82a11 11 0 1 0 0 20a13 13 0 0 1 0-20z" fill="#ffe9b8"/>',
peaks:'<path d="M0 100L22 70 40 92 62 58 100 100V148H0Z" fill="#a83f1c"/><path d="M62 58l10 11-7 4-5-3-6 1zM22 70l7 9-6 2-7-2z" fill="#fff1cf"/><path d="M0 108L30 90 58 110 84 94 100 104V148H0Z" fill="#6f2414"/><path d="M-4 128Q30 108 52 122T104 112" fill="none" stroke="#ffd34d" stroke-width="3" stroke-dasharray="6 4"/>',
clock:'<circle cx="50" cy="92" r="31" fill="#fff3cf" stroke="#ffd34d" stroke-width="4"/>'+[...Array(12)].map((_,i)=>`<path d="M50 65v${i%3?4:8}" transform="rotate(${i*30} 50 92)" stroke="#14234f" stroke-width="2.4"/>`).join('')+'<path d="M50 92V73M50 92L65 98" stroke="#d2301c" stroke-width="3.6" stroke-linecap="round"/><circle cx="50" cy="92" r="3.4" fill="#14234f"/>',
tortoise:'<path d="M0 112H100V148H0Z" fill="#c9a860"/><path d="M22 108q-3 8 2 10h8l2-8zM64 108l2 10h9q4-4 1-10z" fill="#5c6b3a"/><path d="M76 100q4-15 13-15t7 8-15 13z" fill="#7c8c4c"/><path d="M14 108Q16 70 48 70T82 108Z" fill="#4a3a24"/><path d="M38 76h20l7 14-7 14H38l-7-14zM31 90H18M65 90h13M38 76l-4-3M58 76l5-2" fill="none" stroke="#d3a95a" stroke-width="2.4"/><circle cx="90" cy="91" r="1.5" fill="#1b1430"/>',
ship:'<path d="M50 62V104" stroke="#1b1430" stroke-width="3"/><path d="M27 64H73Q78 82 71 95H29Q22 82 27 64Z" fill="#ffe2b0" stroke="#1b1430" stroke-width="2"/><path d="M37 65v29M50 65v29M63 65v29" stroke="#c4552d" stroke-width="3"/><path d="M8 98Q14 108 24 106H78Q88 104 90 88Q98 112 78 119H28Q10 118 8 98Z" fill="#1b1430"/><circle cx="80" cy="111" r="2.6" fill="#ffe2b0"/><path d="M0 128q8-7 16.600 0t16.600 0 16.600 0 16.600 0 16.600 0 16.600 0" fill="none" stroke="#1b1430" stroke-width="2.6"/>',
canoe:'<path d="M0 98L16 66 30 98ZM20 98L38 60 56 98ZM62 98L78 68 96 98Z" fill="#33532f"/><path d="M0 97H100V148H0Z" fill="#3c7f9a"/><path d="M12 108Q50 126 88 108Q84 122 70 123H30Q16 122 12 108Z" fill="#c67c2e" stroke="#2b1b0c" stroke-width="1.6"/><path d="M58 88L44 118" stroke="#ffe2a0" stroke-width="2.6"/>',
moon:'<circle cx="64" cy="82" r="21" fill="#d2301c"/><path d="M0 116Q24 92 46 110T100 104V148H0Z" fill="#23306b"/><path d="M10 122Q40 112 58 126T100 130" fill="none" stroke="#e9e2cf" stroke-width="2" stroke-dasharray="4 4"/><path d="M26 108V80M26 88l-10-6M26 94l11-7M26 82l7-6" stroke="#1b1430" stroke-width="2.4" stroke-linecap="round"/>',
ice:'<path d="M0 104L24 96 44 106 70 95 100 105V148H0Z" fill="#fff"/><path d="M12 148L28 116 40 148ZM56 148L74 112 92 148Z" fill="#8fb9d0"/><g stroke="#12305c" stroke-width="2.400" fill="none"><path d="M30 103L24 54M48 104L45 46M66 101L67 54M17 64l18-2M16 76l20-2M36 58h18M35 72h20M60 64h15M60 76h16"/></g><path d="M16 98Q46 108 82 96L76 110H26Z" fill="#12305c"/>'};
const esc=t=>t.replace(/[&<>"]/g,c=>'&#'+c.charCodeAt(0)+';');
const jacket=b=>{const n=b.tl.length,z=n===1?Math.min(28,150/b.tl[0].length*.95):n===2?21:Math.min(17,150/Math.max(...b.tl.map(t=>t.length))),a=b.al||b.a;return`<svg viewBox="0 0 100 148" aria-hidden="true"><path d="M0 0H100V148H0Z" fill="${b.c}"/>${M[b.m]||''}${b.tl.map((t,i)=>`<text x="50" y="${(n===1?36:n===2?27:20)+i*z*.98}" text-anchor="middle" font-family="Almendra,serif" font-weight="700" font-size="${z}" fill="${b.f}">${esc(t)}</text>`).join('')}<path d="M0 131H100V148H0Z" fill="${b.c}"/><text x="50" y="142.500" text-anchor="middle" font-family="Alegreya Sans,sans-serif" font-weight="700" font-size="${Math.min(9.5,170/a.length)}" fill="${b.f}">${esc(a)}</text><path d="M4 0V148" stroke="#000" stroke-opacity=".22" stroke-width="2"/><path d="M.5.5H99.5V147.500H.5Z" fill="none" stroke="#fff" stroke-opacity=".35"/></svg>`};
/* routes; long Pacific legs run off one edge and back on the other */
function line(s){let d='M'+s[0].x+' '+s[0].y;for(let i=1;i<s.length;i++){const a=s[i-1],b=s[i],dx=b.x-a.x;if(Math.abs(dx)>1800){const e=dx<0?W:0,bx=b.x+(dx<0?W:-W),y=a.y+(b.y-a.y)*(e-a.x)/(bx-a.x);d+=`L${e} ${y}M${W-e} ${y}L${b.x} ${b.y}`}else d+=`Q${(a.x+b.x)/2-(b.y-a.y)*.07} ${(a.y+b.y)/2+dx*.07} ${b.x} ${b.y}`}return d}
const RC={'narrow-road':'#ff5a45','south':'#dff3ff','odyssey':'#ff8a5c','eighty-days':'#ffd34d','golden-trade':'#c2183f','mungo-park':'#1f8a5a','lewis-clark':'#8a4b1c','marco-polo':'#e8641c','ibn-battuta':'#0f8593','beagle':'#7fe0dc'};
function add(b){for(const c of b.atlas||b.k==='places'?[]:['rc','rt']){const p=document.createElementNS(NS,'path');p.setAttribute('d',line(b.s));p.setAttribute('class',c);if(c==='rt')p.style.stroke=RC[b.id]||b.r;p.dataset.b=b.id;$('rts').append(p)}
 const e=document.createElement('button');e.className='cv';e.innerHTML=jacket(b);e.setAttribute('aria-label',b.t+' by '+b.a);e.dataset.b=b.id;b.el=e;$('pins').append(e);
 const s=document.createElement('button');s.className='bk';s.innerHTML='<span>'+jacket(b)+'</span>';s.setAttribute('aria-label',b.t+' by '+b.a);s.onclick=()=>go(b.id);s.onpointerenter=e=>e.pointerType==='mouse'&&hot(b.id);s.onpointerleave=()=>hot(null);s.onfocus=()=>s.matches(':focus-visible')&&hot(b.id);b.bk=s;$('rw').insertBefore(s,$('nb'))}
B.forEach(add);
{const s=document.createElement('button');s.id='nb';s.className='bk';s.innerHTML='<span><b>+</b>Add your book</span>';$('rw').append(s);s.onclick=()=>$('ab').click()}
function hot(id){if(cur)return;map.classList.toggle('hot',!!id);map.querySelectorAll('[data-b]').forEach(p=>p.classList.toggle('on',p.dataset.b===id))}
/* view */
let cur=null,sel=null,stop_=-1,lay={T:1,P:1,M:1},v={x:0,y:0,k:.1},raf=0,an=0,ok=0;const MX=34,bx=()=>({w:st.clientWidth,h:st.clientHeight});
const room=()=>{const b=bx();if(!cur){const t=innerWidth<900?$('hd').offsetHeight:0;return{x:0,y:t,w:b.w,h:b.h-t-$('sh').offsetHeight}}const c=$('card');return b.w>=900?{x:460,y:20,w:b.w-500,h:b.h-40}:{x:24,y:74,w:b.w-60,h:b.h-c.offsetHeight-100}};
function relax(){const b=bx(),cw=b.w>=900?70:51,ch=b.w>=900?100:74,p=B.map(q=>({x:q.x*v.k,y:q.y*v.k,ax:q.x*v.k,ay:q.y*v.k})),xl=cw/2+4,xh=W*v.k-cw/2-4;
 for(let n=0;n<260;n++){for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++){const a=p[i],c=p[j],dx=c.x-a.x||.1,dy=c.y-a.y||.1,ox=cw-Math.abs(dx),oy=ch-Math.abs(dy);if(ox>0&&oy>0){if(ox/cw<oy/ch){const m=ox/2*Math.sign(dx);a.x-=m;c.x+=m}else{const m=oy/2*Math.sign(dy);a.y-=m;c.y+=m}}}
  for(const a of p){if(n<200){a.x+=(a.ax-a.x)*.03;a.y+=(a.ay-a.y)*.03}a.x=Math.min(xh,Math.max(xl,a.x))}}
 B.forEach((q,i)=>{q.ox=p[i].x-p[i].ax;q.oy=p[i].y-p[i].ay})}
const cx2=document.createElement('canvas').getContext('2d');
/* the atlas wakes up when you zoom into its part of the world, and rests when you zoom out */
let inA=false,hold=null;const AT=()=>B.find(b=>b.atlas);
function zone(b){if(cur||!MAP.atlas||!AT())return false;if(hold!==null)return hold;const A=MAP.atlas,k=v.k/3.81,x=(v.x+b.w/2/v.k)*3.81-5829.3,y=(v.y+b.h/2/v.k)*3.81-1561.8;return x>-150&&x<A.W+150&&y>-150&&y<A.H+150&&k>Math.min(b.w/A.W,b.h/A.H)*(inA?A.busy()?.55:.78:.95)}
function enterA(o){inA=o;document.body.classList.toggle('at',o);for(const i of['hd','sh'])$(i).hidden=o||!!cur;B.forEach(q=>q.el.hidden=o||!!cur);$('ld').innerHTML='';ok=0;MAP.atlas.live(o);if(!cur)try{history.replaceState(null,'',o?'#'+AT().id:'#shelf')}catch{}}
function toAtlas(){if(cur){close_();$('card').hidden=true;$('bb').hidden=true;hot(null)}halt();hold=true;enterA(true);const b=bx(),big=b.w>=900;fly(((big?1200:860)+5829.3)/3.81,((big?883:1010)+1561.8)/3.81,3.81*(big?Math.max(b.w/2400,b.h/1767):.62),{x:0,y:0,w:b.w,h:b.h},()=>{hold=null})}
function draw(){raf=0;const b=bx(),mn=Math.min(b.w/W,cur?.05:1);v.k=Math.min(MX,Math.max(cur?.06:b.w/W*.98,v.k));{const o=zone(b);if(o!==inA)enterA(o)}const w=b.w/v.k,h=b.h/v.k;v.x=w>=W?(W-w)/2:Math.min(W-w*.5,Math.max(-w*.5,v.x));v.y=Math.min(H-h*.35,Math.max(-h*.65,v.y));
 map.setAttribute('viewBox',`${v.x} ${v.y} ${w} ${h}`);const sx=x=>(x-v.x)*v.k,sy=y=>(y-v.y)*v.k;if(!cur)MAP.atlas?.draw();if(inA)return;
 if(!cur){if(Math.abs(v.k/ok-1)>.01){ok=v.k;relax()}let l='';for(const q of B){const x=sx(q.x),y=sy(q.y);q.el.style.transform=`translate(${x+q.ox}px,${y+q.oy}px)`;if(Math.hypot(q.ox,q.oy)>12)l+=`<path d="M${x} ${y}L${x+q.ox} ${y+q.oy}" stroke="#1b1430" stroke-width="3.400"/><path d="M${x} ${y}L${x+q.ox} ${y+q.oy}" stroke="#fff3cf" stroke-width="1.600"/><circle cx="${x}" cy="${y}" r="4" fill="#fff3cf" stroke="#1b1430" stroke-width="1.500"/>`}$('ld').innerHTML=l}
 else{const done=[],dot=[],on0=cur.s[stop_],on=on0&&(on0.el?on0:cur.s.find(a=>a.el&&a.i===on0.i)),L=cur.s.filter(s=>s.el).sort((a,c)=>(c===on)-(a===on)),hit=(r,l)=>l.some(d=>d[0]<r[2]&&d[2]>r[0]&&d[1]<r[3]&&d[3]>r[1]);
  const label=(s,x,y,must,g)=>{const t=[[x+g,y-11,x+g+4+s.w,y+11],[x-g-4-s.w,y-11,x-g,y+11]],f=t.findIndex(r=>r[2]<b.w-2&&r[0]>2&&!hit(r,done)),n=f<0&&must?0:f;s.el.classList.toggle('q',n<0);s.el.classList.toggle('l',n===1);if(n>=0)done.push(t[n]);return n};
  if(sel){const x=sx(sel.x),y=sy(sel.y);done.push([x-10,y-10,x+10,y+10])}
  for(const s of L){const x=sx(s.x),y=sy(s.y),r=[x-10,y-10,x+10,y+10],c=s!==on&&hit(r,dot);s.el.style.transform=`translate(${x}px,${y}px)`;s.el.classList.toggle('s',c);s.sm=c;dot.push(r);done.push(c?[x-4,y-4,x+4,y+4]:r)}
  for(const s of L)if(!s.sm)label(s,sx(s.x),sy(s.y),s===on,12);else s.el.classList.add('q');
  for(const p of cur.o||[]){const x=sx(p.x),y=sy(p.y),me=p===sel,out=x<-60||y<-20||x>b.w+60||y>b.h+20;let ok=!out&&(me||lay[p.k==='P'?'P':'MW'.includes(p.k)?'M':'T']);
   if(ok){if(p.k==='P'){const r=[x-p.w/2-3,y-11,x+p.w/2+3,y+11];ok=me||!hit(r,done)&&!hit(r,dot);if(ok){done.push(r);p.el.classList.remove('q')}}else{const r=[x-7,y-7,x+7,y+7];ok=me||!hit(r,done)&&!hit(r,dot);if(ok){const n=label(p,x,y,me,8);if(n<0&&!me)ok=false;else dot.push(r)}}}
   p.el.classList.toggle('off',!ok);if(ok)p.el.style.transform=`translate(${x}px,${y}px)`}}}
const req=()=>{raf||(raf=requestAnimationFrame(draw))},cut=()=>{cancelAnimationFrame(an);hold=null},halt=()=>{cut();MAP.atlas?.stop()};window.MAP={v,draw:()=>draw(),req,cut,zoom:(...a)=>zoom(...a)};
function zoom(f,cx,cy){const k=Math.min(MX,Math.max(.05,v.k*f));v.x+=cx/v.k-cx/k;v.y+=cy/v.k-cy/k;v.k=k;req()}
function fly(x,y,k,o,then){const keep=hold;halt();hold=keep;const mx=o.x+o.w/2,my=o.y+o.h/2,a={...v},ax=a.x+mx/a.k,ay=a.y+my/a.k,t0=performance.now(),d=calm?1:850;const f=t=>{let u=Math.min(1,Math.max(0,(t-t0)/d));u=u*u*(3-2*u);v.k=a.k*(k/a.k)**u;const q=a.k===k?u:(1/a.k-1/v.k)/(1/a.k-1/k);v.x=ax+(x-ax)*q-mx/v.k;v.y=ay+(y-ay)*q-my/v.k;draw();if(u<1)an=requestAnimationFrame(f);else then?.()};an=requestAnimationFrame(f)}
function fitBox(s,then){const xs=s.map(a=>a.x),ys=s.map(a=>a.y),x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys),o=room();fly((x0+x1)/2,(y0+y1)/2,Math.min(MX,.86*Math.min(o.w/Math.max(8,x1-x0),o.h/Math.max(8,y1-y0))),o,then)}
/* opening a place leaves the map still when the place is already in view. Otherwise it glides there, and never closer than a region, so you can tell where you are */
function glide(p){const o=room(),xs=cur.s.map(a=>a.x),ys=cur.s.map(a=>a.y),kf=Math.min(MX,.86*Math.min(o.w/Math.max(8,Math.max(...xs)-Math.min(...xs)),o.h/Math.max(8,Math.max(...ys)-Math.min(...ys)))),kr=Math.max(kf,Math.min(MX,Math.min(o.w,o.h)/380)),k=Math.min(kr,Math.max(kf,v.k)),x=(p.x-v.x)*v.k,y=(p.y-v.y)*v.k,m=6;if(Math.abs(k/v.k-1)<.02&&x>o.x+m&&x<o.x+o.w-m&&y>o.y+m&&y<o.y+o.h-m)req();else fly(p.x,p.y,k,o)}
function home(now){if(!now){halt();hold=false}if(inA)enterA(false);const o=room(),big=innerWidth>=900,xs=B.map(b=>b.x),ys=B.map(b=>b.y),x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys),k=Math.max(bx().w/W*.98,Math.min((o.w-(big?110:62))/Math.max(900,x1-x0),(o.h-(big?120:86))/Math.max(500,y1-y0)));
 if(now){v.k=k;v.x=(x0+x1)/2-(o.x+o.w/2)/k;v.y=(y0+y1)/2-(o.y+o.h/2)/k;ok=0;draw()}else fly((x0+x1)/2,(y0+y1)/2,k,o,()=>{hold=null;ok=0;draw()})}
/* books */
const mk=(t,x,c)=>{const e=document.createElement(t);if(x!=null)e.textContent=x;if(c)e.className=c;return e};
const btn=(t,f,c)=>{const e=mk('button',t,c);e.onclick=f;return e};
function sheet(){const b=cur,c=$('card'),L=b.s.filter(s=>s.n),s=b.s[stop_],i=L.indexOf(s);c.textContent='';c.hidden=false;c.scrollTop=0;const h=mk('div',null,s?'':'h'),j=mk('div'),r=mk('div');if(!s){j.innerHTML=jacket(b);h.append(j)}h.append(r);const P=s&&b.p&&b.p[s.i];
 if(s)r.append(mk('h2',s.n),mk('p',`Stop ${i+1} of ${L.length}`+(P?', '+KN[P.k].toLowerCase():''),'k'),mk('p',s.t));else r.append(mk('h2',b.t),mk('p',`${b.a}, ${b.yr}`,'k'),mk('p',b.n));
 const g=mk('div',null,'go');{if(s&&i>0)g.append(btn('Back',()=>visit(L[i-1])));if(i<L.length-1)g.append(btn(s?'Next stop':b.k==='places'?'Tour the places':'Follow the route',()=>visit(L[i+1]),'m'));if(s)g.append(btn(b.k==='places'?'All places':'Whole route',()=>visit(null)))}
 if(!s&&b.toc)g.append(btn('Read the book here',()=>read(0)));else if(b.u&&!s||b.u&&i===L.length-1){const a=mk('a',b.ul||'Find the full text');a.href=b.u;a.target='_blank';a.rel='noopener';g.append(a)}c.append(h,g);if(s&&b.p&&s.i!=null)c.append(detail(b.p[s.i]));if(!s&&b.p)c.append(about(b))}
const KN={T:'Town or port',P:'People',W:'Water',M:'Land or mountain',E:'Where it happened'};
function about(b){const f=document.createDocumentFragment(),n=k=>b.p.filter(p=>k.includes(p.k)).length,top=(ks,m)=>b.p.filter(p=>ks.includes(p.k)).sort((a,c)=>c.c-a.c).slice(0,m);f.append(mk('h3',`${n('TE')} places, ${n('P')} peoples, ${n('MW')} lands and waters on this map`));for(const [t,ks,m] of [['Named most often','TEMW',8],['Peoples in the book','P',8]]){const l=top(ks,m);if(!l.length)continue;f.append(mk('h4',t));const d=mk('div',null,'cp');d.append(...l.map(p=>btn(p.n,()=>pick(p,true))));f.append(d)}
 const ev=b.p.filter(p=>p.k==='E');if(ev.length){f.append(mk('h4','What happened where'));for(const p of ev){const e=btn(null,()=>pick(p,true),'ps');e.append(mk('b',p.n),mk('span',p.g+'.'));f.append(e)}}
 if(b.u){const a=mk('a',b.ul||'Find the full text');a.href=b.u;a.target='_blank';a.rel='noopener';const w=mk('p');w.append(a);f.append(w)}return f}
function mark(t,p,el){const x=p&&RegExp(p.rx,cur.ci?'gi':'g');let i=0;if(x)for(const m of t.matchAll(x)){if(!m[0])continue;el.append(t.slice(i,m.index),mk('mark',m[0]));i=m.index+m[0].length}el.append(t.slice(i));return el}
function detail(p){const f=document.createDocumentFragment();
 if(p.q){const q=mk('blockquote',(/^[“"]/.test(p.q)?p.q:'“'+p.q+'”').replace(/ \/ /g,'\n')),k=btn(p.qc+' ›',()=>read(p.qk,p),'lk');f.append(q,k)}
 if(p.c){f.append(mk('h3',cur.id==='ibn-battuta'?`Named about ${p.c} ${p.c===1?'time':'times'} in the Arabic text`:cur.id==='lewis-clark'?`Named on ${p.nch} ${p.nch===1?'day':'days'} of the journals`:`Named ${p.c} ${p.c===1?'time':'times'}, in ${p.nch} ${p.nch===1?'chapter':'chapters'}`));
  if(p.ch){const d=mk('div'),row=([t,k,s])=>{const e=btn(null,()=>read(k,p),'ps');e.append(mk('b',t));e.append(mark(s||'Read this chapter',s?p:null,mk('span')));return e};d.append(...p.ch.slice(0,5).map(row));if(p.ch.length>5){const m=btn(p.ch.length<p.nch?`Show ${p.ch.length} of ${p.nch}`:`Show all ${p.nch}`,()=>m.replaceWith(...p.ch.slice(5).map(row)),'lk');d.append(m)}f.append(d)}}
 return f}
let at=0,from=null,tk=0;const got={};
async function part(b,k){let i=b.parts.length-1;while(b.parts[i]>k)i--;const u=`text/${b.id}/${i}.json`;got[u]??=fetch(u).then(r=>{if(!r.ok)throw 0;return r.json()}).catch(e=>{delete got[u];throw e});return(await got[u])[k-b.parts[i]]}
async function read(k,p){const b=cur,me=++tk,x=$('rx');at=k;from=p||null;$('rd').hidden=false;const s=$('rs');if(s.dataset.b!==b.id){s.dataset.b=b.id;s.textContent='';s.append(...b.toc.map((t,i)=>{const o=mk('option',t);o.value=i;return o}))}s.value=k;$('rp').disabled=!k;$('rn').disabled=k===b.toc.length-1;x.textContent='';x.append(mk('p','Opening the page…'));let d;
 try{d=await part(b,k)}catch{if(me===tk){x.textContent='';x.append(mk('p','This chapter did not load. Check your connection and try again.'),btn('Try again',()=>read(k,p),'lk'))}return}
 if(me!==tk||cur!==b)return;x.textContent='';x.append(mk('h2',d[0]));const fl=b.ci?'gi':'g';b.rs??=b.p.filter(q=>q.rx).map(q=>[q,RegExp(q.rx,fl)]);
 for(const t0 of d[1]){const t=t0.replace(/ \/ /g,'\n'),e=mk('p'),h=[];for(const [q,r] of b.rs)for(const m of t.matchAll(r))if(m[0])h.push([m.index,m.index+m[0].length,q]);h.sort((a,c)=>a[0]-c[0]||(c[2]===p)-(a[2]===p)||c[1]-a[1]);let i=0;for(const [a,z,q] of h){if(a<i)continue;const l=btn(t.slice(a,z),()=>{unread();pick(q,true)},q===p?'pn me':'pn');l.title='Show '+q.n+' on the map';e.append(t.slice(i,a),l);i=z}e.append(t.slice(i));x.append(e)}
 x.append(mk('p','Original wording, including attitudes of its time. Tap an underlined name to see it on the map.','k'));$('rx').scrollTop=0;const m=x.querySelector('.me');if(m)m.closest('p').scrollIntoView({block:'start'});$('rc').focus({preventScroll:true})}
const unread=()=>{tk++;$('rd').hidden=true};
$('rc').onclick=unread;$('rp').onclick=()=>read(at-1,from);$('rn').onclick=()=>read(at+1,from);$('rs').onchange=e=>read(+e.target.value,from);
function pick(p,far){const s=cur.s.find(s=>s.i===cur.p.indexOf(p));if(s)return visit(s);unsel();stop_=-1;cur.s.forEach(a=>a.el?.classList.remove('on'));sel=p;p.el.classList.add('on');const c=$('card');c.textContent='';c.scrollTop=0;const g=mk('div',null,'go');g.append(btn('Whole route',()=>visit(null)));c.append(mk('h2',p.n),mk('p',KN[p.k],'k'),mk('p',p.g+'.'),g,detail(p));if(far)glide(p);else req()}
const unsel=()=>{sel?.el?.classList.remove('on');sel=null};
async function rich(b){if(!b.ax||b.p){if(b.p)dress(b);return}try{const d=await(await fetch(`atlas/${b.id}.json`)).json();b.p=d.p;b.toc=d.toc;b.parts=d.parts;b.ci=d.ci;if(cur===b){dress(b);if(!sel){const y=$('card').scrollTop;sheet();$('card').scrollTop=y}draw()}}catch{}}
function dress(b){const on=new Set(b.s.map(s=>s.i));b.o=b.p.filter((p,i)=>!on.has(i)).sort((a,c)=>c.c-a.c);for(const p of b.o){p.w=cx2.measureText(p.n).width;const e=mk('button',null,'sp pl k'+p.k);e.append(mk('i'),mk('b',p.n));e.setAttribute('aria-label',p.n);p.el=e;$('pins').append(e)}$('ch').hidden=false}
const nm=t=>t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
function index(){const q=nm($('bq').value.trim()),l=$('bl');l.textContent='';let n=0;for(const [t,ks] of [['Places','TE'],['Peoples','P'],['Land and water','MW']]){const it=cur.p.filter(p=>ks.includes(p.k)&&(!q||nm(p.n+' '+p.g+' '+(p.q||'')).includes(q))).sort((a,c)=>(nm(c.n).startsWith(q)-nm(a.n).startsWith(q))||a.n.localeCompare(c.n));if(!it.length)continue;l.append(mk('h3',t));for(const p of it){n++;const e=btn(null,()=>{$('bi').hidden=true;pick(p,true)});if(p.c)e.append(mk('em',cur.id==='lewis-clark'?p.nch+(p.nch===1?' day':' days'):p.c+(p.c===1?' mention':' mentions')));e.append(mk('b',p.n),mk('span',p.g+'.'));l.append(e)}}if(!n)l.append(mk('p','Nothing matches in this book.'))}
$('ib').onclick=()=>{$('bq').value='';$('bi').hidden=false;$('bi').scrollTop=0;index()};$('bc').onclick=()=>$('bi').hidden=true;$('bq').oninput=index;
$('ch').querySelectorAll('[data-k]').forEach(e=>e.onclick=()=>{const o=lay[e.dataset.k]^=1;e.setAttribute('aria-pressed',!!o);req()});
function visit(s){unsel();stop_=s?cur.s.indexOf(s):-1;cur.s.forEach(a=>a.el?.classList.toggle('on',!!s&&(a===s||a.i!=null&&a.i===s.i)));sheet();if(!s)return fitBox(cur.s);glide(s)}
function open(b){close_();halt();cur=b;if(inA)enterA(false);stop_=-1;document.body.dataset.v='book';for(const i of['hd','sh'])$(i).hidden=true;$('bb').hidden=false;B.forEach(q=>q.el.hidden=true);$('ld').innerHTML='';map.classList.add('hot','bk1');map.querySelectorAll('[data-b]').forEach(p=>p.classList.toggle('on',p.dataset.b===b.id));
 cx2.font="700 16px 'Alegreya Sans',sans-serif";let n=0;const done=new Set;for(const s of b.s)if(s.n){n++;if(s.i!=null){if(done.has(s.i))continue;done.add(s.i)}s.w=cx2.measureText(s.n).width;const e=mk('button',null,'sp');e.append(mk('i',n),mk('b',s.n));e.setAttribute('aria-label',s.n);s.el=e;$('pins').append(e)}
 sheet();rich(b);fitBox(b.s)}
function close_(){if(cur){cur.s.forEach(s=>{s.el?.remove();s.el=null});for(const p of cur.o||[]){p.el?.remove();p.el=null}cur.o=null;sel=null;cur=null;$('ch').hidden=true;$('bi').hidden=true;unread();map.classList.remove('bk1')}}
function shut(){close_();$('card').hidden=true;$('bb').hidden=true;for(const i of['hd','sh'])$(i).hidden=false;B.forEach(q=>q.el.hidden=false);hot(null);home()}
const go=id=>{if(location.hash.slice(1)===id)route();else location.hash=id};
function route(){const b=B.find(b=>b.id===location.hash.slice(1));if(b?.atlas)toAtlas();else if(b){if(b!==cur)open(b)}else if(cur)shut();else if(inA)home()}
addEventListener('hashchange',route);const back=()=>{location.hash='shelf'};$('bb').onclick=back;$('lbk').onclick=()=>{location.hash='shelf';if(inA)home()};
addEventListener('keydown',e=>{if(e.key==='Escape'&&cur){if(!$('rd').hidden)unread();else if(!$('bi').hidden)$('bi').hidden=true;else back()}});
/* touch and mouse */
const pt=new Map;let mv=0,down=null,lt=[0,0,0],vel=[0,0],tl=0,tm=0;
st.addEventListener('pointerdown',e=>{halt();MAP.atlas?.press();if(!pt.size){mv=0;down=e.target}else mv=99;vel=[0,0];tl=e.timeStamp;pt.set(e.pointerId,[e.clientX,e.clientY]);st.setPointerCapture(e.pointerId)});
st.addEventListener('pointermove',e=>{const o=pt.get(e.pointerId);if(!o)return;const n=[e.clientX,e.clientY],dx=n[0]-o[0],dy=n[1]-o[1];
 if(pt.size===1){mv+=Math.abs(dx)+Math.abs(dy);const d=Math.max(1,e.timeStamp-tl);tl=e.timeStamp;vel=[.6*vel[0]+.4*dx/d,.6*vel[1]+.4*dy/d];if(mv>6){v.x-=dx/v.k;v.y-=dy/v.k;req()}}
 else{const q=[...pt].find(a=>a[0]!==e.pointerId)[1],d=(a,c)=>Math.hypot(a[0]-c[0],a[1]-c[1])||1;v.x-=dx/2/v.k;v.y-=dy/2/v.k;zoom(d(n,q)/d(o,q),(n[0]+q[0])/2,(n[1]+q[1])/2)}pt.set(e.pointerId,n)});
function tap(t){const c=t?.closest?.('.cv'),s=t?.closest?.('.sp');if(c)go(c.dataset.b);else if(s){const p=(cur.o||[]).find(p=>p.el===s);p?pick(p):visit(cur.s.find(a=>a.el===s))}return c||s}
const up=e=>{if(!pt.delete(e.pointerId)||pt.size||e.type==='pointercancel')return;
 if(mv>8){if(calm||e.timeStamp-tl>60||Math.hypot(...vel)<.15)return;let l=performance.now();const f=t=>{const d=Math.min(40,Math.max(0,t-l));l=t;v.x-=vel[0]*d/v.k;v.y-=vel[1]*d/v.k;const q=Math.exp(-d/220);vel=[vel[0]*q,vel[1]*q];draw();if(Math.hypot(...vel)>.02)an=requestAnimationFrame(f)};an=requestAnimationFrame(f);return}
 if(!inA&&tap(down))return;const t=e.timeStamp,x=e.clientX,y=e.clientY;clearTimeout(tm);if(t-lt[0]<320&&Math.hypot(x-lt[1],y-lt[2])<30){lt=[0,0,0];MAP.atlas?MAP.atlas.glide(2,x,y):zoom(2,x,y);return}lt=[t,x,y];if(inA){const d=down;tm=setTimeout(()=>inA&&MAP.atlas.tap({clientX:x,clientY:y},d),230)}};
st.addEventListener('pointerup',up);st.addEventListener('pointercancel',up);st.addEventListener('click',e=>{if(e.detail===0)tap(e.target)});
st.addEventListener('wheel',e=>{e.preventDefault();halt();zoom(Math.exp(-e.deltaY*(e.ctrlKey?.01:.0016)),e.clientX,e.clientY)},{passive:false});
let sz='';const ro=new ResizeObserver(()=>{const b=bx(),n=b.w+'x'+b.h;if(n!==sz){sz=n;cur||inA?req():home(true)}});MAP.start=()=>{ro.observe(st);home(true);route()};
/* books made from cover photos: loaded from the site, added while you wait */
const PY=l=>(84-Math.max(-84,Math.min(84,l)))*411/38.1,HX=/^#[0-9a-f]{6}$/i;
function take(b){try{if(!b||B.some(q=>q.id===b.id)||!/^[a-z0-9-]{3,80}$/.test(b.id)||![b.c,b.f,b.r].every(h=>HX.test(h))||!Array.isArray(b.tl)||!b.s.every(s=>isFinite(s.la)&&isFinite(s.lo)))return false;
 b.x=(b.lo+180)*10;b.y=PY(b.la);b.s.forEach(s=>{s.x=(s.lo+180)*10;s.y=PY(s.la)});if(b.u&&!/^https:\/\//.test(b.u))delete b.u;add(b);B.push(b);b.el.hidden=inA||!!cur;ok=0;return true}catch{return false}}
const api=(p,o)=>fetch('/api/'+p,o);
/* the list is cached for a few minutes. Someone whose own book has just been added asks for a list made after it */
if(/^(www\.)?bookclub\.earth$|\.vercel\.app$|^(localhost|127\.0\.0\.1)$/.test(location.hostname))api('books'+(()=>{try{const t=+localStorage.getItem('fresh');return Date.now()-t<9e5?'?v='+t:''}catch{return''}})()).then(r=>r.json()).then(d=>{let n=0;for(const b of d.books||[])n+=take(b);if(n&&!cur&&!inA)home(true);ready=!!d.open;route();old().forEach(j=>track(j,1))}).catch(()=>{});
/* a photo becomes a blank jacket on the shelf at once and fills in while the mapmaker works. Several can run together */
let J=[],shot=null,busy=false,pgt=0;
const say=(t,f)=>{const p=$('pg');clearTimeout(pgt);p.hidden=!t;p.textContent=t||'';p.classList.toggle('up',!!cur||inA);p.onclick=()=>{say('');f?.()};if(t)pgt=setTimeout(say,12e3)};
const keep=()=>{try{localStorage.setItem('jobs',JSON.stringify(J.map(({run,token,at,ti,sg,p})=>({run,token,at,ti,sg,p}))))}catch{}};
const old=()=>{try{const a=JSON.parse(localStorage.getItem('jobs'))||[],o=JSON.parse(localStorage.getItem('job'));localStorage.removeItem('job');return(o?[...a,o]:a).filter(j=>j&&j.run&&j.token&&Date.now()-j.at<18e5)}catch{return[]}};
/* the figure is a guide, not a measurement: each step of the work owns a share of the bar, and the bar creeps while that step runs */
const SG=[['Waiting','In the queue',2,8,6],['Reading','Reading the cover',8,18,5],['Researching','Researching',18,78,40],['Checking','Checking the places',78,94,14],['Adding','Drawing the map',94,99,3]];
function paint(j){const g=SG.find(g=>(j.sg||'').startsWith(g[0]))||SG[0];if(g!==j.g){j.g=g;j.t0=Date.now()}if((j.sg||'').startsWith('Researching '))j.ti=j.sg.slice(12);
 j.p=Math.max(j.p||2,g[2]+(g[3]-g[2])*(1-Math.exp((j.t0-Date.now())/1e3/g[4])));const n=Math.round(j.p);j.a.textContent=j.ti||'Mapmaker at work';j.b.textContent=n+'%';j.u.style.width=n+'%';j.c.textContent=g[1];j.el.setAttribute('aria-label',(j.ti||'A new book')+': '+g[1].toLowerCase()+', '+n+' percent')}
function track(j,quiet){const e=mk('button',null,'bk wip'),s=mk('span'),i=mk('i');i.append(j.u=mk('u'));s.append(j.a=mk('small'),j.b=mk('b'),i,j.c=mk('em'));e.append(s);e.onclick=()=>say((j.sg||'Waiting for the mapmaker')+'. This takes a few minutes.');$('rw').insertBefore(e,$('nb'));j.el=e;J.push(j);paint(j);keep();if(!quiet)e.scrollIntoView?.({inline:'center',block:'nearest',behavior:calm?'auto':'smooth'});follow(j)}
function drop(j,t,f){J=J.filter(q=>q!==j);keep();j.el.remove();if(t)say(t,f)}
setInterval(()=>J.forEach(paint),700);
let ready=false;const reset=()=>{for(const i of['pl','sb','dk'])$(i).hidden=!ready;$('gh').hidden=ready;$('dm').textContent=ready?'Photograph the front cover. We work out which book it is, research where it goes, and draw its map.':'Which book should be on the map next? Photo submissions are opening soon. Until then, send us the title on GitHub (free account needed).';shot=null;$('fm').reset();$('pv').hidden=true;$('pt').textContent='Take or choose a photo';$('sb').disabled=true;$('dk').textContent='Your photo is only used to identify the book. We delete it afterwards and draw a new cover.'};
$('ab').onclick=()=>{reset();$('dg').showModal()};$('cl').onclick=()=>$('dg').close();
/* shrinking the photo also drops its location data */
$('ph').onchange=async()=>{const f=$('ph').files[0];if(!f)return;try{const i=await createImageBitmap(f),k=Math.min(1,1400/Math.max(i.width,i.height)),c=document.createElement('canvas');c.width=i.width*k;c.height=i.height*k;c.getContext('2d').drawImage(i,0,0,c.width,c.height);shot=await new Promise(r=>c.toBlob(r,'image/jpeg',.85));$('pv').src=URL.createObjectURL(shot);$('pv').hidden=false;$('pt').textContent='Tap to change the photo';$('sb').disabled=false}catch{$('dk').textContent='That file could not be opened as a photo. Please try another.'}};
$('fm').onsubmit=async e=>{e.preventDefault();if(!shot||busy)return;busy=true;$('sb').disabled=true;$('dk').textContent='Sending the photo...';try{const r=await api('submit',{method:'POST',headers:{'Content-Type':'image/jpeg'},body:shot}),d=await r.json();if(!r.ok)throw new Error(d.error);$('dg').close();track({...d,at:Date.now()})}catch(x){$('dk').textContent=x.message&&!/fetch|JSON/i.test(x.message)?x.message:'The photo did not send. Check your connection and try again.';$('sb').disabled=false}finally{busy=false}};
async function follow(j){if(!J.includes(j))return;if(Date.now()-j.at>18e5)return drop(j,'That one is taking longer than expected. If it finishes, it will appear in the library.');let d={state:'unknown'};try{d=await(await api('status',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({run:j.run,token:j.token})})).json()}catch{}
 if(d.state==='working'||d.state==='unknown'){if(d.stage&&d.stage!==j.sg){j.sg=d.stage;paint(j)}keep();setTimeout(()=>follow(j),4000);return}
 if(d.state==='done'&&d.book){const id=d.book.id,t=d.book.t;try{localStorage.setItem('fresh',Date.now())}catch{}if(take(d.book))j.el.before(d.book.bk);drop(j,'Your map is ready: '+t+'. Tap to open it.',()=>go(id));if(!cur&&!inA)home(true);return}
 drop(j,{duplicate:(d.title||'That book')+' is already in the library.',held:'Thanks. '+(d.title||'Your book')+' needs a quick check by a person before it appears.',rejected:d.why}[d.state]||'That one did not work out. Please try again later.')}
}</script>@@AJS@@<script>MAP.start()</script></body></html>'''
land=open('cache/land.txt').read()
T=T.replace('<path d="@@LAND@@"','<path id="lnd" d="@@LAND@@"',1).replace('<path d="@@LAND2@@" fill="none" stroke="#1b1430" stroke-width="1"/>','')
T=T.replace('fill="#ecc56c" stroke="#8cc3ea" stroke-width="5" stroke-opacity=".45"','fill="url(#wg)" stroke="#1b1430" stroke-width="1"',1)
import atlas_page as A
# land colours by latitude: the atlas's own between 46 and 3 north, then on to both poles
stops=[(84,'#efe6cc'),(66,'#e6d79c'),(46,'#d9c26a'),(34.4,'#e3c26a'),(28.8,'#f1cb75'),(19.3,'#efc56b'),(12.5,'#d9bd62'),(3,'#a5ae5c'),(-8,'#a9b160'),(-22,'#e0bf66'),(-45,'#dcc684'),(-65,'#efe6cc')]
T=T.replace('@@STOPS@@',''.join(f'<stop offset="{(84-l)/168:.4f}" stop-color="{c}"/>' for l,c in stops)).replace('@@ACSS@@',A.CSS).replace('@@AHTML@@',A.HTML).replace('@@ABODY@@',A.BODY).replace('@@AJS@@',A.JS)
assert '@@ACSS' not in T
open('cache/library.html','w').write(T.replace('@@LAND@@',land).replace('@@RIV@@',open('cache/riv.txt').read()).replace('@@BOOKS@@',json.dumps(B,ensure_ascii=False)))
