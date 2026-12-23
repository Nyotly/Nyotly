// Video invitations: the clean video unlocks only after Razorpay confirms a live payment of the right amount. Run: npm test
import test from 'node:test'; import assert from 'node:assert/strict'; import { build } from 'esbuild'; import { createHmac } from 'node:crypto';
import { mkdtempSync } from 'node:fs'; import { tmpdir } from 'node:os'; import { join } from 'node:path'; import { pathToFileURL } from 'node:url';
const out = join(mkdtempSync(join(tmpdir(), 'ny-')), 'v.mjs');
await build({ entryPoints: ['src/video.ts'], bundle: true, format: 'esm', outfile: out, logLevel: 'error', platform: 'neutral' });
const V = await import(pathToFileURL(out));
let rows = [], pay = { status: 'captured', amount: 49900 };
globalThis.fetch = async (u, init = {}) => { const url = new URL(u);
  if (url.host === 'api.razorpay.com') { if (url.pathname === '/v1/orders') return new Response(JSON.stringify({ id: 'order_ABC123', amount: JSON.parse(init.body).amount }));
    return new Response(JSON.stringify({ order_id: 'order_ABC123', currency: 'INR', ...pay })); }
  if (init.method === 'POST') { rows.push({ id: 'r1', status: 'created', currency: 'INR', ...JSON.parse(init.body) }); return new Response('', { status: 201 }); }
  if (init.method === 'PATCH') { Object.assign(rows[0], JSON.parse(init.body)); return new Response(null, { status: 204 }); }
  return new Response(JSON.stringify(rows.filter(r => url.search.includes(r.provider_order_id)))); };
const env = { SUPABASE_URL: 'https://db.test', SUPABASE_SECRET_KEY: 'x', RATE_SALT: 's', CUSTOMER_SECRET: 'c', RAZORPAY_KEY_ID: 'rzp_live_x', RAZORPAY_KEY_SECRET: 'k' };
const call = (what, body, e = env) => V.videoApi(e, new Request('https://n/api/video/' + what, { method: 'POST', body: JSON.stringify(body) }), what).then(async r => [r.status, await r.json()]);
const sig = (o, p) => createHmac('sha256', 'k').update(`${o}|${p}`).digest('hex');

test('unknown design and switched-off payments are refused', async () => {
  assert.equal((await call('checkout', { design: 'nope' }))[0], 404);
  assert.equal((await call('checkout', { design: 'shiv-vivah' }, { ...env, RAZORPAY_KEY_ID: '' }))[0], 503);
});
test('the server sets the price, and a forged payment does not unlock', async () => {
  const [s, j] = await call('checkout', { design: 'shiv-vivah', amount: 1 }); assert.equal(s, 200); assert.equal(j.amount, 49900); assert.equal(rows[0].amount_paise, 49900);
  assert.equal((await call('verify', { razorpay_order_id: 'order_ABC123', razorpay_payment_id: 'pay_XYZ789', razorpay_signature: 'a'.repeat(64) }))[0], 400);
  assert.deepEqual((await call('status', { orderId: 'order_ABC123' }))[1], { ok: true, paid: false });
});
test('a wrong amount does not unlock; a verified live payment does', async () => {
  pay = { status: 'captured', amount: 100 };
  assert.equal((await call('verify', { razorpay_order_id: 'order_ABC123', razorpay_payment_id: 'pay_XYZ789', razorpay_signature: sig('order_ABC123', 'pay_XYZ789') }))[0], 502);
  pay = { status: 'captured', amount: 49900 };
  const [s, j] = await call('verify', { razorpay_order_id: 'order_ABC123', razorpay_payment_id: 'pay_XYZ789', razorpay_signature: sig('order_ABC123', 'pay_XYZ789') });
  assert.equal(s, 200); assert.equal(j.paid, true); assert.match(j.key, /^[0-9a-f]{64}$/); assert.equal(rows[0].status, 'paid');
  assert.equal((await call('status', { orderId: 'order_ABC123' }))[1].paid, true);
});
