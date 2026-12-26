// The shape of a book in the library, and every check a machine-made one must pass.
import { z } from 'zod';

export const MOTIFS = ['coin', 'river', 'star', 'peaks', 'clock', 'tortoise', 'ship', 'canoe', 'moon', 'ice'];
export const STATIC_IDS = ['golden-trade', 'mungo-park', 'ibn-battuta', 'marco-polo', 'eighty-days', 'beagle', 'odyssey', 'lewis-clark', 'south'];
const STATIC_TITLES = ['the golden trade of the moors', 'travels in the interior districts of africa', 'travels in the interior of africa', 'the travels of ibn battuta', 'the travels of marco polo', 'around the world in eighty days', 'the voyage of the beagle', 'the odyssey', 'the journals of lewis and clark', 'south'];
const TEXT_HOSTS = ['www.gutenberg.org', 'gutenberg.org', 'archive.org', 'openlibrary.org', 'en.wikisource.org', 'standardebooks.org', 'wellcomecollection.org'];

const text = (max) => z.string().trim().min(1).max(max).refine((s) => !/[<>]/.test(s), 'no markup');
const hex = z.string().regex(/^#[0-9a-f]{6}$/i);

/** What an atlas shows, and the letter each kind is stored under. */
export const KINDS = { city: 'C', town: 'T', people: 'P', realm: 'K', land: 'L', mountains: 'M', water: 'W', conflict: 'X' };
/** The kinds with one spot on the ground, whose position can be checked and can be approximate. */
export const POINTS = ['city', 'town', 'conflict'];
const lat = z.number().min(-80).max(80), lon = z.number().min(-180).max(180);
const when = z.string().trim().max(40).refine((s) => !/[<>]/.test(s), 'no markup').default('');
const inChapters = z.array(z.number().int().min(1).max(99)).max(3).default([]);

/** What the research agent must hand back: an atlas of the book, not a list of stops. */
export const Draft = z.object({
  mappable: z.boolean(),
  reason: z.string().max(300).default(''),
  title: text(120), author: text(90), year: text(24),
  cover_lines: z.array(text(18)).min(1).max(3),
  cover_color: hex, cover_text_color: hex, route_color: hex,
  motif: z.enum(MOTIFS),
  summary: text(260),
  kind: z.enum(['route', 'places']),
  pin: z.object({ lat, lon }),
  places: z.array(z.object({
    name: text(48), kind: z.enum(Object.keys(KINDS)), lat, lon,
    modern_place: z.string().trim().max(90).default(''),
    note: text(220), date: when,
    also: z.array(text(48)).max(4).default([]),
    rank: z.number().int().min(1).max(3),
    certain: z.boolean(), chapters: inChapters,
  })).max(90),
  routes: z.array(z.object({ name: text(60), note: text(220), date: when, path: z.array(text(48)).min(2).max(30), chapters: inChapters })).max(12).default([]),
  highlights: z.array(text(48)).max(14).default([]),
  chapters: z.array(z.object({ number: z.number().int().min(1).max(99), title: text(100), first_page: z.number().int().min(1).max(3000).nullable().default(null) })).max(60).default([]),
  isbn: z.string().trim().max(20).default(''),
  full_text_url: z.string().max(300).default(''),
  sources: z.array(z.string().max(400)).max(12).default([]),
});

const BEND = /^\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*$/;
const key = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
const quoted = (l) => l.map((s) => JSON.stringify(s)).join(', ');
/** The checks that cut across fields, such as a route naming a place that is not on the map. Says what is wrong in words the model can act on. */
export function problems(d) {
  if (!d.mappable) return [];
  const out = [], names = new Set(d.places.map((p) => key(p.name)));
  if (d.places.length < 6) out.push('places: an atlas needs at least 6 real places. Add supported ones or set mappable to false.');
  if (names.size < d.places.length) out.push('places: two places share a name. Give each a name of its own.');
  const undated = d.places.filter((p) => p.kind === 'conflict' && !p.date);
  if (undated.length) out.push(`places: every conflict needs a date. Missing for ${quoted(undated.map((p) => p.name))}.`);
  for (const r of d.routes) {
    const lost = r.path.filter((s) => !BEND.test(s) && !names.has(key(s)));
    if (lost.length) out.push(`routes: ${JSON.stringify(r.name)} passes through ${quoted(lost)}, which is not one of your places. Use the place names exactly, or write a bend as "lat,lon".`);
  }
  const stray = d.highlights.filter((s) => !names.has(key(s)));
  if (stray.length) out.push(`highlights: ${quoted(stray)} is not one of your places.`);
  const listed = new Set(d.chapters.map((c) => c.number)), cited = [...new Set([...d.places, ...d.routes].flatMap((x) => x.chapters))].filter((n) => !listed.has(n));
  if (cited.length) out.push(d.chapters.length ? `chapters: places or routes cite chapter ${cited.join(', ')}, which is not in your chapters list.` : 'chapters: places or routes cite chapters, but the chapters list is empty. List the chapters, or leave those references empty.');
  if (d.kind === 'route' && !d.routes.length) out.push('routes: kind is "route", so give the journey as the first route.');
  return out.slice(0, 12);
}

export const slugify = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 60).replace(/-$/, '');
const plain = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[:;(].*$/, '').replace(/[^a-z0-9 ]/g, '').trim();
export const isStatic = (title) => STATIC_TITLES.includes(plain(title));
// The static books that are on the page now (SHOW in src/books.py). The others are mapped but not published yet.
const SHOWN_TITLES = ['the golden trade of the moors'];
export const isShown = (title) => SHOWN_TITLES.includes(plain(title));
/** Stands in for a title or name with no Latin letters, so such books still get ids of their own. */
const tag = (s) => { let h = 5381; for (const c of s) h = ((h * 33) ^ c.codePointAt(0)) >>> 0; return `x${h.toString(36)}`; };
/** Title plus surname, so two books with one title do not collide. */
export const bookId = (title, author) => { const t = title.replace(/[:;(].*$/, '').trim(), a = author.split(/,|&| and /)[0].trim().split(/\s+/).at(-1) ?? ''; return `${slugify(t) || tag(t)}-${slugify(a) || (a ? tag(a) : 'anon')}`.slice(0, 80); };

const lum = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255).map((c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4)).reduce((a, c, i) => a + c * [0.2126, 0.7152, 0.0722][i], 0);
export const contrast = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
export const readable = (bg, fg) => (contrast(bg, fg) >= 4.5 ? fg : contrast(bg, '#fff3cf') >= contrast(bg, '#1b1430') ? '#fff3cf' : '#1b1430');

export const httpsUrl = (u) => { try { const x = new URL(u); return x.protocol === 'https:' && !x.username ? x.href : null; } catch { return null; } };
export const textUrl = (u) => { const h = httpsUrl(u); return h && TEXT_HOSTS.includes(new URL(h).hostname) ? h : null; };

export const km = (a, b) => { const r = Math.PI / 180, h = Math.sin((b.lat - a.lat) * r / 2) ** 2 + Math.cos(a.lat * r) * Math.cos(b.lat * r) * Math.sin((b.lon - a.lon) * r / 2) ** 2; return 12742 * Math.asin(Math.sqrt(h)); };

/** A rough year, for putting conflicts in order: "c. 513 BC" is -513, "5th century BC" is -450, "13 March 1591" is 1591. Null when no year can be read. */
export const yearOf = (s) => {
  const t = s.toLowerCase(), era = /\bb\.?\s?c\.?(e\.?)?\b/.test(t) ? -1 : 1;
  const age = t.match(/(\d+)(?:st|nd|rd|th)\s+(century|millennium)/);
  if (age) { const span = age[2] === 'century' ? 100 : 1000; return era * ((+age[1] - 1) * span + span / 2); }
  const n = t.match(/\d{3,4}/) ?? t.match(/\d{1,2}/);
  return n ? era * +n[0] : null;
};

/** Turn a checked draft into the record the page draws. ia is an archive.org scan readers can open, and lend says it must be borrowed first. cv is the id of the book's cover picture at Open Library. */
export function toBook(d, { ia, lend, isbn, cv } = {}) {
  const url = textUrl(d.full_text_url), code = (isbn || d.isbn).replace(/[^0-9Xx]/g, '');
  // Conflicts go last and in date order, which is the order the page steps through them. The rest keep the order given.
  const fights = d.places.filter((p) => p.kind === 'conflict'), years = fights.map((p) => yearOf(p.date));
  const dated = years.every((y) => y !== null) ? fights.map((p, i) => [years[i], i, p]).sort((a, b) => a[0] - b[0] || a[1] - b[1]).map((x) => x[2]) : fights;
  const places = [...d.places.filter((p) => p.kind !== 'conflict'), ...dated], at = new Map(places.map((p, i) => [key(p.name), i]));
  const approx = (p) => POINTS.includes(p.kind) && !p.certain;
  const tour = [...new Set(d.highlights.map((s) => at.get(key(s))).filter((i) => i !== undefined))];
  // A page that was loaded before atlases existed still reads numbered stops, so the highlights are kept in that form too.
  const stops = (tour.length > 2 ? tour.map((i) => places[i]) : [...places].sort((a, b) => b.rank - a.rank).slice(0, 12)).map((p) => ({ n: p.name, la: p.lat, lo: p.lon, t: approx(p) ? `${p.note} (Position approximate)` : p.note }));
  return {
    id: bookId(d.title, d.author), v: 2, t: d.title, a: d.author, yr: d.year, tl: d.cover_lines,
    c: d.cover_color, f: readable(d.cover_color, d.cover_text_color), r: d.route_color, m: d.motif, k: d.kind,
    la: d.pin.lat, lo: d.pin.lon, n: d.summary,
    ...(ia ? { ia, ...(lend ? { lend: 1 } : {}), u: `https://archive.org/details/${ia}`, ul: 'Open the book' } : url ? { u: url, ul: 'Find the full text' } : {}),
    ...(/^(\d{9}[\dXx]|\d{13})$/.test(code) ? { isbn: code.toUpperCase() } : {}),
    ...(Number.isInteger(cv) && cv > 0 ? { cv } : {}),
    ...(d.chapters.length ? { ch: d.chapters.map((c) => [c.number, c.title, c.first_page ?? 0]) } : {}),
    p: places.map((p) => ({
      n: p.name, k: KINDS[p.kind], la: p.lat, lo: p.lon, g: p.note, z: p.rank,
      ...(p.date ? { dt: p.date } : {}), ...(p.also.length ? { q: [p.name, ...p.also] } : {}), ...(approx(p) ? { d: 1 } : {}), ...(p.chapters.length ? { hc: p.chapters } : {}),
    })),
    rt: d.routes.map((r) => ({
      n: r.name, g: r.note, ...(r.date ? { dt: r.date } : {}), ...(r.chapters.length ? { hc: r.chapters } : {}),
      s: r.path.map((s) => { const b = s.match(BEND), p = places[at.get(key(s))]; return b ? [+b[1], +b[2]] : p && [p.lat, p.lon]; }).filter((q) => q && Math.abs(q[0]) <= 84 && Math.abs(q[1]) <= 180),
      via: [...new Set(r.path.map((s) => at.get(key(s))).filter((i) => i !== undefined))],
    })).filter((r) => r.s.length > 1),
    hl: tour, s: stops,
    src: d.sources.map(httpsUrl).filter(Boolean).slice(0, 8), at: new Date().toISOString(),
  };
}
