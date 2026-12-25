"""World coastline and rivers for the library map, from Natural Earth."""
import json, math
from shapely.geometry import shape, box
X = lambda lo: (lo + 180) * 10
Y = lambda la: (84 - max(-84, min(84, la))) * 411 / 38.1
ATLAS = box(-26.9, 3.1, 35.9, 45.9)  # drawn in finer detail by atlas_map.py
load = lambda f: json.load(open(f'cache/{f}.geojson'))['features']
line = lambda c: 'M' + 'L'.join(f'{X(u):.2f} {Y(v):.2f}' for u, v in c)
d = ''
for x in load('ne_50m_land'):
    g = shape(x['geometry'])
    for p in getattr(g, 'geoms', [g]):
        far = abs(p.centroid.y) > 62
        q = p.simplify(.09 if far else .018)
        if q.is_empty or p.area < (.08 if far else .003): continue
        for r in [q.exterior, *q.interiors]: d += line(r.coords) + 'Z'
open('cache/land.txt', 'w').write(d)
r = ''
for x in load('ne_50m_rivers_lake_centerlines'):
    if x['properties'].get('scalerank', 9) <= 4 and x['geometry']:
        g = shape(x['geometry']).simplify(.03).difference(ATLAS)
        for l in getattr(g, 'geoms', [g]):
            if not l.is_empty and len(l.coords) > 1: r += line(l.coords)
open('cache/riv.txt', 'w').write(r)
