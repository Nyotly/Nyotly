// NYOTLY — Cloudflare Worker (server side of the Invitation Engine).
// Static files in /public are served by Workers Assets; this script handles
// everything dynamic. The Supabase secret key lives only here (Worker secret).
import { forHost } from '../public/engine/library/host.js';
import { dayText, timeText } from '../public/engine/library/message.js';
import { PORTRAIT_WEBP_B64 } from './admin-portrait';
import { adminSummary } from './admin-summary';
import { validateContent } from '../public/engine/schema.js';
import { getTemplate, RENAMED } from '../public/engine/templates/registry.js';
import { index as DESIGN_INDEX } from '../public/engine/templates/index.js';
import { wantsFormer, formerDir } from '../public/engine/templates/setup.js';
import { OPENINGS } from '../public/engine/openings/list.js';
import { insideHTML } from './inside';
import { LANDINGS, landingHTML, landingLD, pricingMd } from './landing';
import { categoryHub, occasionPage, designsIn, designsOf, coverageHTML, coverageText } from './occasion-pages';
import { getCatalogue, pageText, resolve, seo, sitemapXml, siteData, FORMAT_TO_PRODUCT } from './catalogue';
import { collect, serverEvent, prune } from './analytics';
import { expireInvitations } from './expiry';
import { videoApi, reconcileVideo } from './video';
import { putFile, getFile, deleteFiles, roomForPhotos, FULL } from './store';
import { MJ, offerPrice, publicKey } from './partner';
import { PLANS, planOf, upgradeCost } from '../public/engine/studio/plan.js';
import { createCheckout, memberOffer, verifyCheckout, razorpayWebhook, reconcileOrders, paymentsOn, payMode, quote, paidPlan } from './payments';
import { apiMy, type H, sessionFrom, access, can, publicSettings, studioSettings, normOrderRef, normMobile, mobileHash } from './platform';
import { guestFromToken, guestPayload, logRequest, submitRsvp, beacon, postWish, postPhoto, memories, memoryPhoto } from './guestside';
import { GUIDES, guideBySlug, guideUrl, guideHTML, guidesIndexHTML, guideLD } from './guides';
import { getJournal, blogHome, categoryPage, authorPage, articlePage, feedXml, journalUrls, supersededGuides, type PageOut } from './journal';
import { liveDesigns, designMeta, designHTML, designLD, cardHTML, OCCASION_CONTENT, llmsTxt, graph, ORG, WEBSITE, breadcrumbs, esc, SITE } from './seo';

export interface Env {
  ASSETS: Fetcher;
  MEDIA?: R2Bucket;                    // photos (Cloudflare R2); without it photos stay in Supabase Storage
  SUPABASE_URL: string;
  SUPABASE_SECRET_KEY: string;
  RATE_SALT: string;
  GOOGLE_SITE_VERIFICATION?: string;   // Search Console HTML-tag token (optional, set as a plain var)
  BING_SITE_VERIFICATION?: string;     // Bing Webmaster msvalidate.01 token (optional)
  INDEXNOW_KEY?: string;               // IndexNow key (optional); served at /<key>.txt
  RAZORPAY_KEY_ID?: string;            // Razorpay key id (Worker secret). rzp_test_… = practice payments, never publishes
  RAZORPAY_KEY_SECRET?: string;        // Razorpay key secret (Worker secret)
  RAZORPAY_WEBHOOK_SECRET?: string;    // Razorpay webhook secret (Worker secret, optional safety net)
  CUSTOMER_SECRET?: string;            // keys guest links, collaborator invites and mobile hashes (Worker secret; falls back to RATE_SALT)
}

type Json = Record<string, unknown>;
const SLUG_RE = /^[a-z0-9](?:[a-z0-9-]{1,58}[a-z0-9])$/;
const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;
const TOKEN_RE = /^[A-Za-z0-9_-]{43}$/;
const MAX_UPLOAD = 8 * 1024 * 1024;
const MAX_THUMB = 2 * 1024 * 1024;
const MAX_MEDIA_PER_INVITATION = 40;

// ───────── helpers ─────────
const SECURITY_HEADERS: Record<string, string> = {
  'X-Content-Type-Options': 'nosniff',
  'Referrer-Policy': 'strict-origin-when-cross-origin',
  'X-Frame-Options': 'DENY',
  'Strict-Transport-Security': 'max-age=31536000; includeSubDomains',
  'Permissions-Policy': 'camera=(), microphone=(), geolocation=(), payment=()',
  'Content-Security-Policy': "default-src 'self'; img-src 'self' data: blob: https://zawgipgklbbeequvgwxw.supabase.co; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; script-src 'self' https://static.cloudflareinsights.com; connect-src 'self' https://cloudflareinsights.com https://zawgipgklbbeequvgwxw.supabase.co; frame-src 'self' https://maps.google.com https://www.google.com; frame-ancestors 'none'; base-uri 'self'; form-action 'self'; object-src 'none'"
};
/** Invitation pages may be framed by NYOTLY's own pages (homepage live demo) — never by other sites. */
const FRAMEABLE: Record<string, string> = { 'X-Frame-Options': 'SAMEORIGIN', 'Content-Security-Policy': SECURITY_HEADERS['Content-Security-Policy'].replace("frame-ancestors 'none'", "frame-ancestors 'self'")
  .replace("frame-src 'self'", "frame-src 'self' https://www.youtube-nocookie.com https://player.vimeo.com") };   // an owner's video, loaded only after a guest taps it
/** Editor pages (/build, /manage) also allow Razorpay Checkout (script, iframe, API) and the Payment Request API for it. */
const CSP_BASE = SECURITY_HEADERS['Content-Security-Policy'];
const PAYABLE: Record<string, string> = {
  'Content-Security-Policy': CSP_BASE.replace("img-src 'self'", "img-src 'self' https://cdn.razorpay.com").replace("script-src 'self'", "script-src 'self' https://checkout.razorpay.com")
    .replace("connect-src 'self'", "connect-src 'self' https://api.razorpay.com https://lumberjack.razorpay.com").replace("frame-src 'self'", "frame-src 'self' https://api.razorpay.com https://checkout.razorpay.com"),
  'Permissions-Policy': 'camera=(), microphone=(), geolocation=(), payment=(self "https://api.razorpay.com" "https://checkout.razorpay.com")',
};
function withHeaders(res: Response, extra: Record<string, string> = {}): Response {
  const r = new Response(res.body, res);
  for (const [k, v] of Object.entries({ ...SECURITY_HEADERS, ...extra })) r.headers.set(k, v);
  return r;
}
const json = (data: unknown, status = 200, extra: Record<string, string> = {}) =>
  withHeaders(new Response(JSON.stringify(data), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } }), extra);
const err = (status: number, message: string, extra: Json = {}) => json({ error: message, ...extra }, status);

async function sha256Hex(s: string): Promise<string> {
  const d = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(d)].map(b => b.toString(16).padStart(2, '0')).join('');
}
function newToken(): string {
  const b = crypto.getRandomValues(new Uint8Array(32));
  return btoa(String.fromCharCode(...b)).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}

// ───────── Supabase (server-only) ─────────
async function sb(env: Env, path: string, init: RequestInit = {}, prefer?: string): Promise<Response> {
  const headers = new Headers(init.headers);
  headers.set('apikey', env.SUPABASE_SECRET_KEY);
  headers.set('Authorization', `Bearer ${env.SUPABASE_SECRET_KEY}`);
  if (!headers.has('Content-Type') && init.body && typeof init.body === 'string') headers.set('Content-Type', 'application/json');
  if (prefer) headers.set('Prefer', prefer);
  return fetch(`${env.SUPABASE_URL}${path}`, { ...init, headers });
}
async function rows<T = Json>(env: Env, path: string): Promise<T[]> {
  const r = await sb(env, `/rest/v1/${path}`);
  if (!r.ok) throw new Error(`db ${r.status}`);
  return r.json();
}
const PAGE = 1000;   // Supabase returns at most 1,000 rows per request, whatever `limit` asks for
async function allRows<T = Json>(env: Env, path: string, max = 20000): Promise<T[]> {
  const order = /[?&]order=([^&]+)/.exec(path)?.[1];                       // a unique last sort key keeps pages from overlapping
  const base = order ? path.replace(`order=${order}`, `order=${order},id.asc`) : `${path}&order=id.asc`;
  const out: T[] = [];
  for (let from = 0; from < max; from += PAGE) {
    const page = await rows<T>(env, `${base}&limit=${Math.min(PAGE, max - from)}&offset=${from}`);
    out.push(...page);
    if (page.length < PAGE) break;
  }
  return out;
}
async function rpc<T = unknown>(env: Env, fn: string, args: Json): Promise<{ ok: boolean; data?: T; error?: string }> {
  const r = await sb(env, `/rest/v1/rpc/${fn}`, { method: 'POST', body: JSON.stringify(args) });
  const body = await r.json().catch(() => null) as any;
  if (!r.ok) return { ok: false, error: body?.message || `rpc ${r.status}` };
  return { ok: true, data: body as T };
}
async function rateLimit(env: Env, scope: string, id: string, limit: number, windowSec: number): Promise<boolean> {
  const key = `${scope}:${(await sha256Hex(env.RATE_SALT + '|' + id)).slice(0, 32)}`;
  const r = await rpc<boolean>(env, 'hit_rate_limit', { p_key: key, p_limit: limit, p_window_seconds: windowSec });
  return r.ok ? r.data === true : true; // fail open on limiter errors, never lock guests out
}
/** Same limiter for member look-ups: refuses when it cannot count. */
async function strictLimit(env: Env, scope: string, id: string, limit: number, windowSec: number): Promise<boolean> {
  const r = await rpc<boolean>(env, 'hit_rate_limit', { p_key: `${scope}:${(await sha256Hex(env.RATE_SALT + '|' + id)).slice(0, 32)}`, p_limit: limit, p_window_seconds: windowSec });
  return r.ok && r.data === true;
}
/** The visitor's network, for limits only. An IPv6 home or phone owns a whole /64, so the last half of the address is ignored. */
function clientIp(req: Request): string {
  const ip = req.headers.get('CF-Connecting-IP') || 'unknown';
  if (!ip.includes(':')) return ip;
  const [head, tail = ''] = ip.toLowerCase().split('::'), h = head ? head.split(':') : [], t = tail ? tail.split(':') : [];
  const full = ip.includes('::') ? [...h, ...Array(Math.max(0, 8 - h.length - t.length)).fill('0'), ...t] : h;
  return full.slice(0, 4).map(x => x.replace(/^0+(?=.)/, '')).join(':') + '::/64';
}

// ───────── Command Centre support: link a customer's mobile number to a paid order ─────────
// For invitations paid without a number on record (or activated by the team). The number is stored only as a keyed
// hash + last 4 digits, which needs the Worker's secret — so this runs here, after checking the admin's own session.
async function adminFromRequest(env: Env, req: Request, roles: string[]): Promise<{ id: string } | null> {
  const auth = req.headers.get('Authorization') || '';
  const jwt = auth.startsWith('Bearer ') ? auth.slice(7).trim() : '';
  if (!/^[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+$/.test(jwt)) return null;
  const u = await fetch(`${env.SUPABASE_URL}/auth/v1/user`, { headers: { apikey: env.SUPABASE_SECRET_KEY, Authorization: `Bearer ${jwt}` } }).catch(() => null);
  if (!u?.ok) return null;                                             // Supabase Auth validated the token (signature, expiry)
  const user = await u.json().catch(() => null) as any;
  if (!user?.id || !UUID_RE.test(user.id)) return null;
  const a = (await rows<any>(env, `admin_users?user_id=eq.${user.id}&select=role&limit=1`))[0];
  if (!a || !roles.includes(a.role)) return null;
  let aal = ''; try { aal = JSON.parse(atob(jwt.split('.')[1].replace(/-/g, '+').replace(/_/g, '/'))).aal || ''; } catch {}
  const cfg = (await rows<any>(env, 'admin_config?select=require_two_step&limit=1').catch(() => []))[0];
  if (aal !== 'aal2' && (cfg?.require_two_step ?? true)) return null;
  return { id: user.id };
}
// ───────── Nyota HQ · designs ready to publish ─────────
// GET  /api/admin/designs          designs that exist in the code (and are not private previews) but are not yet on sale
// POST /api/admin/designs/publish  { id } — owner only: lists the design in the catalogue and makes it purchasable.
// Only ids from the built design index are accepted; nothing else in the database can be touched from here.
async function adminDesigns(env: Env, req: Request, action: string | undefined, ctx: ExecutionContext): Promise<Response> {
  const noStore = { 'Cache-Control': 'private, no-store' };
  if (!action && req.method === 'GET') {
    if (!(await adminFromRequest(env, req, ['owner', 'admin']))) return err(403, 'Please sign in again.');
    const known = new Set((await allRows<any>(env, 'templates?select=id')).map(t => t.id));   // any row at all: a design taken off sale on purpose is not offered again
    const pending = (DESIGN_INDEX as any[]).filter(d => !known.has(d.id)).map(d => ({ id: d.id, name: d.name, occasion: d.occasion, preview: `/preview/${d.id}` }));
    return json({ pending }, 200, noStore);
  }
  if (action === 'publish' && req.method === 'POST') {
    if ((req.headers.get('Origin') || '') !== new URL(req.url).origin) return err(403, 'Not allowed');
    if (!(await rateLimit(env, 'admin-publish', clientIp(req), 30, 3600))) return err(429, 'Too many changes. Please wait a while.');
    if (!(await adminFromRequest(env, req, ['owner']))) return err(403, 'Only the owner can publish designs.');
    let b: any; try { b = await req.json(); } catch { return err(400, 'Invalid data.'); }
    const d = (DESIGN_INDEX as any[]).find(x => x.id === String(b?.id || ''));
    if (!d) return err(404, 'Design not found.');
    const cfg = getTemplate(d.id) as any; if (!cfg) return err(404, 'Design not found.');
    const sort = Number((await rows<any>(env, `templates?select=sort&occasion=eq.${encodeURIComponent(cfg.occasion)}&order=sort.desc&limit=1`))[0]?.sort || 0) + 1;
    const up = await sb(env, '/rest/v1/templates?on_conflict=id', { method: 'POST', body: JSON.stringify({ id: d.id, occasion: cfg.occasion, name: cfg.name, status: 'published', product_id: 'interactive-website', sort }) }, 'resolution=merge-duplicates,return=minimal');
    if (!up.ok) return err(500, 'Could not publish just now. Please try again.');
    // occasion pages: the occasions the design names, else the same occasions as the first design of its kind
    let occ: string[] = [];
    if (Array.isArray(d.for) && d.for.length) occ = (await rows<any>(env, `occasions?select=id&slug=in.(${d.for.map((x: string) => encodeURIComponent(x)).join(',')})`)).map(o => o.id);
    if (!occ.length) {
      const peer = (await rows<any>(env, `templates?select=id&occasion=eq.${encodeURIComponent(cfg.occasion)}&status=eq.published&id=neq.${encodeURIComponent(d.id)}&order=sort&limit=1`))[0];
      if (peer) occ = (await rows<any>(env, `template_occasions?select=occasion_id&template_id=eq.${encodeURIComponent(peer.id)}`)).map(o => o.occasion_id);
    }
    if (occ.length) await sb(env, '/rest/v1/template_occasions?on_conflict=template_id,occasion_id', { method: 'POST', body: JSON.stringify(occ.map(o => ({ template_id: d.id, occasion_id: o }))) }, 'resolution=ignore-duplicates,return=minimal');
    await getCatalogue(env, ctx, true).catch(() => {});
    return json({ ok: true, id: d.id, occasions: occ.length }, 200, noStore);
  }
  return err(405, 'Method not allowed');
}

async function adminOrderMobile(env: Env, req: Request): Promise<Response> {
  if (req.method !== 'POST') return err(405, 'Method not allowed');
  if ((req.headers.get('Origin') || '') !== new URL(req.url).origin) return err(403, 'Not allowed');
  if (!(await rateLimit(env, 'admin-mob', clientIp(req), 30, 3600))) return err(429, 'Too many changes. Please wait a while.');
  const admin = await adminFromRequest(env, req, ['owner', 'admin', 'support']);
  if (!admin) return err(403, 'Only signed-in admins can do this. Please sign in again.');
  const b = await req.json().catch(() => null) as any;
  const ref = normOrderRef(b?.orderId), mobile = normMobile(b?.mobile);
  if (!ref || !mobile) return err(422, 'Enter the Order ID (NY-…) and a valid mobile number.');
  const o = (await rows<any>(env, `orders?ref=eq.${ref}&status=eq.paid&select=id,mobile_last4&limit=1`))[0];
  if (!o) return err(404, 'No paid order with this Order ID.');
  const r = await sb(env, `/rest/v1/orders?id=eq.${o.id}`, { method: 'PATCH', body: JSON.stringify({ mobile_hash: await mobileHash(env, mobile), mobile_last4: mobile.slice(-4), mobile_source: 'support', updated_at: new Date().toISOString() }) }, 'return=minimal');
  if (!r.ok) return err(500, 'Could not save. Please try again.');
  await adminAudit(env, req, 'order_mobile_set', true, admin.id, { ref, previous_last4: o.mobile_last4 || null, last4: mobile.slice(-4) });
  return json({ ok: true, ref, last4: mobile.slice(-4) });
}

// ───────── Command Centre sign-in (login ID + password → Supabase session; the authenticator code is checked by Supabase next) ─────────
const LOGIN_RE = /^[a-z0-9][a-z0-9._-]{2,31}$/;
async function adminAudit(env: Env, req: Request, event: string, ok: boolean, userId: string | null, detail: Json) {
  const cf = (req as any).cf || {};
  await sb(env, '/rest/v1/admin_audit_log', { method: 'POST', body: JSON.stringify({ event, ok, user_id: userId, detail,
    country: typeof cf.country === 'string' ? cf.country.slice(0, 2) : null, region: typeof cf.region === 'string' ? cf.region.slice(0, 60) : null }) }).catch(() => {});
}
async function adminSignin(env: Env, req: Request): Promise<Response> {
  if (req.method !== 'POST') return err(405, 'Method not allowed');
  const origin = req.headers.get('Origin');
  if (origin && origin !== new URL(req.url).origin) return err(403, 'Not allowed');
  const body = await req.json().catch(() => null) as any;
  const login = typeof body?.login === 'string' ? body.login.trim().toLowerCase() : '';
  const password = typeof body?.password === 'string' ? body.password : '';
  if (!LOGIN_RE.test(login) || password.length < 1 || password.length > 128) return err(400, 'Enter your login ID and password.');
  // 5 attempts per 15 minutes, per network and per login ID — fails closed
  const lim = async (scope: string, id: string) => {
    const key = `${scope}:${(await sha256Hex(env.RATE_SALT + '|' + id)).slice(0, 32)}`;
    const r = await rpc<boolean>(env, 'hit_rate_limit', { p_key: key, p_limit: 5, p_window_seconds: 900 });
    return r.ok && r.data === true;
  };
  if (!(await lim('adm-ip', clientIp(req))) || !(await lim('adm-id', login))) {
    await adminAudit(env, req, 'signin_locked', false, null, { login_id: login });
    return err(429, 'Too many attempts. Please wait 15 minutes and try again.');
  }
  const admin = (await rows<{ user_id: string; role: string }>(env, `admin_users?login_id=eq.${encodeURIComponent(login)}&select=user_id,role&limit=1`).catch(() => []))[0];
  const au = admin ? await authUser(env, admin.user_id) : null, email = au?.email || null;
  const hasPin = typeof au?.app_metadata?.cc_pin === 'string' || admin?.role === 'owner';
  const bad = async () => { await adminAudit(env, req, 'signin_password', false, admin?.user_id || null, { login_id: login }); return err(401, 'Callsign or access cipher is incorrect.'); };
  if (!email) return bad();
  if (hasPin && (await readPass(env, body?.pass)) !== admin!.user_id) return bad();   // the PIN step must come first, for this same admin
  const r = await fetch(`${env.SUPABASE_URL}/auth/v1/token?grant_type=password`, { method: 'POST', headers: { apikey: env.SUPABASE_SECRET_KEY, 'Content-Type': 'application/json' }, body: JSON.stringify({ email, password }) });
  if (!r.ok) return bad();
  const t = await r.json() as any;
  await adminAudit(env, req, 'signin_password', true, admin.user_id, { login_id: login });
  return json({ access_token: t.access_token, refresh_token: t.refresh_token, expires_in: t.expires_in, expires_at: t.expires_at, pin: hasPin }, 200, { 'Cache-Control': 'no-store' });
}

// ───────── Command Centre PIN (4 digits) (checked here, before the callsign + cipher step) ─────────
// The PIN is stored only as an HMAC keyed by a Worker secret, in the admin's Supabase Auth app_metadata (not user-editable),
// so it cannot be guessed offline even by someone who reads that record. A correct PIN earns a 5-minute signed pass that
// the sign-in step requires for that admin. Forgotten PIN: the email sign-in link lets the admin set a new one.
const PIN_RE = /^\d{4}$/;
const OWNER_DEFAULT_PIN = '0107';   // owner's choice (Dec 2026): the owner's access code, until a different one is saved from Nyota HQ

async function hmacHex(secret: string, msg: string): Promise<string> {
  const k = await crypto.subtle.importKey('raw', new TextEncoder().encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return [...new Uint8Array(await crypto.subtle.sign('HMAC', k, new TextEncoder().encode(msg)))].map(b => b.toString(16).padStart(2, '0')).join('');
}
function sameText(a: string, b: string): boolean { if (a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; }
const pinHash = async (env: Env, userId: string, pin: string) => 'v1$' + await hmacHex(env.RATE_SALT, `cc-pin:v1:${userId}:${pin}`);
const PASS_TTL = 300;
async function makePass(env: Env, userId: string): Promise<{ pass: string; exp: number }> {
  const exp = Math.floor(Date.now() / 1000) + PASS_TTL;
  return { pass: `${userId}.${exp}.${await hmacHex(env.RATE_SALT, `cc-pass:v1:${userId}:${exp}`)}`, exp };
}
async function readPass(env: Env, pass: unknown): Promise<string | null> {
  if (typeof pass !== 'string' || pass.length > 200) return null;
  const [userId, exp, sig] = pass.split('.');
  if (!userId || !UUID_RE.test(userId) || !/^\d+$/.test(exp || '') || !sig || Number(exp) < Date.now() / 1000) return null;
  return sameText(sig, await hmacHex(env.RATE_SALT, `cc-pass:v1:${userId}:${exp}`)) ? userId : null;
}
async function authUser(env: Env, id: string): Promise<any> { return sb(env, `/auth/v1/admin/users/${id}`).then(r => r.ok ? r.json() : null).catch(() => null); }
async function adminPin(env: Env, req: Request): Promise<Response> {
  if (req.method !== 'POST') return err(405, 'Method not allowed');
  const origin = req.headers.get('Origin');
  if (origin && origin !== new URL(req.url).origin) return err(403, 'Not allowed');
  const body = await req.json().catch(() => null) as any;
  const pin = typeof body?.pin === 'string' ? body.pin : '';
  if (!PIN_RE.test(pin)) return err(400, 'Enter your access code.');
  // 5 tries per 15 minutes per network, and 30 a day in total — fails closed. Locked out? The email link still works.
  if (!(await strictLimit(env, 'adm-pin', clientIp(req), 5, 900)) || !(await strictLimit(env, 'adm-pin-all', 'all', 30, 86400))) {
    await adminAudit(env, req, 'pin_locked', false, null, {});
    return err(429, 'Too many attempts. Please wait 15 minutes, or use the email sign-in link.');
  }
  const admins = await rows<{ user_id: string; role: string }>(env, 'admin_users?select=user_id,role').catch(() => []);
  const users = (await Promise.all(admins.map(a => authUser(env, a.user_id)))).filter(Boolean);
  const roleOf = (id: string) => admins.find(a => a.user_id === id)?.role;
  const matches = async (u: any) => typeof u.app_metadata?.cc_pin === 'string' ? sameText(u.app_metadata.cc_pin, await pinHash(env, u.id, pin)) : roleOf(u.id) === 'owner' && sameText(pin, OWNER_DEFAULT_PIN);
  if (!users.some((u: any) => typeof u.app_metadata?.cc_pin === 'string' || roleOf(u.id) === 'owner')) return json({ setup: true });   // nobody has a code yet
  for (const u of users) if (await matches(u)) {
    await adminAudit(env, req, 'pin_ok', true, u.id, {});
    return json({ ...(await makePass(env, u.id)), portrait: roleOf(u.id) === 'owner' });
  }
  await adminAudit(env, req, 'pin_bad', false, null, {});
  return err(401, 'Access code not recognised.');
}
async function adminPinSet(env: Env, req: Request): Promise<Response> {
  if (req.method !== 'POST') return err(405, 'Method not allowed');
  if ((req.headers.get('Origin') || '') !== new URL(req.url).origin) return err(403, 'Not allowed');
  if (!(await rateLimit(env, 'adm-pin-set', clientIp(req), 10, 3600))) return err(429, 'Too many changes. Please wait a while.');
  const admin = await adminFromRequest(env, req, ['owner', 'admin', 'support']);
  if (!admin) return err(403, 'Please sign in again.');
  const b = await req.json().catch(() => null) as any;
  const pin = typeof b?.pin === 'string' ? b.pin : '';
  if (!PIN_RE.test(pin)) return err(422, 'Use exactly 4 digits.');
  const r = await sb(env, `/auth/v1/admin/users/${admin.id}`, { method: 'PUT', body: JSON.stringify({ app_metadata: { cc_pin: await pinHash(env, admin.id, pin) } }) });
  if (!r.ok) return err(500, 'Could not save. Please try again.');
  await adminAudit(env, req, 'pin_set', true, admin.id, {});
  return json({ ok: true });
}
async function adminPortrait(env: Env, req: Request): Promise<Response> {
  if (req.method !== 'GET') return err(405, 'Method not allowed');
  let id = await readPass(env, req.headers.get('X-CC-Pass'));
  if (!id) id = (await adminFromRequest(env, req, ['owner', 'admin', 'support']))?.id || null;
  if (!id) return err(403, 'Not allowed');
  const owner = (await rows<{ user_id: string }>(env, 'admin_users?role=eq.owner&select=user_id&limit=1').catch(() => []))[0];
  if (!owner || owner.user_id !== id) return err(404, 'Not found');
  const bytes = Uint8Array.from(atob(PORTRAIT_WEBP_B64), c => c.charCodeAt(0));
  return new Response(bytes, { headers: { 'Content-Type': 'image/webp', 'Cache-Control': 'private, no-store', 'X-Content-Type-Options': 'nosniff' } });
}

interface Invitation { id: string; template_id: string; slug: string; is_demo: boolean; published_version: number; status: string; payment_status: string; created_at?: string }
/** Renamed invitation links keep working (old slug → new slug). */
const SLUG_REDIRECTS: Record<string, string> = { 'aarav-weds-meera': 'amit-weds-janaki' };
const INV_COLS = 'id,template_id,slug,is_demo,published_version,status,payment_status,created_at';
const isLive = (inv: Invitation) => inv.payment_status !== 'unpaid';   // unpaid drafts are private to their owner
async function loadInvitationBySlug(env: Env, slug: string): Promise<Invitation | null> {
  const r = await rows<Invitation>(env, `invitations?slug=eq.${slug}&status=eq.active&select=${INV_COLS}&limit=1`);
  return r[0] || null;
}
async function loadInvitationById(env: Env, id: string): Promise<Invitation | null> {
  const r = await rows<Invitation>(env, `invitations?id=eq.${id}&select=${INV_COLS}&limit=1`);
  return r[0] || null;
}
/** Host settings for the guest side (RSVP options, memories). Never fails: missing → defaults. */
async function loadSettings(env: Env, id: string): Promise<Json> {
  try { return ((await rows<{ settings: Json }>(env, `invitations?id=eq.${id}&select=settings&limit=1`))[0]?.settings) || {}; } catch { return {}; }
}
async function loadContent(env: Env, inv: Invitation): Promise<Json | null> {
  if (!inv.published_version) return null;
  const r = await rows<{ content: Json }>(env, `invitation_versions?invitation_id=eq.${inv.id}&version=eq.${inv.published_version}&select=content&limit=1`);
  return r[0]?.content || null;
}

// ───────── owner auth ─────────
async function ownerFromRequest(env: Env, req: Request): Promise<{ inv: Invitation; tokenId: string; role?: string } | Response> {
  const auth = req.headers.get('Authorization') || '';
  const token = auth.startsWith('Bearer ') ? auth.slice(7).trim() : '';
  // Signed in through /my-invitations: the session cookie plus the invitation's slug; the role must allow editing.
  const slug = (req.headers.get('X-Nyotly-Invitation') || '').toLowerCase();
  if (!token && slug) {
    if (req.method !== 'GET' && (req.headers.get('Origin') || '') !== new URL(req.url).origin) return err(403, 'Not allowed');
    const s = await sessionFrom(env, H_, req);
    const acc = s && await access(env, H_, s, slug);
    if (!acc || !can(acc.role, 'edit')) return err(401, 'Please sign in again to edit this invitation.', { code: 'signin' });
    if (acc.inv.status !== 'active') return err(403, 'This invitation is not available for editing.');
    return { inv: acc.inv as Invitation, tokenId: `session:${s!.id}`, role: acc.role };
  }
  const deny = async () => {
    const allowed = await rateLimit(env, 'owner-fail', clientIp(req), 20, 600);
    return allowed ? err(401, 'This management link is not valid. It may have been replaced.') : err(429, 'Too many attempts. Please wait a few minutes.');
  };
  if (!TOKEN_RE.test(token)) return deny();
  const hash = await sha256Hex(token);
  const t = await rows<{ id: string; invitation_id: string }>(env, `owner_tokens?token_hash=eq.${hash}&revoked_at=is.null&select=id,invitation_id&limit=1`);
  if (!t[0]) return deny();
  const inv = await loadInvitationById(env, t[0].invitation_id);
  if (!inv || inv.status !== 'active') return err(403, 'This invitation is not available for editing.');
  return { inv, tokenId: t[0].id };
}

// helpers handed to the platform modules (platform.ts, workspace.ts, guestside.ts)
const H_: H = { sb: sb as H['sb'], rows: rows as H['rows'], all: allRows as H['all'], rpc: rpc as H['rpc'], json, err, rateLimit: rateLimit as H['rateLimit'], sha256Hex, clientIp, newToken, getTemplate, loadContent: loadContent as H['loadContent'] };

// ───────── media helpers ─────────
function sniffImage(b: Uint8Array): string | null {
  if (b.length > 3 && b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff) return 'image/jpeg';
  if (b.length > 8 && b[0] === 0x89 && b[1] === 0x50 && b[2] === 0x4e && b[3] === 0x47) return 'image/png';
  if (b.length > 12 && b[0] === 0x52 && b[1] === 0x49 && b[2] === 0x46 && b[3] === 0x46 && b[8] === 0x57 && b[9] === 0x45 && b[10] === 0x42 && b[11] === 0x50) return 'image/webp';
  return null;
}
const extOf = (mime: string) => ({ 'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp' } as Record<string, string>)[mime];

async function streamObject(env: Env, path: string, mime: string, cacheControl: string): Promise<Response> {
  const body = await getFile(env, path);
  if (!body) return err(404, 'Not found');
  return withHeaders(new Response(body, { headers: { 'Content-Type': mime, 'Cache-Control': cacheControl } }), { 'Content-Security-Policy': "default-src 'none'", 'Cross-Origin-Resource-Policy': 'same-origin' });
}

// ───────── route handlers ─────────
async function servePage(env: Env, req: Request, asset: string, extra: Record<string, string> = {}): Promise<Response> {
  const url = new URL(req.url);
  const res = await env.ASSETS.fetch(new Request(`${url.origin}/${asset}`, { headers: req.headers }));
  return withHeaders(res, { 'Cache-Control': 'no-cache', ...extra });
}

/* Let the browser fetch the opening's artwork and theme while the scripts load (faster first screen). */
function openingPreloads(templateId: string): string {
  const c = getTemplate(templateId) as any;
  if (!c) return '';
  const base = `/engine/templates/${c.id}/assets/`;
  const img = (n: string) => `<link rel="preload" as="image" href="${base}${n}-m.webp" imagesrcset="${base}${n}-m.webp 1000w, ${base}${n}.webp 2400w" imagesizes="100vw" fetchpriority="high">`;
  const o = c.opening || {};
  const imgs: string[] = o.type === 'door' ? [o.frame, o.left, o.right].filter((n: unknown) => typeof n === 'string' && /^[a-z0-9-]+$/.test(n)).map(img) : [];
  if (o.type === 'flaps' || o.type === 'gatefold') imgs.push(...(o.type === 'flaps' ? [o.base, o.top, o.bottom, o.left, o.right, o.seal] : [o.inside, o.left, o.right, o.seal]).filter((u: unknown) => typeof u === 'string' && /^\/library\/[a-z0-9\/.-]+$/.test(u)).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
  if (o.type === 'heirloom') {   // the closed keepsake card: paper, cap, wings and seal, plus the opening's own stylesheet
    const a = o.art || {};
    imgs.push(...[a.paper, a.cap, a.left, a.right, a.seal].filter((u: unknown) => typeof u === 'string' && /^\/img\/[a-z0-9\/.-]+$/.test(u)).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/heirloom.css">');
  }
  if (o.type === 'aangan') {   // the courtyard floor and the unlit diyas, the kolam's path, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.floor, o.diya].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    if (ok(o.kolam)) imgs.push(`<link rel="preload" as="fetch" href="${o.kolam}" crossorigin="anonymous">`);
    imgs.push('<link rel="preload" as="style" href="/engine/openings/aangan.css">');
  }
  if (o.type === 'kitaab') {   // a book's front cover: its cloth and label emblem, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.cloth, o.emblem].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/kitaab.css">');
  }
  if (o.type === 'festive') {   // Christmas & New Year's Eve: the scene's artwork, plus the openings' stylesheet
    if (typeof o.art === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(o.art)) imgs.push(`<link rel="preload" as="fetch" href="${o.art}" crossorigin="anonymous">`);
    imgs.push('<link rel="preload" as="style" href="/engine/openings/festive.css">');
  }
  if (o.type === 'kantha') {   // the cotton the quilt is stitched on, the medallion's stitch line, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    if (ok(o.cotton)) imgs.push(`<link rel="preload" as="image" href="${o.cotton}" fetchpriority="high">`);
    if (ok(o.motif)) imgs.push(`<link rel="preload" as="fetch" href="${o.motif}" crossorigin="anonymous">`);
    imgs.push('<link rel="preload" as="style" href="/engine/openings/kantha.css">');
  }
  if (o.type === 'pothi') {   // the palm-leaf pothi: its painted board and the leaf texture, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.board, o.leaf].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/pothi.css">');
  }
  if (o.type === 'ghanti') {   // the temple bell, plus the opening's own stylesheet (the stone wall is drawn in CSS)
    if (typeof o.bell === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(o.bell)) imgs.push(`<link rel="preload" as="image" href="${o.bell}" fetchpriority="high">`);
    imgs.push('<link rel="preload" as="style" href="/engine/openings/ghanti.css">');
  }
  if (o.type === 'vinyl') {   // the record sleeve, the record and the tonearm, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.sleeve, o.record, o.arm].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/vinyl.css">');
  }
  if (o.type === 'ubaal') {   // the pot, milk, stove and tile, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.back, o.front, o.milk, o.stove, o.tile].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/ubaal.css">');
  }
  if (o.type === 'akshar') {   // the thali, the ring and the silk, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.thali, o.ring, o.silk].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/akshar.css">');
  }
  if (o.type === 'mehndi') {   // the palm, the cone and the pattern, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.skin, o.cone].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    if (ok(o.motif)) imgs.push(`<link rel="preload" as="fetch" href="${o.motif}" crossorigin="anonymous">`);
    imgs.push('<link rel="preload" as="style" href="/engine/openings/mehndi.css">');
  }
  if (o.type === 'kalash') {   // the pot, its rim, the chowki and the cloth, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.kalash, o.lip, o.chowki, o.cloth].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/kalash.css">');
  }
  if (o.type === 'patang') {   // the kite, the rooftops and the parapet, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.kite, o.skyline, o.parapet, o.charkhi].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/patang.css">');
  }
  if (o.type === 'gath') {   // the two cloths and the knot, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.chunri, o.patka, o.knot].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/gath.css">');
  }
  if (o.type === 'khidki') {   // the sky, the tower and the street, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.sky, o.tower, o.city, o.trees].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/khidki.css">');
  }
  if (o.type === 'jhoola') {   // the courtyard, the swing and the flowers, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.wall, o.swing, o.garland].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/jhoola.css">');
  }
  if (o.type === 'deepdaan') {   // the river, the far bank, the steps and the dona, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.scene, o.bank, o.steps, o.boat].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/deepdaan.css">');
  }
  if (o.type === 'thapa') {   // the wall, the toran and the urli, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.wall, o.toran, o.urli].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/thapa.css">');
  }
  if (o.type === 'inaam') {   // the claw machine's body, glass back and capsule heap, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.front, o.back, o.pile].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/inaam.css">');
  }
  if (o.type === 'saamaan') {   // the room and the box that opens, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.room, o.front, o.lid].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/saamaan.css">');
  }
  if (o.type === 'khilona') {   // the nursery and the elephant, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.room, o.ball].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/khilona.css">');
  }
  if (o.type === 'havan') {   // the courtyard and the kund's front, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.scene, o.front].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/havan.css">');
  }
  if (o.type === 'mandap') {   // the mandap scene, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.scene].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/mandap.css">');
  }
  if (o.type === 'tasveer') {   // the backdrop and the camera, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.scene, o.body].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/tasveer.css">');
  }
  if (o.type === 'dehleez') {   // the corridor and the door, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.scene, o.door, o.toran].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/dehleez.css">');
  }
  if (o.type === 'bulbule') {   // the bathroom and the duck, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.room, o.duck].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/bulbule.css">');
  }
  if (o.type === 'tulsi') {   // the night sky, the courtyard and the plant, plus the opening's own stylesheet
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    imgs.push(...[o.skyCool, o.courtyard, o.plant].filter(ok).map((u: string) => `<link rel="preload" as="image" href="${u}" fetchpriority="high">`));
    imgs.push('<link rel="preload" as="style" href="/engine/openings/tulsi.css">');
  }
  if (o.type === 'scene') {   // design-kit designs: their picture, their cover art and the shared styles
    const ok = (u: unknown): u is string => typeof u === 'string' && /^\/engine\/templates\/[a-z0-9\/.-]+$/.test(u);
    if (ok(o.scene)) imgs.push(`<link rel="preload" as="fetch" href="${o.scene}" crossorigin="anonymous">`);
    imgs.push('<link rel="preload" as="style" href="/engine/openings/scene.css"><link rel="preload" as="style" href="/engine/kit.css"><link rel="modulepreload" href="/engine/kit.js">');
  }
  if (c.own) imgs.push('<link rel="preload" as="style" href="/engine/kit.css"><link rel="modulepreload" href="/engine/kit.js">');   // designs that direct their own opening and page
  if (o.type === 'safar') imgs.push('<link rel="preload" as="style" href="/engine/openings/safar.css">');   // the departure board is built in code; only its stylesheet
  if (c.layout === 'book') imgs.push('<link rel="preload" as="style" href="/engine/book.css">');   // book designs: the page structure
  const css = c.theme?.stylesheet ? `<link rel="preload" as="style" href="${c.theme.stylesheet}">` : '';
  // the scripts this one design needs, all at once instead of one after another
  const js = [`/engine/templates/${c.id}/config.js`, '/engine/templates/setup.js', '/engine/render.js', '/engine/fields.js', '/engine/schema.js', '/engine/library/wedding.js', '/engine/library/celebration.js', '/engine/library/details.js', '/engine/details.js', '/engine/songs.js', ...(c.own ? [`/engine/templates/${c.id}/own.js`, '/engine/openings/shell.js'] : []), ...(c.own ? [] : [((OPENINGS as any)[o.type] || OPENINGS.envelope)[0]])]
    .map(u => `<link rel="modulepreload" href="${u}">`).join('');
  const fonts = typeof c.theme?.fonts === 'string' && /^https:\/\/fonts\.googleapis\.com\/[^"<>\s]+$/.test(c.theme.fonts) ? `<link rel="preload" as="style" href="${c.theme.fonts.replace(/&/g, '&amp;')}">` : '';
  return js + css + fonts + imgs.join('');
}

/** A removed invitation (6 months after its event): a calm "this celebration has ended" page, 410 Gone. */
async function endedPage(env: Env, req: Request): Promise<Response> {
  const page = await withPartials(env, req, undefined, await servePage(env, req, '404'));
  const out = new HTMLRewriter()
    .on('title', { element(e) { e.setInnerContent('This celebration has ended · NYOTLY'); } })
    .on('meta[name="robots"]', { element(e) { e.setAttribute('content', 'noindex'); } })
    .on('main#main', { element(e) { e.setInnerContent(`<section class="page-hero"><div class="wrap"><h1>This celebration has ended</h1><p>This invitation was online until six months after the event and has now been removed, together with its guest list, replies and photos.</p><p class="cta-row"><a class="btn btn-wine" href="/invitations">See invitation designs</a> <a class="btn btn-outline" href="/">Go to the homepage</a></p><p>Hosted this celebration? Your payment receipt is still in <a href="/my-invitations">My Invitations</a>.</p></div></section>`, { html: true }); } })
    .transform(page);
  return new Response(out.body, { status: 410, headers: out.headers });
}

async function guestPage(env: Env, req: Request, slug: string, ctx?: ExecutionContext, guestToken?: string): Promise<Response> {
  if (!SLUG_RE.test(slug)) return servePage(env, req, 'invite', FRAMEABLE);
  const page = await servePage(env, req, 'invite', FRAMEABLE);
  let inv: Invitation | null = null, content: Json | null = null, known = false;
  try { inv = await loadInvitationBySlug(env, slug); known = true; if (inv) content = await loadContent(env, inv); } catch { /* page shows its own error */ }
  if (!inv) { try { if ((await rows<any>(env, `invitations?slug=eq.${slug}&status=eq.archived&select=id&limit=1`))[0]) return endedPage(env, req); } catch { /* fall through */ } }
  if (known && !inv) return new Response(page.body, { status: 404, headers: page.headers });   // the page itself says “Invitation not found”
  if (!inv || !content || !isLive(inv)) return page;
  const settings = studioSettings(await loadSettings(env, inv.id), content);
  // personal link: /i/<slug>/<token> — greets the guest by name and prefills their RSVP. A wrong or revoked token
  // simply shows the general invitation (never an error that would confirm anything about the link).
  let guest: Json | null = null, guestId: string | null = null;
  if (guestToken) {
    try { const g = await guestFromToken(env, H_, inv, guestToken); if (g) { guestId = g.id; guest = { ...(await guestPayload(env, H_, g, settings, content)), token: guestToken }; } } catch { /* fall back to the general page */ }
  }
  logRequest(env, H_, ctx, req, inv, guestId);
  content = forHost(content, new URL(req.url).searchParams.get('from')) as typeof content;   // one family's card: the other family's own functions never reach the page
  const cover = (content!.cover || {}) as Json;
  const names = [cover.partnerA, cover.partnerB].filter(x => typeof x === 'string' && x.trim()).join(' & ');
  const tcfg = getTemplate(inv.template_id) as any;
  const title = `${names} · ${tcfg?.titleSuffix || 'Wedding invitation'}`;
  const payload = JSON.stringify({ templateId: inv.template_id, made: inv.created_at ?? null, isDemo: inv.is_demo, content, slug: inv.slug, settings: publicSettings(settings), guest }).replace(/</g, '\\u003c');
  return new HTMLRewriter()
    .on('title', { element(e) { e.setInnerContent(title); } })
    .on('meta[property="og:title"]', { element(e) { e.setAttribute('content', title); } })
    .on('meta[property="og:image"]', { element(e) { const c = tcfg?.catalogue?.cover; if (typeof c === 'string' && /^\/img\/designs\/[a-z0-9-]+$/.test(c)) e.setAttribute('content', `${new URL(req.url).origin}${c}-og.jpg`); } })
    .on('meta[property="og:description"]', { element(e) { e.setAttribute('content', [`You're invited to celebrate with ${names}.`, [dayText(cover.date as string), timeText(cover.time as string), cover.city].filter(Boolean).join(' · ').replace(/(.)$/, '$1.'), 'Tap to open your invitation.'].filter(Boolean).join(' ')); } })
    .on('main#app', { element(e) { e.before(`<script type="application/json" id="inv-data">${payload}</script>`, { html: true }); } })
    .on('head', { element(e) { const h = wantsFormer(tcfg, { made: inv!.created_at, look: (content!.page as Json | undefined)?.look, isDemo: inv!.is_demo }) ? `<link rel="modulepreload" href="/engine/templates/${tcfg.id}/${formerDir(tcfg, { made: inv!.created_at })}/config.js"><link rel="preload" as="style" href="/engine/templates/${tcfg.id}/${formerDir(tcfg, { made: inv!.created_at })}/theme.css">` : openingPreloads(inv!.template_id); if (h) e.append(h, { html: true }); } })
    .transform(page);
}

async function apiPublic(env: Env, req: Request, slug: string, action: string | undefined, ctx?: ExecutionContext): Promise<Response> {
  if (!SLUG_RE.test(slug)) return err(404, 'Invitation not found');
  const inv = await loadInvitationBySlug(env, slug);
  const content = inv && await loadContent(env, inv);
  if (!inv || !content) return err(404, 'Invitation not found');
  if (!isLive(inv)) return err(403, 'This invitation has not been published yet.', { code: 'not_published' });

  if (!action && req.method === 'GET') return json({ templateId: inv.template_id, made: inv.created_at ?? null, isDemo: inv.is_demo, content: forHost(content, new URL(req.url).searchParams.get('from')) });
  const withSettings = async () => ({ ...inv, settings: studioSettings(await loadSettings(env, inv.id), content) });
  if (action === 'rsvp' && req.method === 'POST') {
    const res = await submitRsvp(env, H_, req, await withSettings(), content, ctx);
    if (res.ok && !inv.is_demo) ctx?.waitUntil(serverEvent(env, 'rsvp_submit', { design: inv.template_id }).catch(() => {}));
    return res;
  }
  if (action === 'ev' && req.method === 'POST') return beacon(env, H_, req, inv);
  if (action === 'wish' && req.method === 'POST') return postWish(env, H_, req, await withSettings());
  if (action === 'photo' && req.method === 'POST') return postPhoto(env, H_, req, await withSettings());
  if (action === 'memories' && req.method === 'GET') return memories(env, H_, await withSettings());
  return err(405, 'Method not allowed');
}

async function publicMedia(env: Env, req: Request, id: string): Promise<Response> {
  if (!UUID_RE.test(id)) return err(404, 'Not found');
  const cache = (caches as any).default as Cache;
  const hit = await cache.match(req);
  if (hit) return hit;
  const m = await rows<{ path: string; thumb_path: string | null; mime: string; invitation_id: string }>(env, `media?id=eq.${id}&deleted_at=is.null&select=path,thumb_path,mime,invitation_id&limit=1`);
  if (!m[0]) return err(404, 'Not found');
  const inv = await loadInvitationById(env, m[0].invitation_id);
  const content = inv && inv.status === 'active' ? await loadContent(env, inv) : null;
  // Only media that is part of the PUBLISHED invitation is public. Drafts/unused uploads stay private.
  if (!content || !isLive(inv!) || !JSON.stringify(content).includes(`media:${id}`)) return err(404, 'Not found');
  const thumb = new URL(req.url).searchParams.get('s') === 't' && m[0].thumb_path;
  const res = await streamObject(env, thumb ? m[0].thumb_path! : m[0].path, thumb ? 'image/webp' : m[0].mime, 'public, max-age=3600');
  if (res.ok) await cache.put(req, res.clone());
  return res;
}

// ───────── self-service creation ─────────

/** A new invitation starts from the design's settings and wording only — never the demo couple's names, dates, venues or events. */
const KEEP_TEXT = new Set(['title', 'heading', 'blessing', 'verse', 'connector', 'greeting', 'request', 'subtitle']);
function cleanStart(config: any, a: string, b: string, date: string): Json {
  const out: Json = {};
  for (const sec of config.schema.sections) {
    const demo = (config.demo?.[sec.key] || {}) as Json; const o: Json = {};
    if (sec.toggleable) o.show = sec.optional ? demo.show === true : demo.show !== false;
    for (const f of sec.fields) {
      const d = demo[f.key];
      if (f.type === 'list' || f.type === 'keys') o[f.key] = [];
      else if (['select', 'toggle', 'number'].includes(f.type)) o[f.key] = d ?? f.default ?? (f.type === 'toggle' ? false : '');
      else if (f.type === 'text' && KEEP_TEXT.has(f.key) && typeof d === 'string' && !/demo/i.test(d)) o[f.key] = d;
      else if (f.default !== undefined) o[f.key] = f.default;
    }
    out[sec.key] = o;
  }
  const cover = out.cover as Json; cover.partnerA = a; cover.partnerB = b; if (date) cover.date = date;
  if (out.closing && 'signature' in (out.closing as Json)) (out.closing as Json).signature = [a, b].filter(Boolean).join(' & ');
  return out;
}

// POST /api/create { templateId, partnerA, partnerB, date } → a private draft invitation + its owner link.
// Drafts are invisible to guests until paid (payment_status = 'unpaid').
const slugPart = (x: string) => x.normalize('NFKD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 20);
async function apiCreate(env: Env, req: Request): Promise<Response> {
  if (req.method !== 'POST') return err(405, 'Method not allowed');
  if ((Number(req.headers.get('Content-Length')) || 0) > 2048) return err(413, 'Too much data.');
  if (!(await rateLimit(env, 'create-ip', clientIp(req), 6, 3600))) return err(429, 'You have created several invitations recently. Please try again in an hour.');
  if (!(await rateLimit(env, 'create-all', 'global', 2000, 3600))) return err(429, 'We are very busy right now. Please try again shortly.');
  let b: any; try { b = await req.json(); } catch { return err(400, 'Invalid data.'); }
  const config = getTemplate(String(b.templateId || '')) as any;
  if (!config) return err(404, 'Design not found.');
  const ok = await rpc<boolean>(env, 'template_is_purchasable', { p_template_id: config.id });
  if (!ok.ok || ok.data !== true) return err(403, 'This design is not available yet.');
  const clean = (v: unknown, max: number) => String(v ?? '').replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, max);
  const a = clean(b.partnerA, 30), c2 = clean(b.partnerB, 30), date = clean(b.date, 10);
  const single = !!config.singleName;   // birthday star / host family: one name, the second is optional
  if (!a || (!single && !c2)) return err(422, single ? 'Please enter a name.' : 'Please enter both names.');
  if (date && !/^\d{4}-\d{2}-\d{2}$/.test(date)) return err(422, 'Please choose a valid date.');
  if (date && Date.parse(`${date}T23:59:59+05:30`) < Date.now() - 864e5) return err(422, 'This date has already passed. Please check the year.');
  const content = cleanStart(config, a, c2, date);
  const { value } = validateContent(config.schema, content) as unknown as { value: Json; errors: unknown[] };   // incomplete until the guided builder is finished
  const joiner = config.occasion === 'wedding' ? 'weds' : 'and';
  const base = (c2 ? [slugPart(a), joiner, slugPart(c2)] : [slugPart(a), config.slugWord || 'celebrates']).filter(Boolean).join('-').replace(/^-+|-+$/g, '') || 'invitation';
  let inv: any = null;
  for (let i = 0; i < 4 && !inv; i++) {
    const slug = `${base}-${[...crypto.getRandomValues(new Uint8Array(3))].map(x => (x % 36).toString(36)).join('')}`.slice(0, 60);
    const r = await sb(env, '/rest/v1/invitations', { method: 'POST', body: JSON.stringify({ template_id: config.id, slug, is_demo: false, payment_status: 'unpaid' }) }, 'return=representation');
    if (r.ok) inv = ((await r.json()) as any[])[0]; else if (r.status !== 409) return err(500, 'Could not create the invitation. Please try again.');
  }
  if (!inv) return err(500, 'Could not create the invitation. Please try again.');
  const pub = await rpc(env, 'publish_invitation_version', { p_invitation_id: inv.id, p_content: value, p_base_version: 0 });
  if (!pub.ok) return err(500, 'Could not create the invitation. Please try again.');
  const token = newToken();
  const t = await sb(env, '/rest/v1/owner_tokens', { method: 'POST', body: JSON.stringify({ invitation_id: inv.id, token_hash: await sha256Hex(token) }) });
  if (!t.ok) return err(500, 'Could not create the invitation. Please try again.');
  const origin = new URL(req.url).origin;
  return json({ slug: inv.slug, ownerUrl: `${origin}/${config.studio ? 'studio' : 'manage'}#t=${token}`, guestUrl: `${origin}/i/${inv.slug}`, name: [a, c2].filter(Boolean).join(" & "), design: config.name }, 201);
}

async function apiManage(env: Env, req: Request, sub: string[]): Promise<Response> {
  const auth = await ownerFromRequest(env, req);
  if (auth instanceof Response) return auth;
  const { inv } = auth;
  const config = getTemplate(inv.template_id) as any;
  if (!config) return err(500, 'Template missing');
  const origin = new URL(req.url).origin;
  const [what, id] = sub;

  // GET /api/manage → everything the editor needs
  if (!what && req.method === 'GET') {
    const content = await loadContent(env, inv);
    const media = await rows(env, `media?invitation_id=eq.${inv.id}&deleted_at=is.null&select=id,width,height,bytes,created_at&order=created_at.desc&limit=${MAX_MEDIA_PER_INVITATION}`);
    const dr = (await rows<any>(env, `invitations?id=eq.${inv.id}&select=draft,draft_rev,draft_saved_at&limit=1`))[0] || {};
    const q = await quote(env as any, inv, config), price = q.price || null, bought = config.studio && inv.payment_status !== 'unpaid' ? await paidPlan(env as any, inv.id) : null, special = price ? offerPrice(inv.template_id, price) : null;
    return json({ slug: inv.slug, templateId: inv.template_id, occasion: config.occasion, made: inv.created_at ?? null, version: inv.published_version, isDemo: inv.is_demo, paymentStatus: inv.payment_status, price, ...(config.studio ? { flatPrice: q.plan ? null : price, paidPlan: bought } : {}), memberOffer: special ? { price: special, percent: MJ.percent } : null, payments: paymentsOn(env) ? payMode(env) : null, guestUrl: `${origin}/i/${inv.slug}`, content, media,
      draft: dr.draft ?? null, draftRev: dr.draft_rev ?? 0, draftSavedAt: dr.draft_saved_at ?? null });
  }

  // PUT /api/manage/draft → private auto-saved draft (incomplete content allowed; guests never see it)
  if (what === 'draft' && req.method === 'PUT') {
    if ((Number(req.headers.get('Content-Length')) || 0) > 150_000) return err(413, 'Too much content.');
    if (!(await rateLimit(env, 'draft', inv.id, 900, 3600))) return err(429, 'Saving too often. Please wait a moment.');
    let b: any;
    try { b = await req.json(); } catch { return err(400, 'Invalid data.'); }
    if (!Number.isInteger(b?.baseRev)) return err(400, 'Invalid data.');
    const { value, imageRefs } = validateContent(config.schema, b.content);   // sanitised; missing required fields are fine in a draft
    const mediaIds = imageRefs.filter((r: string) => r.startsWith('media:')).map((r: string) => r.slice(6));
    if (mediaIds.length) {
      const owned = await rows<{ id: string }>(env, `media?invitation_id=eq.${inv.id}&deleted_at=is.null&id=in.(${mediaIds.join(',')})&select=id`);
      if (owned.length !== new Set(mediaIds).size) return err(422, 'One of the photos is no longer available. Please re-upload it.');
    }
    const res = await rpc<number>(env, 'save_invitation_draft', { p_invitation_id: inv.id, p_content: value, p_base_rev: b.baseRev });
    if (!res.ok) return res.error?.includes('draft_conflict')
      ? err(409, 'This invitation was changed on another device. Reload to continue with the latest version.')
      : err(500, 'Could not save. Please try again.');
    return json({ ok: true, rev: res.data, savedAt: new Date().toISOString() });
  }

  // /api/manage/history → earlier versions of a from-scratch design (private, newest 20)
  if (what === 'history' && config.studio) {
    if (req.method === 'GET' && !id) return json({ items: (await rows<any>(env, `draft_snapshots?invitation_id=eq.${inv.id}&select=id,label,created_at&order=created_at.desc&limit=20`)).map(x => ({ id: x.id, label: x.label, at: x.created_at })) });
    if (req.method === 'GET' && id && UUID_RE.test(id)) {
      const s = (await rows<any>(env, `draft_snapshots?id=eq.${id}&invitation_id=eq.${inv.id}&select=content&limit=1`))[0];
      return s ? json({ content: validateContent(config.schema, s.content).value }) : err(404, 'Not found');
    }
    if (req.method === 'POST' && !id) {
      if (!(await rateLimit(env, 'history', inv.id, 60, 3600))) return err(429, 'Please wait a moment.');
      let b: any; try { b = await req.json(); } catch { b = {}; }
      const dr = (await rows<any>(env, `invitations?id=eq.${inv.id}&select=draft&limit=1`))[0], content = dr?.draft ?? await loadContent(env, inv);
      const r = await rpc<string>(env, 'keep_draft_snapshot', { p_invitation_id: inv.id, p_content: content, p_label: String(b?.label || '').replace(/[^\w ,.]/g, '').slice(0, 60) });
      return r.ok ? json({ ok: true }) : err(500, 'This version could not be kept.');
    }
    return err(405, 'Method not allowed');
  }

  // PUT /api/manage/content → validate, then publish a new version
  if (what === 'content' && req.method === 'PUT') {
    if ((Number(req.headers.get('Content-Length')) || 0) > 150_000) return err(413, 'Too much content.');
    let b: any;
    try { b = await req.json(); } catch { return err(400, 'Invalid data.'); }
    if (!Number.isInteger(b?.baseVersion)) return err(400, 'Invalid data.');
    const { value, errors, imageRefs } = validateContent(config.schema, b.content);
    if (errors.length) return err(422, 'Please fix the highlighted fields.', { errors });
    const mediaIds = imageRefs.filter((r: string) => r.startsWith('media:')).map((r: string) => r.slice(6));
    for (const r of imageRefs) if (r.startsWith('asset:') && !config.assets[r.slice(6)]) return err(422, 'An image is not available.');
    if (mediaIds.length) {
      const owned = await rows<{ id: string }>(env, `media?invitation_id=eq.${inv.id}&deleted_at=is.null&id=in.(${mediaIds.join(',')})&select=id`);
      if (owned.length !== new Set(mediaIds).size) return err(422, 'One of the photos is no longer available. Please re-upload it.');
    }
    if (config.studio && inv.payment_status !== 'unpaid') {   // a paid Studio invitation keeps to the level that was bought
      const need = planOf(value), have = await paidPlan(env as any, inv.id);
      if (need > have) return err(402, `This version uses “${PLANS[need]!.name}”. Pay ₹${upgradeCost(have, need)} more to add it, or take those photos off.`, { code: 'upgrade', plan: need });
    }
    const res = await rpc<number>(env, 'publish_invitation_version', { p_invitation_id: inv.id, p_content: value, p_base_version: b.baseVersion });
    if (!res.ok) return res.error?.includes('version_conflict')
      ? err(409, 'This invitation was saved from another device. Reload to get the latest version before saving.')
      : err(500, 'Could not save. Please try again.');
    let draftRev: number | null = null;
    if (Number.isInteger(b.draftRev)) { const c = await rpc<number>(env, 'clear_invitation_draft', { p_invitation_id: inv.id, p_rev: b.draftRev }); draftRev = c.ok ? (c.data ?? null) : null; }
    return json({ ok: true, version: res.data, content: value, draftRev });
  }

  // media
  if (what === 'media') {
    if (req.method === 'GET' && id && UUID_RE.test(id)) {
      const m = await rows<{ path: string; thumb_path: string | null; mime: string }>(env, `media?id=eq.${id}&invitation_id=eq.${inv.id}&deleted_at=is.null&select=path,thumb_path,mime&limit=1`);
      if (!m[0]) return err(404, 'Not found');
      const thumb = new URL(req.url).searchParams.get('s') === 't' && m[0].thumb_path;
      return streamObject(env, thumb ? m[0].thumb_path! : m[0].path, thumb ? 'image/webp' : m[0].mime, 'private, no-store');
    }
    if (req.method === 'POST' && !id) {
      if (!(await rateLimit(env, 'upload', inv.id, 60, 3600))) return err(429, 'Too many uploads. Please try again in an hour.');
      const count = await rows(env, `media?invitation_id=eq.${inv.id}&deleted_at=is.null&select=id`);
      if (count.length >= MAX_MEDIA_PER_INVITATION) return err(422, `You can keep up to ${MAX_MEDIA_PER_INVITATION} photos. Remove one first.`);
      if ((Number(req.headers.get('Content-Length')) || 0) > MAX_UPLOAD + MAX_THUMB + 20_000) return err(413, 'Photo is too large (8 MB max).');
      let form: FormData;
      try { form = await req.formData(); } catch { return err(400, 'Invalid upload.'); }
      const file = form.get('file'), thumbF = form.get('thumb');
      if (!(file instanceof File)) return err(400, 'No photo received.');
      if (file.size > MAX_UPLOAD) return err(413, 'Photo is too large (8 MB max).');
      const bytes = new Uint8Array(await file.arrayBuffer());
      const mime = sniffImage(bytes);
      if (!mime) return err(415, 'Please upload a JPG, PNG or WebP photo.');
      let thumbBytes: Uint8Array | null = null;
      if (thumbF instanceof File) {
        if (thumbF.size > MAX_THUMB) return err(413, 'Preview image too large.');
        thumbBytes = new Uint8Array(await thumbF.arrayBuffer());
        if (sniffImage(thumbBytes) !== 'image/webp') thumbBytes = null;
      }
      if (!(await roomForPhotos(env, bytes.length + (thumbBytes?.length || 0)))) return err(507, FULL);
      const w = Number(form.get('width')), h = Number(form.get('height'));
      const mediaId = crypto.randomUUID();
      const path = `${inv.id}/${mediaId}.${extOf(mime)}`;
      const thumbPath = thumbBytes ? `${inv.id}/${mediaId}-800.webp` : null;
      if (!(await putFile(env, path, bytes, mime))) return err(500, 'Upload failed. Please try again.');
      if (thumbBytes && thumbPath) await putFile(env, thumbPath, thumbBytes, 'image/webp');
      const ins = await sb(env, '/rest/v1/media', { method: 'POST', body: JSON.stringify({
        id: mediaId, invitation_id: inv.id, path, thumb_path: thumbPath, mime, bytes: bytes.length,
        width: Number.isInteger(w) && w > 0 && w <= 10000 ? w : null, height: Number.isInteger(h) && h > 0 && h <= 10000 ? h : null }) }, 'return=minimal');
      if (!ins.ok) return err(500, 'Upload failed. Please try again.');
      return json({ ok: true, id: mediaId, ref: `media:${mediaId}` }, 201);
    }
    if (req.method === 'DELETE' && id && UUID_RE.test(id)) {
      const content = await loadContent(env, inv);
      if (content && JSON.stringify(content).includes(`media:${id}`)) return err(409, 'This photo is in your published invitation. Remove it from the invitation and save first.');
      const m = await rows<{ path: string; thumb_path: string | null }>(env, `media?id=eq.${id}&invitation_id=eq.${inv.id}&deleted_at=is.null&select=path,thumb_path&limit=1`);
      if (!m[0]) return err(404, 'Not found');
      await sb(env, `/rest/v1/media?id=eq.${id}&invitation_id=eq.${inv.id}`, { method: 'PATCH', body: JSON.stringify({ deleted_at: new Date().toISOString() }) }, 'return=minimal');
      await deleteFiles(env, [m[0].path, m[0].thumb_path || '']);
      return json({ ok: true });
    }
  }

  // GET /api/manage/rsvps
  if (what === 'rsvps' && req.method === 'GET') {
    const list = await allRows<any>(env, `rsvps?invitation_id=eq.${inv.id}&select=guest_name,attending,guest_count,message,details,created_at&order=created_at.desc`, 5000);
    const attending = list.filter(r => r.attending);
    return json({ total: list.length, attending: attending.length, declined: list.length - attending.length, headcount: attending.reduce((s, r) => s + r.guest_count, 0), responses: list });
  }

  // POST /api/manage/checkout → Razorpay order · POST /api/manage/checkout/verify → server-side verification
  const limiter = (scope: string, key: string, limit: number, win: number) => strictLimit(env, scope, key, limit, win);
  if (what === 'checkout' && req.method === 'POST' && !id) return createCheckout(env, inv, config, req, clientIp(req), limiter);
  if (what === 'checkout' && id === 'offer' && req.method === 'POST') return memberOffer(env, req, inv, config, clientIp(req), limiter);
  if (what === 'checkout' && id === 'verify' && req.method === 'POST') return verifyCheckout(env, req, inv, paidEvent(env));

  // POST /api/manage/rotate → replace the owner link
  if (what === 'rotate' && req.method === 'POST') {
    // From the private link itself, or by the owner signed in with mobile number + Order ID (e.g. the link was forwarded by mistake).
    if (auth.tokenId.startsWith('session:') && auth.role !== 'owner') return err(403, 'Only the invitation’s owner can replace the private link.');
    const token = newToken();
    const res = await rpc(env, 'rotate_owner_token', { p_invitation_id: inv.id, p_new_hash: await sha256Hex(token) });
    if (!res.ok) return err(500, 'Could not create a new link. Please try again.');
    return json({ ok: true, manageUrl: `${origin}/${config.studio ? 'studio' : 'manage'}#t=${token}` });
  }

  return err(404, 'Not found');
}

/** After a verified payment is recorded (once): a server-side analytics event. Never personal data. */
const paidEvent = (env: Env) => async (o: { template_id: string; amount_paise: number; mode: string }) => {
  if (o.mode !== 'live') return;   // practice payments never count as sales
  await serverEvent(env, 'payment_success', { design: o.template_id, data: { amount: o.amount_paise / 100, mode: o.mode } });
};

// ───────── shared site chrome ─────────
const PARTIALS: Record<string, string> = { 'site-header': 'header', 'site-footer': 'footer', 'site-bottom-nav': 'bottomnav' };
const partialCache = new Map<string, string>();
async function partial(env: Env, origin: string, name: string): Promise<string> {
  if (partialCache.has(name)) return partialCache.get(name)!;
  const r = await env.ASSETS.fetch(new Request(`${origin}/partials/${name}`));
  const html = r.ok ? await r.text() : '';
  if (r.ok) partialCache.set(name, html);
  return html;
}
async function withPartials(env: Env, req: Request, ctx: ExecutionContext | undefined, res: Response): Promise<Response> {
  if (!(res.headers.get('Content-Type') || '').includes('text/html')) return res;
  // Central product switch: anything marked data-product="<id>" is removed unless that product is active.
  let active: Set<string> | null = null, data = '';
  if (env.SUPABASE_SECRET_KEY) {
    try { const c = await getCatalogue(env, ctx, /^\/(build|manage)\b/.test(new URL(req.url).pathname)); active = new Set(c.products.filter(p => p.status === 'active').map(p => p.id)); data = JSON.stringify(siteData(c)).replace(/</g, '\\u003c'); } catch { /* fall back below */ }
  }
  if (!active) active = new Set(['interactive-website']); // safe default: only the launch product
  const origin = new URL(req.url).origin;
  const html = Object.fromEntries(await Promise.all(Object.entries(PARTIALS).map(async ([tag, file]) => [tag, await partial(env, origin, file)])));
  let rw = new HTMLRewriter();
  for (const tag of Object.keys(PARTIALS)) rw = rw.on(tag, { element(e) { e.replace(html[tag], { html: true }); } });
  rw = rw.on('[data-product]', { element(e) { const p = e.getAttribute('data-product') || ''; if (!active!.has(p)) e.remove(); } });
  if (data) rw = rw.on('head', { element(e) { e.append(`<script type="application/json" id="nyotly-site-data">${data}</script>`, { html: true }); } });
  const verify = [env.GOOGLE_SITE_VERIFICATION && `<meta name="google-site-verification" content="${escAttr(env.GOOGLE_SITE_VERIFICATION)}">`, env.BING_SITE_VERIFICATION && `<meta name="msvalidate.01" content="${escAttr(env.BING_SITE_VERIFICATION)}">`].filter(Boolean).join('');
  if (verify && new URL(req.url).pathname === '/') rw = rw.on('head', { element(e) { e.append(verify, { html: true }); } });
  return rw.transform(res);
}

const escAttr = (s: string) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
/* ───────── server-rendered SEO pages ───────── */
function metaRewriter(m: { title: string; description: string; canonical: string; image?: string }) {
  return new HTMLRewriter()
    .on('title', { element(e) { e.setInnerContent(m.title); } })
    .on('meta[name="description"]', { element(e) { e.setAttribute('content', m.description); } })
    .on('meta[property="og:title"]', { element(e) { e.setAttribute('content', m.title); } })
    .on('meta[property="og:description"]', { element(e) { e.setAttribute('content', m.description); } })
    .on('meta[property="og:url"]', { element(e) { e.setAttribute('content', m.canonical); } })
    .on('meta[property="og:image"]', { element(e) { if (m.image) e.setAttribute('content', m.image); } })
    .on('link[rel="canonical"]', { element(e) { e.setAttribute('href', m.canonical); } })
    .on('head', { element(e) { e.append(`<link rel="canonical" href="${escAttr(m.canonical)}" data-ssr>`, { html: true }); } });
}
/** Removes a duplicate canonical when the static page already had one (we append ours, then drop the extra). */
const dedupeCanonical = (res: Response) => { let seen = false; return new HTMLRewriter().on('link[rel="canonical"]', { element(e) { if (seen) e.remove(); seen = true; } }).transform(res); };

async function designPage(env: Env, req: Request, ctx: ExecutionContext, id: string): Promise<Response> {
  const d = env.SUPABASE_SECRET_KEY ? liveDesigns(await getCatalogue(env, ctx)).find(x => x.id === id) : null;
  const page = await withPartials(env, req, ctx, await servePage(env, req, 'design'));
  if (!d) { const nf = await withPartials(env, req, ctx, await servePage(env, req, '404')); return new Response(nf.body, { status: 404, headers: nf.headers }); }
  const cat = await getCatalogue(env, ctx), all = liveDesigns(cat), same = all.filter(x => x.category === d.category), at = same.findIndex(x => x.id === d.id);
  const more = [...same.slice(at + 1), ...same.slice(0, at)].slice(0, 4);   // the next ones round, so every design is linked from others
  const names = new Map(cat.occasions.map(o => [o.slug, o.name])), suits = (cat.templateOccasions[d.id] || []).map(o => names.get(o)).filter((x): x is string => !!x);
  const m = designMeta(d);
  const out = dedupeCanonical(metaRewriter(m)
    .on('section#detail', { element(e) { e.setInnerContent(designHTML(d, more, suits, insideHTML(d, getTemplate(d.id))), { html: true }); } })
    .on('nav.crumbs', { element(e) { e.append(`<span aria-hidden="true">/</span><a href="${['christmas', 'new-years-eve'].includes(d.category) ? '' : '/occasions'}/${esc(d.category)}">${esc(d.occasionLabel)}</a><span aria-hidden="true">/</span><span aria-current="page">${esc(d.name)}</span>`, { html: true }); } })
    .on('head', { element(e) { e.append(designLD(d) + `<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="${escAttr(d.name + ' invitation design')}">`, { html: true }); } })
    .transform(page));
  const r = new Response(out.body, out); r.headers.set('Cache-Control', 'public, max-age=60'); return r;
}

/* /guides and /guides/<slug> — approved articles (src/guides.ts), server-rendered for search and AI tools */
async function guidesPage(env: Env, req: Request, slug: string | null, ctx: ExecutionContext): Promise<Response> {
  const g = slug ? guideBySlug(slug) : null;
  if (slug && !g) { const nf = await withPartials(env, req, ctx, await servePage(env, req, '404')); return new Response(nf.body, { status: 404, headers: nf.headers }); }
  // guides replaced by a published Journal article link straight to the article (no redirect hop)
  const gone = await getJournal(env, ctx).then(supersededGuides).catch(() => new Map<string, string>());
  const page = await withPartials(env, req, ctx, await servePage(env, req, 'guide'));
  const m = g ? { title: g.title, description: g.description, canonical: guideUrl(g), image: `${SITE}/img/about/about-og.jpg` }
    : { title: 'Event Planning Guides: Programmes, Checklists, Wording · NYOTLY', description: 'Plan a school annual day, farewell, office function, sangeet, garba night or birthday: running orders, checklists, ideas and invitation wording for Indian events.', canonical: `${SITE}/guides`, image: `${SITE}/img/about/about-og.jpg` };
  const crumbs: [string, string][] = g ? [['Home', '/'], ['Guides', '/guides'], [g.h1, `/guides/${g.slug}`]] : [['Home', '/'], ['Guides', '/guides']];
  const data = g ? graph(guideLD(g), breadcrumbs(crumbs))
    : graph({ '@type': 'CollectionPage', '@id': `${SITE}/guides#page`, name: m.title, description: m.description, url: m.canonical, inLanguage: 'en-IN', isPartOf: { '@id': `${SITE}/#website` },
        hasPart: GUIDES.filter(x => !gone.has(`/guides/${x.slug}`)).map(x => ({ '@type': 'Article', '@id': `${guideUrl(x)}#article`, headline: x.h1, url: guideUrl(x) })) }, breadcrumbs(crumbs));
  const cat = env.SUPABASE_SECRET_KEY && g?.occ?.length ? await getCatalogue(env, ctx) : null, live = cat ? liveDesigns(cat) : [];
  const fits = (g?.occ || []).map(o => cat ? designsOf(cat, live, o) : []);   // one from each occasion first, then more of them
  const picks = [...new Map([...fits.map(f => f[0]), ...fits.flat()].filter(Boolean).map(d => [d.id, d])).values()].slice(0, 4);
  let html = g ? guideHTML(g, picks, gone) : guidesIndexHTML(gone);
  for (const [from, to] of gone) html = html.split(`href="${from}"`).join(`href="${to}"`);
  const out = dedupeCanonical(metaRewriter(m)
    .on('#guide', { element(e) { e.setInnerContent(html, { html: true }); } })
    .on('head', { element(e) { e.append(data, { html: true }); } })
    .transform(page));
  const r = new Response(out.body, out); r.headers.set('Cache-Control', 'public, max-age=300'); return r;
}

/* /create-your-own-invitation and /online-rsvp (src/landing.ts), on the guides page shell */
async function landingPage(env: Env, req: Request, ctx: ExecutionContext, path: string): Promise<Response> {
  const l = LANDINGS.find(x => x.path === path)!, page = await withPartials(env, req, ctx, await servePage(env, req, 'guide'));
  const out = dedupeCanonical(metaRewriter({ title: l.title, description: l.description, canonical: `${SITE}/${l.path}`, image: `${SITE}/img/landing/og-${l.path}.jpg` })
    .on('#guide', { element(e) { e.setInnerContent(landingHTML(l), { html: true }); } })
    .on('head', { element(e) { e.append(landingLD(l), { html: true }); } })
    .transform(page));
  const r = new Response(out.body, out); r.headers.set('Cache-Control', 'public, max-age=300'); return r;
}

/* /blog — the NYOTLY Journal (src/journal.ts). Published articles only; server-rendered for people, search engines and AI tools. */
async function journalPage(env: Env, req: Request, ctx: ExecutionContext, lang: string, rest: string[]): Promise<Response> {
  const url = new URL(req.url);
  const j = await getJournal(env, ctx);
  const moved = j.redirects[url.pathname]; if (moved) return Response.redirect(`${url.origin}${moved}`, 301);
  if (lang === 'en' && rest.length === 1 && rest[0] === 'feed.xml') return new Response(feedXml(j), { headers: { 'Content-Type': 'application/rss+xml; charset=utf-8', 'Cache-Control': 'public, max-age=600' } });
  let out: PageOut | null = null;
  if (lang === 'en' && !rest.length) out = blogHome(j);
  else if (lang === 'en' && rest[0] === 'category' && rest[1] && rest.length === 2) {
    const pg = url.searchParams.get('page'); const n = pg ? Number(pg) : 1;
    if (pg && (!Number.isInteger(n) || n < 2)) { url.searchParams.delete('page'); return Response.redirect(url.toString(), 301); }
    out = categoryPage(j, rest[1].toLowerCase(), n);
  }
  else if (lang === 'en' && rest[0] === 'author' && rest[1] && rest.length === 2) out = authorPage(j, rest[1].toLowerCase());
  else if (rest.length === 1) {
    const p = j.posts.find(x => x.lang === lang && x.slug === rest[0].toLowerCase());
    if (p) out = articlePage(j, p, env.SUPABASE_SECRET_KEY ? liveDesigns(await getCatalogue(env, ctx)) : []);
  }
  if (!out) { const nf = await withPartials(env, req, ctx, await servePage(env, req, '404')); return new Response(nf.body, { status: 404, headers: nf.headers }); }
  const o = out;
  const page = await withPartials(env, req, ctx, await servePage(env, req, 'journal'));
  const res = dedupeCanonical(metaRewriter(o)
    .on('#journal', { element(e) { e.setInnerContent(o.html, { html: true }); } })
    .on('meta[property="og:type"]', { element(e) { if (o.head?.includes('og:type')) e.remove(); } })
    .on('head', { element(e) { e.append(o.ld + (o.head || '') + (o.robots ? `<meta name="robots" content="${escAttr(o.robots)}">` : ''), { html: true }); } })
    .transform(page));
  const r = new Response(res.body, res); r.headers.set('Cache-Control', 'public, max-age=300');
  if (lang !== 'en') r.headers.set('Content-Language', lang);
  return r;
}

async function invitationsPage(env: Env, req: Request, ctx: ExecutionContext): Promise<Response> {
  const ds = liveDesigns(await getCatalogue(env, ctx));
  const page = await withPartials(env, req, ctx, await env.ASSETS.fetch(new Request(new URL('/invitations', req.url).toString(), { headers: req.headers })));
  const m = { title: `${ds.length} Digital Invitation Designs for Indian Celebrations · NYOTLY`, description: `${ds.length} interactive invitation designs: weddings, festivals, pujas, birthdays, school, office and community events. Preview any design free; from ₹299.`, canonical: `${SITE}/invitations` };
  const out = dedupeCanonical(metaRewriter(m)
    .on('#grid', { element(e) { e.setInnerContent(ds.slice(0, 24).map((d, i) => cardHTML(d, i)).join(''), { html: true }); } })
    .on('#count', { element(e) { e.setInnerContent(`${ds.length} live designs`); } })
    .on('head', { element(e) { e.append(graph(ORG, breadcrumbs([['Home', '/'], ['Invitations', '/invitations']]), { '@type': 'ItemList', name: 'NYOTLY invitation designs', numberOfItems: ds.length, itemListElement: ds.slice(0, 60).map((d, i) => ({ '@type': 'ListItem', position: i + 1, url: d.url, name: d.name })) }), { html: true }); } })
    .transform(page));
  const r = new Response(out.body, out); r.headers.set('Cache-Control', 'public, max-age=60'); return r;
}

async function occasionsPage(env: Env, req: Request, ctx: ExecutionContext, parts: string[]): Promise<Response> {
  // seasonal occasions have their own festive landing pages (designs, countdown, games): send the bare category there
  const FEST: Record<string, string> = { christmas: '/christmas', 'new-years-eve': '/new-years-eve' };
  if (parts.length === 1 && FEST[parts[0].toLowerCase()]) return Response.redirect(new URL(FEST[parts[0].toLowerCase()], req.url).toString(), 301);
  const cat = await getCatalogue(env, ctx);
  const route = resolve(cat, parts.map(p => p.toLowerCase()));
  const meta = seo(cat, route);
  if (route.kind === 'index') Object.assign(meta, { title: 'Digital Invitations for Every Indian Occasion · NYOTLY', description: 'Online invitations for weddings, festivals, pujas, birthdays, school, office and community events. Pick your occasion and preview any design free.' });
  const page = await withPartials(env, req, ctx, await servePage(env, req, 'occasions'));
  const payload = JSON.stringify({ ...cat, ranks: undefined, templates: undefined, products: undefined, occasions: cat.occasions.map(o => ({ ...o, description: route.kind === 'occasion' && route.occ.slug === o.slug ? o.description : undefined })) }).replace(/</g, '\\u003c');
  const heroLine = route.kind === 'index' ? 'Find the perfect invitation for every special moment — from Indian traditions to celebrations around the world.' : route.kind === 'category' ? route.cat.description
    : route.kind === 'occasion' ? route.occ.description || `Create a beautiful digital ${route.occ.name} invitation — personalise it, share one link and collect RSVPs.`
    : route.kind === 'tradition' ? route.trad.description || `Digital invitations for ${route.trad.name} weddings — every function, beautifully presented.` : '';
  const out = new HTMLRewriter()
    .on('title', { element(e) { e.setInnerContent(meta.title); } })
    .on('meta[name="description"]', { element(e) { e.setAttribute('content', meta.description); } })
    .on('meta[property="og:title"]', { element(e) { e.setAttribute('content', meta.title); } })
    .on('meta[property="og:description"]', { element(e) { e.setAttribute('content', meta.description); } })
    .on('link[rel="canonical"]', { element(e) { e.setAttribute('href', meta.canonical); } })
    .on('meta[property="og:url"]', { element(e) { e.setAttribute('content', meta.canonical); } })
    .on('h1#occ-h1', { element(e) { e.setInnerContent(meta.h1); } })
    .on('p#occ-sub', { element(e) { if (heroLine) e.setInnerContent(heroLine); } })   // the same words the page script writes, so nothing moves
    .on('main#main', { element(e) { e.before(`<script type="application/json" id="catalogue-data">${payload}</script>`, { html: true }); } })
    .transform(page);
  // Landing content only where there is something real to show: a top category with live designs.
  const ds = liveDesigns(cat);
  const top = route.kind === 'category' && !(route as any).cat.parent ? (route as any).cat.slug as string : null;
  const mine = !top ? [] : OCCASION_CONTENT[top] ? ds.filter(d => d.category === top) : designsIn(cat, ds, top);
  const content = top && mine.length ? OCCASION_CONTENT[top] : null;
  // every other category, and every occasion with a live design: words from the database, page made on the server
  const text = content || route.kind === 'missing' || route.kind === 'index' || route.kind === 'tradition' ? null
    : route.kind === 'occasion' ? (route.occ.text && designsOf(cat, ds, route.occ.slug).length ? await pageText(env, ctx, 'occasions', route.occ.slug) : null)
    : top && mine.length && route.cat.text ? await pageText(env, ctx, 'occasion_categories', top) : null;
  const made = !text ? null : route.kind === 'occasion' ? occasionPage(cat, route.cat, route.occ, ds, text) : route.kind === 'category' ? categoryHub(cat, route.cat, ds, text) : null;
  const indexable = route.kind === 'index' || !!content || !!made;
  let rw = new HTMLRewriter();
  if (route.kind === 'index') {   // the hub must link to every occasion page without JavaScript
    const cards = cat.categories.filter(c => !c.parent && designsIn(cat, ds, c.slug).length).sort((a, b) => a.sort - b.sort).map(c => { const l = OCCASION_CONTENT[c.slug] ? ds.filter(d => d.category === c.slug) : designsIn(cat, ds, c.slug);
      return `<li><a href="${FEST[c.slug] || `/occasions/${esc(c.slug)}`}"><b>${esc(OCCASION_CONTENT[c.slug]?.h1 || `${c.name} Invitations`)}</b></a><span>${l.length} designs from ₹${Math.min(...l.map(d => d.price))}: ${esc(l.slice(0, 4).map(d => d.name).join(', '))}</span></li>`; }).join('');
    rw = rw.on('section#occ-app', { element(e) { e.setInnerContent(`<ul class="occ-hub">${cards}</ul>`, { html: true });
      e.after(coverageHTML(cat, ds) + `<section class="wrap occ-seo prose"><h2>One link for any celebration</h2><p>NYOTLY makes interactive digital invitations: small websites that open like a real card, show the date, programme and venue, and collect RSVPs. Choose the occasion, preview a design free, add your names and share one link on WhatsApp. You pay once per event: ₹1999 for corporate events and big school functions, concerts and launches; ₹999 for a wedding; ₹499 for most other occasions; ₹299 for small events and regional festivals.</p></section>`, { html: true }); } })
      .on('head', { element(e) { e.append(graph(ORG, breadcrumbs([['Home', '/'], ['Occasions', '/occasions']])), { html: true }); } });
  }
  if (made && text) {
    const pad = text.seo_title.replace(/ · NYOTLY$/, ' · Digital & Interactive · NYOTLY'), st = text.seo_title.length < 45 && pad.length <= 64 ? pad : text.seo_title;   // search engines want titles long enough to describe the page
    const d = text.seo_description || meta.description, img = (made as any).image || `${SITE}/img/og/${mine[0]?.id}.jpg`;
    rw = rw.on('title', { element(e) { e.setInnerContent(st); } })
      .on('meta[name="description"],meta[property="og:description"]', { element(e) { e.setAttribute('content', d); } })
      .on('meta[property="og:title"]', { element(e) { e.setAttribute('content', st); } })
      .on('meta[property="og:image"]', { element(e) { e.setAttribute('content', img); } })
      .on('h1#occ-h1', { element(e) { e.setInnerContent(text.h1 || text.name); } })
      .on('p#occ-sub', { element(e) { if (text.description) e.setInnerContent(text.description); } })
      .on('section#occ-app', { element(e) { e.setAttribute('data-made', ''); e.setInnerContent(made.app, { html: true }); e.after(made.after, { html: true }); } })
      .on('head', { element(e) { e.append(made.ld, { html: true }); } });
  }
  if (content) {
    rw = rw.on('title', { element(e) { e.setInnerContent(content.title); } })
      .on('meta[name="description"]', { element(e) { e.setAttribute('content', content.description); } })
      .on('meta[property="og:title"]', { element(e) { e.setAttribute('content', content.title); } })
      .on('meta[property="og:description"]', { element(e) { e.setAttribute('content', content.description); } })
      .on('meta[property="og:image"]', { element(e) { e.setAttribute('content', `${SITE}/img/og/${mine[0].id}.jpg`); } })
      .on('h1#occ-h1', { element(e) { e.setInnerContent(content.h1); } })
      .on('body', { element(e) { e.setAttribute('data-occ', top!); } })
      .on('h1#occ-h1', { element(e) { if (top === 'wedding') e.before('<p class="wd-eyebrow"><span lang="hi">शुभ विवाह</span> · Shubh Vivah</p>', { html: true }); } })
      .on('p#occ-sub', { element(e) { if (top === 'wedding') e.after(`<div class="wd-ctas"><a class="btn wd-btn-gold" href="#wd-designs">See the designs</a><a class="btn wd-btn-ghost" href="${mine[0].previewUrl}">Open a live demo</a></div>`, { html: true }); } })
      .on('section#occ-app', { element(e) {
        e.setInnerContent(`<section class="occ-block"><h2 class="occ-h2">Invitation designs</h2><div class="lb-grid occ-ssr">${mine.map((d, i) => cardHTML(d, i)).join('')}</div></section>`, { html: true });
        e.after(`<section class="wrap occ-seo prose">${content.body}<p class="occ-seo-links">See also: <a href="/invitations">all designs</a> · <a href="/pricing">pricing</a> · <a href="/help">how it works &amp; FAQs</a></p></section>`, { html: true }); } })
      .on('head', { element(e) { e.append(graph(ORG, breadcrumbs([['Home', '/'], ['Occasions', '/occasions'], [content.h1, meta.canonical]])), { html: true }); } });
  }
  const res = new Response(rw.transform(new Response(out.body, out)).body, { status: route.kind === 'missing' ? 404 : 200, headers: out.headers });
  res.headers.set('Cache-Control', 'public, max-age=60');
  if (!indexable) res.headers.set('X-Robots-Tag', 'noindex, follow');   // thin pages stay crawlable for links but out of search until they have designs and content
  return res;
}

const NIGHTLY = '30 21 * * *';   // 03:00 India time — must match wrangler.jsonc
export default {
  async scheduled(ev: ScheduledController, env: Env, ctx: ExecutionContext) {
    if (env.SUPABASE_SECRET_KEY) ctx.waitUntil(reconcileOrders(env, paidEvent(env)).catch(() => {}));
    if (env.SUPABASE_SECRET_KEY) ctx.waitUntil(reconcileVideo(env).catch(() => 0));   // every 15 minutes: payments whose confirmation never reached us
    if (ev.cron !== NIGHTLY) return;
    if (env.SUPABASE_SECRET_KEY) ctx.waitUntil(rpc(env, 'housekeeping', {}).then(() => {}, () => {}));
    if (env.SUPABASE_SECRET_KEY) ctx.waitUntil(prune(env));                     // nightly: analytics older than 90 days → daily totals only
    if (env.SUPABASE_SECRET_KEY) ctx.waitUntil(expireInvitations(env).catch(() => {}));   // nightly: invitations 6 months past their event are removed
  },
  async fetch(req: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
    const url = new URL(req.url);
    // Canonical host + HTTPS
    if (url.hostname === 'www.nyotly.com' || (url.protocol === 'http:' && url.hostname === 'nyotly.com')) {
      url.hostname = 'nyotly.com'; url.protocol = 'https:';
      return Response.redirect(url.toString(), 301);
    }
    const was = req.method === 'GET' || req.method === 'HEAD' ? Object.keys(RENAMED).find(id => url.pathname.split('/').includes(id)) : undefined;   // a design that was renamed
    if (was) { url.pathname = url.pathname.split('/').map(p => p === was ? (RENAMED as Record<string, string>)[was] : p).join('/'); return Response.redirect(url.toString(), 301); }
    // One URL per page: no trailing slash, no .html (permanent redirects)
    if (url.pathname.length > 1 && url.pathname.endsWith('/')) { url.pathname = url.pathname.replace(/\/+$/, '') || '/'; return Response.redirect(url.toString(), 301); }
    if (/\.html$/.test(url.pathname) && !url.pathname.startsWith('/lab/')) { url.pathname = url.pathname === '/index.html' ? '/' : url.pathname.replace(/\.html$/, ''); return Response.redirect(url.toString(), 301); }
    const parts = url.pathname.split('/').filter(Boolean);
    if (env.INDEXNOW_KEY && url.pathname === `/${env.INDEXNOW_KEY}.txt`) return new Response(env.INDEXNOW_KEY, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
    try {
      if (parts[0] === 'api') {
        if (!env.SUPABASE_URL || !env.SUPABASE_SECRET_KEY) return err(503, 'Service is being configured. Please try again soon.');
        if (parts[1] === 'i' && parts[2]) return await apiPublic(env, req, parts[2].toLowerCase(), parts[3], ctx);
        if (parts[1] === 'manage') return await apiManage(env, req, parts.slice(2));
        if (parts[1] === 'my') return await apiMy(env, H_, req, parts.slice(2), ctx);
        if (parts[1] === 'create' && parts.length === 2) return await apiCreate(env, req);
        if (parts[1] === 'e' && parts.length === 2) return await collect(req, env, ctx);
        if (parts[1] === 'admin' && parts[2] === 'signin' && parts.length === 3) return await adminSignin(env, req);
        if (parts[1] === 'admin' && parts[2] === 'order-mobile' && parts.length === 3) return await adminOrderMobile(env, req);
        if (parts[1] === 'admin' && parts[2] === 'pin' && parts.length === 3) return await adminPin(env, req);
        if (parts[1] === 'admin' && parts[2] === 'pin' && parts[3] === 'set' && parts.length === 4) return await adminPinSet(env, req);
        if (parts[1] === 'admin' && parts[2] === 'portrait' && parts.length === 3) return await adminPortrait(env, req);
        if (parts[1] === 'admin' && parts[2] === 'designs' && parts.length <= 4) return await adminDesigns(env, req, parts[3], ctx);
        if (parts[1] === 'admin' && parts[2] === 'summary' && parts.length === 3 && req.method === 'GET') {
          if (!(await adminFromRequest(env, req, ['owner', 'admin', 'support']))) return err(403, 'Please sign in again.');
          return json(await adminSummary((path, max) => allRows(env, path, max), path => rows(env, path)), 200, { 'Cache-Control': 'private, no-store' });
        }
        if (parts[1] === 'partner' && parts[2] === 'mithilajodi' && parts[3] === 'key' && parts.length === 4 && req.method === 'GET') return json({ alg: 'Ed25519', x: await publicKey(env as any) }, 200, { 'Cache-Control': 'public, max-age=300' });
        if (parts[1] === 'video' && ['checkout', 'verify', 'status'].includes(parts[2] || '') && parts.length === 3) { if (!(await rateLimit(env, 'video', clientIp(req), 30, 3600))) return err(429, 'Too many tries. Please wait a little.'); return await videoApi(env, req, parts[2]!); }
        if (parts[1] === 'razorpay' && parts[2] === 'webhook' && parts.length === 3) return await razorpayWebhook(env, req, paidEvent(env));
        if (parts[1] === 'catalogue' && req.method === 'GET') return json(await getCatalogue(env, ctx), 200, { 'Cache-Control': 'public, max-age=60' });
        return err(404, 'Not found');
      }
      if (parts[0] === 'media' && parts[1] && req.method === 'GET') return await publicMedia(env, req, parts[1]);
      if (parts[0] === 'i' && parts[1] && SLUG_REDIRECTS[parts[1].toLowerCase()]) return Response.redirect(`${url.origin}/i/${SLUG_REDIRECTS[parts[1].toLowerCase()]}${url.search}`, 301);
      if (parts[0] === 'i' && parts[1] && parts.length === 2) return withHeaders(await guestPage(env, req, parts[1].toLowerCase(), ctx), { 'X-Robots-Tag': 'noindex, nofollow, noimageindex' });
      // personal guest link: never cached anywhere, never sent onwards as a referrer
      if (parts[0] === 'i' && parts[1] && parts.length === 3 && /^[A-Za-z0-9]{22}$/.test(parts[2])) return withHeaders(await guestPage(env, req, parts[1].toLowerCase(), ctx, parts[2]), { 'X-Robots-Tag': 'noindex, nofollow, noimageindex', 'Cache-Control': 'private, no-store', 'Referrer-Policy': 'no-referrer' });
      if (parts[0] === 'mem' && parts[1] && parts.length === 2 && req.method === 'GET') return await memoryPhoto(env, H_, req, parts[1], isLive);
      if (parts[0] === 'p' && parts[1] && parts.length === 2 && /^[0-9A-Za-z]{8}$/.test(parts[1])) return withHeaders(await servePage(env, req, 'pass'), { 'X-Robots-Tag': 'noindex, nofollow', 'Referrer-Policy': 'no-referrer', 'Cache-Control': 'no-store' });
      if (parts[0] === 'my-invitations' && parts.length === 1) return withHeaders(await servePage(env, req, 'my-invitations'), { 'X-Robots-Tag': 'noindex, nofollow', 'Referrer-Policy': 'no-referrer', 'Cache-Control': 'no-store', 'Permissions-Policy': 'camera=(self), microphone=(), geolocation=(), payment=()' });
      if (parts[0] === 'preview' && parts[1] && parts.length === 2) {
        const pg = await servePage(env, req, 'invite', { ...FRAMEABLE, 'X-Robots-Tag': 'noindex, follow' }), hints = openingPreloads(parts[1]);
        if (!getTemplate(parts[1])) return new Response(pg.body, { status: 404, headers: pg.headers });
        return hints ? new HTMLRewriter().on('head', { element(e) { e.append(hints, { html: true }); } }).transform(pg) : pg;
      }
      if (parts[0] === 'invitations' && parts.length === 1 && url.searchParams.has('format') && env.SUPABASE_SECRET_KEY) {
        const pid = FORMAT_TO_PRODUCT[url.searchParams.get('format') || ''];
        const c = await getCatalogue(env, ctx);
        if (!pid || !c.products.some(p => p.id === pid && p.status === 'active')) { url.searchParams.delete('format'); return Response.redirect(url.toString(), 301); }
      }
      if (parts[0] === 'guides' && parts.length === 2 && env.SUPABASE_SECRET_KEY) {        // a guide replaced by a published Journal article moves there
        const to = supersededGuides(await getJournal(env, ctx)).get(`/guides/${parts[1].toLowerCase()}`); if (to) return Response.redirect(`${url.origin}${to}`, 301);
      }
      if (parts[0] === 'guides' && parts.length <= 2) return await guidesPage(env, req, parts[1] ? parts[1].toLowerCase() : null, ctx);
      if (parts.length === 1 && LANDINGS.some(l => l.path === parts[0])) return await landingPage(env, req, ctx, parts[0]);
      if (url.pathname === '/pricing.md' && env.SUPABASE_SECRET_KEY) return withHeaders(new Response(pricingMd(liveDesigns(await getCatalogue(env, ctx))), { headers: { 'Content-Type': 'text/markdown; charset=utf-8', 'Cache-Control': 'public, max-age=300' } }));
      if (parts[0] === 'blog' && parts.length <= 3 && env.SUPABASE_SECRET_KEY) return await journalPage(env, req, ctx, 'en', parts.slice(1));
      if (parts[1] === 'blog' && parts.length === 3 && /^(hi|mai|mr|bn|gu|ta|te|pa)$/.test(parts[0]) && env.SUPABASE_SECRET_KEY) return await journalPage(env, req, ctx, parts[0], parts.slice(2));
      if (parts[0] === 'invitations' && parts[1] && parts.length === 2) return await designPage(env, req, ctx, parts[1].toLowerCase());
      if (parts[0] === 'invitations' && parts.length === 1 && env.SUPABASE_SECRET_KEY) return await invitationsPage(env, req, ctx);
      if (url.pathname === '/llms.txt' && env.SUPABASE_SECRET_KEY) {
        const [cat, jr] = await Promise.all([getCatalogue(env, ctx), getJournal(env, ctx).catch(() => null)]);
        const lv = liveDesigns(cat);
        let txt = llmsTxt(cat, { coverage: coverageText(cat, lv), guides: GUIDES.filter(g => g.topic).map(g => `- [${g.h1}](${guideUrl(g)}): ${g.description}`).join('\n') }) + `- [NYOTLY Journal](${SITE}/blog): articles on invitation wording, etiquette, RSVPs and Indian celebrations\n`;
        if (jr?.posts.length) txt += `\n## Journal articles\n${jr.posts.filter(p => p.lang === 'en').slice(0, 40).map(p => `- [${p.title}](${SITE}/blog/${p.slug})${p.dek ? `: ${p.dek}` : ''}`).join('\n')}\n`;
        return withHeaders(new Response(txt, { headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'public, max-age=300' } }));
      }
      // /create/<occasion> is the same Studio page (the script reads the path); kept out of search, /create itself is indexable
      if (parts[0] === 'create' && parts.length === 2 && /^[a-z-]{2,30}$/.test(parts[1])) return withHeaders(await withPartials(env, req, ctx, await servePage(env, req, 'create')), { 'X-Robots-Tag': 'noindex, follow' });
      if (['build', 'manage', 'studio', 'hub', 'my-invites'].includes(parts[0] || '') && parts.length === 1) return withHeaders(await withPartials(env, req, ctx, await env.ASSETS.fetch(req)), { 'X-Robots-Tag': 'noindex, nofollow', ...(['build', 'manage'].includes(parts[0]!) ? PAYABLE : {}) });
      if (parts[0] === 'video-invitation' && parts.length === 1) return withHeaders(await withPartials(env, req, ctx, await env.ASSETS.fetch(req)), PAYABLE);
      if (parts[0] === 'partials') return err(404, 'Not found');
      // template addresses that are not pages of their own
      if (parts.length === 1 && ({ design: 1, journal: 1, guide: 1 } as Record<string, number>)[parts[0]]) return Response.redirect(new URL(({ design: '/invitations', journal: '/blog', guide: '/guides' } as Record<string, string>)[parts[0]], req.url).toString(), 301);
      if (parts[0] === 'occasions' && env.SUPABASE_SECRET_KEY) return await occasionsPage(env, req, ctx, parts.slice(1));
      if (parts[0] === 'admin' && parts.length === 1) return withHeaders(await servePage(env, req, 'admin'), { 'X-Robots-Tag': 'noindex, nofollow', 'Referrer-Policy': 'no-referrer', 'Cache-Control': 'no-store' });
      if (url.pathname === '/sitemap.xml' && env.SUPABASE_SECRET_KEY) {
        const [cat, jr] = await Promise.all([getCatalogue(env, ctx), getJournal(env, ctx).catch(() => null)]);
        let xml = sitemapXml(cat);
        if (jr) {
          const gone = supersededGuides(jr);
          for (const old of gone.keys()) xml = xml.replace(`  <url><loc>${SITE}${old}</loc></url>\n`, '');
          xml = xml.replace('</urlset>', journalUrls(jr).map(u => `  <url><loc>${u.loc}</loc>${u.lastmod ? `<lastmod>${u.lastmod}</lastmod>` : ''}</url>`).join('\n') + '\n</urlset>');
        }
        return withHeaders(new Response(xml, { headers: { 'Content-Type': 'application/xml; charset=utf-8', 'Cache-Control': 'public, max-age=3600' } }));
      }
    } catch (e) {
      console.error('request failed', (e as Error).message); // never log tokens, bodies or personal data
      return err(500, 'Something went wrong. Please try again.');
    }
    const res = await env.ASSETS.fetch(req);
    if (res.status === 404 && req.method === 'GET' && !/\.[a-z0-9]{2,5}$/i.test(url.pathname)) {   // a helpful page, still status 404
      const page = await withPartials(env, req, ctx, await servePage(env, req, '404'));
      return new Response(page.body, { status: 404, headers: page.headers });
    }
    return withPartials(env, req, ctx, res);
  }
} satisfies ExportedHandler<Env>;
