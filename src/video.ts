// Video invitations. The video is made on the customer's own phone (no server work, no storage). The server only sells it:
// it creates the Razorpay order, verifies the payment with Razorpay, and then hands back an unlock key for the clean file.
// Practice (test-mode) payments never unlock. Holds no names or numbers: only the design, amount and Razorpay ids.
import { hmacHex, sameHex, rzp, paymentsOn, payMode, type PayEnv } from './payments';
import { VIDEO_PRICE } from '../public/engine/prices.js';

/** Video designs on sale (id → price in ₹). */
export const VIDEO_DESIGNS: Record<string, { name: string; price: number }> = {
  'shiv-vivah': { name: 'Shiv Vivah video invitation', price: VIDEO_PRICE },
  'ganesh-swing': { name: 'Bal Ganesh video invitation', price: VIDEO_PRICE },
  'ganesh-kailash': { name: 'Kailash Ganesh video invitation', price: VIDEO_PRICE },
  'retro-tv': { name: 'Retro TV video invitation', price: VIDEO_PRICE },
  'train-journey': { name: 'Train Journey video invitation', price: VIDEO_PRICE },
};
const ORDER_RE = /^order_[A-Za-z0-9]{6,40}$/, PAY_RE = /^pay_[A-Za-z0-9]{6,40}$/, SIG_RE = /^[0-9a-f]{64}$/;
interface Row { id: string; design: string; amount_paise: number; currency: string; mode: string; provider_order_id: string; status: string; created_at: string }
const json = (d: unknown, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } });
const err = (s: number, m: string, x: Record<string, unknown> = {}) => json({ error: m, ...x }, s);
const db = (env: PayEnv, path: string, init: RequestInit = {}) => fetch(`${env.SUPABASE_URL}/rest/v1/${path}`, { ...init, headers: { apikey: env.SUPABASE_SECRET_KEY, Authorization: `Bearer ${env.SUPABASE_SECRET_KEY}`, 'Content-Type': 'application/json', Prefer: 'return=minimal', ...(init.headers as Record<string, string> || {}) } });
async function rowOf(env: PayEnv, orderId: string): Promise<Row | null> {
  const r = await db(env, `video_orders?provider_order_id=eq.${orderId}&select=id,design,amount_paise,currency,mode,provider_order_id,status,created_at&limit=1`);
  return r.ok ? ((await r.json()) as Row[])[0] || null : null;
}
const keyOf = (env: PayEnv, o: Row) => hmacHex(env.CUSTOMER_SECRET || env.RATE_SALT, `video|${o.provider_order_id}|${o.design}`);
const unlocked = async (env: PayEnv, o: Row) => ({ ok: true, paid: true, live: o.mode === 'live', design: o.design, key: o.mode === 'live' ? await keyOf(env, o) : null });

/** Ask Razorpay about the payment; capture it if only authorised. */
async function confirm(env: PayEnv, o: Row, paymentId: string): Promise<'captured' | 'pending' | 'failed' | 'mismatch' | 'error'> {
  const r = await rzp(env, `/payments/${paymentId}`); if (!r.ok) return 'error';
  const p = await r.json() as any;
  if (p.order_id !== o.provider_order_id || p.amount !== o.amount_paise || p.currency !== o.currency) return 'mismatch';
  if (p.status === 'captured') return 'captured';
  if (p.status === 'authorized') {
    const c = await rzp(env, `/payments/${paymentId}/capture`, { method: 'POST', body: JSON.stringify({ amount: o.amount_paise, currency: o.currency }) });
    if (c.ok && (await c.json() as any).status === 'captured') return 'captured';
    const again = await rzp(env, `/payments/${paymentId}`);
    return again.ok && (await again.json() as any).status === 'captured' ? 'captured' : 'pending';
  }
  return p.status === 'failed' ? 'failed' : 'pending';
}
const markPaid = (env: PayEnv, o: Row, paymentId: string) => db(env, `video_orders?id=eq.${o.id}&status=neq.paid`, { method: 'PATCH', body: JSON.stringify({ status: 'paid', provider_payment_id: paymentId, paid_at: new Date().toISOString() }) });

/** /api/video/checkout · /api/video/verify · /api/video/status (all POST, JSON). */
export async function videoApi(env: PayEnv, req: Request, what: string): Promise<Response> {
  if (req.method !== 'POST') return err(405, 'Method not allowed');
  if (!paymentsOn(env)) return err(503, 'Online payment is not switched on yet.', { code: 'payments_off' });
  const b = await req.json().catch(() => null) as any;
  if (what === 'checkout') {
    const d = VIDEO_DESIGNS[String(b?.design || '')]; if (!d) return err(404, 'This video design is not available.');
    const amount = d.price * 100, mode = payMode(env);
    const r = await rzp(env, '/orders', { method: 'POST', body: JSON.stringify({ amount, currency: 'INR', receipt: `video-${b.design}`.slice(0, 40), notes: { product: 'video', design: b.design } }) });
    if (!r.ok) { console.error('razorpay video order failed', r.status); return err(502, 'Could not start the payment. Please try again in a moment.'); }
    const o = await r.json() as any;
    if (!ORDER_RE.test(o?.id || '') || o.amount !== amount) return err(502, 'Could not start the payment. Please try again in a moment.');
    const ins = await db(env, 'video_orders', { method: 'POST', body: JSON.stringify({ design: b.design, amount_paise: amount, mode, provider_order_id: o.id }) });
    if (!ins.ok) return err(500, 'Could not start the payment. Please try again.');
    return json({ keyId: env.RAZORPAY_KEY_ID, orderId: o.id, amount, currency: 'INR', mode, name: 'NYOTLY', description: d.name });
  }
  if (what === 'verify') {
    const orderId = String(b?.razorpay_order_id || ''), paymentId = String(b?.razorpay_payment_id || ''), sig = String(b?.razorpay_signature || '');
    if (!ORDER_RE.test(orderId) || !PAY_RE.test(paymentId) || !SIG_RE.test(sig)) return err(400, 'Payment details are incomplete.');
    if (!sameHex(await hmacHex(env.RAZORPAY_KEY_SECRET!, `${orderId}|${paymentId}`), sig)) return err(400, 'Payment could not be verified.');
    const o = await rowOf(env, orderId); if (!o) return err(404, 'Payment not found.');
    if (o.status === 'paid') return json(await unlocked(env, o));
    const s = await confirm(env, o, paymentId);
    if (s === 'captured') { if (!(await markPaid(env, o, paymentId)).ok) return err(500, 'Your payment was received. Please tap "Check my payment" in a minute.'); return json(await unlocked(env, o)); }
    if (s === 'pending') return json({ ok: false, pending: true, error: 'Your bank is still confirming the payment. Tap "Check my payment" in a few minutes.' }, 202);
    if (s === 'failed') return err(402, 'The payment did not go through. No money was taken — please try again.');
    return err(502, 'We could not confirm the payment yet. If money was taken, it will be matched automatically or refunded.');
  }
  if (what === 'status') {   // after a closed tab: the browser kept its Razorpay order id
    const orderId = String(b?.orderId || ''); if (!ORDER_RE.test(orderId)) return err(400, 'Bad request.');
    const o = await rowOf(env, orderId); if (!o) return err(404, 'Not found.');
    if (o.status === 'paid') return json(await unlocked(env, o));
    return json({ ok: true, paid: false });
  }
  return err(404, 'Not found');
}

/** Every 15 minutes (with the invitation payments): video payments whose confirmation never reached us. */
export async function reconcileVideo(env: PayEnv): Promise<number> {
  if (!paymentsOn(env)) return 0;
  const since = new Date(Date.now() - 3 * 864e5).toISOString(), until = new Date(Date.now() - 5 * 60e3).toISOString();
  const r = await db(env, `video_orders?status=eq.created&mode=eq.${payMode(env)}&created_at=gte.${since}&created_at=lte.${until}&select=id,design,amount_paise,currency,mode,provider_order_id,status,created_at&order=created_at.desc&limit=10`);
  if (!r.ok) return 0; let n = 0;
  for (const o of (await r.json()) as Row[]) {
    try {
      const p = await rzp(env, `/orders/${o.provider_order_id}/payments`); if (!p.ok) continue;
      const hit = (((await p.json()) as any)?.items || []).find((x: any) => (x.status === 'captured' || x.status === 'authorized') && PAY_RE.test(x.id || ''));
      if (hit && await confirm(env, o, hit.id) === 'captured' && (await markPaid(env, o, hit.id)).ok) n++;
    } catch { /* next run */ }
  }
  if (n) console.log(`reconcile: ${n} video payment(s) recovered`);
  return n;
}
