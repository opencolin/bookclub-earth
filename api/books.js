import { paths, readJson } from '../lib/store.js';

export async function GET() {
  try {
    const files = (await paths('books/', 300)).filter((p) => p.endsWith('.json'));
    const read = await Promise.all(files.map((p) => readJson(p).catch(() => null)));
    const books = read.filter(Boolean).map(({ src, at, ...b }) => ({ ...b, at })).sort((a, b) => (a.at < b.at ? 1 : -1));
    const open = Boolean(process.env.TRIGGER_SECRET_KEY) && process.env.SUBMISSIONS !== 'off';
    // A list with a book missing because one read failed is served, but not kept: the next visitor gets a fresh try.
    return Response.json({ books, open }, { headers: { 'Cache-Control': read.every(Boolean) ? 'public, s-maxage=60, stale-while-revalidate=120' : 'no-store' } });
  } catch (e) {
    console.error(e);
    return Response.json({ books: [], open: false }, { status: 503, headers: { 'Cache-Control': 'no-store' } });
  }
}
