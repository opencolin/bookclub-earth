import assert from 'node:assert/strict';
import test from 'node:test';
import { Declined, checkStops, readCover, research } from '../lib/agent.js';
import { findCopy } from '../lib/archive.js';
import { Draft, bookId, contrast, isShown, isStatic, problems, textUrl, toBook, yearOf } from '../lib/book.js';

const place = (name, kind, lat, lon, more = {}) => ({ name, kind, lat, lon, note: `${name} in the book.`, rank: 2, certain: true, ...more });
const draft = { mappable: true, reason: '', title: 'Kon-Tiki', author: 'Thor Heyerdahl', year: '1948', cover_lines: ['Kon-Tiki'], cover_color: '#f0e0b0', cover_text_color: '#ffffff', route_color: '#ff5a45', motif: 'ship', summary: 'Six men cross the Pacific on a balsa raft.', kind: 'route', pin: { lat: -10, lon: -110 },
  places: [
    place('Callao', 'town', -12.05, -77.15, { modern_place: 'Callao, Peru', date: 'April 1947', rank: 3, chapters: [4] }),
    place('Humboldt Current', 'water', -9, -85, { also: ['Peru Current'], certain: false }),
    place('Wreck on the reef', 'conflict', -16.05, -142.4, { modern_place: 'Raroia, French Polynesia', date: '7 August 1947', certain: false }),
    place('Polynesians', 'people', -17, -150),
    place('Inca Empire', 'realm', -13.5, -72),
    place('Storm off Peru', 'conflict', -10, -90, { date: 'late 1946' }),
    place('Tuamotu Archipelago', 'land', -17, -143),
    place('Andes', 'mountains', -11, -76),
    place('Raroia', 'town', -16.05, -142.4, { modern_place: 'Raroia, French Polynesia', rank: 3, chapters: [7] }),
  ],
  routes: [{ name: 'The voyage of the raft', note: 'Six men drift west on the current.', date: '1947', path: ['Callao', '-8.5,-100', 'raroia'], chapters: [4, 7] }],
  highlights: ['Callao', 'Raroia', 'Andes'],
  chapters: [{ number: 4, title: 'Across the Pacific', first_page: 75 }, { number: 7, title: 'To the South Sea Islands' }],
  isbn: '978-0-671-72652-2', full_text_url: 'https://evil.example/x', sources: ['https://en.wikipedia.org/wiki/Kon-Tiki_expedition', 'javascript:alert(1)'] };
const use = (name, input) => ({ stop_reason: 'tool_use', content: [{ type: 'tool_use', id: 'u', name, input }] });
const fake = (...replies) => { const calls = []; return { calls, messages: { stream: (p) => ({ finalMessage: async () => { calls.push(structuredClone(p)); return replies.shift(); } }) } }; };
const cover = { is_book_cover: true, suitable: true, title: 'Kon-Tiki', author: 'Thor Heyerdahl', confidence: 'high' };
const photo = { data: Buffer.from('x'), type: 'image/jpeg' };

test('a draft becomes a safe, readable atlas', () => {
  const b = toBook(Draft.parse(draft));
  assert.equal(b.id, 'kon-tiki-heyerdahl'); assert.equal(b.v, 2); assert.ok(contrast(b.c, b.f) >= 4.5);
  assert.equal(b.u, undefined); assert.deepEqual(b.src, ['https://en.wikipedia.org/wiki/Kon-Tiki_expedition']);
  assert.equal(b.isbn, '9780671726522'); assert.deepEqual(b.ch, [[4, 'Across the Pacific', 75], [7, 'To the South Sea Islands', 0]]);
  // every kind has its letter, and the conflicts come last in order of date, whatever order they were given in
  assert.equal(b.p.map((p) => p.k).join(''), 'TWPKLMTXX'); assert.deepEqual(b.p.slice(-2).map((p) => p.n), ['Storm off Peru', 'Wreck on the reef']);
  // only a place with one spot on the ground is ever marked approximate
  assert.deepEqual(b.p.filter((p) => p.d).map((p) => p.n), ['Wreck on the reef']);
  assert.deepEqual(b.p[1].q, ['Humboldt Current', 'Peru Current']); assert.deepEqual([b.p[0].dt, b.p[0].hc, b.p[0].z], ['April 1947', [4], 3]);
  // a route joins its places by name, whatever the capitals, and bends where it is told to
  assert.deepEqual(b.rt[0].s, [[-12.05, -77.15], [-8.5, -100], [-16.05, -142.4]]); assert.deepEqual(b.rt[0].via.map((i) => b.p[i].n), ['Callao', 'Raroia']);
  assert.deepEqual(b.hl.map((i) => b.p[i].n), ['Callao', 'Raroia', 'Andes']); assert.deepEqual(b.s.map((s) => s.n), ['Callao', 'Raroia', 'Andes']);
});
test('a copy that readers can open becomes the way into the book', () => {
  const b = toBook(Draft.parse(draft), { ia: 'kontiki00heye', lend: true, isbn: '0671726528' });
  assert.deepEqual([b.ia, b.lend, b.u, b.ul, b.isbn], ['kontiki00heye', 1, 'https://archive.org/details/kontiki00heye', 'Open the book', '0671726528']);
  assert.equal(toBook(Draft.parse({ ...draft, full_text_url: 'https://www.gutenberg.org/ebooks/103', isbn: 'none' })).ul, 'Find the full text');
  assert.equal(toBook(Draft.parse(draft), { cv: 6990953 }).cv, 6990953); assert.ok(!('cv' in toBook(Draft.parse(draft), { cv: '12' }))); assert.ok(!('cv' in b));
});
test('markup and off-map coordinates are refused', () => {
  assert.ok(!Draft.safeParse({ ...draft, title: '<img src=x>' }).success);
  assert.ok(!Draft.safeParse({ ...draft, pin: { lat: 95, lon: 0 } }).success);
  assert.ok(!Draft.safeParse({ ...draft, cover_color: 'red;x' }).success);
  assert.ok(!Draft.safeParse({ ...draft, places: [place('Nowhere', 'village', 0, 0)] }).success);
  assert.ok(!Draft.safeParse({ ...draft, places: [place('<b>Callao</b>', 'town', 0, 0)] }).success);
});
test('an atlas that does not hang together is sent back with the reasons', () => {
  const p = (over) => problems(Draft.parse({ ...draft, ...over })).join('\n');
  assert.equal(p({}), '');
  assert.match(p({ places: draft.places.slice(0, 3), routes: [], highlights: [] }), /at least 6/);
  assert.match(p({ places: [...draft.places, place('Callao', 'city', 0, 0)] }), /share a name/);
  assert.match(p({ places: [...draft.places, place('Skirmish', 'conflict', 0, 0)] }), /needs a date.*Skirmish/);
  assert.match(p({ routes: [{ ...draft.routes[0], path: ['Callao', 'Tahiti'] }] }), /"Tahiti", which is not one of your places/);
  assert.match(p({ highlights: ['Easter Island'] }), /highlights: "Easter Island"/);
  assert.match(p({ chapters: [] }), /chapters list is empty/); assert.match(p({ chapters: draft.chapters.slice(0, 1) }), /cite chapter 7/);
  assert.match(p({ routes: [] }), /give the journey as the first route/);
  assert.equal(p({ mappable: false, places: [] }), '');
});
test('dates are read well enough to put conflicts in order', () => {
  assert.deepEqual(['c. 513 BC', '5th century BC', 'AD 451', '13 March 1591', '133 to 119 BC', '2nd millennium BC', 'long ago'].map(yearOf), [-513, -450, 451, 1591, -133, -1500, null]);
});
test('ids and links', () => {
  assert.ok(isStatic('The Odyssey')); assert.ok(isStatic('South: The Endurance Expedition')); assert.ok(!isStatic('Kon-Tiki'));
  assert.equal(bookId('Le Ventre de Paris: a novel', 'Émile Zola'), 'le-ventre-de-paris-zola');
  assert.ok(textUrl('https://www.gutenberg.org/ebooks/103')); assert.equal(textUrl('http://archive.org/x'), null);
});
test('the cover reader sends the photo and returns the title', async () => {
  const c = fake(use('report_cover', cover));
  assert.equal((await readCover(c, 'm', photo)).title, 'Kon-Tiki');
  assert.equal(c.calls[0].messages[0].content[0].source.data, 'eA==');
});
test('the cover reader never forces the tool, and asks again when it is skipped or cut off', async () => {
  const c = fake({ stop_reason: 'end_turn', content: [{ type: 'text', text: 'That is Kon-Tiki.' }] }, { ...use('report_cover', {}), stop_reason: 'max_tokens' });
  await assert.rejects(readCover(c, 'm', photo), /No cover report/);
  assert.equal(c.calls.length, 2); assert.ok(c.calls.every((p) => !('tool_choice' in p)));
  assert.match(c.calls[1].messages.at(-1).content, /report_cover/);
  const d = fake({ ...use('report_cover', {}), stop_reason: 'max_tokens' }, use('report_cover', cover));
  assert.equal((await readCover(d, 'm', photo)).title, 'Kon-Tiki');
  assert.deepEqual([d.calls[1].messages.at(-1).content[0].tool_use_id, d.calls[1].messages.at(-1).content[0].is_error], ['u', true]);
});
test('research resumes after a pause and sends bad drafts back', async () => {
  const c = fake({ stop_reason: 'pause_turn', content: [{ type: 'text', text: '...' }], container: { id: 'box' } }, use('save_map', { ...draft, highlights: ['Tahiti'] }), use('save_map', draft));
  assert.equal((await research(c, 'm', 'Kon-Tiki', 'Heyerdahl')).places.length, 9);
  assert.equal(c.calls.length, 3); assert.equal(c.calls[1].messages.at(-1).role, 'assistant');
  assert.deepEqual([c.calls[0].container, c.calls[1].container, c.calls[2].container], [undefined, 'box', 'box']);
  assert.match(c.calls[2].messages.at(-1).content[0].content, /"Tahiti" is not one of your places/);
});
test('a map from a cut-off reply is not used', async () => {
  const c = fake({ ...use('save_map', draft), stop_reason: 'max_tokens' }, use('save_map', draft));
  assert.equal((await research(c, 'm', 'Kon-Tiki', 'Heyerdahl')).places.length, 9);
  assert.equal(c.calls.length, 2); assert.match(c.calls[1].messages.at(-1).content[0].content, /cut off/);
});
test('a place found somewhere else is marked uncertain, and one that cannot be checked keeps its own judgement', async () => {
  const f = async (u) => ({ ok: true, json: async () => (u.includes('Callao') ? [{ lat: '-12.06', lon: '-77.14' }] : [{ lat: '10', lon: '10' }]) });
  const points = [draft.places[0], draft.places[5], draft.places[8]]; // Callao, a storm with no present-day place, Raroia
  const r = await checkStops(points, { fetch: f, wait: 0 });
  assert.deepEqual([r.checked, r.far, r.stops.map((s) => s.certain)], [2, 1, [true, true, false]]);
  const few = await checkStops(points, { fetch: f, wait: 0, limit: 1 });
  assert.deepEqual([few.checked, few.far, few.stops.map((s) => s.certain)], [1, 0, [true, true, true]]);
});
test('books with no Latin letters in the title or name still get ids of their own', () => {
  const a = bookId('Война и мир', 'Лев Толстой'), b = bookId('Анна Каренина', 'Лев Толстой');
  assert.match(a, /^[a-z0-9-]{3,80}$/); assert.notEqual(a, b); assert.equal(a, bookId('Война и мир', 'Лев Толстой'));
  assert.equal(bookId('Kon-Tiki', ''), 'kon-tiki-anon');
});
test('a refusal is reported as declined, and a cover report that fails the schema goes back once', async () => {
  await assert.rejects(readCover(fake({ stop_reason: 'refusal', content: [] }), 'm', photo), Declined);
  await assert.rejects(research(fake({ stop_reason: 'refusal', content: [] }), 'm', 'Kon-Tiki', 'Heyerdahl'), Declined);
  const c = fake(use('report_cover', { ...cover, confidence: 'certain' }), use('report_cover', cover));
  assert.equal((await readCover(c, 'm', photo)).confidence, 'high');
  assert.match(c.calls[1].messages.at(-1).content[0].content, /confidence/);
});
test('a map with no proper source goes back once, then is accepted as it is', async () => {
  const bare = { ...draft, sources: ['wikipedia'] };
  const c = fake(use('save_map', bare), use('save_map', bare));
  assert.deepEqual((await research(c, 'm', 'Kon-Tiki', 'Heyerdahl')).sources, ['wikipedia']);
  assert.equal(c.calls.length, 2); assert.match(c.calls[1].messages.at(-1).content[0].content, /https/);
});
test('the place check stops asking a service that keeps failing, and survives an odd reply', async () => {
  let asked = 0;
  const stops = Array.from({ length: 6 }, (_, i) => ({ ...draft.places[0], name: `Stop ${i}` }));
  const down = await checkStops(stops, { fetch: async () => { asked++; throw new Error('down'); }, wait: 0 });
  assert.deepEqual([asked, down.checked, down.far, down.stops.every((s) => s.certain)], [3, 0, 0, true]);
  const odd = await checkStops(stops.slice(0, 2), { fetch: async () => ({ ok: true, json: async () => ({ error: 'busy' }) }), wait: 0 });
  assert.equal(odd.checked, 0);
});
test('hidden static books are told apart from the ones on the page', () => {
  assert.ok(isShown('The Golden Trade of the Moors')); assert.ok(isStatic('The Odyssey')); assert.ok(!isShown('The Odyssey'));
});
test('the copy to open is the same book by the same author, readable before lendable', async () => {
  const docs = [
    { title: 'Kon-Tiki and I', author_name: ['Erik Hesselberg'], ebook_access: 'public', ia: ['kontikiandi00hess'] },
    { title: 'Kon-Tiki', author_name: ['Someone Else'], ebook_access: 'public', ia: ['wrongauthor'] },
    { title: 'Kon-tiki', author_name: ['Thor Heyerdahl'], ebook_access: 'printdisabled', ia: ['blindonly'], isbn: ['0671726528', '9780671726522'] },
    { title: 'KON-TIKI', author_name: ['Heyerdahl, Thor'], ebook_access: 'borrowable', lending_identifier_s: 'kontiki00heye', ia: ['other', 'kontiki00heye'] },
  ];
  const asked = [], f = (list) => async (u) => { asked.push(u); return { ok: true, json: async () => ({ docs: list }) }; };
  assert.deepEqual(await findCopy('Kon-Tiki: Across the Pacific by Raft', 'Thor Heyerdahl', { fetch: f(docs) }), { ia: 'kontiki00heye', lend: true, isbn: '9780671726522' });
  assert.match(asked[0], /title=Kon-Tiki&author=Heyerdahl/);
  assert.deepEqual(await findCopy('Kon-Tiki', 'Thor Heyerdahl', { fetch: f([...docs, { title: 'Kon-Tiki', author_name: ['Thor Heyerdahl'], ebook_access: 'public', ia: ['free copy!', 'kontikifree'] }]) }), { ia: 'kontikifree', lend: false, isbn: '9780671726522' });
  // The cover is the one on the scan's own record, or failing that on the first record of the same book that has one.
  const shown = [{ ...docs[2], cover_i: 111 }, { ...docs[3], cover_i: 222 }];
  assert.equal((await findCopy('Kon-Tiki', 'Thor Heyerdahl', { fetch: f(shown) })).cv, 222);
  assert.equal((await findCopy('Kon-Tiki', 'Thor Heyerdahl', { fetch: f([shown[0], docs[3]]) })).cv, 111);
  assert.match(asked.at(-1), /cover_i/);
  assert.deepEqual(await findCopy('Kon-Tiki', 'Thor Heyerdahl', { fetch: f([{ title: 'Kon-Tiki', author_name: ['Thor Heyerdahl'], ebook_access: 'no_ebook', cover_i: 333 }]) }), { cv: 333 });
  assert.deepEqual(await findCopy('Kon-Tiki', 'Thor Heyerdahl', { fetch: f([{ ...docs[1], cover_i: 444 }, { ...docs[3], cover_i: -1 }]) }), { ia: 'kontiki00heye', lend: true });
  assert.equal(await findCopy('Kon-Tiki', 'Thor Heyerdahl', { fetch: f(docs.slice(0, 2)) }), null);
  assert.equal(await findCopy('Kon-Tiki', 'Thor Heyerdahl', { fetch: async () => { throw new Error('down'); } }), null);
});
