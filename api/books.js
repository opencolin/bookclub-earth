import { paths, readJson } from '../lib/store.js';

export async function GET() {
  try {
    const files = (await paths('books/', 300)).filter((p) => p.endsWith('.json'));
    const books = (await Promise.all(files.map((p) => readJson(p).catch(() => null)))).filter(Boolean).map(({ src, at, ...b }) => ({ ...b, at })).sort((a, b) => (a.at < b.at ? 1 : -1));
    const open = Boolean(process.env.TRIGGER_SECRET_KEY) && process.env.SUBMISSIONS !== 'off';
    return Response.json({ books, open }, { headers: { 'Cache-Control': 'public, s-maxage=60, stale-while-revalidate=120' } });
  } catch (e) {
    console.error(e);
    return Response.json({ books: [], open: false }, { status: 503, headers: { 'Cache-Control': 'no-store' } });
  }
}
