// NYOTLY — Razorpay payments (Phase 4).
// Flow: the owner taps Pay → POST /api/manage/checkout creates a Razorpay order for the design's server-side price
// → Razorpay Checkout runs in the browser → POST /api/manage/checkout/verify checks the signature AND asks Razorpay
// itself for the payment (order, amount, status) → mark_order_paid() records it once and publishes the invitation.
// POST /api/razorpay/webhook is the safety net (tab closed mid-payment): same checks, same idempotent function.
// • Keys live only in Worker secrets. Nothing is marked paid on the browser's word.
// • Test keys (rzp_test_…): the order is recorded as a test payment and the invitation is NOT published,
//   so test cards can never publish an invitation for free. Live keys (rzp_live_…) publish.
// • Without keys, checkout answers 503 { code: 'payments_off' } and the editor keeps the email-to-publish path.

import { normMobile, mobileHash, type PEnv } from './platform';
import { MJ, checkMember, offerPrice, type Limiter } from './partner';
import { PLAN_PRICE } from '../public/engine/prices.js';
import { PLANS, planOf, upgradeCost } from '../public/engine/studio/plan.js';

export interface PayEnv {
  SUPABASE_URL: string;
  RATE_SALT: string;
  CUSTOMER_SECRET?: string;
  SUPABASE_SECRET_KEY: string;
  RAZORPAY_KEY_ID?: string;
  RAZORPAY_KEY_SECRET?: string;
  RAZORPAY_WEBHOOK_SECRET?: string;
}
type Json = Record<string, unknown>;
interface Inv { id: string; template_id: string; slug: string; is_demo: boolean; payment_status: string }
interface OrderRow { id: string; invitation_id: string; template_id: string; amount_paise: number; currency: string; mode: string; provider_order_id: string; status: string; created_at: string; ref: string; mobile_hash: string | null; plan?: number | null }

const ORDER_RE = /^order_[A-Za-z0-9]{6,40}$/;
const PAY_RE = /^pay_[A-Za-z0-9]{6,40}$/;
const SIG_RE = /^[0-9a-f]{64}$/;
const REUSE_MS = 6 * 3600 * 1000;   // an unpaid Razorpay order is reused for a few hours instead of creating many

const json = (data: unknown, status = 200) => new Response(JSON.stringify(data), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } });
const err = (status: number, message: string, extra: Json = {}) => json({ error: message, ...extra }, status);

export const paymentsOn = (env: PayEnv) => !!(env.RAZORPAY_KEY_ID && env.RAZORPAY_KEY_SECRET && /^rzp_(test|live)_/.test(env.RAZORPAY_KEY_ID));
export const payMode = (env: PayEnv): 'test' | 'live' => (env.RAZORPAY_KEY_ID || '').startsWith('rzp_live_') ? 'live' : 'test';

export async function hmacHex(secret: string, msg: string): Promise<string> {
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const sig = await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(msg));
  return [...new Uint8Array(sig)].map(b => b.toString(16).padStart(2, '0')).join('');
}
/** Constant-time comparison of two hex strings. */
export function sameHex(a: string, b: string): boolean {
  if (a.length !== b.length) return false;
  let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}

export function rzp(env: PayEnv, path: string, init: RequestInit = {}): Promise<Response> {
  const auth = btoa(`${env.RAZORPAY_KEY_ID}:${env.RAZORPAY_KEY_SECRET}`);
  return fetch(`https://api.razorpay.com/v1${path}`, { ...init, headers: { Authorization: `Basic ${auth}`, 'Content-Type': 'application/json', ...(init.headers || {}) } });
}
function db(env: PayEnv, path: string, init: RequestInit = {}, prefer?: string): Promise<Response> {
  return fetch(`${env.SUPABASE_URL}${path}`, { ...init, headers: { apikey: env.SUPABASE_SECRET_KEY, Authorization: `Bearer ${env.SUPABASE_SECRET_KEY}`, 'Content-Type': 'application/json', ...(prefer ? { Prefer: prefer } : {}), ...(init.headers || {}) } });
}
async function orderBy(env: PayEnv, filter: string): Promise<OrderRow | null> {
  const r = await db(env, `/rest/v1/orders?${filter}&select=id,invitation_id,template_id,amount_paise,currency,mode,provider_order_id,status,created_at,ref,mobile_hash,plan&limit=1`);
  if (!r.ok) throw new Error(`orders ${r.status}`);   // "could not look" must never read as "no such order"
  return ((await r.json()) as OrderRow[])[0] || null;
}

/** Record a verified payment once; publishes the invitation for live payments. Returns whether this call changed anything. */
async function markPaid(env: PayEnv, order: OrderRow, paymentId: string, onPaid?: (o: OrderRow) => Promise<void>): Promise<{ ok: boolean; changed: boolean }> {
  const r = await db(env, '/rest/v1/rpc/mark_order_paid', { method: 'POST', body: JSON.stringify({ p_provider_order_id: order.provider_order_id, p_payment_id: paymentId, p_amount_paise: order.amount_paise }) });
  if (!r.ok) return { ok: false, changed: false };
  const changed = (await r.json()) === true;
  if (changed && onPaid) await onPaid(order).catch(() => {});
  return { ok: true, changed };
}

/** The buyer's mobile number, kept only as a keyed hash + last 4 digits: with the Order ID it opens /my-invitations. */
async function mobileFields(env: PayEnv, raw: unknown, source: 'checkout' | 'razorpay'): Promise<Json | null> {
  const m = normMobile(raw);
  return m ? { mobile_hash: await mobileHash(env as unknown as PEnv, m), mobile_last4: m.slice(-4), mobile_source: source } : null;
}
/** Fill in the mobile number from Razorpay's payment record when the checkout did not have one. */
async function backfillMobile(env: PayEnv, order: OrderRow, contact: unknown) {
  if (order.mobile_hash) return;
  const f = await mobileFields(env, contact, 'razorpay');
  if (f) await db(env, `/rest/v1/orders?id=eq.${order.id}&mobile_hash=is.null`, { method: 'PATCH', body: JSON.stringify(f) }).catch(() => {});
}

/** A price the admin has set for this design (Prices screen), or null. */
async function adminPrice(env: PayEnv, templateId: string): Promise<number | null> {
  try {
    const r = await db(env, `/rest/v1/templates?id=eq.${encodeURIComponent(templateId)}&select=price_inr&limit=1`);
    if (r.ok) { const p = ((await r.json()) as any[])[0]?.price_inr; if (Number.isInteger(p) && p >= 1 && p <= 100000) return p; }
  } catch { /* fall back */ }
  return null;
}
/** What to charge for this invitation. A ready design has one price. One made in the Studio is priced by what is used on it
 *  (plan 1-3), worked out here from the saved design; a price set by the admin then covers everything (plan null). */
export async function quote(env: PayEnv, inv: { id: string; template_id: string }, config: any): Promise<{ price: number; plan: number | null }> {
  const set = await adminPrice(env, inv.template_id);
  if (!config?.studio || set) return { price: set ?? Number(config?.catalogue?.price), plan: null };
  const r = await db(env, `/rest/v1/invitations?id=eq.${inv.id}&select=draft,published_version`);
  if (!r.ok) throw new Error('quote: invitation not readable');
  const row = ((await r.json()) as any[])[0]; let content = row?.draft;
  if (row?.published_version) {   // what guests will see once it is paid
    const v = await db(env, `/rest/v1/invitation_versions?invitation_id=eq.${inv.id}&version=eq.${row.published_version}&select=content&limit=1`);
    if (!v.ok) throw new Error('quote: content not readable');
    content = ((await v.json()) as any[])[0]?.content;
  }
  const plan = planOf(content); return { price: PLAN_PRICE[plan], plan };
}
/** The Studio level already bought. Orders without a level (or an invitation activated by the admin) include everything. */
export async function paidPlan(env: PayEnv, invitationId: string): Promise<number> {
  const r = await db(env, `/rest/v1/orders?invitation_id=eq.${invitationId}&status=eq.paid&mode=eq.live&select=plan`);
  if (!r.ok) throw new Error('paidPlan: orders not readable');
  const l = (await r.json()) as { plan: number | null }[];
  return l.length ? Math.max(...l.map(o => o.plan ?? 3)) : 3;
}

/** Has this member already bought a discounted invitation? null = could not check. */
async function memberUsed(env: PayEnv, hash: string): Promise<boolean | null> {
  const r = await db(env, `/rest/v1/orders?partner=eq.mithilajodi&partner_member_hash=eq.${hash}&status=eq.paid&mode=eq.${payMode(env)}&select=id&limit=1`).catch(() => null);
  return r?.ok ? ((await r.json()) as unknown[]).length > 0 : null;
}

/** POST /api/manage/checkout/offer { memberMobile } — checks the Mithila Jodi member number and returns the member price. Charges nothing. */
export async function memberOffer(env: PayEnv, req: Request, inv: Inv, config: any, ip: string, limit: Limiter): Promise<Response> {
  const { price: list } = await quote(env, inv, config), price = offerPrice(inv.template_id, list);
  if (!price || inv.is_demo) return err(404, 'This design has no member offer.');
  if (inv.payment_status !== 'unpaid') return err(409, 'This invitation is already published.', { code: 'already_paid' });
  const b = await req.json().catch(() => null) as any;
  const m = await checkMember(env as unknown as PEnv, b?.memberMobile, { ip, invitation: inv.id }, limit, h => memberUsed(env, h));
  return m.ok ? json({ ok: true, price, list, percent: MJ.percent }) : err(m.status, m.message, { code: 'member_offer' });
}

/** POST /api/manage/checkout { mobile, memberMobile? } — create (or reuse) a Razorpay order for this invitation. */
export async function createCheckout(env: PayEnv, inv: Inv, config: any, req?: Request, ip = 'unknown', limit?: Limiter): Promise<Response> {
  if (!paymentsOn(env)) return err(503, 'Online payment is not switched on yet.', { code: 'payments_off' });
  if (inv.is_demo) return err(403, 'Sample invitations cannot be bought.');
  const mode = payMode(env);
  const b = req ? await req.json().catch(() => null) as any : null;
  let price: number, plan: number | null, up = 0;
  if (config?.studio && inv.payment_status !== 'unpaid' && (b?.upgrade === 2 || b?.upgrade === 3)) {   // already paid: only the difference
    up = b.upgrade; const have = await paidPlan(env, inv.id);
    if (have >= up) return err(409, 'Your invitation already includes this.', { code: 'already_paid' });
    price = upgradeCost(have, up); plan = up;
  } else {
    if (mode === 'live' && inv.payment_status !== 'unpaid') return err(409, 'This invitation is already published.', { code: 'already_paid' });
    ({ price, plan } = await quote(env, inv, config));
  }
  if (!Number.isInteger(price) || price < 1 || price > 100000) return err(500, 'This design has no valid price.');
  const rawMobile = typeof b?.mobile === 'string' ? b.mobile.slice(0, 30) : '';
  const mob = rawMobile ? await mobileFields(env, rawMobile, 'checkout') : null;
  if (rawMobile && !mob) return err(422, 'Please enter a valid mobile number (10 digits for India, or with + and country code).', { code: 'bad_mobile' });
  // Member offer: checked again here on the server — the browser never decides the price.
  let offer: Json = {}, amount = price * 100;
  if (b?.memberMobile && !up) {
    const special = offerPrice(inv.template_id, price);
    if (!special || !limit) return err(422, 'This design has no member offer.', { code: 'member_offer' });
    const m = await checkMember(env as unknown as PEnv, b.memberMobile, { ip, invitation: inv.id }, limit, h => memberUsed(env, h));
    if (!m.ok) return err(m.status, m.message, { code: 'member_offer' });
    offer = { partner: 'mithilajodi', partner_member_hash: m.hash, list_amount_paise: amount };
    amount = special * 100;
  }
  const base = { keyId: env.RAZORPAY_KEY_ID, amount, currency: 'INR', mode, name: 'NYOTLY', description: `${config.name} · ${up ? `Upgrade to ${PLANS[up]!.name}` : 'Interactive Invitation Website'}`.slice(0, 250) };

  const prev = await orderBy(env, `invitation_id=eq.${inv.id}&status=eq.created&mode=eq.${mode}&amount_paise=eq.${amount}&plan=${plan ? `eq.${plan}` : 'is.null'}&${offer.partner ? `partner_member_hash=eq.${offer.partner_member_hash}` : 'partner=is.null'}&order=created_at.desc`);
  if (prev && Date.now() - Date.parse(prev.created_at) < REUSE_MS) {
    if (mob) await db(env, `/rest/v1/orders?id=eq.${prev.id}&status=eq.created`, { method: 'PATCH', body: JSON.stringify(mob) });
    return json({ ...base, orderId: prev.provider_order_id });
  }

  const r = await rzp(env, '/orders', { method: 'POST', body: JSON.stringify({ amount, currency: 'INR', receipt: inv.id, notes: { invitation: inv.slug, design: config.id, ...(offer.partner ? { offer: `mithilajodi-${MJ.percent}` } : {}) } }) });
  if (!r.ok) { console.error('razorpay order failed', r.status); return err(502, 'Could not start the payment. Please try again in a moment.'); }
  const o = await r.json() as any;
  if (!ORDER_RE.test(o?.id || '') || o.amount !== amount) return err(502, 'Could not start the payment. Please try again in a moment.');
  const ins = await db(env, '/rest/v1/orders', { method: 'POST', body: JSON.stringify({ invitation_id: inv.id, template_id: inv.template_id, amount_paise: amount, currency: 'INR', mode, provider_order_id: o.id, ...(plan ? { plan } : {}), ...(mob || {}), ...offer }) });
  if (!ins.ok) return err(500, 'Could not start the payment. Please try again.');
  return json({ ...base, orderId: o.id });
}

/** Ask Razorpay for the payment, check it belongs to this order and amount, capture if only authorised. */
async function confirmWithRazorpay(env: PayEnv, order: OrderRow, paymentId: string): Promise<'captured' | 'pending' | 'failed' | 'mismatch' | 'error' | 'duplicate'> {
  const r = await rzp(env, `/payments/${paymentId}`);
  if (!r.ok) return 'error';
  const p = await r.json() as any;
  if (p.order_id === order.provider_order_id) await backfillMobile(env, order, p.contact);
  if (p.order_id !== order.provider_order_id || p.amount !== order.amount_paise || p.currency !== order.currency) return 'mismatch';
  if (p.status === 'captured') return 'captured';
  if (p.status === 'authorized') {
    // never take a second payment for an invitation that is already paid (an uncaptured payment goes back to the buyer)
    if (order.mode === 'live') {
      const done = await db(env, `/rest/v1/orders?invitation_id=eq.${order.invitation_id}&status=eq.paid&mode=eq.live&select=plan`).catch(() => null);
      if (!done?.ok) return 'error';
      const paid = (await done.json()) as { plan: number | null }[], have = paid.length ? Math.max(...paid.map(o => o.plan ?? 3)) : 0;
      const upgrade = !!order.plan && order.plan > have && order.amount_paise === upgradeCost(have, order.plan) * 100;   // moving a paid Studio invitation up a level
      if (paid.length && !upgrade) { console.warn('payment: second payment for a paid invitation was not captured'); return 'duplicate'; }
    }
    const c = await rzp(env, `/payments/${paymentId}/capture`, { method: 'POST', body: JSON.stringify({ amount: order.amount_paise, currency: order.currency }) });
    if (c.ok && (await c.json() as any).status === 'captured') return 'captured';
    const again = await rzp(env, `/payments/${paymentId}`);   // another path (webhook, auto-capture) may have captured it meanwhile
    return again.ok && (await again.json() as any).status === 'captured' ? 'captured' : 'pending';
  }
  return p.status === 'failed' ? 'failed' : 'pending';
}

/** POST /api/manage/checkout/verify — the browser reports a finished payment; we verify everything server-side. */
export async function verifyCheckout(env: PayEnv, req: Request, inv: Inv, onPaid: (o: OrderRow) => Promise<void>): Promise<Response> {
  if (!paymentsOn(env)) return err(503, 'Online payment is not switched on yet.', { code: 'payments_off' });
  const b = await req.json().catch(() => null) as any;
  const orderId = String(b?.razorpay_order_id || ''), paymentId = String(b?.razorpay_payment_id || ''), sig = String(b?.razorpay_signature || '');
  if (!ORDER_RE.test(orderId) || !PAY_RE.test(paymentId) || !SIG_RE.test(sig)) return err(400, 'Payment details are incomplete.');
  if (!sameHex(await hmacHex(env.RAZORPAY_KEY_SECRET!, `${orderId}|${paymentId}`), sig)) return err(400, 'Payment could not be verified.', { code: 'bad_signature' });
  const order = await orderBy(env, `provider_order_id=eq.${orderId}&invitation_id=eq.${inv.id}`);
  if (!order) return err(404, 'Payment not found for this invitation.');
  // what the buyer's receipt shows — only after the payment is verified as captured (never before)
  const paidBody = () => ({ ok: true, mode: order.mode, published: order.mode === 'live', orderRef: order.ref, receipt: { amountPaise: order.amount_paise, currency: order.currency, paymentId } });
  if (order.status === 'paid') return json(paidBody());
  const state = await confirmWithRazorpay(env, order, paymentId);
  if (state === 'captured') {
    const m = await markPaid(env, order, paymentId, onPaid);
    if (!m.ok) return err(500, 'Your payment was received. We are finishing up — please refresh in a minute.', { code: 'record_failed' });
    return json(paidBody());
  }
  if (state === 'pending') return json({ ok: false, pending: true, error: 'Your payment is still being confirmed by your bank. This page will update when it completes.' }, 202);
  if (state === 'duplicate') return err(409, 'This invitation is already paid for. We did not take this second payment; your bank will release it.', { code: 'already_paid' });
  if (state === 'failed') return err(402, 'The payment did not go through. No money was taken — please try again.', { code: 'failed' });
  return err(502, 'We could not confirm the payment yet. If money was taken, it will be matched automatically or refunded.', { code: state });
}

/** Every 15 minutes: ask Razorpay about recent unpaid orders, so a payment is recorded even when the buyer closed the tab
 *  and the webhook never arrived. Same checks and the same once-only function as the normal path. Logs counts only. */
export async function reconcileOrders(env: PayEnv, onPaid: (o: OrderRow) => Promise<void>): Promise<{ checked: number; recovered: number }> {
  if (!paymentsOn(env)) return { checked: 0, recovered: 0 };
  const since = new Date(Date.now() - 3 * 864e5).toISOString(), until = new Date(Date.now() - 5 * 60e3).toISOString();
  const r = await db(env, `/rest/v1/orders?status=in.(created,failed)&mode=eq.${payMode(env)}&created_at=gte.${since}&created_at=lte.${until}&select=id,invitation_id,template_id,amount_paise,currency,mode,provider_order_id,status,created_at,ref,mobile_hash,plan&order=created_at.desc&limit=400`);
  if (!r.ok) { console.error('reconcile: orders', r.status); return { checked: 0, recovered: 0 }; }
  // the 8 newest every time, and the older ones in turn, so none is left out however many there are
  const all = (await r.json()) as OrderRow[], older = all.slice(8), turns = Math.max(1, Math.ceil(older.length / 8)), at = (Math.floor(Date.now() / 900e3) % turns) * 8;
  const list = [...all.slice(0, 8), ...older.slice(at, at + 8)]; let recovered = 0;
  for (const o of list) {
    try {
      const p = await rzp(env, `/orders/${o.provider_order_id}/payments`);
      if (!p.ok) continue;
      const hit = (((await p.json()) as any)?.items || []).find((x: any) => (x.status === 'captured' || x.status === 'authorized') && PAY_RE.test(x.id || ''));
      if (hit && await confirmWithRazorpay(env, o, hit.id) === 'captured' && (await markPaid(env, o, hit.id, onPaid)).changed) recovered++;
    } catch { /* next run tries again */ }
  }
  if (recovered) console.log(`reconcile: ${recovered} payment(s) recovered`);
  return { checked: list.length, recovered };
}

/** POST /api/razorpay/webhook — signed by Razorpay with the webhook secret. */
export async function razorpayWebhook(env: PayEnv, req: Request, onPaid: (o: OrderRow) => Promise<void>): Promise<Response> {
  if (req.method !== 'POST') return err(405, 'Method not allowed');
  if (!paymentsOn(env) || !env.RAZORPAY_WEBHOOK_SECRET) return err(503, 'Not configured');
  if ((Number(req.headers.get('Content-Length')) || 0) > 256 * 1024) return err(413, 'Too large');
  const raw = await req.text();
  const sig = req.headers.get('X-Razorpay-Signature') || '';
  if (!SIG_RE.test(sig) || !sameHex(await hmacHex(env.RAZORPAY_WEBHOOK_SECRET, raw), sig)) return err(401, 'Bad signature');
  let ev: any; try { ev = JSON.parse(raw); } catch { return err(400, 'Bad body'); }
  const p = ev?.payload?.payment?.entity;
  if (!p || !ORDER_RE.test(p.order_id || '') || !PAY_RE.test(p.id || '')) return json({ ok: true, ignored: true });
  const order = await orderBy(env, `provider_order_id=eq.${p.order_id}`);
  if (!order) return json({ ok: true, ignored: true });   // not ours (e.g. another integration on the same account)
  if (ev.event === 'payment.captured' || ev.event === 'order.paid') {
    if (order.status === 'paid') return json({ ok: true });
    const state = await confirmWithRazorpay(env, order, p.id);   // never trust the payload alone
    if (state === 'error' || state === 'pending') return err(503, 'Retry', { state });   // non-2xx → Razorpay sends it again later
    if (state !== 'captured') return json({ ok: false, state });
    const m = await markPaid(env, order, p.id, onPaid);
    return m.ok ? json({ ok: true }) : err(500, 'Retry');   // non-2xx → Razorpay retries
  }
  if (ev.event === 'payment.failed' && order.status === 'created') {
    await db(env, `/rest/v1/orders?id=eq.${order.id}&status=eq.created`, { method: 'PATCH', body: JSON.stringify({ status: 'failed', failure_reason: String(p.error_description || p.error_code || 'failed').slice(0, 200), updated_at: new Date().toISOString() }) });
  }
  return json({ ok: true });
}
