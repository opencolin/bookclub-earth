// Finds a copy of the book that readers can open, so the map can link into its pages.
// Open Library's search knows which Internet Archive scan of a book can be read or borrowed.
const AGENT = 'bookclub.earth map checker (https://github.com/opencolin/bookclub-earth)';
const key = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').replace(/^(the|a|an) /, '').trim();
const item = (d) => [d.lending_identifier_s, ...(d.ia ?? [])].find((id) => /^[\w.-]{3,100}$/.test(id ?? ''));

/** A readable or lendable scan of the book and an ISBN, or null when nothing fits. It never throws: a book without a copy is still a book. */
export async function findCopy(title, author, { fetch: f = fetch } = {}) {
  try {
    const short = title.replace(/[:;(].*$/, '').trim(), surname = author.split(/,|&| and /)[0].trim().split(/\s+/).at(-1) ?? '';
    const q = new URLSearchParams({ title: short, author: surname, fields: 'title,author_name,ia,ebook_access,isbn,lending_identifier_s', limit: '10' });
    const r = await f(`https://openlibrary.org/search.json?${q}`, { headers: { 'User-Agent': AGENT }, signal: AbortSignal.timeout(15000) });
    if (!r.ok) return null;
    // Only the same title by the same author counts. A near miss would send readers into the wrong book.
    const docs = ((await r.json()).docs ?? []).filter((d) => key(d.title ?? '') === key(short) && (d.author_name ?? []).some((a) => key(a).includes(key(surname))));
    const scan = docs.find((d) => d.ebook_access === 'public' && item(d)) ?? docs.find((d) => d.ebook_access === 'borrowable' && item(d));
    const numbers = docs.flatMap((d) => d.isbn ?? []), isbn = numbers.find((n) => /^\d{13}$/.test(n)) ?? numbers.find((n) => /^\d{9}[\dX]$/.test(n));
    if (!scan && !isbn) return null;
    return { ...(scan ? { ia: item(scan), lend: scan.ebook_access === 'borrowable' } : {}), ...(isbn ? { isbn } : {}) };
  } catch { return null; }
}
