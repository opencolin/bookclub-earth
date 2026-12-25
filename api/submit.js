import { createHmac, randomUUID } from 'node:crypto';
import { tasks } from '@trigger.dev/sdk';
import { deletePhoto, mark, paths, putPhoto, remove } from '../lib/store.js';

const MAX = 2_000_000;
// A limit that is not a number must not switch the limit off.
const limit = (v, d) => (Number.isFinite(Number(v)) && v !== '' && v != null ? Number(v) : d);
const fail = (status, error) => Response.json({ error }, { status, headers: { 'Cache-Control': 'no-store' } });
const kind = (b) => (b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff ? 'image/jpeg' : b[0] === 0x89 && b[1] === 0x50 && b[2] === 0x4e && b[3] === 0x47 ? 'image/png' : null);

export async function POST(request) {
  if (!process.env.TRIGGER_SECRET_KEY || process.env.SUBMISSIONS === 'off') return fail(503, 'The library is not taking new books right now.');
  const origin = request.headers.get('origin');
  if (origin && (!URL.canParse(origin) || new URL(origin).host !== request.headers.get('host'))) return fail(403, 'Please add books from the site itself.');
  if (Number(request.headers.get('content-length') ?? 0) > MAX) return fail(413, 'That photo is too large.');
  const bytes = new Uint8Array(await request.arrayBuffer());
  const type = kind(bytes);
  if (!type || bytes.length > MAX) return fail(400, 'Please send a JPEG or PNG photo under 2 MB.');

  // Every book costs money to research, so each visitor and each day has a limit.
  const day = new Date().toISOString().slice(0, 10);
  const ip = request.headers.get('x-real-ip') ?? 'unknown';
  const who = createHmac('sha256', process.env.TRIGGER_SECRET_KEY).update(day + ip).digest('hex').slice(0, 20);
  let id;
  try {
    const used = await paths(`limits/${day}/`);
    if (used.length >= limit(process.env.DAILY_LIMIT, 25)) return fail(429, 'The mapmaker is fully booked today. Please try tomorrow.');
    if (used.filter((p) => p.startsWith(`limits/${day}/${who}-`)).length >= limit(process.env.VISITOR_LIMIT, 10)) return fail(429, 'You have reached the limit for today. Please try tomorrow.');
    id = randomUUID();
    await mark(`limits/${day}/${who}-${id}`);
    await putPhoto(id, bytes, type);
    const run = await tasks.trigger('add-book', { photo: id }, { idempotencyKey: id });
    return Response.json({ run: run.id, token: run.publicAccessToken }, { status: 202, headers: { 'Cache-Control': 'no-store' } });
  } catch (e) {
    console.error(e);
    // A submission that never started should not cost the visitor a turn or leave their photo behind.
    if (id) await Promise.allSettled([remove(`limits/${day}/${who}-${id}`), deletePhoto(id)]);
    return fail(502, 'Something went wrong on our side. Please try again.');
  }
}
