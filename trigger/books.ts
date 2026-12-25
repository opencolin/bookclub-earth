import Anthropic from '@anthropic-ai/sdk';
import { AbortTaskRunError, logger, metadata, task } from '@trigger.dev/sdk';
import { Declined, checkStops, readCover, research } from '../lib/agent.js';
import { bookId, isShown, isStatic, toBook } from '../lib/book.js';
import { deletePhoto, getPhoto, readJson, remove, writeJson } from '../lib/store.js';

const MODEL = process.env.ANTHROPIC_MODEL ?? 'claude-sonnet-5-6';
const stage = (s: string) => metadata.set('stage', s);
const safeId = (id: string) => { if (!/^[a-z0-9-]{3,80}$/.test(id)) throw new AbortTaskRunError('Bad book id'); return id; };

/** Cover photo in, finished map out. */
export const addBook = task({
  id: 'add-book',
  queue: { concurrencyLimit: 2 },
  run: async ({ photo }: { photo: string }) => {
    const client = new Anthropic();
    stage('Reading the cover');
    const image = await getPhoto(photo);
    if (!image) throw new AbortTaskRunError('The photo is gone');

    const deadline = AbortSignal.timeout(10 * 60_000); // research must stop early enough for the place checks to fit in maxDuration
    // Cleaning up must never fail a finished book. A photo that survives this expires within a day.
    const done = async <T,>(r: T) => { await deletePhoto(photo).catch((e) => logger.warn('Photo not deleted', { photo, error: String(e) })); return r; };
    // A refusal is an answer, not a fault: say so once instead of failing and running the task again.
    const declined = <T,>(p: Promise<T>) => p.catch((e) => { if (e instanceof Declined) return null; throw e; });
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

    stage(`Researching ${seen.title}`);
    const draft = await declined(research(client, MODEL, seen.title, seen.author, () => { metadata.increment('turns', 1); }, deadline)
      // A second attempt cannot fix these, and it would pay for the whole book again.
      .catch((e) => { throw deadline.aborted ? new AbortTaskRunError('Research ran out of time') : /No valid map/.test(String(e?.message)) ? new AbortTaskRunError(e.message) : e; }));
    if (!draft) return done({ state: 'rejected', why: 'That one is not a fit for the library.' } as const);
    if (!draft.mappable) return done({ state: 'rejected', why: `We could not find enough real places in ${draft.title} to make a map.` } as const);

    stage('Checking the places');
    const { stops, checked, far } = await checkStops(draft.stops);
    logger.info('Places checked', { stops: draft.stops.length, checked, far });
    const book = toBook({ ...draft, stops });
    if (book.id !== coverId) await writeJson(`alias/${coverId}.json`, { id: book.id });
    const again = await readJson(`books/${book.id}.json`);
    if (again) return done({ state: 'done', book: again } as const);

    // Anything doubtful waits for a person. So does everything if REVIEW_ALL is on.
    const doubt = seen.confidence !== 'high' || far > Math.max(1, checked * 0.25) || book.src.length === 0;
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
