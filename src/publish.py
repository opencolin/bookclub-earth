"""Add page metadata and write the finished pages to the site root."""
def out(src, dst, title, desc, url):
    s = open(src).read(); a = '<link rel="stylesheet" href="https://fonts'
    assert a in s
    s = s.replace(a, f'<meta name="description" content="{desc}"><link rel="canonical" href="{url}"><link rel="icon" href="/icon.svg" type="image/svg+xml"><meta name="theme-color" content="#8f1734"><meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">' + a, 1)
    open('../public/' + dst, 'w').write(s)
out('cache/library.html', 'index.html', 'The map library', 'Books on a world map. Open one to explore its places, peoples and routes, and add your own.', 'https://bookclub.earth/')
# The atlas used to be a page of its own; keep its old address working.
open('../public/golden.html','w').write('<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>The Golden Trade Roads</title><link rel="canonical" href="https://bookclub.earth/"><meta http-equiv="refresh" content="0;url=./#golden-trade"><a href="./#golden-trade">Open the map</a></html>')
