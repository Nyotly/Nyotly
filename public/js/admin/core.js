// NYOTLY Command Centre — shared core: elements, session, database calls, toasts, number formatting.
// Admin rights are enforced by the database (Row Level Security + is_admin()).
// This page only carries the admin's own short-lived session, kept in this browser tab (sessionStorage).
import { SUPABASE_URL as U, SUPABASE_PUBLISHABLE_KEY as PK } from '../supabase-public.js';
export { U, PK };

export const $ = (tag, attrs = {}, ...kids) => {
  const el = tag === 'svg' || attrs?.svg ? document.createElementNS('http://www.w3.org/2000/svg', tag) : document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false || k === 'svg') continue;
    if (k === 'class') el.setAttribute('class', v); else if (k === 'text') el.textContent = v;
    else if (k.startsWith('on')) el.addEventListener(k.slice(2), v); else if (k === 'value') el.value = v; else if (k === 'checked') el.checked = !!v; else el.setAttribute(k, v === true ? '' : v);
  }
  for (const c of kids.flat()) if (c != null && c !== false && c !== '') el.append(c.nodeType ? c : document.createTextNode(String(c)));
  return el;
};
export const svg = (inner, cls = '') => { const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); s.setAttribute('viewBox', '0 0 24 24'); s.setAttribute('aria-hidden', 'true'); if (cls) s.setAttribute('class', cls); s.innerHTML = inner; return s; };
export const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ── session ── */
const KEY = 'nyotly-cc-session';
const MAX_AGE = 12 * 3600;                                                     // sign in again after 12 hours, whatever happens
export let session = null;
export function saveSession(s) { session = s; try { s ? sessionStorage.setItem(KEY, JSON.stringify(s)) : sessionStorage.removeItem(KEY); } catch {} }
export function loadSession() {
  try { const s = JSON.parse(sessionStorage.getItem(KEY) || 'null'); if (s && s.signed_at && Date.now() / 1000 - s.signed_at > MAX_AGE) { sessionStorage.removeItem(KEY); return null; } session = s; return s; } catch { return null; }
}
export const fromTokens = (t, extra = {}) => ({ access_token: t.access_token, refresh_token: t.refresh_token, expires_at: Number(t.expires_at) || Date.now() / 1000 + Number(t.expires_in || 3600), signed_at: session?.signed_at || Date.now() / 1000, ...extra });
export const claims = () => { try { return JSON.parse(atob(session.access_token.split('.')[1].replace(/-/g, '+').replace(/_/g, '/'))); } catch { return {}; } };
export const isTwoStep = () => !!claims().aal;          // a valid sign-in; the database decides what it may see (is_admin)

let onExpired = () => {};
export const setOnExpired = fn => { onExpired = fn; };
async function refresh() {
  const r = await fetch(`${U}/auth/v1/token?grant_type=refresh_token`, { method: 'POST', headers: { apikey: PK, 'Content-Type': 'application/json' }, body: JSON.stringify({ refresh_token: session.refresh_token }) });
  if (!r.ok) throw new Error('expired');
  saveSession(fromTokens(await r.json(), { signed_at: session.signed_at }));
}
export async function api(path, init = {}) {
  if (session?.signed_at && Date.now() / 1000 - session.signed_at > MAX_AGE) { onExpired('For your security, please sign in again (12-hour limit).'); throw new Error('Session ended'); }
  if (session && session.expires_at - 60 < Date.now() / 1000) await refresh().catch(() => { onExpired('Your session expired. Please sign in again.'); throw new Error('Session ended'); });
  const r = await fetch(`${U}${path}`, { ...init, headers: { apikey: PK, Authorization: `Bearer ${session?.access_token || PK}`, ...(init.body && !(init.body instanceof Blob) ? { 'Content-Type': 'application/json' } : {}), ...(init.headers || {}) } });
  if (!r.ok) { const j = await r.json().catch(() => ({})); const e = new Error(j.message || j.msg || j.error_description || `Request failed (${r.status})`); e.status = r.status; e.code = j.code || j.error_code; throw e; }
  return r.status === 204 ? null : r.json().catch(() => null);
}
export const rest = (p, init) => api(`/rest/v1/${p}`, init);
export const write = (p, method, body) => rest(p, { method, body: JSON.stringify(body), headers: { Prefer: 'return=representation' } });
export const rpc = (fn, args = {}) => rest(`rpc/${fn}`, { method: 'POST', body: JSON.stringify(args) });

/* ── toasts ── */
let toastT;
export function toast(msg, bad) {
  let t = document.querySelector('.cc-toast');
  if (!t) { t = $('div', { class: 'cc-toast', role: 'status', 'aria-live': 'polite' }); document.body.append(t); }
  t.className = `cc-toast is-show ${bad ? 'is-bad' : 'is-good'}`; t.textContent = msg;
  clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('is-show'), 3200);
}

/* ── numbers ── */
export const num = n => Number(n || 0).toLocaleString('en-IN');
export const rupee = n => `₹${Number(n || 0).toLocaleString('en-IN')}`;
export const when = d => new Date(d).toLocaleString('en-IN', { dateStyle: 'medium', timeStyle: 'short' });
/** Count up once (0.8 s); instant when motion is reduced. Figures keep tabular digits so they don't jump. */
export function countUp(el, to) {
  const target = Number(to) || 0;
  if (reduce || target === 0) { el.textContent = num(target); return; }
  const t0 = performance.now(), dur = 800;
  const step = t => { const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3); el.textContent = num(Math.round(target * e)); if (k < 1) requestAnimationFrame(step); };
  requestAnimationFrame(step);
}
