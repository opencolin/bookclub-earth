// The shape of a book in the library, and every check a machine-made one must pass.
import { z } from 'zod';

export const MOTIFS = ['coin', 'river', 'star', 'peaks', 'clock', 'tortoise', 'ship', 'canoe', 'moon', 'ice'];
export const STATIC_IDS = ['golden-trade', 'mungo-park', 'ibn-battuta', 'marco-polo', 'eighty-days', 'beagle', 'odyssey', 'lewis-clark', 'south'];
const STATIC_TITLES = ['the golden trade of the moors', 'travels in the interior districts of africa', 'travels in the interior of africa', 'the travels of ibn battuta', 'the travels of marco polo', 'around the world in eighty days', 'the voyage of the beagle', 'the odyssey', 'the journals of lewis and clark', 'south'];
const TEXT_HOSTS = ['www.gutenberg.org', 'gutenberg.org', 'archive.org', 'openlibrary.org', 'en.wikisource.org', 'standardebooks.org', 'wellcomecollection.org'];

const text = (max) => z.string().trim().min(1).max(max).refine((s) => !/[<>]/.test(s), 'no markup');
const hex = z.string().regex(/^#[0-9a-f]{6}$/i);

/** What the research agent must hand back. */
export const Draft = z.object({
  mappable: z.boolean(),
  reason: z.string().max(300).default(''),
  title: text(120), author: text(90), year: text(24),
  cover_lines: z.array(text(18)).min(1).max(3),
  cover_color: hex, cover_text_color: hex, route_color: hex,
  motif: z.enum(MOTIFS),
  summary: text(260),
  kind: z.enum(['route', 'places']),
  pin: z.object({ lat: z.number().min(-80).max(80), lon: z.number().min(-180).max(180) }),
  stops: z.array(z.object({
    name: text(40), modern_place: z.string().trim().max(90).default(''),
    lat: z.number().min(-80).max(80), lon: z.number().min(-180).max(180),
    note: text(220), certain: z.boolean(),
  })).max(24),
  full_text_url: z.string().max(300).default(''),
  sources: z.array(z.string().max(400)).max(12).default([]),
});

export const slugify = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 60).replace(/-$/, '');
const plain = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[:;(].*$/, '').replace(/[^a-z0-9 ]/g, '').trim();
export const isStatic = (title) => STATIC_TITLES.includes(plain(title));
// The static books that are on the page now (SHOW in src/books.py). The others are mapped but not published yet.
const SHOWN_TITLES = ['the golden trade of the moors'];
export const isShown = (title) => SHOWN_TITLES.includes(plain(title));
/** Title plus surname, so two books with one title do not collide. */
/** Stands in for a title or name with no Latin letters, so such books still get ids of their own. */
const tag = (s) => { let h = 5381; for (const c of s) h = ((h * 33) ^ c.codePointAt(0)) >>> 0; return `x${h.toString(36)}`; };
export const bookId = (title, author) => { const t = title.replace(/[:;(].*$/, '').trim(), a = author.split(/,|&| and /)[0].trim().split(/\s+/).at(-1) ?? ''; return `${slugify(t) || tag(t)}-${slugify(a) || (a ? tag(a) : 'anon')}`.slice(0, 80); };

const lum = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255).map((c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4)).reduce((a, c, i) => a + c * [0.2126, 0.7152, 0.0722][i], 0);
export const contrast = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
export const readable = (bg, fg) => (contrast(bg, fg) >= 4.5 ? fg : contrast(bg, '#fff3cf') >= contrast(bg, '#1b1430') ? '#fff3cf' : '#1b1430');

export const httpsUrl = (u) => { try { const x = new URL(u); return x.protocol === 'https:' && !x.username ? x.href : null; } catch { return null; } };
export const textUrl = (u) => { const h = httpsUrl(u); return h && TEXT_HOSTS.includes(new URL(h).hostname) ? h : null; };

export const km = (a, b) => { const r = Math.PI / 180, h = Math.sin((b.lat - a.lat) * r / 2) ** 2 + Math.cos(a.lat * r) * Math.cos(b.lat * r) * Math.sin((b.lon - a.lon) * r / 2) ** 2; return 12742 * Math.asin(Math.sqrt(h)); };

/** Turn a checked draft into the record the page draws. */
export function toBook(d) {
  const url = textUrl(d.full_text_url);
  return {
    id: bookId(d.title, d.author), t: d.title, a: d.author, yr: d.year, tl: d.cover_lines,
    c: d.cover_color, f: readable(d.cover_color, d.cover_text_color), r: d.route_color, m: d.motif, k: d.kind,
    la: d.pin.lat, lo: d.pin.lon, n: d.summary,
    ...(url ? { u: url, ul: 'Find the full text' } : {}),
    s: d.stops.map((s) => ({ n: s.name, la: s.lat, lo: s.lon, t: s.certain || /uncertain|approximate/i.test(s.note) ? s.note : `${s.note} (Position approximate)` })),
    src: d.sources.map(httpsUrl).filter(Boolean).slice(0, 8), at: new Date().toISOString(),
  };
}
