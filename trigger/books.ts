import Anthropic from '@anthropic-ai/sdk';
import { AbortTaskRunError, logger, metadata, task } from '@trigger.dev/sdk';
import { checkStops, readCover, research } from '../lib/agent.js';
import { bookId, isStatic, toBook } from '../lib/book.js';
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

    const seen = await readCover(client, MODEL, image as never);
    logger.info('Cover read', seen);
    const done = async <T,>(r: T) => { await deletePhoto(photo); return r; };
    if (!seen.is_book_cover || !seen.title || seen.confidence === 'low') return done({ state: 'rejected', why: 'We could not read that cover. Try a sharper photo with the title in view.' } as const);
    if (!seen.suitable) return done({ state: 'rejected', why: 'That one is not a fit for the library.' } as const);
    if (isStatic(seen.title)) return done({ state: 'duplicate', title: seen.title } as const);
    const first = await readJson(`books/${bookId(seen.title, seen.author)}.json`);
    if (first) return done({ state: 'done', book: first } as const);

    stage(`Researching ${seen.title}`);
    const draft = await research(client, MODEL, seen.title, seen.author, () => { metadata.increment('turns', 1); });
    if (!draft.mappable) return done({ state: 'rejected', why: `We could not find enough real places in ${draft.title} to make a map.` } as const);

    stage('Checking the places');
    const { stops, checked, far } = await checkStops(draft.stops);
    const book = toBook({ ...draft, stops });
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
