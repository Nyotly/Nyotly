// NYOTLY — Invitation Management Platform (server side).
// Customer access without passwords or OTP: registered mobile number + Order ID → a short-lived session
// cookie (HttpOnly, Secure, SameSite=Strict). Collaborators join through a signed invite link instead.
// Every request re-checks on the server which invitations this session may see and what its role allows;
// ids sent by the browser are only ever used together with that check.
//
// Secrets: personal guest links, collaborator invites and mobile hashes are keyed with CUSTOMER_SECRET
// (falls back to RATE_SALT). Changing that secret would invalidate every guest link and stored mobile hash.

import { coverNames, functionNames } from '../public/engine/library/host.js';
type Json = Record<string, unknown>;
export interface PEnv { MEDIA?: R2Bucket; SUPABASE_URL: string; SUPABASE_SECRET_KEY: string; RATE_SALT: string; CUSTOMER_SECRET?: string; RAZORPAY_KEY_ID?: string }
export interface Inv { id: string; template_id: string; slug: string; is_demo: boolean; published_version: number; status: string; payment_status: string }

/** Helpers shared with worker.ts (injected so the modules stay independent). */
export interface H {
  sb(env: PEnv, path: string, init?: RequestInit, prefer?: string): Promise<Response>;
  rows<T = Json>(env: PEnv, path: string): Promise<T[]>;
  /** Every matching row, in pages of 1,000 (the database never returns more than 1,000 at once). */
  all<T = Json>(env: PEnv, path: string, max?: number): Promise<T[]>;
  rpc<T = unknown>(env: PEnv, fn: string, args: Json): Promise<{ ok: boolean; data?: T; error?: string }>;
  json(data: unknown, status?: number, extra?: Record<string, string>): Response;
  err(status: number, message: string, extra?: Json): Response;
  rateLimit(env: PEnv, scope: string, id: string, limit: number, windowSec: number): Promise<boolean>;
  sha256Hex(s: string): Promise<string>;
  clientIp(req: Request): string;
  newToken(): string;
  getTemplate(id: string): any;
  loadContent(env: PEnv, inv: Inv): Promise<Json | null>;
}

// ───────── small crypto helpers ─────────
const B62 = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz';
const CROCK = '0123456789ABCDEFGHJKMNPQRSTVWXYZ';
const secretOf = (env: PEnv) => env.CUSTOMER_SECRET || env.RATE_SALT;
async function hmacBytes(secret: string, msg: string): Promise<Uint8Array> {
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return new Uint8Array(await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(msg)));
}
const hex = (b: Uint8Array) => [...b].map(x => x.toString(16).padStart(2, '0')).join('');
const b62 = (b: Uint8Array, n: number) => [...b].slice(0, n).map(x => B62[x % 62]).join('');   // 62 does not divide 256: tiny bias, irrelevant for 12 chars of an HMAC
export const randomKey = (n: number, alphabet = B62): string => { const b = crypto.getRandomValues(new Uint8Array(n * 2)); let s = ''; for (const x of b) { if (x < Math.floor(256 / alphabet.length) * alphabet.length) s += alphabet[x % alphabet.length]; if (s.length === n) break; } return s.length === n ? s : randomKey(n, alphabet); };
export function sameStr(a: string, b: string): boolean { if (a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; }
/** A signed link token: 10-char key stored in the database + 12-char HMAC only the Worker can make. */
export async function signKey(env: PEnv, purpose: string, key: string): Promise<string> { return key + b62(await hmacBytes(secretOf(env), `${purpose}:${key}`), 12); }
export async function openKey(env: PEnv, purpose: string, token: string, keyLen: number): Promise<string | null> {
  if (typeof token !== 'string' || token.length !== keyLen + 12 || !/^[A-Za-z0-9]+$/.test(token)) return null;
  const key = token.slice(0, keyLen);
  return sameStr(await signKey(env, purpose, key), token) ? key : null;
}

// ───────── mobile numbers and Order IDs ─────────
/** Indian 10-digit numbers (with or without +91 / 0) → +91XXXXXXXXXX; other countries need a leading +. */
export function normMobile(raw: unknown): string | null {
  let s = String(raw ?? '').replace(/[\s().-]/g, '');
  if (/^\+?91[6-9]\d{9}$/.test(s)) return '+91' + s.slice(-10);
  if (/^0?[6-9]\d{9}$/.test(s)) return '+91' + s.slice(-10);
  if (/^\+[1-9]\d{7,14}$/.test(s)) return s;
  return null;
}
export async function mobileHash(env: PEnv, e164: string): Promise<string> { return hex(await hmacBytes(secretOf(env), `mobile:${e164}`)); }
export function normOrderRef(raw: unknown): string | null {
  let s = String(raw ?? '').toUpperCase().replace(/[\s_-]/g, '').replace(/O/g, '0').replace(/[IL]/g, '1').replace(/U/g, 'V');
  if (s.startsWith('NY')) s = s.slice(2);
  if (!/^[0-9A-HJKMNP-TV-Z]{12}$/.test(s)) return null;
  return `NY-${s.slice(0, 4)}-${s.slice(4, 8)}-${s.slice(8, 12)}`;
}
export const maskMobile = (last4: string | null) => last4 ? `•••••• ${last4}` : null;

// ───────── roles ─────────
export type Role = 'owner' | 'admin' | 'guest_manager' | 'coordinator' | 'viewer';
const PERMS: Record<Role, string[]> = {
  owner:         ['view', 'edit', 'guests_read', 'guests_write', 'contacts', 'export', 'messages', 'settings', 'eventday', 'moderate', 'analytics', 'collaborators', 'payments'],
  admin:         ['view', 'edit', 'guests_read', 'guests_write', 'contacts', 'export', 'messages', 'settings', 'eventday', 'moderate', 'analytics'],
  guest_manager: ['view', 'guests_read', 'guests_write', 'contacts', 'export', 'messages', 'analytics'],
  coordinator:   ['view', 'guests_read', 'eventday'],
  viewer:        ['view', 'guests_read', 'analytics'],
};
export const ROLE_LABEL: Record<Role, string> = { owner: 'Owner', admin: 'Administrator', guest_manager: 'Guest manager', coordinator: 'Event coordinator', viewer: 'Read-only viewer' };
export const can = (role: Role, p: string) => PERMS[role].includes(p);

// ───────── sessions ─────────
export const COOKIE = '__Host-nyc';
const SESSION_HOURS = 24;
export interface Session { id: string; mobile_hash: string | null; collaborator_id: string | null; order_ids: string[]; actor: string }
export function readCookie(req: Request, name: string): string {
  const c = req.headers.get('Cookie') || '';
  for (const part of c.split(';')) { const [k, ...v] = part.trim().split('='); if (k === name) return v.join('='); }
  return '';
}
const setCookie = (token: string, maxAge: number) => `${COOKIE}=${token}; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=${maxAge}`;
async function startSession(env: PEnv, h: H, who: { mobile_hash?: string; collaborator_id?: string; order_ids?: string[] }): Promise<string | null> {
  const token = h.newToken();
  const r = await h.sb(env, '/rest/v1/customer_sessions', { method: 'POST', body: JSON.stringify({ token_hash: await h.sha256Hex(token), mobile_hash: who.mobile_hash || null, collaborator_id: who.collaborator_id || null, order_ids: who.order_ids || [], expires_at: new Date(Date.now() + SESSION_HOURS * 3600e3).toISOString() }) }, 'return=minimal');
  return r.ok ? token : null;
}
export async function sessionFrom(env: PEnv, h: H, req: Request): Promise<Session | null> {
  const token = readCookie(req, COOKIE);
  if (!/^[A-Za-z0-9_-]{43}$/.test(token)) return null;
  const now = new Date().toISOString();
  const s = (await h.rows<any>(env, `customer_sessions?token_hash=eq.${await h.sha256Hex(token)}&revoked_at=is.null&expires_at=gt.${now}&select=id,mobile_hash,collaborator_id,order_ids,last_seen_at&limit=1`))[0];
  if (!s) return null;
  if (Date.now() - Date.parse(s.last_seen_at) > 10 * 60e3) await h.sb(env, `/rest/v1/customer_sessions?id=eq.${s.id}`, { method: 'PATCH', body: JSON.stringify({ last_seen_at: now }) }, 'return=minimal').catch(() => {});
  let actor = 'Owner';
  if (s.collaborator_id) {
    const c = (await h.rows<any>(env, `collaborators?id=eq.${s.collaborator_id}&status=eq.active&select=name,role&limit=1`))[0];
    if (!c) return null;                                     // access revoked → the session stops working at once
    actor = `${c.name} (${ROLE_LABEL[c.role as Role]})`;
  }
  return { id: s.id, mobile_hash: s.mobile_hash, collaborator_id: s.collaborator_id, order_ids: s.order_ids || [], actor };
}

/** Which invitations this session may open, with its role on each. Owner = the paid orders this host has proven
 *  with that order's own ID. The mobile number alone proves nothing: anyone can type someone else's number at checkout. */
export async function accessible(env: PEnv, h: H, s: Session): Promise<{ inv_id: string; role: Role }[]> {
  if (s.mobile_hash) {
    if (!s.order_ids.length) return [];
    const o = await h.rows<{ invitation_id: string }>(env, `orders?id=in.(${s.order_ids.join(',')})&mobile_hash=eq.${s.mobile_hash}&status=eq.paid&select=invitation_id`);
    return [...new Set(o.map(x => x.invitation_id))].map(inv_id => ({ inv_id, role: 'owner' as Role }));
  }
  const c = (await h.rows<any>(env, `collaborators?id=eq.${s.collaborator_id}&status=eq.active&select=invitation_id,role&limit=1`))[0];
  return c ? [{ inv_id: c.invitation_id, role: c.role as Role }] : [];
}
const INV_COLS = 'id,template_id,slug,is_demo,published_version,status,payment_status,settings,updated_at';
/** Resolve one invitation by slug for this session, or null. The slug alone grants nothing. */
export async function access(env: PEnv, h: H, s: Session, slug: string): Promise<{ inv: Inv & { settings: Json; updated_at: string }; role: Role } | null> {
  if (!/^[a-z0-9](?:[a-z0-9-]{1,58}[a-z0-9])$/.test(slug)) return null;
  const inv = (await h.rows<any>(env, `invitations?slug=eq.${slug}&select=${INV_COLS}&limit=1`))[0];
  if (!inv || inv.status === 'suspended') return null;
  const mine = (await accessible(env, h, s)).find(x => x.inv_id === inv.id);
  return mine ? { inv, role: mine.role } : null;
}
export async function audit(env: PEnv, h: H, invId: string, actor: string, action: string, detail?: Json) {
  await h.sb(env, '/rest/v1/invitation_audit', { method: 'POST', body: JSON.stringify({ invitation_id: invId, actor: actor.slice(0, 80), action, detail: detail || null }) }, 'return=minimal').catch(() => {});
}

// ───────── RSVP maths (shared by dashboard, analytics, insights and event day) ─────────
export const respOf = (r: any): 'yes' | 'no' | 'maybe' => r.response || (r.attending ? 'yes' : 'no');
export const MEALS: Record<string, string> = { veg: 'Vegetarian', nonveg: 'Non-vegetarian', vegan: 'Vegan', jain: 'Jain', other: 'Other' };
export function rsvpSummary(list: any[]) {
  const s = { responses: list.length, yes: 0, no: 0, maybe: 0, attendees: 0, accompanying: 0, meals: {} as Record<string, number> };
  for (const r of list) {
    const v = respOf(r); s[v]++;
    if (v === 'yes') { s.attendees += r.guest_count; s.accompanying += Math.max(0, r.guest_count - 1); for (const [k, n] of Object.entries(r.meals || {})) s.meals[k] = (s.meals[k] || 0) + (Number(n) || 0); }
  }
  return s;
}
/** Function-wise counts: explicit per-function answers first; older responses that only listed functions count with their party size. */
export function functionCounts(list: any[], fnNames: string[]) {
  const out: Record<string, { yes: number; maybe: number; no: number; people: number }> = {};
  for (const f of fnNames) out[f] = { yes: 0, maybe: 0, no: 0, people: 0 };
  for (const r of list) {
    const fr = r.function_responses as Record<string, { r: string; n?: number }> | null;
    if (fr) { for (const [f, a] of Object.entries(fr)) { if (!out[f]) continue; const k = (a.r === 'yes' || a.r === 'no' || a.r === 'maybe') ? a.r : 'no'; out[f][k]++; if (k === 'yes') out[f].people += Number(a.n) || r.guest_count || 1; } continue; }
    if (respOf(r) !== 'yes') continue;
    const fns: string[] = r.details?.functions?.length ? r.details.functions : fnNames;
    for (const f of fns) if (out[f]) { out[f].yes++; out[f].people += r.guest_count; }
  }
  return out;
}
export const fnNamesOf = (content: any): string[] => functionNames(content);

// ───────── public settings (safe to send to guests) ─────────
export function publicSettings(settings: any) {
  const r = settings?.rsvp || {}, m = settings?.memories || {};
  return {
    rsvp: { allowMaybe: r.allowMaybe !== false, askMeal: !!r.askMeal, mealOptions: (Array.isArray(r.mealOptions) ? r.mealOptions : Object.keys(MEALS)).filter((k: string) => MEALS[k]), perFunction: !!r.perFunction,
      questions: (Array.isArray(r.questions) ? r.questions : []).slice(0, 8), showPass: r.showPass !== false },
    memories: { wishesOpen: m.wishesOpen !== false, photosOpen: !!m.photosOpen, show: !!m.show, thankYou: typeof m.thankYou === 'string' ? m.thankYou : '', announcement: typeof m.announcement === 'string' ? m.announcement : '', videoUrl: typeof m.videoUrl === 'string' ? m.videoUrl : '', archived: !!m.archived },
  };
}
/** An invitation made in the Studio: guests can add photos only when that is part of its design (and so of its price). It is then on
 *  until the host switches it off. Ready designs are not affected. */
export function studioSettings(settings: any, content: any) {
  const doc = content?.studio?.doc; if (!doc) return settings;
  return { ...(settings || {}), memories: { ...(settings?.memories || {}), photosOpen: doc.gp === true && settings?.memories?.photosOpen !== false } };
}
/** Validate host settings from the dashboard; anything unknown is dropped. */
/** Personal invitation messages, one per guest, kept in settings.guestMsg { guestId: text }. Never part of publicSettings: a guest's own
 *  link gets only that guest's message. The settings column holds under 20,000 bytes, so there is room for about 40 long ones. */
export const guestMessage = (settings: any, guestId: string): string | null => { const v = settings?.guestMsg?.[guestId]; return typeof v === 'string' && v ? v : null; };
export function withGuestMessage(settings: any, guestId: string, text: string): any | null {   // null: no room left
  const all: Record<string, string> = { ...(settings?.guestMsg || {}) }; if (text) all[guestId] = text; else delete all[guestId];
  const next = { ...(settings || {}), guestMsg: all }; if (!Object.keys(all).length) delete next.guestMsg;
  return text && new TextEncoder().encode(JSON.stringify(next)).length > 17000 ? null : next;
}
export function cleanSettings(input: any, prev: any) {
  const t = (v: unknown, n: number) => typeof v === 'string' ? v.replace(/[\u0000-\u0008\u000B-\u001F\u007F<>]/g, '').trim().slice(0, n) : '';
  const out: any = { ...(prev || {}) };
  if (input?.rsvp && typeof input.rsvp === 'object') {
    const r = input.rsvp;
    const qs = (Array.isArray(r.questions) ? r.questions : []).slice(0, 8).map((q: any, i: number) => ({
      id: typeof q?.id === 'string' && /^[a-z0-9]{1,12}$/.test(q.id) ? q.id : `q${i + 1}`, label: t(q?.label, 120), type: ['text', 'yesno', 'choice'].includes(q?.type) ? q.type : 'text',
      options: q?.type === 'choice' ? (Array.isArray(q.options) ? q.options : []).map((o: unknown) => t(o, 40)).filter(Boolean).slice(0, 8) : [], required: !!q?.required,
    })).filter((q: any) => q.label && (q.type !== 'choice' || q.options.length >= 2));
    const ids = new Set<string>(); for (const q of qs) { let k = 1; while (ids.has(q.id)) q.id = `q${k++}`; ids.add(q.id); }   // two questions never share an answer
    out.rsvp = { allowMaybe: r.allowMaybe !== false, askMeal: !!r.askMeal, mealOptions: (Array.isArray(r.mealOptions) ? r.mealOptions : []).filter((k: string) => MEALS[k]), perFunction: !!r.perFunction, questions: qs, showPass: r.showPass !== false, notify: !!r.notify };
    if (!out.rsvp.mealOptions.length) out.rsvp.mealOptions = Object.keys(MEALS);
  }
  if (input?.memories && typeof input.memories === 'object') {
    const m = input.memories, url = t(m.videoUrl, 300);
    out.memories = { wishesOpen: m.wishesOpen !== false, photosOpen: !!m.photosOpen, show: !!m.show, thankYou: t(m.thankYou, 1000), announcement: t(m.announcement, 600),
      videoUrl: /^https:\/\/(www\.)?(youtube\.com|youtu\.be|vimeo\.com|drive\.google\.com|photos\.app\.goo\.gl)\//.test(url) ? url : '', archived: !!m.archived };
  }
  if (input?.tables && Array.isArray(input.tables)) out.tables = input.tables.map((x: unknown) => t(x, 40)).filter(Boolean).slice(0, 200);
  return out;
}

// ───────── sign-in (POST /api/my/login) ─────────
const sleep = (ms: number) => new Promise(r => setTimeout(r, ms));
async function lim(env: PEnv, h: H, scope: string, id: string, limit: number, windowSec: number): Promise<boolean> {   // fails CLOSED (sign-in)
  const key = `${scope}:${(await h.sha256Hex(env.RATE_SALT + '|' + id)).slice(0, 32)}`;
  const r = await h.rpc<boolean>(env, 'hit_rate_limit', { p_key: key, p_limit: limit, p_window_seconds: windowSec });
  return r.ok && r.data === true;
}
async function login(env: PEnv, h: H, req: Request): Promise<Response> {
  if ((Number(req.headers.get('Content-Length')) || 0) > 1024) return h.err(413, 'Too much data.');
  const b = await req.json().catch(() => null) as any;
  const mobile = normMobile(b?.mobile), ref = normOrderRef(b?.orderId);
  const generic = () => h.err(401, 'We could not find an order with these details. Check the mobile number and the Order ID on your receipt.');
  if (!mobile || !ref) return h.err(422, 'Enter the mobile number you used at checkout and your Order ID (it starts with NY-).');
  const ip = h.clientIp(req), mh = await mobileHash(env, mobile);
  // Attempt limits (any outcome counts): per network, per mobile number from that network
  // (so a stranger's wrong guesses cannot lock the real host out) and per Order ID, plus a high global ceiling.
  const ok = await lim(env, h, 'my-ip', ip, 10, 900) && await lim(env, h, 'my-mob', `${mh}|${ip}`, 8, 3600) && await lim(env, h, 'my-ref', ref, 8, 3600) && await lim(env, h, 'my-all', 'global', 20000, 3600);
  if (!ok) {
    await h.sb(env, '/rest/v1/admin_audit_log', { method: 'POST', body: JSON.stringify({ event: 'customer_signin_locked', ok: false, user_id: null, detail: {} }) }).catch(() => {});
    return h.err(429, 'Too many attempts. For your security, please wait 15 minutes and try again.');
  }
  const o = (await h.rows<any>(env, `orders?ref=eq.${ref}&status=eq.paid&select=id,mobile_hash&limit=1`))[0];
  if (!o || !o.mobile_hash || !sameStr(o.mobile_hash, mh)) {
    // progressive delay: each recent failure from this network slows the next answer a little
    const fails = await h.rpc<boolean>(env, 'hit_rate_limit', { p_key: `my-fail:${(await h.sha256Hex(env.RATE_SALT + '|' + ip)).slice(0, 32)}`, p_limit: 1, p_window_seconds: 900 });
    await sleep(fails.ok && fails.data === false ? 1500 : 400);
    return generic();
  }
  // Already signed in with this number? Then this Order ID is added to what the host can open.
  const cur = await sessionFrom(env, h, req);
  const known = cur?.mobile_hash && sameStr(cur.mobile_hash, mh) ? cur.order_ids : [];
  const token = await startSession(env, h, { mobile_hash: mh, order_ids: [...new Set([...known, o.id as string])].slice(-50) });
  if (token && cur) await h.sb(env, `/rest/v1/customer_sessions?id=eq.${cur.id}`, { method: 'PATCH', body: JSON.stringify({ revoked_at: new Date().toISOString() }) }, 'return=minimal').catch(() => {});
  if (!token) return h.err(500, 'Could not sign you in. Please try again.');
  return h.json({ ok: true }, 200, { 'Set-Cookie': setCookie(token, SESSION_HOURS * 3600) });
}

// ───────── collaborator join (POST /api/my/join) ─────────
async function join(env: PEnv, h: H, req: Request): Promise<Response> {
  const b = await req.json().catch(() => null) as any;
  if (!(await lim(env, h, 'my-join', h.clientIp(req), 20, 900))) return h.err(429, 'Too many attempts. Please wait a few minutes.');
  const key = await openKey(env, 'collab', String(b?.code || ''), 12);
  if (!key) return h.err(401, 'This invitation link is not valid. Ask the host to send it again.');
  const c = (await h.rows<any>(env, `collaborators?invite_key=eq.${key}&status=neq.revoked&select=id,invitation_id,status&limit=1`))[0];
  if (!c) return h.err(401, 'This invitation link is not valid. Ask the host to send it again.');
  if (c.status === 'invited') {
    await h.sb(env, `/rest/v1/collaborators?id=eq.${c.id}`, { method: 'PATCH', body: JSON.stringify({ status: 'active', accepted_at: new Date().toISOString() }) }, 'return=minimal');
    await audit(env, h, c.invitation_id, 'Collaborator', 'collaborator_joined', { id: c.id });
  }
  const token = await startSession(env, h, { collaborator_id: c.id });
  if (!token) return h.err(500, 'Could not open the invitation. Please try again.');
  return h.json({ ok: true }, 200, { 'Set-Cookie': setCookie(token, SESSION_HOURS * 3600) });
}

// ───────── /api/my router ─────────
import { workspace } from './workspace';
export async function apiMy(env: PEnv, h: H, req: Request, parts: string[], ctx?: ExecutionContext): Promise<Response> {
  // Changes must come from a NYOTLY page: browsers send Origin (or at least Sec-Fetch-Site) on every non-GET fetch.
  if (req.method !== 'GET') {
    const origin = req.headers.get('Origin'), site = req.headers.get('Sec-Fetch-Site');
    if (origin ? origin !== new URL(req.url).origin : site !== 'same-origin') return h.err(403, 'Not allowed');
  }
  const [a, b, ...rest] = parts;
  if (a === 'login' && req.method === 'POST') return login(env, h, req);
  if (a === 'join' && req.method === 'POST') return join(env, h, req);
  const s = await sessionFrom(env, h, req);
  if (a === 'logout' && req.method === 'POST') {
    if (s) await h.sb(env, `/rest/v1/customer_sessions?id=eq.${s.id}`, { method: 'PATCH', body: JSON.stringify({ revoked_at: new Date().toISOString() }) }, 'return=minimal');
    return h.json({ ok: true }, 200, { 'Set-Cookie': setCookie('', 0) });
  }
  if (!s) return h.err(401, 'Please sign in.', { code: 'signin' });
  if (a === 'logout-all' && req.method === 'POST' && s.mobile_hash) {   // sign out every device that opened these orders
    await h.sb(env, `/rest/v1/customer_sessions?mobile_hash=eq.${s.mobile_hash}&order_ids=ov.{${s.order_ids.join(',')}}&revoked_at=is.null`, { method: 'PATCH', body: JSON.stringify({ revoked_at: new Date().toISOString() }) }, 'return=minimal');
    return h.json({ ok: true }, 200, { 'Set-Cookie': setCookie('', 0) });
  }
  if (!a && req.method === 'GET') return listInvitations(env, h, s, req);
  if (a === 'inv' && b) {
    const acc = await access(env, h, s, b.toLowerCase());
    if (!acc) return h.err(404, 'Invitation not found.');
    return workspace(env, h, req, s, acc, rest, ctx);
  }
  return h.err(404, 'Not found');
}

async function listInvitations(env: PEnv, h: H, s: Session, req: Request): Promise<Response> {
  const list = await accessible(env, h, s);
  if (!list.length) return h.json({ invitations: [], role: s.mobile_hash ? 'owner' : 'collaborator', actor: s.actor });
  const ids = list.map(x => x.inv_id).join(',');
  const [invs, orders, guests, rsvps] = await Promise.all([
    h.rows<any>(env, `invitations?id=in.(${ids})&select=${INV_COLS}`),
    s.mobile_hash ? h.rows<any>(env, `orders?id=in.(${s.order_ids.join(',')})&status=eq.paid&mobile_hash=eq.${s.mobile_hash}&select=invitation_id,ref,mode,paid_at&order=paid_at.desc`) : Promise.resolve([]),
    h.all<any>(env, `guests?invitation_id=in.(${ids})&select=invitation_id,first_open_at`),
    h.all<any>(env, `rsvps?invitation_id=in.(${ids})&select=invitation_id,attending,response,guest_count`),
  ]);
  const out = [];
  for (const inv of invs) {
    const role = list.find(x => x.inv_id === inv.id)!.role;
    const content: any = await h.loadContent(env, inv) || {};
    const cfg = h.getTemplate(inv.template_id);
    const g = guests.filter(x => x.invitation_id === inv.id), rs = rsvps.filter(x => x.invitation_id === inv.id);
    out.push({
      slug: inv.slug, role, roleLabel: ROLE_LABEL[role], names: coverNames(content) || cfg?.name || 'Invitation',
      design: cfg?.name || inv.template_id, occasion: cfg?.occasion || '', thumb: `/img/designs/${inv.template_id}-phone-400.webp`, date: content.cover?.date || null,
      status: inv.status !== 'active' ? inv.status : inv.payment_status === 'unpaid' ? 'practice' : 'live', updated: inv.updated_at,
      orders: role === 'owner' ? orders.filter(o => o.invitation_id === inv.id).map(o => ({ ref: o.ref, mode: o.mode, paidAt: o.paid_at })) : [],
      guests: g.length, opened: g.filter(x => x.first_open_at).length, rsvp: rsvpSummary(rs), guestUrl: `${new URL(req.url).origin}/i/${inv.slug}`,
    });
  }
  out.sort((x, y) => String(y.updated).localeCompare(String(x.updated)));
  return h.json({ invitations: out, role: s.mobile_hash ? 'owner' : 'collaborator', actor: s.actor });
}
