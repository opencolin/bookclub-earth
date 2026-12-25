// Private Vercel Blob storage: photos/ (deleted after use), books/, review/, limits/.
import { del, get, list, put } from '@vercel/blob';
const priv = { access: 'private' };
// The SDK retries a failing call ten times, about 25 minutes. Two is enough to ride out a blip without hanging a visitor.
process.env.VERCEL_BLOB_RETRIES ??= '2';

export async function readJson(path) {
  const r = await get(path, { ...priv, useCache: false });
  return r?.stream ? new Response(r.stream).json() : null;
}
export const writeJson = (path, data) => put(path, JSON.stringify(data), { ...priv, allowOverwrite: true, contentType: 'application/json' });
// A photo is deleted when its run ends. The one-day expiry is the backstop for a run that never starts or is cut off.
export const putPhoto = (id, bytes, type) => put(`photos/${id}`, Buffer.from(bytes), { ...priv, contentType: type, allowOverwrite: true, ttlDays: 1 });
export async function getPhoto(id) {
  const r = await get(`photos/${id}`, { ...priv, useCache: false });
  return r?.stream ? { data: Buffer.from(await new Response(r.stream).arrayBuffer()), type: r.blob.contentType } : null;
}
export const deletePhoto = (id) => del(`photos/${id}`);
export const remove = (path) => del(path);
export async function paths(prefix, max = 1000) {
  const out = []; let cursor;
  do { const r = await list({ prefix, cursor, limit: Math.min(1000, max) }); out.push(...r.blobs.map((b) => b.pathname)); cursor = r.hasMore ? r.cursor : undefined; } while (cursor && out.length < max);
  return out;
}
export const mark = (path) => put(path, '1', { ...priv, allowOverwrite: true, contentType: 'text/plain' });
