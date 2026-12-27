// Server rules that must never break: who can open an invitation, and that a payment is never lost. No network: Supabase and
// Razorpay are small in-memory stand-ins. Run: npm test
import test from 'node:test'; import assert from 'node:assert/strict'; import { build } from 'esbuild'; import { webcrypto, createHmac } from 'node:crypto';
import { mkdtempSync } from 'node:fs'; import { tmpdir } from 'node:os'; import { join } from 'node:path'; import { pathToFileURL } from 'node:url';
globalThis.crypto ??= webcrypto;
const out = join(mkdtempSync(join(tmpdir(), 'ny-')), 'w.mjs');
await build({ entryPoints: ['src/worker.ts'], bundle: true, format: 'esm', outfile: out, logLevel: 'error', platform: 'neutral', mainFields: ['module', 'main'], external: ['cloudflare:*'] });
const store = new Map(); globalThis.caches = { default: { match: async k => store.get(String(k.url || k))?.clone(), put: async (k, v) => void store.set(String(k.url || k), v.clone()) } };
const worker = (await import(pathToFileURL(out))).default;
const env = { SUPABASE_URL: 'https://db.test', SUPABASE_SECRET_KEY: 'x', RATE_SALT: 'salt', CUSTOMER_SECRET: 'cust', RAZORPAY_KEY_ID: 'rzp_live_test', RAZORPAY_KEY_SECRET: 's', RAZORPAY_WEBHOOK_SECRET: 'wh',
  ASSETS: { fetch: async () => new Response('', { status: 404 }) } };
const id = n => `00000000-0000-4000-8000-${String(n).padStart(12, '0')}`;
const INV = [['victim-wedding', 1], ['victim-second', 2], ['attacker-card', 3]];
let db, calls, rzpState, fail, rzpPay;
const J = (d, s = 200) => new Response(JSON.stringify(d), { status: s });
// just enough of PostgREST: col=eq./in./is./gt., order ignored, limit + offset, max 1,000 rows like production
function query(table, url) {
  let l = db[table] || [];
  for (const [k, v] of url.searchParams) { if (['select', 'order', 'limit', 'offset'].includes(k)) continue;
    if (v.startsWith('eq.')) l = l.filter(r => String(r[k]) === v.slice(3)); else if (v.startsWith('in.(')) { const s = v.slice(4, -1).split(','); l = l.filter(r => s.includes(String(r[k]))); }
    else if (v === 'is.null') l = l.filter(r => r[k] == null); else if (v === 'not.is.null') l = l.filter(r => r[k] != null); }
  const o = +(url.searchParams.get('offset') || 0); return l.slice(o, o + Math.min(1000, +(url.searchParams.get('limit') || 1000)));
}
globalThis.fetch = async (u, init = {}) => {
  const url = new URL(String(u.url || u)), m = init.method || 'GET', p = url.pathname; calls.push(`${m} ${url.host}${p}`);
  if (url.host === 'api.razorpay.com') {
    if (rzpState === 'down') return J({}, 503);
    if (m === 'POST' && p.endsWith('/orders')) { const b = JSON.parse(init.body); return J({ id: `order_NEW${b.amount}XX`, amount: b.amount }); }
    if (rzpPay && !p.endsWith('/payments')) return p.endsWith('/capture') ? J({ status: 'captured' }) : J(rzpPay);
    const pay = { id: 'pay_AAAAAA1', order_id: 'order_VICTIM1', amount: 99900, currency: 'INR', status: rzpState, contact: '+919811111111' };
    return p.endsWith('/payments') ? J({ items: rzpState === 'none' ? [] : [pay] }) : J(pay);
  }
  if (fail && p.includes(fail)) return J({}, 500);
  if (p.startsWith('/rest/v1/rpc/')) { const fn = p.split('/').pop(), a = JSON.parse(init.body || '{}');
    if (fn === 'hit_rate_limit') { const n = db.hits[a.p_key] = (db.hits[a.p_key] || 0) + 1; return J(n <= a.p_limit); }
    if (fn === 'mark_order_paid') { const o = db.orders.find(x => x.provider_order_id === a.p_provider_order_id && x.status !== 'paid'); if (o) o.status = 'paid'; return J(!!o); }
    return J(null); }
  const t = p.split('/').pop();
  if (m === 'GET') return J(query(t, url));
  if (m === 'POST') { const b = JSON.parse(init.body); (db[t] ||= []).push({ id: id(900 + db[t].length), last_seen_at: new Date().toISOString(), revoked_at: null, ...b }); return J([b], 201); }
  if (m === 'PATCH') { for (const r of query(t, url)) Object.assign(r, JSON.parse(init.body)); return J([]); }
  return J([]);
};

const call = (path, { body, cookie, method, headers } = {}) => worker.fetch(new Request(`https://nyotly.com${path}`, { method: method || (body ? 'POST' : 'GET'), body: body && (typeof body === 'string' ? body : JSON.stringify(body)), headers: { Origin: 'https://nyotly.com', 'CF-Connecting-IP': '1.2.3.4', ...(cookie ? { Cookie: cookie } : {}), ...headers } }), env, { waitUntil() {}, passThroughOnException() {} });
const ORDER = { v1: 'NY-1111-1111-1111', v2: 'NY-2222-2222-2222', atk: 'NY-3333-3333-3333' };
async function reset() {
  calls = []; rzpState = 'captured'; fail = null; rzpPay = null; store.clear();
  db = { hits: {}, _h: {}, customer_sessions: [], admin_audit_log: [], invitation_audit: [], guests: [], rsvps: [], checkins: [], invitation_events: [], wishes: [], memory_photos: [], reminders: [], collaborators: [], templates: [], orders: [],
    invitations: INV.map(([slug, n]) => ({ id: id(n), slug, template_id: 'ivory-floral-wedding-001', status: 'active', payment_status: 'paid', is_demo: false, published_version: 1, settings: {}, updated_at: '2026-12-01' })), invitation_versions: INV.map(([, n]) => ({ id: id(50 + n), invitation_id: id(n), version: 1, content: { cover: { partnerA: 'A', partnerB: 'B', date: '2027-02-01' } } })) };
  const { mobileHash } = await import(pathToFileURL(out2)); const vic = await mobileHash(env, '+919811111111');
  db.orders = [[1, 1, ORDER.v1], [2, 2, ORDER.v2], [3, 3, ORDER.atk]].map(([n, inv, ref]) => ({ id: id(100 + n), invitation_id: id(inv), ref, status: 'paid', mode: 'live', mobile_hash: vic, mobile_last4: '1111', amount_paise: 99900, currency: 'INR', provider_order_id: `order_X${n}XXXXX`, template_id: 'ivory-floral-wedding-001', created_at: '2026-12-20T00:00:00Z' }));
}
const out2 = out.replace('w.mjs', 'p.mjs'); await build({ entryPoints: ['src/platform.ts'], bundle: true, format: 'esm', outfile: out2, logLevel: 'error', external: ['cloudflare:*'] });
const login = async (ref, cookie, ip) => { const r = await call('/api/my/login', { body: { mobile: '98111 11111', orderId: ref }, cookie, headers: ip ? { 'CF-Connecting-IP': ip } : {} }); return { r, cookie: (r.headers.get('Set-Cookie') || '').split(';')[0] }; };
const slugs = async cookie => (await (await call('/api/my', { cookie })).json()).invitations.map(i => i.slug).sort();

test('an order bought with someone else’s mobile number never opens that person’s invitations', async () => {
  await reset(); const { r, cookie } = await login(ORDER.atk); assert.equal(r.status, 200);
  assert.deepEqual(await slugs(cookie), ['attacker-card']);
  assert.equal((await call('/api/my/inv/victim-wedding', { cookie })).status, 404);
  assert.equal((await call('/api/my/inv/victim-wedding/guests', { cookie })).status, 404);
  assert.equal((await call('/api/my/inv/attacker-card', { cookie })).status, 200);
});
test('a host adds a second Order ID and then sees both; the older sign-in stops working', async () => {
  await reset(); const a = await login(ORDER.v1); assert.deepEqual(await slugs(a.cookie), ['victim-wedding']);
  const b = await login(ORDER.v2, a.cookie); assert.deepEqual(await slugs(b.cookie), ['victim-second', 'victim-wedding']);
  assert.ok(db.customer_sessions[0].revoked_at);
});
test('a wrong Order ID or mobile gives the same answer and no session', async () => {
  await reset(); const { r, cookie } = await login('NY-9999-9999-9999'); assert.equal(r.status, 401); assert.equal(cookie, ''); assert.equal(db.customer_sessions.length, 0);
});
test('a stranger’s wrong guesses do not lock the real host out', async () => {
  await reset(); for (let i = 0; i < 9; i++) await login('NY-9999-9999-9999', '', '9.9.9.9');
  assert.equal((await login(ORDER.v1)).r.status, 200);
}, { timeout: 60000 });
test('sessions from before the change (no proven orders) open nothing', async () => {
  await reset(); const { cookie } = await login(ORDER.v1); db.customer_sessions[0].order_ids = []; assert.deepEqual(await slugs(cookie), []);
});
test('a wedding with 2,300 guests is listed completely', async () => {
  await reset(); db.guests = Array.from({ length: 2300 }, (_, i) => ({ id: id(5000 + i), invitation_id: id(1), name: `Guest ${i}`, link_status: 'revoked', visits: 0, functions: [], allowed: 1 }));
  const { cookie } = await login(ORDER.v1); const j = await (await call('/api/my/inv/victim-wedding/guests', { cookie })).json(); assert.equal(j.guests.length, 2300);
});
test('changes from another website are refused', async () => {
  await reset(); const { cookie } = await login(ORDER.v1);
  assert.equal((await call('/api/my/inv/victim-wedding/guests', { cookie, body: { name: 'x' }, headers: { Origin: 'https://evil.test' } })).status, 403);
});

const unpaid = () => { Object.assign(db.orders[0], { status: 'created', provider_order_id: 'order_VICTIM1', created_at: new Date(Date.now() - 3600e3).toISOString() }); db.invitations[0].payment_status = 'unpaid'; };
const hook = (event = 'payment.captured') => { const body = JSON.stringify({ event, payload: { payment: { entity: { id: 'pay_AAAAAA1', order_id: 'order_VICTIM1' } } } }); return call('/api/razorpay/webhook', { body, headers: { 'X-Razorpay-Signature': createHmac('sha256', 'wh').update(body).digest('hex') } }); };
test('webhook: a captured payment is recorded once', async () => { await reset(); unpaid(); assert.equal((await hook()).status, 200); assert.equal(db.orders[0].status, 'paid'); assert.equal((await hook()).status, 200); });
test('webhook: Razorpay unreachable or payment pending → asks for a retry, records nothing', async () => {
  for (const s of ['down', 'created']) { await reset(); unpaid(); rzpState = s; assert.equal((await hook()).status, 503); assert.equal(db.orders[0].status, 'created'); }
});
test('webhook: database problem → asks for a retry instead of “ignored”', async () => { await reset(); unpaid(); fail = '/orders'; assert.ok((await hook()).status >= 500); });
test('webhook: a wrong signature is refused', async () => { await reset(); unpaid(); assert.equal((await call('/api/razorpay/webhook', { body: '{}', headers: { 'X-Razorpay-Signature': 'a'.repeat(64) } })).status, 401); assert.equal(db.orders[0].status, 'created'); });
test('every 15 minutes a lost payment is found; an unpaid order stays unpaid', async () => {
  const run = async () => { const w = []; await worker.scheduled({ cron: '*/15 * * * *' }, env, { waitUntil: p => w.push(p) }); await Promise.all(w); };
  await reset(); unpaid(); await run(); assert.equal(db.orders[0].status, 'paid');
  await reset(); unpaid(); rzpState = 'none'; await run(); assert.equal(db.orders[0].status, 'created');
  assert.ok(!calls.some(c => c.includes('expire_invitations')), 'removal runs nightly only');
});
test('a second payment for an invitation that is already paid is never taken', async () => {
  await reset(); unpaid(); rzpState = 'authorized';
  db.orders.push({ ...db.orders[0], id: id(300), status: 'paid', provider_order_id: 'order_EARLIER1' });
  const w = []; await worker.scheduled({ cron: '*/15 * * * *' }, env, { waitUntil: p => w.push(p) }); await Promise.all(w);
  assert.equal((await hook()).status, 200); assert.equal(db.orders[0].status, 'created');
  assert.ok(!calls.some(c => c.endsWith('/capture')), 'nothing is captured');
});
test('a date that has already passed is refused when creating', async () => {
  await reset(); const real = globalThis.fetch; globalThis.fetch = async (u, i) => String(u).includes('template_is_purchasable') ? J(true) : real(u, i);
  const r = await call('/api/create', { body: { templateId: 'ivory-floral-wedding-001', partnerA: 'A', partnerB: 'B', date: '2026-02-10' } }); globalThis.fetch = real; assert.equal(r.status, 422); assert.match((await r.json()).error, /passed/);
});

const replySetup = async () => { await reset(); db.guests = [{ id: id(5001), invitation_id: id(1), name: 'Rahul', allowed: 3, functions: [], link_status: 'active', visits: 0 }, { id: id(5002), invitation_id: id(3), name: 'Other host’s guest', allowed: 2, functions: [], link_status: 'active', visits: 0 }]; return (await login(ORDER.v1)).cookie; };
const G = '/api/my/inv/victim-wedding';
test('a host records, corrects and is limited to the people invited', async () => {
  const cookie = await replySetup();
  assert.equal((await call(`${G}/guests/${id(5001)}/reply`, { cookie, body: { response: 'yes', count: 9 } })).status, 422);
  assert.equal((await call(`${G}/guests/${id(5001)}/reply`, { cookie, body: { response: 'perhaps', count: 1 } })).status, 422);
  assert.equal((await call(`${G}/guests/${id(5001)}/reply`, { cookie, body: { response: 'yes', count: 2 } })).status, 200);
  db.rsvps[0].function_responses = { Haldi: { r: 'yes', n: 2 } };
  assert.equal((await call(`${G}/guests/${id(5001)}/reply`, { cookie, body: { response: 'no' } })).status, 200);
  assert.equal(db.rsvps.length, 1); assert.equal(db.rsvps[0].response, 'no'); assert.equal(db.rsvps[0].guest_count, 0); assert.equal(db.rsvps[0].function_responses, null);
});
test('a personal invitation message reaches only its own guest, and never the public settings', async () => {
  const cookie = await replySetup(), guest = `${G}/guests/${id(5001)}`, inv = () => db.invitations.find(i => i.id === id(1));
  assert.equal((await call(guest, { cookie, method: 'PATCH', body: { message: 'Rahul bhai,\nyou <b>must</b> dance!' } })).status, 200);
  assert.equal(inv().settings.guestMsg[id(5001)], 'Rahul bhai,\nyou  b must /b  dance!');
  const l = await (await call(`${G}/guests`, { cookie })).json(); assert.ok(l.guests.find(g => g.id === id(5001)).message.startsWith('Rahul bhai'));
  const st = await (await call(`${G}/settings`, { cookie })).text(); assert.ok(!st.includes('Rahul bhai'));
  assert.equal((await call(`${G}/settings`, { cookie, method: 'PUT', body: { tables: ['1'] } })).status < 300, true); assert.ok(inv().settings.guestMsg[id(5001)], 'saving other settings keeps it');
  inv().settings.guestMsg.x = 'क'.repeat(5700); assert.equal((await call(guest, { cookie, method: 'PATCH', body: { message: 'One more' } })).status, 422); delete inv().settings.guestMsg.x;
  assert.equal((await call(guest, { cookie, method: 'PATCH', body: { message: '' } })).status, 200); assert.equal(inv().settings.guestMsg, undefined);
  assert.equal((await call(`${G}/guests/${id(5002)}`, { cookie, method: 'PATCH', body: { message: 'x' } })).status, 404);
});
test('a host cannot touch another host’s guests or replies', async () => {
  const cookie = await replySetup(); db.rsvps = [{ id: id(7001), invitation_id: id(3), guest_id: id(5002), guest_name: 'x', response: 'yes', guest_count: 1 }];
  assert.equal((await call(`${G}/guests/${id(5002)}/reply`, { cookie, body: { response: 'yes', count: 1 } })).status, 404);
  assert.equal((await call(`${G}/rsvps/${id(7001)}`, { cookie, method: 'DELETE' })).status, 404);
  assert.ok(!calls.some(c => c.startsWith('DELETE')));
  assert.equal((await call(`${G}/guests/${id(5001)}/reply`, { body: { response: 'yes', count: 1 } })).status, 401);
});

// ── NYOTLY Studio: earlier versions of a private draft ──
const studioSetup = async () => { await reset(); const { createHash } = await import('node:crypto'), T = 'S'.repeat(43), O = 'Z'.repeat(43), sha = t => createHash('sha256').update(t).digest('hex');
  db.invitations[0].template_id = 'studio-wedding-001'; db.invitations[2].template_id = 'studio-wedding-001'; db.invitation_versions = [];
  db.owner_tokens = [{ id: id(801), invitation_id: id(1), token_hash: sha(T), revoked_at: null }, { id: id(802), invitation_id: id(3), token_hash: sha(O), revoked_at: null }];
  db.draft_snapshots = [{ id: id(8001), invitation_id: id(1), label: 'Mine', content: { cover: { partnerA: 'A', partnerB: 'B' } }, created_at: '2026-12-01T00:00:00Z' }, { id: id(8003), invitation_id: id(3), label: 'Theirs', content: {}, created_at: '2026-12-01T00:00:00Z' }];
  return t => ({ headers: { Authorization: `Bearer ${t === 'other' ? O : t === 'bad' ? 'Q'.repeat(43) : T}` } }); };
test('Studio history: an owner sees only the versions of their own invitation', async () => {
  const as = await studioSetup();
  const l = await (await call('/api/manage/history', as())).json(); assert.deepEqual(l.items.map(x => x.label), ['Mine']);
  assert.equal((await call(`/api/manage/history/${id(8001)}`, as())).status, 200);
  assert.equal((await call(`/api/manage/history/${id(8003)}`, as())).status, 404);
  assert.equal((await call(`/api/manage/history/${id(8001)}`, as('other'))).status, 404);
  assert.equal((await call('/api/manage/history', as('bad'))).status, 401); assert.equal((await call('/api/manage/history')).status, 401);
});
test('Studio: a from-scratch invitation that is not paid never opens for guests', async () => {
  await studioSetup(); db.invitations[0].payment_status = 'unpaid'; const r = await call('/api/i/victim-wedding'); assert.ok(r.status >= 400 || !(await r.json()).content);
});

// ── NYOTLY Studio: the price follows the photos, and the server decides it ──
const M = 'media:00000000-0000-4000-8000-000000000077', page = (n, more = {}) => ({ cover: { partnerA: 'A', partnerB: 'B', date: '2027-02-01', time: '18:00', city: 'Pune' }, rsvp: { maxGuests: 4 }, studio: { doc: { occ: 'corporate', ...more, secs: [{ k: 'cover', bg: { i: { src: M } }, objs: [] }, { k: 'free', bg: n > 1 ? { i: { src: M } } : {}, objs: [] }, { k: 'rsvp', objs: [] }] } } });
const buySetup = async (content, paid) => { const as = await studioSetup(); db.media = [{ id: M.slice(6), invitation_id: id(1), deleted_at: null }]; db.orders = []; Object.assign(db.invitations[0], { payment_status: paid ? 'paid' : 'unpaid', published_version: 1, draft: null });
  db.invitation_versions = [{ id: id(51), invitation_id: id(1), version: 1, content }]; if (paid) db.orders = [{ id: id(101), invitation_id: id(1), status: 'paid', mode: 'live', plan: paid, provider_order_id: 'order_FIRST1', amount_paise: [0, 49900, 99900, 199900][paid] }]; return as; };
const buy = (as, body = {}) => call('/api/manage/checkout', { ...as(), body });
test('Studio price: card ₹499, own photos ₹999, guest photos ₹1999, whatever the browser says', async () => {
  for (const [c, amount, plan] of [[page(1), 49900, 1], [page(2), 99900, 2], [page(1, { gp: true }), 199900, 3]]) {
    const as = await buySetup(c), r = await buy(as, { price: 1, plan: 1, upgrade: 2 }), j = await r.json(); assert.equal(r.status, 200, JSON.stringify(j)); assert.equal(j.amount, amount); assert.equal(db.orders[0].plan, plan); assert.equal(db.orders[0].amount_paise, amount); }
});
test('Studio price: a price set by the admin covers everything', async () => {
  const as = await buySetup(page(2)); db.templates = [{ id: 'studio-wedding-001', price_inr: 99 }]; const j = await (await buy(as)).json(); assert.equal(j.amount, 9900); assert.equal(db.orders[0].plan, undefined);
});
test('Studio: a paid invitation cannot go above its level until the difference is paid', async () => {
  const as = await buySetup(page(1), 1), put = c => call('/api/manage/content', { ...as(), method: 'PUT', body: { content: c, baseVersion: 1 } });
  assert.notEqual((await put(page(1))).status, 402);
  const no = await put(page(2)), j = await no.json(); assert.equal(no.status, 402); assert.equal(j.code, 'upgrade'); assert.match(j.error, /₹500/);
  assert.equal((await buy(as)).status, 409); assert.equal((await buy(as, { upgrade: 1 })).status, 409);
  const o = await (await buy(as, { upgrade: 2 })).json(); assert.equal(o.amount, 50000); assert.equal(db.orders[1].plan, 2);
  db.orders[1].status = 'paid'; assert.notEqual((await put(page(2))).status, 402); assert.equal((await put(page(1, { gp: true }))).status, 402); assert.equal((await buy(as, { upgrade: 2 })).status, 409);
  db.orders = []; assert.notEqual((await put(page(1, { gp: true }))).status, 402, 'activated by the admin: everything included');
});
test('Studio: an upgrade is captured; a stray second full payment is not', async () => {
  for (const [paise, taken] of [[50000, true], [99900, false]]) {
    await buySetup(page(1), 1); db.orders.push({ id: id(102), invitation_id: id(1), status: 'created', mode: 'live', plan: 2, provider_order_id: 'order_VICTIM1', amount_paise: paise, currency: 'INR', created_at: new Date().toISOString() });
    rzpPay = { id: 'pay_AAAAAA1', order_id: 'order_VICTIM1', amount: paise, currency: 'INR', status: 'authorized' }; assert.equal((await hook()).status, 200); assert.equal(db.orders[1].status, taken ? 'paid' : 'created'); }
});
test('Studio: guests can add photos only when that is part of the design', async () => {
  const seen = async (c, set = {}) => { await buySetup(c, 3); db.invitations[0].settings = set; const r = await call('/api/i/victim-wedding/photo', { body: {} }); return (await r.json()).error; };
  assert.match(await seen(page(2), { memories: { photosOpen: true } }), /not open/); assert.doesNotMatch(await seen(page(1, { gp: true })), /not open/); assert.match(await seen(page(1, { gp: true }), { memories: { photosOpen: false } }), /not open/);
});

test('a combined wedding card opens as one side’s card, and that side’s RSVP is accepted', async () => {
  await reset(); const c = { cover: { partnerA: 'Janaki', partnerB: 'Amit', date: '2027-01-29' }, couple: { show: true }, rsvp: { show: true, allowGuestCount: true, maxGuests: 5 }, events: { show: true, items: [{ name: 'Haldi', side: 'bride', address: 'Her home' }, { name: 'Haldi', side: 'groom', address: 'His home' }, { name: 'Wedding', side: 'both' }] } };
  db.invitation_versions[0].content = c; const get = async q => { const r = await call(`/api/i/victim-wedding${q}`); return (await r.json()).content; };
  assert.equal((await get('')).events.items.length, 3); const b = await get('?from=bride'), g = await get('?from=groom'); assert.ok(!JSON.stringify(b).includes('His home')); assert.ok(!JSON.stringify(g).includes('Her home')); assert.equal(g.cover.partnerA, 'Amit');
  assert.equal((await get('?from=evil')).events.items.length, 3);
  c.cover.hostSide = 'bride'; assert.ok(!JSON.stringify(await get('')).includes('His home')); assert.ok(!JSON.stringify(await get('?from=groom')).includes('His home')); });

test('the renamed design: old Rajwada links forward to Nyota Wedding, and anything saved under the old id still opens', async () => {
  const r = await call('/preview/rajwada-wedding-001?from=groom'); assert.equal(r.status, 301); assert.equal(r.headers.get('location'), 'https://nyotly.com/preview/nyota-wedding-001?from=groom');
  const { getTemplate, templateIds } = await import('../public/engine/templates/registry.js');
  assert.equal(getTemplate('rajwada-wedding-001').id, 'nyota-wedding-001'); assert.ok(!templateIds.includes('rajwada-wedding-001')); assert.equal(getTemplate('constructor'), null);
});
