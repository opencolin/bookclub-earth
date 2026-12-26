import Anthropic from '@anthropic-ai/sdk';
import { AbortTaskRunError, logger, metadata, task } from '@trigger.dev/sdk';
import { Declined, checkStops, readCover, research } from '../lib/agent.js';
import { findCopy } from '../lib/archive.js';
import { POINTS, bookId, isShown, isStatic, toBook } from '../lib/book.js';
import { deletePhoto, getPhoto, readJson, remove, writeJson } from '../lib/store.js';

const MODEL = process.env.ANTHROPIC_MODEL ?? 'claude-sonnet-5-6';
const stage = (s: string) => metadata.set('stage', s);
const safeId = (id: string) => { if (!/^[a-z0-9-]{3,80}$/.test(id)) throw new AbortTaskRunError('Bad book id'); return id; };
// A refusal is an answer, not a fault: say so once instead of failing and running the task again.
const declined = <T,>(p: Promise<T>) => p.catch((e) => { if (e instanceof Declined) return null; throw e; });

/** Research a book, check its places, find a copy readers can open, and assemble the atlas. Null when the model declines the book. */
async function compose(client: Anthropic, title: string, author: string) {
  const deadline = AbortSignal.timeout(10 * 60_000); // research must stop early enough for the checks to fit in maxDuration
  stage(`Researching ${title}`);
  const draft = await declined(research(client, MODEL, title, author, () => { metadata.increment('turns', 1); }, deadline)
    // A second attempt cannot fix these, and it would pay for the whole book again.
    .catch((e) => { throw deadline.aborted ? new AbortTaskRunError('Research ran out of time') : /No valid map/.test(String(e?.message)) ? new AbortTaskRunError(e.message) : e; }));
  if (!draft) return null;
  if (!draft.mappable) return { draft, book: null, checked: 0, far: 0 };

  stage('Checking the places');
  // Only a place with one spot on the ground can be checked. Two books may be in the works at once, so each asks at half the pace the service allows.
  const points = draft.places.filter((p) => POINTS.includes(p.kind));
  const { stops, checked, far } = await checkStops(points, { limit: 40, wait: 2200 });
  const fixed = new Map(points.map((p, i) => [p, stops[i]]));
  const copy = await findCopy(draft.title, draft.author);
  logger.info('Places checked', { places: draft.places.length, routes: draft.routes.length, chapters: draft.chapters.length, checked, far, copy: copy?.ia ?? null });
  return { draft, book: toBook({ ...draft, places: draft.places.map((p) => fixed.get(p) ?? p) }, copy ?? {}), checked, far };
}

/** Cover photo in, finished atlas out. */
export const addBook = task({
  id: 'add-book',
  queue: { concurrencyLimit: 2 },
  run: async ({ photo }: { photo: string }) => {
    const client = new Anthropic();
    stage('Reading the cover');
    const image = await getPhoto(photo);
    if (!image) throw new AbortTaskRunError('The photo is gone');

    // Cleaning up must never fail a finished book. A photo that survives this expires within a day.
    const done = async <T,>(r: T) => { await deletePhoto(photo).catch((e) => logger.warn('Photo not deleted', { photo, error: String(e) })); return r; };
    const seen = await declined(readCover(client, MODEL, image as never));
    if (!seen) return done({ state: 'rejected', why: 'That one is not a fit for the library.' } as const);
    logger.info('Cover read', seen);
    if (!seen.is_book_cover || !seen.title || seen.confidence === 'low') return done({ state: 'rejected', why: 'We could not read that cover. Try a sharper photo with the title in view.' } as const);
    if (!seen.suitable) return done({ state: 'rejected', why: 'That one is not a fit for the library.' } as const);
    // A static book that is not on the page yet is waiting for a person, not already in the library.
    if (isStatic(seen.title)) return done(isShown(seen.title) ? { state: 'duplicate', title: seen.title } as const : { state: 'held', title: seen.title } as const);
    // Research may title the book differently from the cover, so the cover's id is remembered as an alias.
    const coverId = bookId(seen.title, seen.author);
    const known = (await readJson(`alias/${coverId}.json`))?.id ?? coverId;
    const first = await readJson(`books/${known}.json`);
    if (first) return done({ state: 'done', book: first } as const);
    const waiting = await readJson(`review/${known}.json`);
    if (waiting) return done({ state: 'held', title: waiting.t } as const);

    const made = await compose(client, seen.title, seen.author);
    if (!made) return done({ state: 'rejected', why: 'That one is not a fit for the library.' } as const);
    const { draft, book, checked, far } = made;
    if (!book) return done({ state: 'rejected', why: `We could not find enough real places in ${draft.title} to make a map.` } as const);
    if (book.id !== coverId) await writeJson(`alias/${coverId}.json`, { id: book.id });
    const again = await readJson(`books/${book.id}.json`);
    if (again) return done({ state: 'done', book: again } as const);

    // Anything doubtful waits for a person. So does everything if REVIEW_ALL is on.
    const doubt = seen.confidence !== 'high' || far > Math.max(2, checked * 0.25) || book.src.length === 0;
    if (doubt || process.env.REVIEW_ALL === 'true') {
      await writeJson(`review/${book.id}.json`, book);
      logger.warn('Held for review', { id: book.id, confidence: seen.confidence, checked, far, sources: book.src });
      return done({ state: 'held', title: book.t } as const);
    }
    stage('Adding it to the library');
    await writeJson(`books/${book.id}.json`, book);
    return done({ state: 'done', book } as const);
  },
  onFailure: async ({ payload }) => { await deletePhoto(payload.photo).catch(() => {}); },
});

/** Run from the Trigger.dev dashboard to map a book again to the current standard. It keeps its id and its place, in the library or in review. */
export const remapBook = task({
  id: 'remap-book',
  queue: { concurrencyLimit: 1 },
  run: async ({ id }: { id: string }) => {
    const where = (await readJson(`books/${safeId(id)}.json`)) ? 'books' : 'review';
    const old = await readJson(`${where}/${id}.json`);
    if (!old) throw new AbortTaskRunError('No such book');
    const made = await compose(new Anthropic(), old.t, old.a);
    if (!made?.book) throw new AbortTaskRunError('The book could not be mapped again. The old map is unchanged.');
    stage('Adding it to the library');
    // A cover the book already has, perhaps chosen by hand, stays.
    const book = { ...made.book, id, ...(old.cv ? { cv: old.cv } : {}) };
    await writeJson(`${where}/${id}.json`, book);
    return { remapped: id, in: where, places: book.p.length, routes: book.rt.length, chapters: book.ch?.length ?? 0, copy: 'ia' in book ? book.ia : null, checked: made.checked, far: made.far };
  },
});

/** Run from the Trigger.dev dashboard as { "id": "..." } to give a book its published cover. It asks Open Library again. Add "cover" to choose one by hand: an Open Library cover id, or 0 for the drawn jacket. */
export const coverBook = task({
  id: 'cover-book',
  run: async ({ id, cover }: { id: string; cover?: number }) => {
    const where = (await readJson(`books/${safeId(id)}.json`)) ? 'books' : 'review';
    const book = await readJson(`${where}/${id}.json`);
    if (!book) throw new AbortTaskRunError('No such book');
    if (cover !== undefined && !(Number.isInteger(cover) && cover >= 0)) throw new AbortTaskRunError('cover is an Open Library cover id, a whole number, or 0 for the drawn jacket');
    const cv = cover ?? (await findCopy(book.t, book.a))?.cv;
    if (cover === undefined && !cv) throw new AbortTaskRunError('Open Library has no cover for this book. Nothing was changed.');
    const next = { ...book, cv };
    if (!cv) delete next.cv;
    await writeJson(`${where}/${id}.json`, next);
    return { covered: id, in: where, cover: cv || null };
  },
});

/** Run from the Trigger.dev dashboard to publish a book that was held. */
export const approveBook = task({
  id: 'approve-book',
  run: async ({ id }: { id: string }) => {
    const book = await readJson(`review/${safeId(id)}.json`);
    if (!book) throw new AbortTaskRunError('Nothing in review with that id');
    await writeJson(`books/${id}.json`, book);
    await remove(`review/${id}.json`);
    return { published: id };
  },
});

/** Run from the dashboard to take a book off the map. It goes back to review. */
export const removeBook = task({
  id: 'remove-book',
  run: async ({ id }: { id: string }) => {
    const book = await readJson(`books/${safeId(id)}.json`);
    if (!book) throw new AbortTaskRunError('No such book');
    await writeJson(`review/${id}.json`, book);
    await remove(`books/${id}.json`);
    return { removed: id };
  },
});
