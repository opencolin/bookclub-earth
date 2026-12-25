"""Check every gazetteer entry against the book's own text and write public/atlas/*.json.
Needs cache/texts.json (see texts.py). Entries the text never names are dropped."""
from picks import pick
import json, math, os, re, sys
import places_a, places_b
from books import B
from routes import R
T = json.load(open('cache/texts.json')); AR = open('cache/rihla.txt').read() if os.path.exists('cache/rihla.txt') else ''
AR = re.sub(r'[\u064b-\u0652\u0670~#|]', '', re.sub(r'\bms\d+|PageV\d+P\d+|\bPage\S+', '', AR))
G = {**places_a.G, **places_b.G}
X = lambda lo: round((lo + 180) * 10, 1)
m = lambda p: 1.25 * math.log(math.tan(math.pi / 4 + .4 * math.radians(p)))
Y = lambda la: round((m(84) - m(la)) * 573, 1)
SE = {'eighty-days': 'jules-verne/around-the-world-in-eighty-days/george-makepeace-towle', 'beagle': 'charles-darwin/the-voyage-of-the-beagle', 'south': 'ernest-shackleton/south', 'odyssey': 'homer/the-odyssey/william-cullen-bryant'}
MON = {n: i + 1 for i, n in enumerate('January February March April May June July August September October November December'.split())}
NOQ = {'Blackfeet fight', 'Indian Ocean', 'Patience Camp'}
BAD = re.compile(r'savage|negro|nigger|squar|squaw|wretch|barbar|cannibal|heathen|infidel|dirty|filth|naked|idolat|brute|\bblacks?\b|inferior|slave|whore|devil|Mahomm', re.I)
GOOD = re.compile(r'arriv|reach|came|entered|town|city|river|island|saw|view|mountain|called|capital|passed|landed|beautiful|people|country|falls|sea|gold|stands|lies|miles', re.I)
roman = lambda s: re.sub(r'\b([IVXLC][ivxlc]+)\b', lambda k: k.group(1).upper(), s)
def link(b, i, label):
    if b in SE: return f"https://standardebooks.org/ebooks/{SE[b]}/text/{'book' if b == 'odyssey' else 'chapter'}-{i + 1}"
    if b == 'lewis-clark':
        k = re.match(r'(\w+) (\d+), (\d{4})', label); return f'https://lewisandclarkjournals.unl.edu/item/lc.jrn.{k[3]}-{MON[k[1]]:02d}-{int(k[2]):02d}'
def label(b, t):
    if b == 'eighty-days': return 'Chapter ' + t
    if b in ('beagle', 'south'): return 'Chapter ' + t
    return roman(t)
def quote(ps, rx, i_):
    best = None
    for ci, p in ps:
        for s in re.split(r'(?<=[.!?;])(?<!\b[A-Z]\.)\s+(?=[A-Z“"‘])', p):
            if not rx.search(s) or not 60 <= len(s) <= 260 or BAD.search(s) or (i_ == 'lewis-clark' and re.match(r'(Fields?|Gass|Pryor|Ordway|Lewis|Clark|M|S|N) ', s)) or s.isupper() or sum(c.isupper() for c in s) > len(s) * .18 or re.search(r'[\[\]{}_|*]|\d{3,}|NOTE', s): continue
            if re.search(r'(\b[A-Z]|\b\w{1,2})\.$|^[A-Z] ', s) and i_ == 'lewis-clark': continue
            if s.count('“') != s.count('”') or s.count('"') % 2: continue
            v = len(GOOD.findall(s)) * 3 - abs(len(s) - 150) / 25 - (0 if s[0].isupper() or s[0] in '“"' else 8) - (6 if s[-1] not in '.!?”"' else 0) - ci * .002 + (3 if rx.search(s[:70]) else 0)
            if best is None or v > best[0]: best = (v, ci, s)
    return best
os.makedirs('../public/atlas', exist_ok=True)
for b in B:
    i = b['id']
    if i not in G: continue
    ch = T.get(i); P = []; dropped = []; picks = pick(ch) if i == 'lewis-clark' else {}
    flags = re.I if i == 'marco-polo' else 0
    for l in G[i].strip().splitlines():
        f = l.split('|', 5); rx = re.compile(f[5] if len(f) > 5 else re.escape(f[0]), flags)
        o = dict(n=f[0], x=X(float(f[2])), y=Y(float(f[1])), k=f[3], g=f[4])
        if ch is None: o['c'] = len(rx.findall(AR)); 
        else:
            hits = [(k, len(rx.findall(' '.join(ps)))) for k, (_, ps) in enumerate(ch)]; o['c'] = sum(h for _, h in hits)
            seen = []
            for k, h in hits:
                if h and label(i, ch[k][0]) not in [s[0] for s in seen]: seen.append([label(i, ch[k][0]), link(i, k, ch[k][0])])
            o['nch'] = len(seen); o['ch'] = seen[:8]
            q = quote([(k, p) for k, (_, ps) in enumerate(ch) for p in ps], rx, i) if f[0] not in NOQ else None
            if f[0] in picks: k, t = picks[f[0]]; q = (0, k, t)
            if q: o['q'] = q[2]; o['qc'], o['qu'] = label(i, ch[q[1]][0]), link(i, q[1], ch[q[1]][0])
        (P.append(o) if o['c'] else dropped.append(f[0]))
    ix = {p['n']: k for k, p in enumerate(P)}; r = []
    old = [(X(s['lo']), Y(s['la']), s['t']) for s in b['s'] if s['n']]
    for n in R[i].split(';'):
        if n[0] == '@': la, lo = map(float, n[1:].split(',')); r.append([X(lo), Y(la)])
        elif n in ix: r.append(ix[n])
        else: print('  route stop not in text:', i, n)
    for o in old:
        near = min((p for p in P if p['k'] in 'TEW'), key=lambda p: math.dist(o[:2], (p['x'], p['y'])))
        if math.dist(o[:2], (near['x'], near['y'])) < 2.5 and 't' not in near: near['t'] = o[2]
    d = dict(p=P, r=r, src={'ibn-battuta': 'the Arabic Rihla'}.get(i, 'the text'))
    json.dump(d, open(f'../public/atlas/{i}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print(i, len(P), 'places,', len([x for x in r if isinstance(x, int)]), 'stops,', sum('q' in p for p in P), 'quotes, dropped', dropped, os.path.getsize(f'../public/atlas/{i}.json'))
