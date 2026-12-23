// NYOTLY photo storage. New photos are kept in Cloudflare R2 (binding MEDIA): 10 GB free, and serving them costs nothing.
// Photos stored before the move are still in Supabase Storage: they are read from there once, copied into R2 on the way,
// and removed from both places when deleted. Without the MEDIA binding (local tests) everything stays in Supabase.
export interface StoreEnv { MEDIA?: R2Bucket; SUPABASE_URL: string; SUPABASE_SECRET_KEY: string }

const OLD = 'invitation-media';
/** Our own ceiling, below R2's free 10 GB: uploads pause here, so storage never costs money. */
export const PHOTO_LIMIT_BYTES = 8 * 1024 ** 3;
const sb = (env: StoreEnv, path: string, init: RequestInit = {}) => fetch(`${env.SUPABASE_URL}/storage/v1/object/${path}`, { ...init, headers: { apikey: env.SUPABASE_SECRET_KEY, Authorization: `Bearer ${env.SUPABASE_SECRET_KEY}`, ...(init.headers as Record<string, string> || {}) } });

/** Keep one file. */
export async function putFile(env: StoreEnv, path: string, bytes: Uint8Array, mime: string): Promise<boolean> {
  if (env.MEDIA) { try { await env.MEDIA.put(path, bytes, { httpMetadata: { contentType: mime } }); return true; } catch { return false; } }
  return (await sb(env, `${OLD}/${path}`, { method: 'POST', body: bytes, headers: { 'Content-Type': mime, 'x-upsert': 'false' } })).ok;
}

/** One file's bytes, or null. A photo from before the move is copied into R2 the first time it is read. */
export async function getFile(env: StoreEnv, path: string): Promise<ReadableStream | ArrayBuffer | null> {
  if (env.MEDIA) { try { const o = await env.MEDIA.get(path); if (o) return o.body; } catch { /* fall back to the old store */ } }
  const r = await sb(env, `authenticated/${OLD}/${path}`); if (!r.ok) return null;
  if (!env.MEDIA) return r.body;
  const bytes = await r.arrayBuffer(); try { await env.MEDIA.put(path, bytes, { httpMetadata: { contentType: r.headers.get('Content-Type') || 'application/octet-stream' } }); } catch { /* still serve it */ }
  return bytes;
}

/** Remove files from both stores. True when the new store (or the only store) confirmed it. */
export async function deleteFiles(env: StoreEnv, paths: string[]): Promise<boolean> {
  const list = paths.filter(Boolean); if (!list.length) return true; let ok = true;
  for (let i = 0; i < list.length; i += 100) {
    const batch = list.slice(i, i + 100);
    if (env.MEDIA) { try { await env.MEDIA.delete(batch); } catch { ok = false; } }
    const old = await sb(env, OLD, { method: 'DELETE', body: JSON.stringify({ prefixes: batch }), headers: { 'Content-Type': 'application/json' } }).catch(() => null);
    if (!env.MEDIA && !old?.ok) ok = false;
  }
  return ok;
}

/** Is there room for one more photo? Asks the database how much the kept photos weigh. Fails open only if the count is unavailable. */
export async function roomForPhotos(env: StoreEnv, adding: number): Promise<boolean> {
  const r = await fetch(`${env.SUPABASE_URL}/rest/v1/rpc/photo_storage_bytes`, { method: 'POST', headers: { apikey: env.SUPABASE_SECRET_KEY, Authorization: `Bearer ${env.SUPABASE_SECRET_KEY}`, 'Content-Type': 'application/json' }, body: '{}' }).catch(() => null);
  if (!r?.ok) return true;
  const used = Number(await r.json().catch(() => 0)) || 0;
  if (used + adding > PHOTO_LIMIT_BYTES) { console.log('storage: photo limit reached'); return false; }
  return true;
}
export const FULL = 'New photos cannot be added right now. Please try again later.';
