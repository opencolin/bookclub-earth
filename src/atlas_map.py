import json,math,random,html
from data import *
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from shapely.geometry import shape,box,LineString,Point
from shapely.ops import unary_union
random.seed(4)
W,H=2400,1767
X=lambda lo:(lo+27)*38.1
Y=lambda la:(46-la)*41.1
NE='cache/'
bx=box(-28,2.5,37,46.5)
load=lambda f:json.load(open(NE+f+'.geojson'))['features']
land=unary_union([shape(f['geometry']).buffer(0).intersection(bx) for f in load('ne_50m_land')]).simplify(.02)
polys=[g for g in getattr(land,'geoms',[land]) if g.geom_type=='Polygon' and g.area>.004]
ring=lambda c:'M'+'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a,b in c)
landd=''.join(ring(p.exterior.coords)+'Z'+''.join(ring(i.coords)+'Z' for i in p.interiors) for p in polys)
want={'Niger':3.6,'Sénégal':2.8,'Bafing':1.8,'Bakoy':1.5,'Gambia':2.2,'Bani':2.2,'Bagoé':1.4,'Mouhoun':1.8,'Volta':2.2,'Nakanbé':1.4,'Benue':2.8,'Bénoué':2.4,'Nile':4,'El Bahr el Abyad':3,'El Bahr el Azraq':2.6,'Atbara':1.8,'Bahr el Jebel':2.6,'Chari':2.2,'Logone':1.8,'Komadugu Yobe':1.5,'Hadejia':1.2,'Sokoto':1.4,'Moulouya':1.4,'Rosetta Branch':2.4,'Damietta Branch':2.4,'Komoé':1.4,'Kaduna':1.3,'Bandama':1.2,'Sous':1.2}
rivers=[]
for f in load('ne_10m_rivers_lake_centerlines'):
    n=f['properties']['name']
    if n in want and f['geometry']:
        g=shape(f['geometry']).intersection(bx).simplify(.015)
        for l in getattr(g,'geoms',[g]):
            if l.geom_type=='LineString':
                if n=='Bafing' and l.bounds[0]>-5: continue
                rivers.append((list(l.coords),want[n]))
# hand-drawn: Faleme, Draa (approximate)
rivers.append(([(-12.23,14.77),(-12.15,14.2),(-12.2,13.6),(-11.6,13.1),(-11.45,12.6),(-11.35,12.2)],1.6))
rivers.append(([(-6.9,30.9),(-6.3,30.4),(-5.8,29.9),(-6.3,29.6),(-7.4,29.4),(-8.6,28.9),(-10,28.7),(-11.1,28.68)],1.4))
def smooth(pts):
    # catmull-rom to bezier in px
    p=[pts[0]]+pts+[pts[-1]]; s=f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    def lim(v,b,c):
        m=math.hypot(*v) or 1; k=min(1,math.dist(b,c)*2/m); return v[0]*k,v[1]*k
    for i in range(1,len(p)-2):
        a,b,c,d=p[i-1:i+3]; u=lim((c[0]-a[0],c[1]-a[1]),b,c); v=lim((d[0]-b[0],d[1]-b[1]),b,c)
        s+=f'C{b[0]+u[0]/6:.1f} {b[1]+u[1]/6:.1f} {c[0]-v[0]/6:.1f} {c[1]-v[1]/6:.1f} {c[0]:.1f} {c[1]:.1f}'
    return s
chad=[(13.0,13.2),(13.4,13.9),(14.1,14.25),(14.9,13.9),(15.3,13.2),(14.8,12.75),(14.1,12.6),(13.4,12.75),(13.0,13.2)]
chadd=smooth([(X(a),Y(b)) for a,b in chad])+'Z'
route=[]
for n,t,pts in ROUTES:
    route.append((n,[(X(q[0]),Y(q[1])) for q in [p if isinstance(p,tuple) else P[p] for p in pts]]))
# ---- fonts / occupancy
FD='cache/'
F={'b':'Almendra-Bold','r':'Almendra-Regular','i':'Almendra-Italic','m':'AlegreyaSans-Medium','B':'AlegreyaSans-Bold','I':'AlegreyaSans-MediumItalic'}
def width(s,f,sz,ls=0): return ImageFont.truetype(FD+F[f]+'.ttf',100).getlength(s)*sz/100+ls*len(s)
S=2
occ=Image.new('I',(W//S,H//S),0); dr=ImageDraw.Draw(occ)
def add(fn,w):
    global occ,dr
    m=Image.new('1',occ.size,0); fn(ImageDraw.Draw(m)); a=np.array(occ)+np.array(m)*w; occ=Image.fromarray(a.astype(np.int32)); dr=ImageDraw.Draw(occ)
sc=lambda pts:[(x/S,y/S) for x,y in pts]
def base(d):
    for p in polys: d.line(sc([(X(a),Y(b)) for a,b in p.exterior.coords]),fill=1,width=3)
add(base,2)
add(lambda d:[d.line(sc([(X(a),Y(b)) for a,b in c]),fill=1,width=2) for c,w in rivers],1)
add(lambda d:[d.line(sc(p),fill=1,width=2) for n,p in route],1)
R={'C':8,'T':4.5,'S':7,'G':17,'I':4}
for d_ in D:
    if d_['k'] in R:
        r=R[d_['k']]+2; x,y=X(d_['lon']),Y(d_['lat']); 
        add(lambda d:d.ellipse([(x-r)/S,(y-r)/S,(x+r)/S,(y+r)/S],fill=1),40)
def rect(x,y,w,h,a=0):
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
    return [(x+u*c-v*s,y+u*s+v*c) for u,v in [(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]]
def cost(q,sea=0):
    xs=[p[0] for p in q];ys=[p[1] for p in q]
    if min(xs)<14 or max(xs)>W-14 or min(ys)<14 or max(ys)>H-14: return 1e9
    x0,y0,x1,y1=int(min(xs)/S),int(min(ys)/S),int(max(xs)/S)+1,int(max(ys)/S)+1
    a=OA[y0:y1+1,x0:x1+1]
    m=Image.new('1',(a.shape[1],a.shape[0]),0); ImageDraw.Draw(m).polygon([(p[0]/S-x0,p[1]/S-y0) for p in q],fill=1)
    return float(((a+sea*SM[y0:y1+1,x0:x1+1])*np.array(m)).sum())
OA=np.array(occ)
def put(q,w=60):
    global OA
    add(lambda d:d.polygon(sc(q),fill=1),w); OA=np.array(occ)
put([(0,0),(560,0),(560,455),(0,455)]); put([(0,1385),(430,1385),(430,H),(0,H)])
put(rect(150,625,250,250)); put(rect(205,1055,190,150)); put(rect(1735,1120,190,90))
sm=Image.new('1',occ.size,1); _d=ImageDraw.Draw(sm)
for p in polys: _d.polygon(sc([(X(a),Y(b)) for a,b in p.exterior.coords]),fill=0)
_d.polygon(sc([(X(a),Y(b)) for a,b in chad]),fill=1)
SM=np.array(sm).astype(int)
# style: font,size,ls,upper
ST={'K':('b',34,5,1),'L':('i',22,2,0),'M':('i',18,1,0),'P':('I',20,1.2,0),'W':('i',20,1.5,0),'C':('b',21,0,0),'T':('m',15.5,0,0),'S':('B',16,0,0),'G':('b',20,.5,0),'I':('m',15.5,0,0)}
BIG={'Mali':50,'Songhai':44,'Ghana':44,'Morocco':42,'Egypt':42,'Al-Andalus':36,'Hausaland':32,'Kanem':32,'Bornu':30,'Nubia':32,'Bilad as-Sudan':36,'Mediterranean Sea':38,'Sea of Darkness':38,'Gulf of Guinea':26,'Lake Debo':15,'Bani':17,'Bandiagara':16,'Lake Chad':17,'Tuareg':34,'Sanhaja':32,'Red Sea':24,'Barbary':34,'Libyan Desert':32,'Niger':24,'Nile':24,'Guinea':32,'Tanezrouft':28,'El Djouf':26,'Tibesti':22,'Ahaggar':22,'High Atlas':20,'Timbuktu':27,'Cairo':25,'Lisbon':20}
SMALLK={'Takrur','Gobir','Kebbi','Kaarta','Jolof','Soso','Masina','Mossi states','Gonja','Ashanti','Nupe','Ifriqiya','Darfur','Wadai'}
ROT={'Red Sea':62,'Nile':0,'Senegal':0,'Gulf of Guinea':0,'High Atlas':-32,'Saharan Atlas':-20,'Tibesti':0}
def style(d):
    f,s,ls,u=ST[d['k']]
    if d['n'] in SMALLK: s,ls=21,2.5
    s=BIG.get(d['n'],s)
    if d['k'] in 'PLW' and s>=30: ls=5
    return f,s,ls,u
SEA={'Mediterranean Sea','Sea of Darkness','Gulf of Guinea','Red Sea','Canary Islands','Madeira','Cape Verde Islands','Strait of Gibraltar','Cape Verde','Cape Blanco','Cape Bojador','Cerne','Arguin','Majorca','Gold Coast','Lake Chad'}
out={}
area=[d for d in D if d['k'] in 'KLMPW']; pt=[d for d in D if d['k'] in 'CTSGI']
first=[d for d in D if d['n'] in('Bani','Sansanding','Segu','Djenne','High Atlas','Lake Debo','Lake Chad','Saharan Atlas','Soso','Kaarta','Bandiagara')]
order=[d for d in area if style(d)[1]>=30]
order.sort(key=lambda d:-style(d)[1])
order+= [d for d in pt if d['k'] in 'CG' and d not in first]+[d for d in pt if d['k'] in 'STI' and d not in first]
order+= sorted([d for d in area if d not in order],key=lambda d:-style(d)[1])
order=first+[d for d in order if d not in first]
bad=[]
for d in order:
    f,s,ls,u=style(d); t=d['n'].upper() if u else d['n']
    w=width(t,f,s,ls); h=s*.8; x,y=X(d['lon']),Y(d['lat']); a=ROT.get(d['n'],0); best=None
    if d in pt:
        r=R[d['k']]+4
        for ex in (0,5,12,20):
          for i,(dx,dy) in enumerate([(r+ex+w/2,0),(-r-ex-w/2,0),(0,-r-ex-h/2),(0,r+ex+h/2),(r+w/2,-r-ex),(r+w/2,r+ex),(-r-w/2,-r-ex),(-r-w/2,r+ex)]):
            q=rect(x+dx,y+dy,w+4,h+1); c=cost(q)+i*2+ex*6
            if best is None or c<best[0]: best=(c,x+dx,y+dy,q)
    else:
        rr=230 if s>=30 else 150
        if d['k']=='W' : rr=110
        for rad in range(0,rr,8):
          for k in range(max(1,int(rad/5))):
            th=2*math.pi*k/max(1,int(rad/5)); dx,dy=rad*math.cos(th),rad*math.sin(th)
            q=rect(x+dx,y+dy,w+6,h+3,a); c=cost(q,0 if d['n'] in SEA else 12)+rad*(2.2 if s<30 else 3)
            if best is None or c<best[0]: best=(c,x+dx,y+dy,q)
          if best and best[0]<rad*2: break
    c,lx,ly,q=best
    if c>600: bad.append((d['n'],round(c),round(math.hypot(lx-x,ly-y))))
    put(q); out[d['n']]=(lx,ly,f,s,ls,t,a,w)
print('tight:',bad,'far:',[(d['n'],round(math.hypot(out[d['n']][0]-X(d['lon']),out[d['n']][1]-Y(d['lat'])))) for d in area if math.hypot(out[d['n']][0]-X(d['lon']),out[d['n']][1]-Y(d['lat']))>62])
# ---- svg
e=html.escape
COL={'K':'#2a1740','L':'#6b4313','M':'#5a3a1c','P':'#8c1240','W':'#173a86','C':'#1b1430','T':'#1b1430','S':'#1b1430','G':'#7a3d00','I':'#1b1430'}
g=[];A=g.append
A(f'<rect class="sea" width="{W}" height="{H}" fill="#16357a"/>')
# rhumb lines
rh=''
for cx,cy in [(150,625),(1540,430)]:
    for i in range(32):
        t=math.pi*i/16; rh+=f'M{cx} {cy}L{cx+2600*math.cos(t):.0f} {cy+2600*math.sin(t):.0f}'
A(f'<path d="{rh}" stroke="#8fb0e6" stroke-width=".8" opacity=".28" fill="none"/>')
for w,o in((26,.13),(15,.2),(6,.34)): A(f'<path d="{landd}" fill="none" stroke="#8cc3ea" stroke-width="{w}" opacity="{o}" stroke-linejoin="round"/>')
A(f'<path d="{landd}" fill="url(#landg)" fill-rule="evenodd" stroke="#1b1430" stroke-width="1.8" stroke-linejoin="round"/>')
A('<g clip-path="url(#lc)">')
A(f'<path d="{rh}" stroke="#8a5a1c" stroke-width=".7" opacity=".17" fill="none"/>')
# dunes
def dunes(cx,cy,rx,ry,n):
    s='';k=0
    while k<n:
        u,v=random.uniform(-1,1),random.uniform(-1,1)
        if u*u+v*v>1: continue
        k+=1;x,y=X(cx+u*rx),Y(cy+v*ry);l=random.uniform(9,17); s+=f'M{x-l:.1f} {y:.1f}q{l*.6:.1f} {-l*.55:.1f} {l:.1f} 0q{l*.4:.1f} {-l*.3:.1f} {l:.1f} 0'
    return s
du=dunes(-7,21.5,4,3.2,120)+dunes(0,31,4,1.4,60)+dunes(8.5,31.5,1.8,1.8,40)+dunes(12.4,17.6,3,2.4,70)+dunes(26.5,26,3.6,4,150)+dunes(-1.5,20.5,2.6,2.4,55)+dunes(-13,24,2,3,45)+dunes(11,28,2,1.2,25)+dunes(19.5,27,3.2,1.8,50)
A(f'<path d="{du}" fill="none" stroke="#a8701f" stroke-width="1.3" opacity=".42" stroke-linecap="round"/>')
A('</g>')
# mountains
LB=[rect(v[0],v[1],v[7]+4,v[3]*.8+2,v[6]) for v in out.values()]
def mts(line,n,spread,h):
    L=LineString([(X(a),Y(b)) for a,b in line]); r=[]
    for i in range(n):
        p=L.interpolate((i+.5)/n,normalized=True); r.append((p.x+random.uniform(-spread,spread),p.y+random.uniform(-spread,spread),h*random.uniform(.75,1.2)))
    return r
M=mts([(-9.3,30.8),(-7.6,31.1),(-5.8,31.9),(-4.2,32.6)],17,7,20)+mts([(-1,32.9),(2,34),(5.5,34.9),(8,35.4)],16,7,15)+mts([(-8.6,30),(-6.6,30.6)],6,4,11)+mts([(-5.3,35),(-3.5,34.9)],5,3,11)+mts([(4.6,22.6),(5.6,23.9),(6.8,23.2)],14,20,21)+mts([(6.4,25),(8.4,25.8),(9.9,25.4)],10,8,14)+mts([(8.2,17.6),(8.8,19.4)],9,12,17)+mts([(1.2,19.2),(2,20.2)],6,12,12)+mts([(16.2,20.4),(17.8,21.3),(18.8,20.2)],15,18,22)+mts([(24,12.7),(24.5,13.5)],6,8,16)+mts([(-12.8,10.6),(-11.8,11.8)],10,16,15)+mts([(-3.8,14.1),(-2.8,14.9)],6,3,9)+mts([(-5.2,37),(-2.6,37.3)],7,5,12)+mts([(9.5,6),(11,7.3)],7,12,14)
M=[(x,y,h*.92) for x,y,h in M]+[(x+random.uniform(-14,14),y+random.uniform(-9,9),h*.7) for x,y,h in M]
def hit(x,y,h):
    pt_=[Point(x,y-h*.4)]
    for l in LB:
        xs=[p[0] for p in l];ys=[p[1] for p in l]
        if min(xs)-h<x<max(xs)+h and min(ys)-2<y and y-h<max(ys)+2: return 1
    return any(d['k'] in R and abs(X(d['lon'])-x)<h+6 and -10<y-Y(d['lat'])<h+10 for d in D)
mm='<g id="mts" stroke="#3b2350" stroke-width="1.1" stroke-linejoin="round">'
for x,y,h in sorted(M,key=lambda m:m[1]):
    if hit(x,y,h): continue
    w=h*.85
    mm+=f'<path d="M{x-w:.1f} {y:.1f}C{x-w*.6:.1f} {y-h*.15:.1f} {x-w*.42:.1f} {y-h:.1f} {x:.1f} {y-h:.1f}C{x+w*.42:.1f} {y-h:.1f} {x+w*.6:.1f} {y-h*.15:.1f} {x+w:.1f} {y:.1f}Z" fill="#e2a95c"/><path d="M{x:.1f} {y-h:.1f}C{x+w*.42:.1f} {y-h:.1f} {x+w*.6:.1f} {y-h*.15:.1f} {x+w:.1f} {y:.1f}H{x+w*.3:.1f}C{x+w*.02:.1f} {y-h*.3:.1f} {x+w*.3:.1f} {y-h*.6:.1f} {x:.1f} {y-h:.1f}Z" fill="#96576a" stroke="none"/>'
A(mm+'</g>')
A('<g class="riv" fill="none" stroke="#2456ad" stroke-linecap="round" stroke-linejoin="round">'+''.join(f'<path d="{ring(c)}" stroke-width="{w}"/>' for c,w in rivers)+f'<path d="{chadd}" fill="#2f66bd" stroke="#1b1430" stroke-width="1.2"/></g>')
A('<g class="f-R" fill="none" stroke-linecap="round" stroke-linejoin="round">')
last=''
for n,p in route:
    last=n or last; q=last.startswith('Judar'); s=smooth(p)
    A(f'<g data-r="{e(last)}"><path d="{s}" stroke="#f6dc97" stroke-width="5" opacity=".75"/><path class="rl" d="{s}" stroke="{"#2a1740" if q else "#d2301c"}" stroke-width="{2.4 if q else 2.7}" stroke-dasharray="{"2 7" if q else "11 6"}"/></g>')
A('</g>')
def city(x,y,big):
    k=1.0 if big else .8
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="#1b1430" stroke-width="1.2" stroke-linejoin="round"><path d="M-10 7V-1H-6V-4Q-6 -10 0 -13Q6 -10 6 -4V-1H10V7Z" fill="#fff3cf"/><path d="M-6 -4Q-6 -10 0 -13Q6 -10 6 -4Z" fill="#d2301c"/><path d="M-2 7V2Q0 -1 2 2V7Z" fill="#1b1430"/><path d="M0 -13V-17" /></g>'
grp={'C':'T','T':'T','I':'L','S':'G','G':'G','P':'P','K':'K','L':'L','M':'L','W':'L'}
for d in sorted(D,key=lambda d:'KLMWPGTISC'.index(d['k'])):
    k=d['k'];x,y=X(d['lon']),Y(d['lat']); lx,ly,f,s,ls,t,a,w=out[d['n']]; m=''
    if k=='C': m=city(x,y,d['n'] in('Timbuktu','Cairo'))
    elif k=='T': m=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#fff3cf" stroke="#1b1430" stroke-width="1.7"/>'
    elif k=='I': m=f'<path d="M{x:.1f} {y-5:.1f}l1.6 3.4 3.4 1.6-3.4 1.6-1.6 3.4-1.6-3.4-3.4-1.6 3.4-1.6z" fill="#ffd34d" stroke="#1b1430" stroke-width="1"/>'
    elif k=='S': m=f'<path d="M{x:.1f} {y-8:.1f}l8 8-8 8-8-8z" fill="#fff" stroke="#1b1430" stroke-width="1.6"/><path d="M{x-8:.1f} {y:.1f}h16l-8 8z" fill="#a9c4e8"/>'
    elif k=='G': m=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="#ffcf33" stroke="#8a4b00" stroke-width="2"/><circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="none" stroke="#8a4b00" stroke-width="1.3" stroke-dasharray="2 3"/><path d="M{x-9:.1f} {y-7:.1f}a12 12 0 0 1 9-4" stroke="#fff6c9" stroke-width="2.4" fill="none"/>'
    xx,yy=int(lx/S),int(ly/S); hw=int(w/2/S); fr=SM[yy-3:yy+4,max(0,xx-hw):xx+hw].mean(); sea=fr>.5
    c='#e9f1ff' if sea else COL[k]; halo='#16357a' if sea else '#f0cd7c'
    fam="'Almendra',serif" if f in'bri' else "'Alegreya Sans',sans-serif"
    st=f'font-family="{fam}" font-size="{s}" fill="{c}" stroke="{halo}" stroke-width="{3.4 if s<30 else 4}"'
    if f in'bB': st+=' font-weight="700"'
    if f in'mI': st+=' font-weight="500"'
    if f in'iI': st+=' font-style="italic"'
    if ls: st+=f' letter-spacing="{ls}"'
    ty=ly+s*(.36 if u else .31) if (u:=k=='K') or True else 0
    tr=f' transform="rotate({a} {lx:.1f} {ly:.1f})"' if a else ''
    A(f'<g class="p f-{grp[k]}" data-n="{e(d["n"])}">{m}<text x="{lx-w/2:.1f}" y="{ty:.1f}" {st}{tr}>{e(t)}</text></g>')
# ornaments
comp='<g transform="translate(150 625)"><circle r="92" fill="#16357a" stroke="#ffd34d" stroke-width="1.6"/><circle r="84" fill="none" stroke="#ffd34d" stroke-width=".8"/>'
for i in range(32):
    comp+=f'<path transform="rotate({i*11.25})" d="M0 -84V-{78 if i%2 else 72}" stroke="#ffd34d"/>'
for off,L,w,c1,c2 in((22.5,50,9,'#8cc3ea','#4d83c4'),(45,62,12,'#d2301c','#8f1c12'),(0,80,15,'#ffd34d','#c98a12')):
    for i in range(8 if off==22.5 else 4):
        r=(i*45 if off==22.5 else i*90)+off; comp+=f'<g transform="rotate({r})"><path d="M0 0L-{w} -{w}L0 -{L}Z" fill="{c1}"/><path d="M0 0L{w} -{w}L0 -{L}Z" fill="{c2}"/></g>'
comp+='<circle r="6" fill="#fff3cf" stroke="#1b1430"/><path d="M0 -118q10 8 5 17q9-5 11 3q-6 6-16 6q-10 0-16-6q2-8 11-3q-5-9 5-17z" fill="#ffd34d"/></g>'
A(comp)
A('''<g transform="translate(205 1058)" stroke="#1b1430" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"><path d="M-66 28Q-40 38 0 36Q44 36 62 14L74 8L66 34Q52 56 20 57H-28Q-56 54-66 28Z" fill="#8a4b1c"/><path d="M-60 36Q-30 47 10 45Q46 44 66 26" fill="none" stroke="#ffd34d" stroke-width="2.4"/><path d="M-34 32V-40M8 34V-58M44 26V-26" stroke-width="3"/><path d="M-34 -40Q-2 -22-8 14Q-22 20-42 16Q-26 -8-34 -40Z" fill="#fff3cf"/><path d="M8 -58Q50 -26 38 14Q18 24-4 16Q18 -16 8 -58Z" fill="#fff3cf"/><path d="M44 -26Q72 -8 66 8Q54 12 42 8Q52 -8 44 -26Z" fill="#fff3cf"/><path d="M20 -22v26M9 -9h24" stroke="#d2301c" stroke-width="5"/><path d="M8 -58l22 -6-22 -7zM-34 -40l16 -5-16 -6z" fill="#d2301c"/><path d="M-84 60q10 -8 20 0t20 0 20 0 20 0 20 0 20 0 20 0 20 0" fill="none" stroke="#8cc3ea" stroke-width="2.2"/></g>''')
camel='<g id="cam" stroke="#1b1430" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"><path d="M-22 4L-25 32M-14 6L-13 32M12 6L10 32M18 4L23 32" stroke="#1b1430" stroke-width="5.4"/><path d="M-22 4L-25 31M-14 6L-13 31M12 6L10 31M18 4L23 31" stroke="#a5611f" stroke-width="3"/><path d="M-26 6Q-30 -8-16 -9Q-8 -10-3 -20Q3 -25 8 -18Q13 -9 21 -8Q29 -6 33 -17Q35 -29 41 -33Q50 -36 55 -29Q54 -25 45 -25Q42 -22 40 -12Q36 6 22 9Q0 14-26 6Z" fill="#c67c2e"/><path d="M-26 -2Q-32 6-29 14" fill="none"/><path d="M-10 -12Q3 -24 15 -11L17 5Q3 10-11 5Z" fill="#CC"/><path d="M-10 -5Q3 -14 16 -4" stroke="#ffd34d" fill="none" stroke-width="2"/><path d="M46 -30l.1 .1" stroke-width="2.6"/></g>'
for i,(cx,cy,c) in enumerate([(1668,1120,'#8c1240'),(1735,1112,'#16357a'),(1802,1120,'#d2301c')]):
    A(f'<g transform="translate({cx} {cy}) scale(.68)">'+camel.replace('#CC',c).replace(' id="cam"','')+'</g>')
A('<path d="M1625 1143q55 -7 110 -2t115 0" fill="none" stroke="#a8701f" stroke-width="2"/>')
AL="font-family=\"'Almendra',serif\"";AS="font-family=\"'Alegreya Sans',sans-serif\""
A(f'<g><rect x="36" y="36" width="500" height="396" fill="#8f1734" stroke="#ffd34d" stroke-width="3"/><rect x="46" y="46" width="480" height="376" fill="none" stroke="#ffd34d" stroke-width="1"/>'
 +''.join(f'<text x="286" y="{y}" text-anchor="middle" {AL} font-weight="700" font-size="{s}" fill="{c}">{t}</text>' for y,s,c,t in((128,66,'#ffd34d','The Golden'),(196,66,'#ffd34d','Trade Roads'),(258,38,'#fff3cf','of the Moors')))
 +'<path d="M146 284H426" stroke="#ffd34d"/><path d="M286 277l7 7-7 7-7-7z" fill="#ffd34d"/>'
 +''.join(f'<text x="286" y="{y}" text-anchor="middle" {AS} font-size="{s}" fill="#ffe9c4">{t}</text>' for y,s,t in((320,20,'The Sahara and the western Sudan, antiquity to the 1800s'),(350,18,'Places, peoples, kingdoms, rivers and caravan roads in'),(373,18,'the world of E. W. Bovill’s history. Routes approximate,'),(396,18,'eras overlaid. Not transcribed from the book’s index.')))+'</g>')
lg=[(f'<path d="M62 1452h44" stroke="#ff6a4d" stroke-width="3.4" stroke-dasharray="11 6"/>','Caravan road'),('<path d="M62 1484h44" stroke="#fff" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round"/>','Moroccan invasion, 1591'),(city(84,1518,0),'Great city or market'),('<circle cx="84" cy="1548" r="5" fill="#fff3cf" stroke="#1b1430" stroke-width="1.7"/>','Town, oasis or port'),('<path d="M84 1572l8 8-8 8-8-8z" fill="#fff"/>','Salt'),('<circle cx="84" cy="1612" r="12" fill="#ffcf33" stroke="#8a4b00" stroke-width="2"/>','Gold country'),('','')]
A(f'<g><rect x="36" y="1405" width="330" height="326" fill="#102a63" stroke="#ffd34d" stroke-width="2"/>'+''.join(a+f'<text x="126" y="{1458+32*i}" {AS} font-size="19" fill="#fff3cf">{b}</text>' for i,(a,b) in enumerate(lg))
 +f'<text x="60" y="1652" {AS} font-size="20" font-style="italic" font-weight="500" fill="#ffa3c0">Tuareg</text><text x="126" y="1652" {AS} font-size="19" fill="#fff3cf">People or tribe</text><text x="60" y="1682" {AL} font-weight="700" font-size="20" fill="#ffd34d">MALI</text><text x="126" y="1682" {AS} font-size="19" fill="#fff3cf">Kingdom or realm</text>'
 +f'<path d="M60 1706v8h{41.1*500/111.2:.1f}v-8" fill="none" stroke="#fff3cf" stroke-width="1.6"/><text x="254" y="1716" {AS} font-size="16" fill="#fff3cf">500 km (N to S)</text></g>')
A(f'<rect x="7" y="7" width="{W-14}" height="{H-14}" fill="none" stroke="#ffd34d" stroke-width="5"/><rect x="14.5" y="14.5" width="{W-29}" height="{H-29}" fill="none" stroke="#8f1734" stroke-width="4"/><rect x="19" y="19" width="{W-38}" height="{H-38}" fill="none" stroke="#ffd34d" stroke-width="1.2"/>')
defs=f'<defs><clipPath id="lc"><path d="{landd}" clip-rule="evenodd"/></clipPath><linearGradient id="landg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="{H}"><stop offset="0" stop-color="#d9c26a"/><stop offset=".27" stop-color="#e3c26a"/><stop offset=".4" stop-color="#f1cb75"/><stop offset=".62" stop-color="#efc56b"/><stop offset=".78" stop-color="#d9bd62"/><stop offset="1" stop-color="#a5ae5c"/></linearGradient></defs><style>text{{paint-order:stroke;stroke-linejoin:round}}</style>'
body=defs+'\n'.join(g)
open('cache/map.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{body}</svg>')
from data2 import *
from book import *
import re
xy=lambda p:(X(p[0]),Y(p[1])) if isinstance(p,tuple) else (X(P[p][0]),Y(P[p][1]))
# split drawing: ground (static), roads and Judar removed, labels rebuilt per item
ground=[];labs=[];orn=[]
i0=next(i for i,l in enumerate(g) if 'class="f-R"' in l); lastp=max(i for i,l in enumerate(g) if l.startswith('<g class="p'))
i1=next(i for i,l in enumerate(g) if l.startswith('<g class="p'))
ground=g[:i0]; labs=g[i1:lastp+1]
frame=[l for l in g[lastp+1:] if 'M62 1452' not in l]   # ornaments without the printed legend
R2='<g id="roads" fill="none" stroke-linecap="round" stroke-linejoin="round">'; TX='<g id="rnames">'
last='';seg={}
for n,p in route:
    last=n or last
    if last.startswith('Judar'): continue
    s_=smooth(p); R2+=f'<g data-r="{e(last)}"><path class="rb" d="{s_}"/><path class="rl" d="{s_}"/><path class="rh" d="{s_}"/></g>'
    if n:
        q=p if p[-1][0]>=p[0][0] else p[::-1]
        TX+=f'<path id="rt{len(seg)}" d="{smooth(q)}" fill="none"/><text class="rn" data-r="{e(n)}" dy="-.45em" text-anchor="middle"><textPath href="#rt{len(seg)}" startOffset="{"42%" if len(p)>3 else "50%"}">{e(n)}</textPath></text>'; seg[n]=1
R2+='</g>'; TX+='</g>'
CA='<g id="camp" fill="none" stroke-linecap="round" stroke-linejoin="round">'
for n,ls_ in CAMP:
    CA+=f'<g data-c="{e(n)}">'+''.join(f'<path class="cb" d="{smooth([xy(q) for q in l])}"/><path class="cl" d="{smooth([xy(q) for q in l])}" marker-end="url(#ar)"/>' for l in ls_)+'</g>'
CA+='</g>'
cx=[]
for i,c in enumerate(CONF):
    x,y=X(c['lon']),Y(c['lat']); y1=c['yr']; w=width(y1,'B',16)
    cx.append(f'<g class="p cf" data-i="{i}"><path d="M{x:.1f} {y:.1f}C{x-3:.1f} {y-9:.1f} {x-14:.1f} {y-14:.1f} {x-14:.1f} {y-25:.1f}A14 14 0 1 1 {x+14:.1f} {y-25:.1f}C{x+14:.1f} {y-14:.1f} {x+3:.1f} {y-9:.1f} {x:.1f} {y:.1f}Z" fill="#a3122f" stroke="#fff3cf" stroke-width="2"/><path d="M{x-6:.1f} {y-31:.1f}l12 12M{x+6:.1f} {y-31:.1f}l-12 12M{x-7:.1f} {y-22:.1f}l4 4M{x+7:.1f} {y-22:.1f}l-4 4" stroke="#fff3cf" stroke-width="2.2" stroke-linecap="round" fill="none"/><text x="{x-w/2:.1f}" y="{y+16:.1f}" font-family="Alegreya Sans,sans-serif" font-weight="700" font-size="16" fill="#a3122f" stroke="#fff3cf" stroke-width="4">{e(y1)}</text></g>')
defs2=defs.replace('</defs>','<marker id="ar" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.2" markerHeight="4.2" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#2a1740"/></marker></defs>')
WZ='<g id="wz" class="off">'
for t_,la,lo,rx,ry,dy in (('Bure: Bovill',11.7,-9.7,1.5,1.0,1.75),('Bambuk: usual view, with Bure',13.6,-11.4,1.5,1.35,-1.6),('Inland delta: McIntosh',14.9,-4.3,1.7,1.5,-1.75)):
    WZ+=f'<ellipse cx="{X(lo):.1f}" cy="{Y(la):.1f}" rx="{rx*38.1:.1f}" ry="{ry*41.1:.1f}"/><text x="{X(lo):.1f}" y="{Y(la-dy):.1f}" text-anchor="middle">{t_}</text>'
WZ+='</g>'
# On the site the atlas lies on the world map, so the sea, coast, rhumb lines, title and border stay out.
plain=lambda l:not(l.startswith('<rect class="sea"') or landd in l and '<g' not in l or rh in l or l.startswith('<g><rect x="36"') or l.startswith('<rect x="7"'))
body=defs2+'\n'.join(l for l in ground+frame if plain(l))+R2+CA+TX+'<g id="labs">'+'\n'.join(labs+cx)+'</g>'+WZ
LO={re.search('data-n="([^"]*)"',l).group(1):i for i,l in enumerate(labs)}
pts=[]
tier=lambda d:(-style(d)[1] if d['k'] not in 'CSG' else {'C':-29,'G':-21,'S':-18}[d['k']])
for d in D:
    lx,ly,f,s_,ls,t,a,w=out[d['n']]; pn=d['k'] in R
    ax,ay=(X(d['lon']),Y(d['lat'])) if pn else (lx,ly)
    pts.append(dict(n=d['n'],k=d['k'],t=d['t'],x=round(ax,1),y=round(ay,1),lx=round(lx,1),ly=round(ly,1),w=round(w),h=round(s_*.8),r=R.get(d['k'],0),p=tier(d),i=LO[e(d['n'])],q=VAR.get(d['n'],[d['n']]),b=pages(d['n'])))
cf=[dict(n=c['n'],yr=c['yr'],t=c['t'],q=[c['q']],c=c['c'],b=pages(c['n']),x=round(X(c['lon']),1),y=round(Y(c['lat']),1),w=round(width(c['yr'],'B',16)),lat=c['lat'],lon=c['lon']) for c in CONF]
rt=[dict(n=n,t=t,s=RD[n][0],o=RD[n][1],q=[RD[n][2]],u=RD[n][3],b=pages(n)) for n,t,_ in ROUTES if n and n in RD]
# travel graph
nodes={};edges=[];last=''
def nd(p):
    k=p if isinstance(p,str) else f'{p[0]},{p[1]}'; ll=P[p] if isinstance(p,str) else p
    nodes[k]=[round(X(ll[0]),1),round(Y(ll[1]),1)]; return k,ll
def km(a,b):
    a1,b1=math.radians(a[1]),math.radians(b[1]); h=math.sin((b1-a1)/2)**2+math.cos(a1)*math.cos(b1)*math.sin(math.radians(b[0]-a[0])/2)**2; return round(12742*math.asin(math.sqrt(h)))
for n,t,l in ROUTES+[('Niger by boat','',['Djenne',(-4.1,15.3),'Kabara','Timbuktu']),('Niger by boat','',['Kabara','Tirekka','Tondibi','Gao','Kukiya','Say','Bussa']),('Nile by boat','',['Aswan','Asyut','Cairo','Alexandria'])]:
    last=n or last
    if last.startswith('Judar'): continue
    for a_,b_ in zip(l,l[1:]):
        (ka,la),(kb,lb)=nd(a_),nd(b_); edges.append([ka,kb,km(la,lb),last])
miss=[n for n in [d['n'] for d in D]+[c['n'] for c in CONF]+[r['n'] for r in rt] if not pages(n)]; print('no chapter:',miss)
assert all(k in {d['n'] for d in D}|{c['n'] for c in CONF}|{r[0] for r in ROUTES} for k in BK),[k for k in BK if k not in {d['n'] for d in D}|{c['n'] for c in CONF}|{r[0] for r in ROUTES}]
json.dump(dict(ch=CH,body=body,pts=pts,rt=rt,cf=cf,g=dict(n=nodes,e=edges)),open('cache/map.json','w'))
