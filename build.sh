#!/bin/sh
# Rebuilds public/index.html and public/golden.html. Needs Python 3 with: pip install shapely numpy pillow
set -e
cd "$(dirname "$0")/src"; mkdir -p cache
get() { [ -s "cache/$1" ] || curl -sSfL -o "cache/$1" "$2"; }
for f in ne_50m_land ne_50m_rivers_lake_centerlines ne_10m_rivers_lake_centerlines; do
  get $f.geojson https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/$f.geojson; done
for f in almendra/Almendra-Regular almendra/Almendra-Bold almendra/Almendra-Italic alegreyasans/AlegreyaSans-Medium alegreyasans/AlegreyaSans-Bold alegreyasans/AlegreyaSans-MediumItalic; do
  get "$(basename $f).ttf" https://raw.githubusercontent.com/google/fonts/main/ofl/$f.ttf; done
[ -s cache/texts.json ] || python3 texts.py
for s in basemap atlas_books atlas_map atlas_page library publish; do python3 $s.py; done
