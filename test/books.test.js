import assert from 'node:assert/strict';
import test from 'node:test';
import { Declined, checkStops, readCover, research } from '../lib/agent.js';
import { Draft, bookId, contrast, isShown, isStatic, textUrl, toBook } from '../lib/book.js';

const draft = { mappable: true, reason: '', title: 'Kon-Tiki', author: 'Thor Heyerdahl', year: '1948', cover_lines: ['Kon-Tiki'], cover_color: '#f0e0b0', cover_text_color: '#ffffff', route_color: '#ff5a45', motif: 'ship', summary: 'Six men cross the Pacific on a balsa raft.', kind: 'route', pin: { lat: -10, lon: -110 },
  stops: [{ name: 'Callao', modern_place: 'Callao, Peru', lat: -12.05, lon: -77.15, note: 'April 1947. The raft is towed out.', certain: true }, { name: 'Open sea', modern_place: '', lat: -7, lon: -110, note: 'Weeks of drifting.', certain: true }, { name: 'Raroia', modern_place: 'Raroia, French Polynesia', lat: -16.05, lon: -142.4, note: 'August 1947. The raft hits the reef.', certain: true }], full_text_url: 'https://evil.example/x', sources: ['https://en.wikipedia.org/wiki/Kon-Tiki_expedition', 'javascript:alert(1)'] };
const use = (name, input) => ({ stop_reason: 'tool_use', content: [{ type: 'tool_use', id: 'u', name, input }] });
const fake = (...replies) => { const calls = []; return { calls, messages: { stream: (p) => ({ finalMessage: async () => { calls.push(structuredClone(p)); return replies.shift(); } }) } }; };
const cover = { is_book_cover: true, suitable: true, title: 'Kon-Tiki', author: 'Thor Heyerdahl', confidence: 'high' };
const photo = { data: Buffer.from('x'), type: 'image/jpeg' };

test('a draft becomes a safe, readable book', () => {
  const b = toBook(Draft.parse(draft));
  assert.equal(b.id, 'kon-tiki-heyerdahl'); assert.ok(contrast(b.c, b.f) >= 4.5);
  assert.equal(b.u, undefined); assert.deepEqual(b.src, ['https://en.wikipedia.org/wiki/Kon-Tiki_expedition']);
});
test('markup and off-map coordinates are refused', () => {
  assert.ok(!Draft.safeParse({ ...draft, title: '<img src=x>' }).success);
  assert.ok(!Draft.safeParse({ ...draft, pin: { lat: 95, lon: 0 } }).success);
  assert.ok(!Draft.safeParse({ ...draft, cover_color: 'red;x' }).success);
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
  const c = fake({ stop_reason: 'pause_turn', content: [{ type: 'text', text: '...' }], container: { id: 'box' } }, use('save_map', { ...draft, stops: draft.stops.slice(0, 1) }), use('save_map', draft));
  assert.equal((await research(c, 'm', 'Kon-Tiki', 'Heyerdahl')).stops.length, 3);
  assert.equal(c.calls.length, 3); assert.equal(c.calls[1].messages.at(-1).role, 'assistant');
  assert.deepEqual([c.calls[0].container, c.calls[1].container, c.calls[2].container], [undefined, 'box', 'box']);
  assert.match(c.calls[2].messages.at(-1).content[0].content, /at least 3 stops/);
});
test('a map from a cut-off reply is not used', async () => {
  const c = fake({ ...use('save_map', draft), stop_reason: 'max_tokens' }, use('save_map', draft));
  assert.equal((await research(c, 'm', 'Kon-Tiki', 'Heyerdahl')).stops.length, 3);
  assert.equal(c.calls.length, 2); assert.match(c.calls[1].messages.at(-1).content[0].content, /cut off/);
});
test('wrong coordinates are caught', async () => {
  const f = async (u) => ({ ok: true, json: async () => (u.includes('Callao') ? [{ lat: '-12.06', lon: '-77.14' }] : [{ lat: '10', lon: '10' }]) });
  const r = await checkStops(draft.stops, { fetch: f, wait: 0 });
  assert.deepEqual([r.checked, r.far, r.stops.map((s) => s.certain)], [2, 1, [true, false, false]]);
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
  const stops = Array.from({ length: 6 }, (_, i) => ({ ...draft.stops[0], name: `Stop ${i}` }));
  const down = await checkStops(stops, { fetch: async () => { asked++; throw new Error('down'); }, wait: 0 });
  assert.deepEqual([asked, down.checked, down.stops.every((s) => !s.certain)], [3, 0, true]);
  const odd = await checkStops(stops.slice(0, 2), { fetch: async () => ({ ok: true, json: async () => ({ error: 'busy' }) }), wait: 0 });
  assert.equal(odd.checked, 0);
});
test('hidden static books are told apart from the ones on the page', () => {
  assert.ok(isShown('The Golden Trade of the Moors')); assert.ok(isStatic('The Odyssey')); assert.ok(!isShown('The Odyssey'));
});
