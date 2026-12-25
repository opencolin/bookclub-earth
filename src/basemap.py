"""World coastline and rivers for the library map, from Natural Earth."""
import json, math
from shapely.geometry import shape
X = lambda lo: (lo + 180) * 10
m = lambda p: 1.25 * math.log(math.tan(math.pi / 4 + .4 * math.radians(p)))
Y = lambda la: (m(84) - m(max(-84, min(84, la)))) * 573
load = lambda f: json.load(open(f'cache/{f}.geojson'))['features']
line = lambda c: 'M' + 'L'.join(f'{X(u):.1f} {Y(v):.1f}' for u, v in c)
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
        g = shape(x['geometry']).simplify(.03)
        for l in getattr(g, 'geoms', [g]):
            if len(l.coords) > 1: r += line(l.coords)
open('cache/riv.txt', 'w').write(r)
