# bookclub.earth

A library of travel and history books on a world map. Tap a cover to open its map and follow the route.

- `public/index.html`: the library, with ten books and nine route maps
- `public/golden.html`: a full atlas for *The Golden Trade of the Moors*, with places, trade routes, conflicts and caravan directions

Both are static pages with no framework. A few small functions and one background task handle new books.

## Add a book from a photo

Tap **Add a book** on the site and photograph a cover. Behind it:

1. `api/submit.js` checks the photo, applies daily limits, stores it privately and starts a [Trigger.dev](https://trigger.dev) run.
2. `trigger/books.ts` runs the `add-book` task. Claude reads the cover, researches the book with web search and files a structured map.
3. The map is validated (`lib/book.js`) and its coordinates are compared with OpenStreetMap. Clear cases are published. Doubtful ones wait in review.
4. The photo is deleted. The cover on the map is an original drawing, never the photo.

Run `approve-book` or `remove-book` with `{ "id": "..." }` from the Trigger.dev dashboard to publish a held book or take one down.

### Set it up

1. Create a Trigger.dev project and put its ref in `trigger.config.ts`.
2. Connect the GitHub repo, and optionally the Vercel project, in Trigger.dev so tasks deploy with the site.
3. Connect a **private** Vercel Blob store to the Vercel project.
4. Set the variables in `.env.example`. The task needs `ANTHROPIC_API_KEY` and `BLOB_READ_WRITE_TOKEN` in Trigger.dev. The site needs `TRIGGER_SECRET_KEY` in Vercel.

The button stays hidden until `TRIGGER_SECRET_KEY` is set. Each book uses paid API calls, so set a spend limit on the Claude key as well as `DAILY_LIMIT`.

Tests: `npm test`. Types: `npm run check`.

## Add a book by hand

Add an entry to `src/books.py`, then run:

    pip install shapely numpy pillow
    ./build.sh

Open it locally with `python3 -m http.server -d public`.

## Accuracy

Notes and stops come from general historical knowledge, not from the books' own text or indexes. Routes are simplified, several sites are disputed and marked as uncertain, and most Odyssey locations are later tradition. Corrections are welcome.

## Credits

- Coastlines and rivers: [Natural Earth](https://www.naturalearthdata.com/), public domain
- Typefaces: Almendra and Alegreya Sans, SIL Open Font License, served by Google Fonts
- Place checks: OpenStreetMap Nominatim, data © OpenStreetMap contributors, ODbL
- Book covers are original designs for this project, not the publishers' artwork

Code and content are released under the MIT License.
