# bookclub.earth

A library of travel and history books on a world map. Tap a cover to open its map and follow the route.

- `index.html`: the library, with ten books and nine route maps
- `golden.html`: a full atlas for *The Golden Trade of the Moors*, with places, trade routes, conflicts and caravan directions

Both are static pages with no framework and no server.

## Add a book

Add an entry to `src/books.py` with a title, author, colours, a cover motif and a list of stops (`name|lat|lon|note`), then run:

    pip install shapely numpy pillow
    ./build.sh

Open the site locally with `python3 -m http.server`.

## Accuracy

Notes and stops come from general historical knowledge, not from the books' own text or indexes. Routes are simplified, several sites are disputed and marked as uncertain, and most Odyssey locations are later tradition. Corrections are welcome.

## Credits

- Coastlines and rivers: [Natural Earth](https://www.naturalearthdata.com/), public domain
- Typefaces: Almendra and Alegreya Sans, SIL Open Font License, served by Google Fonts
- Book covers are original designs for this project, not the publishers' artwork

Code and content are released under the MIT License.
