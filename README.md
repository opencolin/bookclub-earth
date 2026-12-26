# bookclub.earth

A library of travel and history books on a world map. Tap a cover to open its map and follow the route.

- `public/index.html`: the library. It currently shows one book, the atlas below. Eight more are mapped from their complete texts and ready in `src/`; add an id to `SHOW` in `src/books.py` to publish one
- The atlas for *The Golden Trade of the Moors* lies on the same map: zoom into West Africa and its places, trade routes, conflicts and caravan directions appear. `public/golden.html` only redirects there

Both are static pages with no framework. A few small functions and one background task handle new books.

## Add a book from a photo

Tap **Add a book** on the site and photograph a cover. Behind it:

1. `api/submit.js` checks the photo, applies daily limits, stores it privately and starts a [Trigger.dev](https://trigger.dev) run.
2. `trigger/books.ts` runs the `add-book` task. Claude reads the cover, researches the book with web search and files a structured map.
3. The map is validated (`lib/book.js`) and its coordinates are compared with OpenStreetMap. Clear cases are published. Doubtful ones wait in review.
4. The photo is deleted. The cover on the map is the book's published cover from Open Library when it has one, and an original drawing otherwise. It is never the photo.

Run `approve-book` or `remove-book` with `{ "id": "..." }` from the Trigger.dev dashboard to publish a held book or take one down. `remap-book` maps a book again to the current standard, and `cover-book` looks up its published cover again. Give `cover-book` a `"cover"` as well to choose one by hand: an Open Library cover id, or `0` for the drawn jacket.

### Set it up

1. Create a Trigger.dev project and put its ref in `trigger.config.ts`.
2. Connect the GitHub repo, and optionally the Vercel project, in Trigger.dev so tasks deploy with the site.
3. Connect a **private** Vercel Blob store to the Vercel project.
4. Set the variables in `.env.example`. The task needs `ANTHROPIC_API_KEY` and `BLOB_READ_WRITE_TOKEN` in Trigger.dev. The site needs `TRIGGER_SECRET_KEY` in Vercel.

The photo form stays closed, and the button points to GitHub issues instead, until `TRIGGER_SECRET_KEY` is set. Each book uses paid API calls, so set a spend limit on the Claude key as well as `DAILY_LIMIT`.

Tests: `npm test`. Types: `npm run check`.

## Add a book by hand

Add an entry to `src/books.py`, then run:

    pip install shapely numpy pillow
    ./build.sh

Open it locally with `python3 -m http.server -d public`.

## How the maps are made

Each book's names were pulled from its complete text, then matched to places in `src/places_*.py`. `src/atlas_books.py` checks every entry against the text, counts its mentions, lists its chapters and picks a quotation. A place the text never names is dropped. Coordinates and short notes are editorial.

| Book | Text checked |
| --- | --- |
| Around the World in Eighty Days | Towle translation, Standard Ebooks |
| The Voyage of the Beagle | Standard Ebooks |
| South | Standard Ebooks |
| The Odyssey | Bryant translation, Standard Ebooks |
| Journals of Lewis and Clark | Project Gutenberg 8419 |
| Travels in the Interior of Africa | Project Gutenberg 5266 and 5305 |
| Travels of Marco Polo | Yule and Cordier, Project Gutenberg 10636 and 12410, notes excluded |
| Travels of Ibn Battuta | Arabic text, OpenITI (place names counted only) |

The Golden Trade of the Moors is under copyright, so its atlas uses general knowledge and a published chapter guide, with links to the Internet Archive's lending copy. A book without a complete, freely readable text stays hidden (`hide=1` in `src/books.py`).

The public-domain texts themselves are split into `public/text/<book>/` so chapters open inside the map, with every mapped name linked back to its place.

## Accuracy

Some sites are disputed and marked as approximate, and most Odyssey locations are later tradition. Quotations keep the original spelling and the attitudes of their time. Corrections are welcome.

## Credits

- Coastlines and rivers: [Natural Earth](https://www.naturalearthdata.com/), public domain
- Typefaces: Almendra and Alegreya Sans, SIL Open Font License, served by Google Fonts
- Place checks: OpenStreetMap Nominatim, data © OpenStreetMap contributors, ODbL
- Book covers are original designs for this project, not the publishers' artwork

Code and content are released under the MIT License.
