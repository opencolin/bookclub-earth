"""Fetch public-domain texts from GitHub and split them into chapters: cache/texts.json, cache/rihla.txt."""
import os,subprocess
os.makedirs("cache/texts",exist_ok=True); os.chdir("cache/texts")
for r in ["standardebooks/jules-verne_around-the-world-in-eighty-days_george-makepeace-towle","standardebooks/charles-darwin_the-voyage-of-the-beagle","standardebooks/ernest-shackleton_south","standardebooks/homer_the-odyssey_william-cullen-bryant","GITenberg/The-Journals-of-Lewis-and-Clark-1804-1806_8419","GITenberg/Travels-in-the-Interior-of-Africa-Volume-01_5266","GITenberg/Travels-in-the-Interior-of-Africa-Volume-02_5305","GITenberg/The-Travels-of-Marco-Polo---Volume-1_10636","GITenberg/The-Travels-of-Marco-Polo---Volume-2_12410"]:
    if not os.path.isdir(r.split("/")[1]): subprocess.run(["git","clone","-q","--depth","1","https://github.com/"+r],check=True)
if not os.path.exists("../rihla.txt"):
    subprocess.run(["git","clone","-q","--depth","1","--filter=blob:none","--no-checkout","https://github.com/OpenITI/0800AH","iti"],check=True)
    open("../rihla.txt","wb").write(subprocess.run(["git","-C","iti","show","HEAD:data/0779IbnBattuta/0779IbnBattuta.Rihla/0779IbnBattuta.Rihla.Shamela0011769-ara1.completed"],check=True,capture_output=True).stdout)
import re,glob,html,json,os
out={}
def clean(s): return re.sub(r'\s+',' ',s).strip()
def se(d):
    r=[]
    order=re.findall(r'<itemref idref="([^"]+)"',open(d+'/src/epub/content.opf').read())
    for f in order:
        p=f'{d}/src/epub/text/{f}'
        if not os.path.exists(p) or not re.search(r'(chapter|book)-',f): continue
        x=open(p).read(); x=re.sub(r'<a [^>]*noteref[^>]*>.*?</a>','',x)
        h=re.search(r'<title>(.*?)</title>',x,re.S); b=re.sub(r'<(h\d|header|hgroup).*?</\1>','',x[x.index('<body'):],flags=re.S)
        ps=[clean(html.unescape(re.sub(r'<br/>',' / ',q)and re.sub(r'<[^>]+>','',re.sub(r'<br/>',' / ',q)))) for q in re.findall(r'<p[ >].*?</p>',b,re.S)]
        r.append((clean(html.unescape(h.group(1))),[re.sub(r'^p[^>]*>','',q) for q in ps if q]))
    return r
out['eighty-days']=se('jules-verne_around-the-world-in-eighty-days_george-makepeace-towle'); out['beagle']=se('charles-darwin_the-voyage-of-the-beagle'); out['south']=se('ernest-shackleton_south'); out['odyssey']=se('homer_the-odyssey_william-cullen-bryant')
def raw(p):
    b=open(p,'rb').read()
    try: s=b.decode('utf8')
    except: s=b.decode('latin1')
    s=s.replace('\r',''); i=re.search(r'\*\*\* ?START.*?\n',s); j=re.search(r'\*\*\* ?END',s)
    return s[i.end() if i else 0:j.start() if j else None]
paras=lambda s:[clean(q) for q in re.split(r'\n\s*\n',s) if clean(q)]
# Park
r=[]
for v,p in((1,'Travels-in-the-Interior-of-Africa-Volume-01_5266/5266-0.txt'),(2,glob.glob('Travels-in-the-Interior-of-Africa-Volume-02_5305/5305*.txt')[0])):
    parts=re.split(r'\n(?=CHAPTER [IVXL]+)',raw(p))
    for q in parts[1:]:
        q=paras(q); r.append((q[0].split('.')[0].title().replace('Chapter ','Chapter ')[:60],q[1:]))
out['mungo-park']=r
# Lewis and Clark: by dated heading
s=raw('The-Journals-of-Lewis-and-Clark-1804-1806_8419/8419.txt'); r=[];cur=None
for q in paras(s):
    m=re.match(r'^\[[^\]]{0,40}?((?:January|February|March|April|May|June|July|August|September|October|November|December) \d+(?:st|nd|rd|th)?,? 180\d)',q)
    if m: t=re.sub(r'(\d+)(st|nd|rd|th),?',r'\1,',m.group(1)).replace(',,',','); cur=(t,[re.sub(r'^\[[^\]]*\]\s*','',q)]); r.append(cur)
    elif cur: cur[1].append(q)
out['lewis-clark']=r
# Polo: main text only
r=[]
for v,g in((1,'The-Travels-of-Marco-Polo---Volume-1_10636'),(2,'The-Travels-of-Marco-Polo---Volume-2_12410')):
    f=sorted(glob.glob(g+'/*.txt'),key=os.path.getsize)[-1]; s=raw(f); cur=None;book=''; s=s[[m.start() for m in re.finditer('PROLOGUE',s)][-1]:] if v==1 else s; book='Prologue' if v==1 else 'Book Second'
    for q in paras(s):
        if re.match(r'^BOOK (FIRST|SECOND|THIRD|FOURTH)',q): book=q.split('.')[0].title()
        m=re.match(r'^(CHAPTER [IVXL]+)\.?',q)
        if m: cur=[(book+' '+m.group(1).title()).strip(),[]]; r.append(cur); on=True; continue
        if cur is not None:
            if re.match(r'^(NOTE|Note) ?\d*\.?|^\[(NOTE|Illustration)|^FOOTNOTE',q): on=False
            if on: cur[1].append(re.sub(r'\[\d+\]|\{\d+\}|\[NOTE \d+\]','',q))
out['marco-polo']=r
json.dump(out,open('../texts.json','w'))
for k,v in out.items(): print(k,len(v),sum(len(p) for _,ps in v for p in ps),[t for t,_ in v[:3]])
