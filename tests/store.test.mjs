// Photo storage: new photos go to Cloudflare R2, old ones are still found in Supabase and copied over, and uploads stop
// before the free 10 GB is passed. No network: R2 and Supabase are small in-memory stand-ins. Run: npm test
import test from 'node:test'; import assert from 'node:assert/strict'; import { build } from 'esbuild';
import { mkdtempSync } from 'node:fs'; import { tmpdir } from 'node:os'; import { join } from 'node:path'; import { pathToFileURL } from 'node:url';
const out = join(mkdtempSync(join(tmpdir(), 'ny-')), 's.mjs');
await build({ entryPoints: ['src/store.ts'], bundle: true, format: 'esm', outfile: out, logLevel: 'error', platform: 'neutral' });
const S = await import(pathToFileURL(out));
const r2 = new Map(), old = new Map([['inv/old.jpg', 'OLD']]); let used = 0;
const MEDIA = { put: async (k, v) => void r2.set(k, typeof v === 'string' ? v : new TextDecoder().decode(v)), get: async k => r2.has(k) ? { body: r2.get(k) } : null, delete: async ks => [].concat(ks).forEach(k => r2.delete(k)) };
globalThis.fetch = async (u, init = {}) => { const url = new URL(u), p = decodeURIComponent(url.pathname);
  if (p === '/rest/v1/rpc/photo_storage_bytes') return new Response(String(used));
  if (init.method === 'DELETE') { JSON.parse(init.body).prefixes.forEach(k => old.delete(k)); return new Response('[]'); }
  const k = p.replace(/^\/storage\/v1\/object\/(authenticated\/)?invitation-media\//, ''); return old.has(k) ? new Response(old.get(k), { headers: { 'Content-Type': 'image/jpeg' } }) : new Response('', { status: 404 }); };
const env = { MEDIA, SUPABASE_URL: 'https://db.test', SUPABASE_SECRET_KEY: 'x' };

test('a new photo is kept in R2, not in Supabase', async () => {
  assert.equal(await S.putFile(env, 'inv/new.webp', new TextEncoder().encode('NEW'), 'image/webp'), true);
  assert.equal(r2.get('inv/new.webp'), 'NEW'); assert.equal(old.has('inv/new.webp'), false); assert.equal(await S.getFile(env, 'inv/new.webp'), 'NEW');
});
test('a photo from before the move is still shown, and copied into R2', async () => {
  const b = await S.getFile(env, 'inv/old.jpg'); assert.equal(new TextDecoder().decode(b), 'OLD'); assert.equal(r2.get('inv/old.jpg'), 'OLD');
  assert.equal(await S.getFile(env, 'inv/missing.jpg'), null);
});
test('deleting removes the photo from both places', async () => {
  assert.equal(await S.deleteFiles(env, ['inv/old.jpg', 'inv/new.webp', '']), true); assert.equal(r2.size, 0); assert.equal(old.size, 0);
});
test('uploads stop before the free storage is used up', async () => {
  used = 1e6; assert.equal(await S.roomForPhotos(env, 5e5), true);
  used = S.PHOTO_LIMIT_BYTES - 1000; assert.equal(await S.roomForPhotos(env, 5e5), false); assert.ok(S.PHOTO_LIMIT_BYTES < 10 * 1024 ** 3);
});
